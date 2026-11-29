#!/usr/bin/env python3
"""Step 2. Does removing state-sensitive CpGs (as predicted by AlphaGenome 2) give a clock that reads cell composition less?

Decided before looking at any result:
  * State sensitivity of a CpG = SD of predicted methylation across 16 normal blood and marrow cell states.
  * Primary filter: keep the 50% of CpGs with the lowest predicted state sensitivity (25% and 75% as sensitivity checks).
  * Every clock is an elastic net (l1 ratio 0.5, 5-fold CV for the penalty) trained on the same 80% of GSE40279.
  * Comparators: all CpGs; a random 50% (5 draws); the 50% with lowest MEASURED cell-type SD (sorted blood, GSE35069);
    the 50% with the HIGHEST predicted sensitivity; and the published Horvath, Hannum and PhenoAge clocks.
  * Tests: hold-out accuracy; spread of predicted age across purified cell types of the same donor (GSE35069);
    in TCGA-LAML, how much age acceleration depends on blast percentage and FAB class, and its link to survival.
"""
import json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd, scipy.stats as st
from sklearn.linear_model import ElasticNetCV
from lifelines import CoxPHFitter

warnings.filterwarnings('ignore')
BUNDLE, D, OUT = Path(sys.argv[1]), Path('data'), Path('results'); OUT.mkdir(exist_ok=True)
SEED = 20261128
rng = np.random.default_rng(SEED)

arr = pd.read_csv(BUNDLE / 'clock/array_cpgs.csv.gz'); probes = arr['probe'].to_numpy()
z = np.load(BUNDLE / 'clock/predicted_beta.npz'); pred = z['beta'].astype(np.float32); conds = [str(c) for c in z['conditions']]
NORMAL = ['HSC', 'MPP', 'CMP', 'GMP', 'MEP', 'Monocyte', 'Erythroblast', 'Megakaryocyte', 'B cell', 'T cell',
          'blood CD14 monocyte', 'blood B cell', 'blood CD4 T cell', 'blood CD8 T cell', 'blood NK cell', 'blood neutrophil']
NORMAL = [c for c in NORMAL if c in conds]
state_sd = np.nanstd(pred[:, [conds.index(c) for c in NORMAL]], axis=1)

Xh = np.load(D / 'hannum_X.npy'); Sh = pd.read_csv(D / 'hannum_samples.csv')
Xr = np.load(D / 'reinius_X.npy'); Sr = pd.read_csv(D / 'reinius_samples.csv')
Xt = np.load(D / 'tcga_X.npy');   St = pd.read_csv(D / 'tcga_samples.csv')
Xq = np.load(D / 'qu_X.npy');     Sq = pd.read_csv(D / 'qu_samples.csv')

# CpGs usable everywhere: measured in at least 98% of samples of every cohort, and predicted
ok = np.isfinite(state_sd)
for X in (Xh, Xr, Xt, Xq): ok &= np.isfinite(X).mean(axis=0) >= 0.98
U = np.where(ok)[0]
print(f'{len(U):,} of {len(probes):,} predicted CpGs are measured in all four cohorts; {len(NORMAL)} normal states define state sensitivity')

tr_mean = np.nanmean(Xh, axis=0)
def fill(X):                                   # residual missing values -> training-cohort mean of that CpG
    X = X.copy(); m = ~np.isfinite(X); X[m] = np.broadcast_to(tr_mean, X.shape)[m]; return X
Xh, Xr, Xt, Xq = fill(Xh), fill(Xr), fill(Xt), fill(Xq)

# measured cell-type variability (the empirical alternative to the model's prediction)
PURE = ['CD4+ T cells', 'CD8+ T cells', 'CD14+ Monocytes', 'CD19+ B cells', 'CD56+ NK cells', 'Neutrophils', 'Eosinophils']
ct_means = np.stack([Xr[(Sr['cell_type'] == c).to_numpy()].mean(axis=0) for c in PURE])
meas_sd = ct_means.std(axis=0)
rho_pred_meas = st.spearmanr(state_sd[U], meas_sd[U])[0]
print(f'predicted state SD vs measured cell-type SD across CpGs: Spearman {rho_pred_meas:.2f}')

# ---------------------------------------------------------------------- feature sets
def lowest(score, frac): s = score[U]; return U[s <= np.quantile(s, frac)]
def highest(score, frac): s = score[U]; return U[s >= np.quantile(s, 1 - frac)]
ARMS = {'All CpGs': U,
        'AG2 filter (lowest 50%)': lowest(state_sd, .5), 'AG2 filter (lowest 25%)': lowest(state_sd, .25), 'AG2 filter (lowest 75%)': lowest(state_sd, .75),
        'Measured filter (lowest 50%)': lowest(meas_sd, .5), 'AG2 inverse (highest 50%)': highest(state_sd, .5)}
for k in range(5): ARMS[f'Random 50% #{k + 1}'] = np.sort(rng.choice(U, size=len(U) // 2, replace=False))

# ---------------------------------------------------------------------- train
age = Sh['age'].to_numpy(dtype=float)
idx = rng.permutation(len(age)); n_te = len(age) // 5; te, tr = idx[:n_te], idx[n_te:]
MODELS = {}
for name, feats in ARMS.items():
    m = ElasticNetCV(l1_ratio=0.5, alphas=40, cv=5, max_iter=20000, tol=1e-3, n_jobs=4, random_state=SEED).fit(Xh[tr][:, feats], age[tr])
    MODELS[name] = (feats, m)
    print(f'  trained {name:30s} {len(feats):6,} candidate CpGs -> {int((m.coef_ != 0).sum()):4d} used', flush=True)
def predict(name, X): feats, m = MODELS[name]; return m.predict(X[:, feats])

# published clocks, applied as published (missing CpGs take the training mean)
pidx = {p: i for i, p in enumerate(probes)}
def published(name, intercept=0.0, horvath_transform=False):
    c = pd.read_csv(Path('raw') / f'clock_{name}.csv').iloc[:, :2]; c.columns = ['probe', 'coef']
    ic = c[c['probe'].str.lower() == 'intercept']; intercept = float(ic['coef'].iloc[0]) if len(ic) else intercept
    c = c[c['probe'].str.startswith('cg')]; have = c['probe'].isin(pidx)
    j = np.array([pidx[p] for p in c['probe'][have]]); w = c['coef'][have].to_numpy()
    def f(X):
        y = X[:, j] @ w + intercept
        if horvath_transform: y = np.where(y < 0, 21 * np.exp(y) - 1, 21 * y + 20)
        return y
    return f, int(have.sum()), int(len(c))
PUB = {'Horvath 2013': published('Horvath1', 0.695507258, True), 'Hannum 2013': published('Hannum'), 'PhenoAge 2018': published('PhenoAge'),
       'Horvath skin & blood': published('Horvath2', -0.447119319, True)}
for k, (_, n, tot) in PUB.items(): print(f'  {k}: {n} of {tot} CpGs available')

def all_predictors():
    for name in MODELS: yield name, (lambda X, n=name: predict(n, X))
    for name, (f, _, _) in PUB.items(): yield name, f

# ---------------------------------------------------------------------- tests
def eta2(values, groups):
    g = pd.Series(values).groupby(pd.Series(groups).to_numpy()); grand = np.mean(values)
    ssb = sum(len(v) * (v.mean() - grand) ** 2 for _, v in g); sst = ((values - grand) ** 2).sum()
    return float(ssb / sst)

rows, per_sample = [], {}
tc = St.copy(); tc['os_time'] = pd.to_numeric(tc['os_time'], errors='coerce')
fab_ok = tc['fab'].isin(['M0 Undifferentiated', 'M1', 'M2', 'M3', 'M4', 'M5']).to_numpy()
pure = Sr['cell_type'].isin(PURE).to_numpy()
for name, f in all_predictors():
    r = {'clock': name}
    if name in MODELS:
        r['n_candidates'] = int(len(MODELS[name][0])); r['n_used'] = int((MODELS[name][1].coef_ != 0).sum())
        p = f(Xh[te]); r['holdout_mae'] = float(np.median(np.abs(p - age[te]))); r['holdout_r'] = float(st.pearsonr(p, age[te])[0])
    # same donor, different purified cell types: how far apart are the predicted ages?
    pr = f(Xr); d = pd.DataFrame({'age': pr[pure], 'donor': Sr['donor'][pure].to_numpy(), 'ct': Sr['cell_type'][pure].to_numpy()})
    r['celltype_sd_within_donor'] = float(d.groupby('donor')['age'].std().mean())
    r['celltype_range_within_donor'] = float((d.groupby('donor')['age'].max() - d.groupby('donor')['age'].min()).mean())
    r['celltype_eta2'] = eta2(d['age'].to_numpy() - d.groupby('donor')['age'].transform('mean').to_numpy(), d['ct'])
    # TCGA-LAML
    pt = f(Xt); a = tc['age'].to_numpy(dtype=float)
    slope, icpt = np.polyfit(a, pt, 1); acc = pt - (slope * a + icpt)
    r['tcga_r_age'] = float(st.pearsonr(pt, a)[0]); r['tcga_median_abs_error'] = float(np.median(np.abs(pt - a))); r['tcga_mean_offset'] = float(np.mean(pt - a))
    r['tcga_rho_blast'] = float(st.spearmanr(acc, tc['pb_blast'])[0]); r['tcga_rho_blast2'] = float(st.spearmanr(acc, tc['bm_blast'])[0])
    r['tcga_rho_monocyte'] = float(st.spearmanr(acc, tc['pb_monocyte'])[0])
    r['tcga_eta2_fab'] = eta2(acc[fab_ok], tc['fab'][fab_ok])
    cx = pd.DataFrame({'T': tc['os_time'], 'E': tc['os'], 'acc': acc / acc.std(), 'age': a / 10.0,
                       'poor': (tc['cyto_risk'] == 'Poor').astype(float), 'fav': (tc['cyto_risk'] == 'Favorable').astype(float)}).dropna()
    cx = cx[cx['T'] > 0]
    try:
        cph = CoxPHFitter().fit(cx, 'T', 'E'); s = cph.summary.loc['acc']
        r.update(cox_hr=float(s['exp(coef)']), cox_lo=float(s['exp(coef) lower 95%']), cox_hi=float(s['exp(coef) upper 95%']), cox_p=float(s['p']), cox_n=int(len(cx)))
    except Exception as e:                                   # noqa: BLE001
        r['cox_error'] = str(e)[:80]
    # CN-AML (GSE58477): age signal retained in blasts
    pq = f(Xq); mq = (Sq['group'] == 'AML').to_numpy() & Sq['age'].notna().to_numpy()
    r['qu_r_age'] = float(st.pearsonr(pq[mq], Sq['age'][mq])[0])
    rows.append(r); per_sample[name] = dict(tcga_acc=acc, reinius=pr)

R = pd.DataFrame(rows).set_index('clock')
rand = [c for c in R.index if c.startswith('Random')]
R.loc['Random 50% (mean of 5)'] = R.loc[rand].mean(numeric_only=True)
R = R.drop(index=rand)
order = ['All CpGs', 'AG2 filter (lowest 50%)', 'Random 50% (mean of 5)', 'Measured filter (lowest 50%)', 'AG2 inverse (highest 50%)',
         'AG2 filter (lowest 25%)', 'AG2 filter (lowest 75%)', 'Horvath 2013', 'Hannum 2013', 'PhenoAge 2018', 'Horvath skin & blood']
R = R.loc[order]
R.to_csv(OUT / 'results.csv')
pd.set_option('display.width', 250)
print('\n== accuracy and composition-robustness in healthy donors ==')
print(R[['n_candidates', 'n_used', 'holdout_mae', 'holdout_r', 'celltype_sd_within_donor', 'celltype_range_within_donor', 'celltype_eta2']].round(3).to_string())
print('\n== TCGA-LAML (n = %d) ==' % len(tc))
print(R[['tcga_r_age', 'tcga_median_abs_error', 'tcga_mean_offset', 'tcga_rho_blast', 'tcga_rho_blast2', 'tcga_rho_monocyte', 'tcga_eta2_fab', 'cox_hr', 'cox_lo', 'cox_hi', 'cox_p', 'qu_r_age']].round(3).to_string())

# ---------------------------------------------------------------------- is the AG2 filter better than all CpGs / random? bootstrap over patients
def boot_diff(a_name, b_name, n=2000):
    A, B = per_sample[a_name]['tcga_acc'], per_sample[b_name]['tcga_acc']; fab = tc['fab'].to_numpy(); bl = tc['pb_blast'].to_numpy(dtype=float)
    out = {'eta2_fab': [], 'abs_rho_blast': []}
    for _ in range(n):
        i = rng.integers(0, len(A), len(A)); k = fab_ok[i]
        out['eta2_fab'].append(eta2(A[i][k], fab[i][k]) - eta2(B[i][k], fab[i][k]))
        out['abs_rho_blast'].append(abs(st.spearmanr(A[i], bl[i])[0]) - abs(st.spearmanr(B[i], bl[i])[0]))
    return {k: [float(np.mean(v)), float(np.quantile(v, .025)), float(np.quantile(v, .975))] for k, v in out.items()}
BOOT = {'AG2 filter vs all CpGs': boot_diff('AG2 filter (lowest 50%)', 'All CpGs'),
        'AG2 filter vs measured filter': boot_diff('AG2 filter (lowest 50%)', 'Measured filter (lowest 50%)'),
        'AG2 filter vs AG2 inverse': boot_diff('AG2 filter (lowest 50%)', 'AG2 inverse (highest 50%)')}
print('\n== bootstrap differences in TCGA (negative = AG2 filter depends less on composition) ==')
for k, v in BOOT.items(): print(f'  {k}: FAB variance explained {v["eta2_fab"][0]:+.3f} [{v["eta2_fab"][1]:+.3f}, {v["eta2_fab"][2]:+.3f}];  |rho| with blast % {v["abs_rho_blast"][0]:+.3f} [{v["abs_rho_blast"][1]:+.3f}, {v["abs_rho_blast"][2]:+.3f}]')

# per-donor paired comparison in sorted cells
d = {}
for name in ('All CpGs', 'AG2 filter (lowest 50%)', 'Measured filter (lowest 50%)', 'AG2 inverse (highest 50%)', 'Horvath 2013'):
    x = pd.DataFrame({'age': per_sample[name]['reinius'][pure], 'donor': Sr['donor'][pure].to_numpy()}); d[name] = x.groupby('donor')['age'].std()
print('\n== per-donor SD of predicted age across 7 purified cell types (years) ==')
print(pd.DataFrame(d).round(2).to_string())
json.dump(dict(n_universe=int(len(U)), normal_states=NORMAL, spearman_predicted_vs_measured_sd=float(rho_pred_meas), bootstrap=BOOT,
               published_cpgs={k: [n, t] for k, (_, n, t) in PUB.items()}, per_donor_sd={k: v.round(3).to_dict() for k, v in d.items()}),
          open(OUT / 'summary.json', 'w'), indent=1)
np.savez_compressed(OUT / 'per_sample.npz', **{f'{k}|tcga_acc': v['tcga_acc'] for k, v in per_sample.items()}, **{f'{k}|reinius': v['reinius'] for k, v in per_sample.items()})
