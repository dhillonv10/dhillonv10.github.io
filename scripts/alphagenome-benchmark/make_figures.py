#!/usr/bin/env python3
"""All figures for the AlphaGenome 2 leukemia benchmark post. 600 dpi WebP, one figure per test."""
import io, json, sys, gzip, zipfile
from pathlib import Path
import numpy as np, pandas as pd, scipy.stats as st
from sklearn.metrics import roc_curve, precision_recall_curve, roc_auc_score, average_precision_score
sys.path.insert(0, str(Path(__file__).parent))
from style import *                                                     # noqa: F401,F403
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

SCR = Path('/tmp/claude-0/-home-user/b769003e-36fc-5c32-9383-180f7f3c3baf/scratchpad')
B = SCR / 'bundle_full'; BM = Path('/home/user/benchmark'); CA = Path('/home/user/clock_analysis'); SITE = Path('/home/user/atlas_site/data')
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
W = 7.2
HEX = LinearSegmentedColormap.from_list('hex', ['#e9f1fb', '#9cc4f0', BLUE, '#123f7a'])
rng = np.random.default_rng(11)
sizes = {}

z = np.load(B / 'clock/predicted_beta.npz'); PRED = z['beta'].astype(np.float32); CONDS = [str(c) for c in z['conditions']]
ARR = pd.read_csv(B / 'clock/array_cpgs.csv.gz')
MEAS = pd.read_csv(B / 'clock/measured_blood_450k.csv.gz', index_col=0).reindex(ARR.probe)
PAIRS = [('blood CD14 monocyte', 'CD14+ Monocytes', 'Monocyte'), ('blood B cell', 'CD19+ B cells', 'B cell'),
         ('blood CD4 T cell', 'CD4+ T cells', 'CD4 T'), ('blood CD8 T cell', 'CD8+ T cells', 'CD8 T'),
         ('blood NK cell', 'CD56+ NK cells', 'NK'), ('blood neutrophil', 'Neutrophils', 'Neutrophil')]
P = lambda c: PRED[:, CONDS.index(c)]

# ---------------------------------------------------------------- 1. methylation levels
fig = plt.figure(figsize=(W, 2.55)); gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.0], wspace=0.62)
a = fig.add_subplot(gs[0]); x, y = P('blood CD14 monocyte'), MEAS['CD14+ Monocytes'].to_numpy(); m = np.isfinite(x) & np.isfinite(y)
hb = a.hexbin(x[m], y[m], gridsize=55, cmap=HEX, bins='log', mincnt=1, linewidths=0, extent=(0, 1, 0, 1))
a.plot([0, 1], [0, 1], color=INK3, lw=0.7, ls='--'); a.set_xlim(0, 1); a.set_ylim(0, 1); a.set_aspect('equal')
a.set_xlabel('Predicted methylation'); a.set_ylabel('Measured methylation (450k)'); a.set_title('CD14 monocytes')
a.text(0.04, 0.93, f'r = {st.pearsonr(x[m], y[m])[0]:.2f}\nn = {m.sum():,}', transform=a.transAxes, fontsize=7.2, va='top', color=INK)
letter(a, 'a', x=-0.3)
b = fig.add_subplot(gs[1]); edges = np.linspace(0, 1, 11); mids = (edges[:-1] + edges[1:]) / 2
cols = [BLUE, GREEN, ORANGE, PURPLE, GOLD, RED]
for (pc, mc, lab), c in zip(PAIRS, cols):
    x, y = P(pc), MEAS[mc].to_numpy(); m = np.isfinite(x) & np.isfinite(y); idx = np.digitize(x[m], edges[1:-1])
    yy = [y[m][idx == i].mean() if (idx == i).sum() >= 30 else np.nan for i in range(10)]
    b.plot(mids, yy, '-o', color=c, ms=2.6, lw=1.0, label=lab)
b.plot([0, 1], [0, 1], color=INK3, lw=0.7, ls='--'); b.set_xlim(0, 1); b.set_ylim(0, 1); b.set_aspect('equal'); grid(b, 'both')
b.set_xlabel('Predicted methylation (decile bins)'); b.set_ylabel('Mean measured methylation'); b.set_title('Calibration')
b.legend(loc='lower right', fontsize=6.3, handlelength=1.2, borderaxespad=0.2, labelspacing=0.25); letter(b, 'b', x=-0.3)
c_ = fig.add_subplot(gs[2]); rows = []
for pc, mc, lab in PAIRS:
    x, y = P(pc), MEAS[mc].to_numpy(); m = np.isfinite(x) & np.isfinite(y); rows.append((lab, 'Blood (measured state)', st.pearsonr(x[m], y[m])[0]))
for pc, mc, lab in (('Monocyte', 'CD14+ Monocytes', 'Monocyte'), ('B cell', 'CD19+ B cells', 'B cell'), ('T cell', 'CD4+ T cells', 'CD4 T'), ('Neutrophil', 'Neutrophils', 'Neutrophil')):
    x, y = P(pc), MEAS[mc].to_numpy(); m = np.isfinite(x) & np.isfinite(y); rows.append((lab, 'Marrow state (imputed)', st.pearsonr(x[m], y[m])[0]))
R = pd.DataFrame(rows, columns=['cell', 'kind', 'r']); order = ['Monocyte', 'B cell', 'CD4 T', 'CD8 T', 'NK', 'Neutrophil']
for k, (kind, col, mk) in enumerate((('Blood (measured state)', BLUE, 'o'), ('Marrow state (imputed)', ORANGE, 's'))):
    d = R[R.kind == kind].set_index('cell').reindex(order)
    c_.scatter(d.r, np.arange(len(order)) + (k - 0.5) * 0.22, color=col, marker=mk, s=20, zorder=3, label=kind, edgecolor=BG, linewidth=0.5)
c_.set_yticks(range(len(order))); c_.set_yticklabels(order); c_.invert_yaxis(); c_.set_xlim(0.90, 0.96); grid(c_, 'x')
c_.set_xlabel('Pearson r with measured'); c_.set_title('Pearson r by cell type')
c_.legend(loc='upper center', bbox_to_anchor=(0.45, -0.22), fontsize=6.3, ncol=1, borderaxespad=0)
letter(c_, 'c', x=-0.42)
sizes['agb_methylation'] = save(fig, OUT / 'agb_methylation.webp')

# ---------------------------------------------------------------- 2. cell-type differences in methylation
fig = plt.figure(figsize=(W, 2.6)); gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.25], wspace=0.85)
a = fig.add_subplot(gs[0]); dp = P('blood CD14 monocyte') - P('blood B cell'); dm = (MEAS['CD14+ Monocytes'] - MEAS['CD19+ B cells']).to_numpy()
m = np.isfinite(dp) & np.isfinite(dm)
a.hexbin(dm[m], dp[m], gridsize=60, cmap=HEX, bins='log', mincnt=1, linewidths=0, extent=(-0.8, 0.8, -0.8, 0.8))
for v in (-0.2, 0.2): a.axvline(v, color=INK3, lw=0.6, ls=':')
a.axhline(0, color=AXIS, lw=0.6); a.axvline(0, color=AXIS, lw=0.6); a.set_xlim(-0.8, 0.8); a.set_ylim(-0.8, 0.8); a.set_aspect('equal')
big = m & (np.abs(dm) > 0.2)
a.text(0.04, 0.95, f'|Δ measured| > 0.2: n = {big.sum():,}\nsame sign {np.mean(np.sign(dp[big]) == np.sign(dm[big])):.0%}', transform=a.transAxes, fontsize=7, va='top')
a.set_xlabel('Measured Δ (monocyte − B cell)'); a.set_ylabel('Predicted Δ'); a.set_title('Monocyte vs B cell'); letter(a, 'a', x=-0.33)
b = fig.add_subplot(gs[1]); rows = []
for i in range(len(PAIRS)):
    for j in range(i + 1, len(PAIRS)):
        (p1, m1, l1), (p2, m2, l2) = PAIRS[i], PAIRS[j]
        dp = P(p1) - P(p2); dm = (MEAS[m1] - MEAS[m2]).to_numpy(); bb = np.isfinite(dp) & np.isfinite(dm) & (np.abs(dm) > 0.2)
        if bb.sum() < 50: continue
        s = (np.sign(dp[bb]) == np.sign(dm[bb])).astype(float); bs = [s[rng.integers(0, len(s), len(s))].mean() for _ in range(500)]
        rows.append((f'{l1} vs {l2}', s.mean(), np.quantile(bs, .025), np.quantile(bs, .975), int(bb.sum())))
D = pd.DataFrame(rows, columns=['pair', 'sign', 'lo', 'hi', 'n']).sort_values('sign')
yy = np.arange(len(D)); b.hlines(yy, D.lo, D.hi, color=LBLUE, lw=2.2); b.scatter(D.sign, yy, color=BLUE, s=16, zorder=3)
b.axvline(0.5, color=INK3, lw=0.7, ls='--'); b.text(0.505, len(D) - 0.6, 'chance', fontsize=6.5, color=INK3)
b.set_yticks(yy); b.set_yticklabels([f'{p}  (n={n:,})' for p, n in zip(D.pair, D.n)], fontsize=6.3); b.set_xlim(0.45, 1.0); grid(b, 'x')
b.set_xlabel('Direction matches measured\n(CpGs with |measured Δ| > 0.2)'); b.set_title('All 15 pairs'); letter(b, 'b', x=-0.72)
sizes['agb_celltype_differences'] = save(fig, OUT / 'agb_celltype_differences.webp')
CT_MEDIAN = float(D.sign.median())

# ---------------------------------------------------------------- 3. gene expression vs measured RNA
atlas = json.load(open(SITE / 'atlas.json')); states = [s['label'] for s in atlas['states']]
import zipfile as zf
with zf.ZipFile(SCR / 'dl/hpa_immune.zip') as zz: hpa = pd.read_csv(zz.open(zz.namelist()[0]), sep='\t')
H = hpa.pivot_table(index='Gene', columns='Immune cell', values='nTPM', aggfunc='mean')
PAIRX = [('Monocyte', 'classical monocyte'), ('B cell', 'naive B-cell'), ('T cell', 'naive CD4 T-cell'), ('Neutrophil', 'neutrophil')]
pred = {s: {} for s, _ in PAIRX}
for L in atlas['loci']:
    d = json.load(open(SITE / f'locus-{L["gene"]}.json'))
    for gid, e in d['expr'].items():
        for s, _ in PAIRX:
            v = e['sc'][states.index(s)]
            if v is not None: pred[s][gid] = v
fig = plt.figure(figsize=(W, 2.55)); gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.25], wspace=0.38)
a = fig.add_subplot(gs[0]); s0, h0 = PAIRX[0]; g = pd.Series(pred[s0]); g = g[g.index.isin(H.index)]
xx, yy = np.log10(g + 1), np.log10(H.loc[g.index, h0] + 1)
a.scatter(xx, yy, s=5, color=BLUE, alpha=0.55, linewidths=0); a.set_xlabel('Predicted expression, log10(CPM + 1)'); a.set_ylabel('Measured, log10(nTPM + 1)')
a.text(0.04, 0.95, f'Spearman {st.spearmanr(xx, yy)[0]:.2f}\nn = {len(g):,} genes', transform=a.transAxes, fontsize=7, va='top'); a.set_title('Monocytes (HPA)')
grid(a, 'both'); letter(a, 'a', x=-0.3)
b = fig.add_subplot(gs[1]); rows = []
for s, h in PAIRX:
    g = pd.Series(pred[s]); g = g[g.index.isin(H.index)]; rows.append((s, 'single-cell readout', st.spearmanr(g, H.loc[g.index, h])[0]))
ex = json.load(open(B / 'trust/trust.json'))['expression']
for k, v in ex.items():
    if 'expr_rna' in k: rows.append((k.split(' | ')[0], 'bulk RNA track', v['spearman']))
D = pd.DataFrame(rows, columns=['cell', 'readout', 'rho']); cells = [s for s, _ in PAIRX]
for i, (rd, col) in enumerate((('single-cell readout', BLUE), ('bulk RNA track', GREEN))):
    d = D[D.readout == rd].set_index('cell').reindex(cells)
    b.bar(np.arange(4) + (i - 0.5) * 0.36, d.rho, width=0.34, color=col, label=rd)
    for xi, v in zip(np.arange(4) + (i - 0.5) * 0.36, d.rho): b.text(xi, v + 0.01, f'{v:.2f}', ha='center', fontsize=6.3)
b.set_xticks(range(4)); b.set_xticklabels(['Monocyte', 'B cell', 'CD4 T', 'Neutrophil']); b.set_ylim(0, 1.15); b.set_yticks(np.arange(0, 1.01, 0.2)); grid(b)
b.set_ylabel('Spearman with measured RNA'); b.set_title('Four blood cell types'); b.legend(loc='upper left', fontsize=6.5, ncol=2); letter(b, 'b', x=-0.2)
sizes['agb_expression'] = save(fig, OUT / 'agb_expression.webp')

# ---------------------------------------------------------------- 4. CRISPR enhancers
C = pd.read_csv(BM / 'crispr_enhancer_test.csv'); y = C.functional.astype(int)
fig = plt.figure(figsize=(W, 2.6)); gs = fig.add_gridspec(1, 2, wspace=0.33)
a, b = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
for col, lab, c, ls in (('grad_K562', 'AlphaGenome 2, K562 state', BLUE, '-'), ('grad_HSC', 'AlphaGenome 2, HSC state', LBLUE, '-'),
                        ('grad_T cell', 'AlphaGenome 2, T cell state', PURPLE, '-'), ('distance', 'Distance to TSS', INK3, '--')):
    s = -C[col] if col == 'distance' else C[col]
    f, t, _ = roc_curve(y, s); a.plot(f, t, color=c, ls=ls, lw=1.3, label=f'{lab}  {roc_auc_score(y, s):.2f}')
    pr, rc, _ = precision_recall_curve(y, s); b.plot(rc, pr, color=c, ls=ls, lw=1.3, label=f'{average_precision_score(y, s):.2f}')
a.plot([0, 1], [0, 1], color=GRID, lw=0.8); a.set_xlabel('False positive rate'); a.set_ylabel('True positive rate'); a.set_title('ROC  (AUROC in legend)')
a.legend(loc='lower right', fontsize=6.3); a.set_aspect('equal'); letter(a, 'a', x=-0.25)
b.axhline(y.mean(), color=GRID, lw=0.8); b.text(0.98, y.mean() + 0.02, f'base rate {y.mean():.2f}', ha='right', fontsize=6.5, color=INK3)
b.set_xlabel('Recall'); b.set_ylabel('Precision'); b.set_title(f'Precision–recall  ({int(y.sum())} functional of {len(y)} pairs)'); b.legend(loc='upper right', fontsize=6.3, title='AUPRC', title_fontsize=6.5)
b.set_xlim(0, 1); b.set_ylim(0, 1.03); letter(b, 'b', x=-0.18)
sizes['agb_crispr'] = save(fig, OUT / 'agb_crispr.webp')

# ---------------------------------------------------------------- 5. eQTL direction
with zipfile.ZipFile(BM / 'results/eqtl_scores.zip') as zz: E = pd.read_csv(io.BytesIO(zz.read('eqtl_scores.csv')))
fig = plt.figure(figsize=(W, 2.6)); gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.95)
a = fig.add_subplot(gs[0])
for which, c, lab in (('matched', BLUE, 'Matched cell type'), ('other', ORANGE, 'Other blood cell type')):
    d = E[(E.which == which) & E.lfc_mean.notna()].copy(); d['q'] = pd.qcut(d.lfc_mean.abs().rank(method='first'), 5, labels=False)
    g = d.groupby('q').apply(lambda x: pd.Series({'s': np.mean(np.sign(x.lfc_mean) == np.sign(x.beta)), 'n': len(x)}))
    lo = [st.binomtest(int(r.s * r.n), int(r.n)).proportion_ci().low for r in g.itertuples()]
    hi = [st.binomtest(int(r.s * r.n), int(r.n)).proportion_ci().high for r in g.itertuples()]
    a.fill_between(g.index + 1, lo, hi, color=c, alpha=0.15, lw=0); a.plot(g.index + 1, g.s, '-o', color=c, ms=3, label=lab)
a.axhline(0.5, color=INK3, lw=0.7, ls='--'); a.set_xticks(range(1, 6)); a.set_xticklabels(['lowest', '2', '3', '4', 'highest'])
a.set_xlabel('Predicted effect size, quintile'); a.set_ylabel('Predicted direction correct'); a.set_ylim(0.3, 1.02); grid(a)
a.set_title(f'{len(E) // 2} fine-mapped eQTLs'); a.legend(loc='upper left', fontsize=6.5); letter(a, 'a', x=-0.25)
b = fig.add_subplot(gs[1]); rows = []
for (sty, cell), g in E.groupby(['study', 'cell']):
    for which in ('matched', 'other'):
        d = g[(g.which == which) & g.lfc_mean.notna()]; k = int((np.sign(d.lfc_mean) == np.sign(d.beta)).sum()); ci = st.binomtest(k, len(d)).proportion_ci()
        rows.append((f'{cell} ({sty}, n={len(d)})', which, k / len(d), ci.low, ci.high))
D = pd.DataFrame(rows, columns=['ds', 'which', 's', 'lo', 'hi']); dss = D.ds.unique()
for i, (which, c) in enumerate((('matched', BLUE), ('other', ORANGE))):
    d = D[D.which == which].set_index('ds').reindex(dss); yy = np.arange(len(dss)) + (i - 0.5) * 0.26
    b.hlines(yy, d.lo, d.hi, color=c, alpha=0.35, lw=2); b.scatter(d.s, yy, color=c, s=14, zorder=3)
b.axvline(0.5, color=INK3, lw=0.7, ls='--'); b.set_yticks(range(len(dss))); b.set_yticklabels(dss, fontsize=6.3); b.invert_yaxis(); b.set_xlim(0.3, 1.0)
b.set_xlabel('Direction correct'); b.set_title('By dataset'); grid(b, 'x'); letter(b, 'b', x=-0.95)
sizes['agb_eqtl'] = save(fig, OUT / 'agb_eqtl.webp')

# ---------------------------------------------------------------- 6. known pathogenic regulatory variants
ism = pd.read_csv(B / 'variants/ism.csv.gz'); cv = pd.read_csv(B / 'variants/clinvar.csv.gz'); gn = pd.read_csv(B / 'variants/gnomad.csv.gz')
cvs = cv[(cv.ref.str.len() == 1) & (cv.alt.str.len() == 1)].copy(); okc = ~cvs.germline.str.contains('Conflict', na=False)
cvs['cls'] = np.where(cvs.germline.str.contains('athogenic', na=False) & okc, 'P', np.where(cvs.germline.str.contains('enign', na=False) & okc, 'B', 'o'))
TESTS = [('R00_GATA2', 'GATA2 intron 4 enhancer', -1, 'HSC', None), ('R01_ANKRD26', "ANKRD26 5'UTR", +1, 'Megakaryocyte', None),
         ('R02_TERT', 'TERT promoter', +1, 'HSC', [(1295113, 'G', 'A'), (1295135, 'G', 'A')])]
fig = plt.figure(figsize=(W, 2.45)); gs = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, 0.95], wspace=0.75)
heat = []
for k, (reg, name, sign, state, fixed) in enumerate(TESTS):
    a = fig.add_subplot(gs[k]); d = ism[(ism.region == reg) & (ism.condition == state)].copy(); d['e'] = d.expr_target * sign
    d = d.sort_values('e').reset_index(drop=True); d['pct'] = (np.arange(len(d)) + 1) / len(d)
    a.scatter(d.pct, d.e, s=1.2, color=GREY, linewidths=0, zorder=1)
    key = lambda df: set(zip(df.pos, df.ref, df.alt))
    Pk = set(fixed) if fixed else key(cvs[(cvs.region == reg) & (cvs.cls == 'P')]); Bk = key(cvs[(cvs.region == reg) & (cvs.cls == 'B')])
    Gk = key(gn[(gn.region == reg) & (gn.ref.str.len() == 1) & (gn.alt.str.len() == 1)]) - Pk
    dk = list(zip(d.pos, d.ref, d.alt))
    gb = d[[t in (Bk | Gk) for t in dk]]; pp = d[[t in Pk for t in dk]]
    a.scatter(gb.pct, gb.e, s=5, facecolor='none', edgecolor=BLUE, linewidths=0.6, zorder=2, label='benign / gnomAD')
    a.scatter(pp.pct, pp.e, s=16, color=ORANGE, edgecolor=BG, linewidths=0.4, zorder=3, label='pathogenic')
    a.axhline(0, color=AXIS, lw=0.6); a.set_xlim(0, 1.02); a.set_xticks([0, 0.5, 1]); grid(a)
    a.set_xlabel('Rank among all changes'); a.set_title(f'{name.split()[0]}\n{state}', fontsize=7.4)
    if k == 0: a.set_ylabel('Predicted log fold change\n(sign: expected direction ↑)'); a.legend(loc='upper left', fontsize=5.9, handletextpad=0.2, borderaxespad=0.1)
    letter(a, 'abc'[k], x=-0.42 if k == 0 else -0.3)
    for s in ['HSC', 'GMP', 'MEP', 'Megakaryocyte', 'Monocyte', 'AML HSC-like']:
        dd = ism[(ism.region == reg) & (ism.condition == s)].copy(); dd['e'] = dd.expr_target * sign; dd['r'] = dd.e.rank(pct=True)
        heat.append((name.split()[0], s, float(np.median([r for t, r in zip(zip(dd.pos, dd.ref, dd.alt), dd.r) if t in Pk]))))
a = fig.add_subplot(gs[3]); Hm = pd.DataFrame(heat, columns=['reg', 'state', 'v']).pivot(index='state', columns='reg', values='v')
Hm = Hm.reindex(['HSC', 'GMP', 'MEP', 'Megakaryocyte', 'Monocyte', 'AML HSC-like'])[['GATA2', 'ANKRD26', 'TERT']]
im = a.imshow(Hm.to_numpy(), cmap=LinearSegmentedColormap.from_list('h', ['#f3f1ec', LBLUE, BLUE, '#123f7a']), vmin=0.5, vmax=1, aspect='auto')
for i in range(Hm.shape[0]):
    for j in range(Hm.shape[1]): a.text(j, i, f'{Hm.iloc[i, j]:.2f}', ha='center', va='center', fontsize=6.3, color='white' if Hm.iloc[i, j] > 0.85 else INK)
a.set_xticks(range(3)); a.set_xticklabels(['GATA2', 'ANK', 'TERT'], fontsize=6.4); a.set_yticks(range(len(Hm))); a.set_yticklabels(['HSC', 'GMP', 'MEP', 'Mk', 'Mono', 'AML HSC'], fontsize=6.4)
a.set_title('Median rank, by state', fontsize=7.6); a.spines[:].set_visible(False); a.tick_params(length=0); letter(a, 'd', x=-0.5)
sizes['agb_known_variants'] = save(fig, OUT / 'agb_known_variants.webp')

# ---------------------------------------------------------------- 7. ClinVar classification
T = pd.read_csv(BM / 'results/variant_scores.csv')
Cm = pd.read_csv(BM / 'external/comparators_phylop_cadd.csv').merge(pd.read_csv(BM / 'external/comparators_spliceai_pangolin.csv'), on='key', how='left')
d = T[T.set.isin(['positive', 'benign_matched']) & (T.gene != 'TERC')].merge(Cm, on='key', how='left'); d['y'] = (d.set == 'positive').astype(int)
TC = json.load(open(BM / 'results/tool_comparison.json'))
tools = [('AG2_combined', 'AlphaGenome 2', TOOL['AG2'], '-'), ('AG1_combined', 'AlphaGenome 1', TOOL['AG1'], '-'), ('cadd', 'CADD', TOOL['CADD'], '-'),
         ('pangolin', 'Pangolin', TOOL['Pangolin'], '-'), ('phylop', 'phyloP', TOOL['phyloP'], '-'), ('spliceai', 'SpliceAI', TOOL['SpliceAI'], '-'),
         ('distance', 'Distance to exon', INK3, '--')]
fig = plt.figure(figsize=(W, 2.75)); gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 0.95, 0.9], wspace=0.75)
a = fig.add_subplot(gs[0])
for col, lab, c, ls in tools:
    m = d[col].notna(); f, t, _ = roc_curve(d.y[m], d[col][m]); a.plot(f, t, color=c, ls=ls, lw=1.2 if col != 'AG2_combined' else 1.8, label=f'{lab}  {roc_auc_score(d.y[m], d[col][m]):.2f}')
a.plot([0, 1], [0, 1], color=GRID, lw=0.8); a.set_aspect('equal'); a.set_xlabel('False positive rate'); a.set_ylabel('True positive rate')
a.set_title(f'{int(d.y.sum())} pathogenic vs {int((1 - d.y).sum())} benign'); a.legend(loc='upper center', bbox_to_anchor=(0.5, -0.27), ncol=2, fontsize=5.8, handlelength=1.4, labelspacing=0.25, columnspacing=0.8); letter(a, 'a', x=-0.3)
b = fig.add_subplot(gs[1]); rows = TC['excluding TERC']['AG2_minus']
names = {'AG1_combined': 'AlphaGenome 1', 'cadd': 'CADD*', 'spliceai': 'SpliceAI', 'pangolin': 'Pangolin', 'phylop': 'phyloP', 'distance': 'Distance'}
D = pd.DataFrame([(names[k], v['diff'], v['lo'], v['hi']) for k, v in rows.items()], columns=['tool', 'diff', 'lo', 'hi']).sort_values('diff')
yy = np.arange(len(D)); b.hlines(yy, D.lo, D.hi, color=LBLUE, lw=2.4); b.scatter(D['diff'], yy, color=BLUE, s=18, zorder=3)
b.axvline(0, color=INK3, lw=0.8, ls='--'); b.set_yticks(yy); b.set_yticklabels(D.tool); grid(b, 'x')
b.set_xlabel('AUROC difference,\nAlphaGenome 2 minus tool'); b.set_title('Head to head (95% CI)'); letter(b, 'b', x=-0.55)
c_ = fig.add_subplot(gs[2]); cb = TC['excluding TERC']
labs = ['alone', '+ AG2', 'alone', '+ AG2']
vals = [cb['cadd_plus_AG2']['cadd_alone'], cb['cadd_plus_AG2']['cadd_plus_ag2'], cb['cadd_spliceai_plus_AG2']['cadd_spliceai'], cb['cadd_spliceai_plus_AG2']['plus_ag2']]
cols = [TOOL['CADD'], BLUE, ORANGE, BLUE]; xs = [0, 1.15, 2.85, 4.0]
c_.bar(xs, vals, color=cols, width=0.8)
for xi, v in zip(xs, vals): c_.text(xi, v + 0.008, f'{v:.2f}', ha='center', fontsize=6.6)
c_.set_xticks(xs); c_.set_xticklabels(labs, fontsize=6.3)
for xm, t in ((0.575, 'CADD'), (3.425, 'CADD + SpliceAI')): c_.text(xm, -0.13, t, transform=c_.get_xaxis_transform(), ha='center', va='top', fontsize=6.6, color=INK); c_.set_ylim(0.75, 0.96); grid(c_)
c_.set_ylabel('AUROC, 5-fold cross-validated'); c_.set_title('Added value'); letter(c_, 'c', x=-0.45)
sizes['agb_clinvar'] = save(fig, OUT / 'agb_clinvar.webp')

# ---------------------------------------------------------------- 8. inv(3)
RG = pd.read_csv(B / 'rearrangements/gene_expression.csv.gz'); RG = RG[RG.focus.astype(str) == 'True']
fig = plt.figure(figsize=(W, 2.35)); gs = fig.add_gridspec(1, 2, width_ratios=[1.2, 1], wspace=0.6)
a = fig.add_subplot(gs[0]); m = RG[RG.rearrangement == 'inv3_enhancer_to_MECOM'].copy()
m['lr'] = np.log2(m.rearranged / m.native); m['ls'] = np.log2(m.enhancer_scrambled / m.native); m = m.sort_values('lr')
yy = np.arange(len(m)); a.hlines(yy, m.ls, m.lr, color=GRID, lw=2)
a.scatter(m.ls, yy, color=GREY, s=16, zorder=3, label='enhancer scrambled'); a.scatter(m.lr, yy, color=BLUE, s=18, zorder=3, label='rearranged')
a.axvline(0, color=INK3, lw=0.7, ls='--'); a.set_yticks(yy); a.set_yticklabels(m.condition, fontsize=6.3); grid(a, 'x')
a.set_xlabel('MECOM, log2 fold vs normal position'); a.set_title('GATA2 enhancer moved next to MECOM'); a.legend(loc='lower right', fontsize=6.3); letter(a, 'a', x=-0.45)
b = fig.add_subplot(gs[1]); g = RG[RG.rearrangement == 'inv3_GATA2_loses_enhancer'].copy(); g['lr'] = np.log2(g.rearranged / g.native); g = g.sort_values('lr', ascending=False)
yy = np.arange(len(g)); b.hlines(yy, 0, g.lr, color=GRID, lw=2); b.scatter(g.lr, yy, color=BLUE, s=18, zorder=3)
b.axvline(0, color=INK3, lw=0.7, ls='--'); b.set_yticks(yy); b.set_yticklabels(g.condition, fontsize=6.3); grid(b, 'x')
b.set_xlabel('GATA2, log2 fold vs normal position'); b.set_title('GATA2 allele without its enhancer'); letter(b, 'b', x=-0.55)
sizes['agb_inv3'] = save(fig, OUT / 'agb_inv3.webp')

# ---------------------------------------------------------------- 9. AML methylation
QX = np.load(CA / 'data/qu_X.npy'); QS = pd.read_csv(CA / 'data/qu_samples.csv')
aml, cd34 = np.nanmean(QX[(QS.group == 'AML').to_numpy()], 0), np.nanmean(QX[(QS.group == 'CD34+').to_numpy()], 0); dm = aml - cd34
ai = [CONDS.index(c) for c in CONDS if c.startswith('AML ')]; ni = [CONDS.index(c) for c in CONDS if c.startswith('SeqWell')]
dp = np.nanmean(PRED[:, ai], 1) - np.nanmean(PRED[:, ni], 1); m = np.isfinite(dp) & np.isfinite(dm); big = m & (np.abs(dm) > 0.2)
fig = plt.figure(figsize=(W, 2.6)); gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.0], wspace=1.05)
a = fig.add_subplot(gs[0])
a.hexbin(dm[m], dp[m], gridsize=60, cmap=HEX, bins='log', mincnt=1, linewidths=0, extent=(-0.6, 0.6, -0.15, 0.15))
sl = np.polyfit(dm[big], dp[big], 1)[0]; xs = np.linspace(-0.6, 0.6, 2)
a.plot(xs, xs, color=INK3, lw=0.7, ls='--'); a.plot(xs, sl * xs, color=ORANGE, lw=1.2)
a.set_xlim(-0.6, 0.6); a.set_ylim(-0.15, 0.15); a.axhline(0, color=AXIS, lw=0.6); a.axvline(0, color=AXIS, lw=0.6)
a.text(0.03, 0.96, f'slope {sl:.2f} (orange)\nidentity (dashed)', transform=a.transAxes, fontsize=6.8, va='top')
a.set_xlabel('Measured Δ, AML blasts − CD34+ (GSE58477)'); a.set_ylabel('Predicted Δ, AML − matched normal'); a.set_title('All CpGs'); letter(a, 'a', x=-0.33)
b = fig.add_subplot(gs[1]); lab = CONDS
tests = [('All AML states − matched normal', dp), ('AML Prog-like − normal HSC', P('AML Prog-like') - P('SeqWell normal HSC')),
         ('AML HSC-like − normal HSC', P('AML HSC-like') - P('SeqWell normal HSC')), ('AML GMP-like − normal GMP', P('AML GMP-like') - P('SeqWell normal GMP')),
         ('AML Mono-like − normal Mono', P('AML Mono-like') - P('SeqWell normal Mono')),
         ('Control: monocyte − HSC (normal)', P('Monocyte') - P('HSC')), ('Control: Seq-Well HSC − reference HSC', P('SeqWell normal HSC') - P('HSC'))]
rows = []
for name, x in tests:
    bb = np.isfinite(x) & np.isfinite(dm) & (np.abs(dm) > 0.2); s = (np.sign(x[bb]) == np.sign(dm[bb])).astype(float)
    ci = st.binomtest(int(s.sum()), len(s)).proportion_ci(); rows.append((name, s.mean(), ci.low, ci.high))
D = pd.DataFrame(rows, columns=['t', 's', 'lo', 'hi']); yy = np.arange(len(D))
colors = [BLUE] * 5 + [GOLD, GREY]
b.hlines(yy, D.lo, D.hi, color=colors, alpha=0.4, lw=2.2); b.scatter(D.s, yy, color=colors, s=18, zorder=3)
b.axvline(0.5, color=INK3, lw=0.7, ls='--'); b.set_yticks(yy); b.set_yticklabels(D.t, fontsize=6.4); b.invert_yaxis(); b.set_xlim(0.35, 0.95); grid(b, 'x')
b.set_xlabel(f'Direction matches measured AML change\n({big.sum():,} CpGs with |Δ| > 0.2)'); b.set_title('By contrast (95% CI)'); letter(b, 'b', x=-1.05)
sizes['agb_aml_methylation'] = save(fig, OUT / 'agb_aml_methylation.webp')
AML_SLOPE = float(sl)

# ---------------------------------------------------------------- 10. clocks
CR = pd.read_csv(CA / 'results/results.csv').set_index('clock')
fig = plt.figure(figsize=(W, 2.55)); gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.05], wspace=0.75)
a = fig.add_subplot(gs[0])
names = [('Measured filter (lowest 50%)', 'Measured-variability filter'), ('All CpGs', 'All CpGs'), ('AG2 filter (lowest 50%)', 'AlphaGenome 2 filter'),
         ('Random 50% (mean of 5)', 'Random half'), ('Horvath 2013', 'Horvath 2013'), ('Hannum 2013', 'Hannum 2013'), ('PhenoAge 2018', 'PhenoAge 2018')]
v = [CR.loc[n, 'celltype_sd_within_donor'] for n, _ in names]; yy = np.arange(len(names))
a.barh(yy, v, color=[BLUE if 'AG2' in n else GREY for n, _ in names], height=0.6)
for yi, vi in zip(yy, v): a.text(vi + 0.2, yi, f'{vi:.1f}', va='center', fontsize=6.5)
a.set_yticks(yy); a.set_yticklabels([l for _, l in names]); a.invert_yaxis(); a.set_xlim(0, 14.5); grid(a, 'x')
a.set_xlabel('Predicted-age SD across 7 purified cell\ntypes of the same donor (years)'); a.set_title('Cell-type sensitivity'); letter(a, 'a', x=-0.62)
b = fig.add_subplot(gs[1]); names2 = [('All CpGs', 'All CpGs'), ('AG2 filter (lowest 50%)', 'AlphaGenome 2 filter'), ('Horvath 2013', 'Horvath 2013'), ('Hannum 2013', 'Hannum 2013'), ('PhenoAge 2018', 'PhenoAge 2018')]
yy = np.arange(len(names2))
for yi, (n, l) in zip(yy, names2):
    pts = [(CR.loc[n, 'tcga_r_age'], ORANGE), (CR.loc[n, 'qu_r_age'], GOLD)]
    if not np.isnan(CR.loc[n, 'holdout_r']): pts.append((CR.loc[n, 'holdout_r'], BLUE))
    b.hlines(yi, min(p for p, _ in pts), max(p for p, _ in pts), color=GRID, lw=2)
    for p, c in pts: b.scatter(p, yi, color=c, s=18, zorder=3)
h = [plt.Line2D([], [], marker='o', ls='', color=c, ms=4) for c in (BLUE, ORANGE, GOLD)]
b.legend(h, ['healthy hold-out', 'AML, TCGA (n=194)', 'AML, GSE58477 (n=62)'], loc='lower right', fontsize=6.3)
b.axvline(0, color=INK3, lw=0.7, ls='--'); b.set_yticks(yy); b.set_yticklabels([l for _, l in names2]); b.invert_yaxis(); b.set_xlim(-0.15, 1.02); grid(b, 'x')
b.set_xlabel('r, predicted vs chronological age'); b.set_title('Age signal in AML'); letter(b, 'b', x=-0.55)
sizes['agb_clocks'] = save(fig, OUT / 'agb_clocks.webp')

json.dump(dict(sizes={k: list(v) for k, v in sizes.items()}, celltype_sign_median=CT_MEDIAN, aml_slope=AML_SLOPE), open(OUT / 'figure_stats.json', 'w'), indent=1)
print(json.dumps(sizes)); print('celltype median', CT_MEDIAN, 'aml slope', AML_SLOPE)
