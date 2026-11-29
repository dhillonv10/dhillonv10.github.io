#!/usr/bin/env python3
"""Analysis of myeloid_variant_scores_full.zip (fixed before the real scores are seen).

Primary question: among noncoding variants in hereditary myeloid genes, does the AlphaGenome 2 score separate
Pathogenic/Likely pathogenic from Benign/Likely benign variants that sit in the same kind of position
(same consequence class and distance to the nearest exon)?
  primary metric     AUROC, positives vs benign_matched, AlphaGenome 2 combined score (splicing + |expression change|),
                     max over the four blood conditions, target gene, observed tracks
  baselines          distance to nearest exon boundary (closer = more suspicious); AlphaGenome 1 same score, all tissues
  uncertainty        2,000 bootstrap resamples of variants; paired differences for AG2 - baseline
  secondary          positives vs benign_random; per consequence class; canonical splice sanity check
  output             VUS ranked by AG2 score, with the score expressed as the fraction of benign_random variants it exceeds
"""
import io, json, sys, zipfile
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score

ZIP, OUT = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(ZIP)
L = pd.read_csv(io.BytesIO(z.read('long_scores.csv'))); V = pd.read_csv(io.BytesIO(z.read('variants.csv')))
V['key'] = V['chrom'] + ':' + V['pos'].astype(str) + ':' + V['ref'] + '>' + V['alt']
NAMES = ['SPLICE_SITES', 'SPLICE_SITE_USAGE', 'SPLICE_JUNCTIONS', 'RNA_SEQ']
rng = np.random.default_rng(20261128)

def scores(model, scope='target'):
    d = L[(L['model'] == model) & (L['scope'] == scope)]
    if not len(d): return pd.DataFrame()
    p = d.pivot_table(index=['key', 'condition'], columns='output_type', values='max_abs_obs', aggfunc='max')
    for c in NAMES:
        if c not in p.columns: p[c] = np.nan
    p['splice'] = p['SPLICE_SITES'].fillna(0) + p['SPLICE_SITE_USAGE'].fillna(0) + p['SPLICE_JUNCTIONS'].fillna(0) / 5
    p['expr'] = p['RNA_SEQ']
    g = p.groupby('key')[['splice', 'expr']].max()
    g['combined'] = g['splice'] + g['expr'].fillna(0)
    return g

S = {}
for m in ('AG2', 'AG1'):
    t, o = scores(m, 'target'), scores(m, 'other')
    if len(t) or len(o):
        anyg = pd.concat([t, o]).groupby(level=0).max().reindex(V['key'].unique())
        S[m] = t.reindex(V['key'].unique()).combine_first(anyg)      # target gene; any gene only if the target has no rows
        S[m + '_anygene'] = anyg
        S[m + '_targetonly'] = t.reindex(V['key'].unique())
T = V.drop_duplicates(['key', 'set']).copy()
for m, g in S.items():
    for c in ('splice', 'expr', 'combined'): T[f'{m}_{c}'] = T['key'].map(g[c])
T['distance'] = -T['dist_exon_boundary'].fillna(1e6)
coverage = {m: float(T[f'{m}_combined'].notna().mean()) for m in S}

def auc_ci(y, s, n=2000):
    y, s = np.asarray(y), np.asarray(s, float); ok = np.isfinite(s); y, s = y[ok], s[ok]
    if len(set(y)) < 2: return None
    a = roc_auc_score(y, s); b = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if len(set(y[i])) == 2: b.append(roc_auc_score(y[i], s[i]))
    return dict(auroc=round(a, 3), lo=round(float(np.quantile(b, .025)), 3), hi=round(float(np.quantile(b, .975)), 3),
                auprc=round(float(average_precision_score(y, s)), 3), n_pos=int(y.sum()), n_neg=int((1 - y).sum()))

def paired(y, a, b, n=2000):
    y, a, b = map(np.asarray, (y, a, b)); ok = np.isfinite(a.astype(float)) & np.isfinite(b.astype(float)); y, a, b = y[ok], a[ok], b[ok]
    d = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if len(set(y[i])) == 2: d.append(roc_auc_score(y[i], a[i]) - roc_auc_score(y[i], b[i]))
    return dict(diff=round(float(roc_auc_score(y, a) - roc_auc_score(y, b)), 3), lo=round(float(np.quantile(d, .025)), 3),
                hi=round(float(np.quantile(d, .975)), 3), p_le_0=round(float(np.mean(np.array(d) <= 0)), 4))

COLS = ['distance'] + [f'{m}_{c}' for m in S for c in ('combined', 'splice', 'expr')]
res = {'coverage_target_gene': coverage, 'tests': {}, 'paired': {}, 'by_class': {}}
for bset in ('benign_matched', 'benign_random'):
    d = T[T['set'].isin(['positive', bset])]; y = (d['set'] == 'positive').astype(int)
    res['tests'][bset] = {c: auc_ci(y, d[c]) for c in COLS if c in d}
    for a, b in (('AG2_combined', 'distance'), ('AG2_combined', 'AG1_combined'), ('AG2_anygene_combined', 'AG1_anygene_combined')):
        if a in d and b in d: res['paired'][f'{bset}: {a} - {b}'] = paired(y, d[a], d[b])
    by = {}
    for cc, g in d.groupby('ccls'):
        yy = (g['set'] == 'positive').astype(int)
        if yy.sum() >= 3 and (1 - yy).sum() >= 3:
            by[cc] = {c: auc_ci(yy, g[c], n=500) for c in ('distance', 'AG2_combined', 'AG1_combined') if c in g}
    res['by_class'][bset] = by
cc = T[T['set'] == 'control_canon']
if len(cc) and 'AG2_combined' in cc:
    br = T.loc[T['set'] == 'benign_random', 'AG2_combined'].dropna()
    thr = float(np.quantile(br, .95)) if len(br) else np.nan
    res['canonical_control'] = dict(threshold_95pct_benign=round(thr, 4),
                                    pathogenic_flagged=round(float((cc.loc[cc['cls'] == 'P/LP', 'AG2_combined'] > thr).mean()), 3),
                                    benign_flagged=round(float((cc.loc[cc['cls'] == 'B/LB', 'AG2_combined'] > thr).mean()), 3),
                                    n_pathogenic=int((cc['cls'] == 'P/LP').sum()), n_benign=int((cc['cls'] == 'B/LB').sum()))
# VUS ranking, scaled against benign_random
if 'AG2_combined' in T:
    br = np.sort(T.loc[T['set'] == 'benign_random', 'AG2_combined'].dropna().to_numpy())
    pp = np.sort(T.loc[T['set'] == 'positive', 'AG2_combined'].dropna().to_numpy())
    vus = T[T['set'] == 'vus'].copy()
    vus['benign_percentile'] = np.searchsorted(br, vus['AG2_combined'].to_numpy(), side='right') / max(len(br), 1)
    vus['beyond_median_pathogenic'] = vus['AG2_combined'] >= (np.median(pp) if len(pp) else np.inf)
    keep = ['gene', 'chrom', 'pos', 'ref', 'alt', 'clinvar_id', 'hgvs', 'ccls', 'dist_exon_boundary', 'AG2_combined', 'AG2_splice', 'AG2_expr',
            'AG1_combined', 'benign_percentile', 'beyond_median_pathogenic']
    vus = vus[[c for c in keep if c in vus]].sort_values('AG2_combined', ascending=False)
    vus.to_csv(f'{OUT}/vus_ranked.csv', index=False)
    res['vus'] = dict(n=int(len(vus)), above_99pct_benign=int((vus['benign_percentile'] >= .99).sum()),
                      beyond_median_pathogenic=int(vus['beyond_median_pathogenic'].sum()))
T.to_csv(f'{OUT}/variant_scores.csv', index=False)
json.dump(res, open(f'{OUT}/benchmark_results.json', 'w'), indent=1)
print(json.dumps(res, indent=1)[:6000])
