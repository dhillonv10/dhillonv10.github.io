#!/usr/bin/env python3
"""Head-to-head on the primary test (59 pathogenic vs 427 matched benign noncoding variants).

Every comparison uses only variants that both scores cover (CADD's public API misses most indels).
Paired bootstrap (2,000 resamples) for each AUROC difference. Sensitivity: without TERC (no benign TERC variants
in the matched set), and ranks within gene. Added value: does AG2 improve a combination with CADD, judged by
5-fold cross-validated logistic regression on ranks (so no score is tuned on its own test variants)?
"""
import json, numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
rng = np.random.default_rng(7)
T = pd.read_csv('results/variant_scores.csv')
C = pd.read_csv('external/comparators_phylop_cadd.csv')
for f in ('external/comparators_spliceai_pangolin.csv', 'external/comparators_spliceai.csv', 'external/comparators_pangolin.csv'):
    try: C = C.merge(pd.read_csv(f), on='key', how='left', suffixes=('', '_dup'))
    except FileNotFoundError: pass
C = C[[c for c in C.columns if not c.endswith('_dup')]]
d = T[T.set.isin(['positive', 'benign_matched'])].merge(C, on='key', how='left'); d['y'] = (d.set == 'positive').astype(int)
TOOLS = [c for c in ['AG2_combined', 'AG1_combined', 'cadd', 'spliceai', 'pangolin', 'phylop', 'distance'] if c in d]
def boot_diff(x, a, b, n=2000):
    m = x[a].notna() & x[b].notna(); y, A, B = x.y[m].to_numpy(), x[a][m].to_numpy(), x[b][m].to_numpy(); out = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if len(set(y[i])) == 2: out.append(roc_auc_score(y[i], A[i]) - roc_auc_score(y[i], B[i]))
    return dict(n=int(m.sum()), pos=int(y.sum()), auc_a=round(roc_auc_score(y, A), 3), auc_b=round(roc_auc_score(y, B), 3),
                diff=round(float(np.mean(out)), 3), lo=round(float(np.quantile(out, .025)), 3), hi=round(float(np.quantile(out, .975)), 3))
def cv_combo(x, cols):
    m = x[cols].notna().all(axis=1); X = x.loc[m, cols].rank(pct=True).to_numpy(); y = x.y[m].to_numpy(); p = np.zeros(len(y))
    for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(X, y):
        p[te] = LogisticRegression().fit(X[tr], y[tr]).predict_proba(X[te])[:, 1]
    return round(roc_auc_score(y, p), 3), int(m.sum())
res = {}
for label, x in (('all', d), ('excluding TERC', d[d.gene != 'TERC'])):
    r = {'coverage': {t: int(x[t].notna().sum()) for t in TOOLS},
         'auroc_each_on_own_coverage': {t: round(roc_auc_score(x.y[x[t].notna()], x[t][x[t].notna()]), 3) for t in TOOLS},
         'AG2_minus': {t: boot_diff(x, 'AG2_combined', t) for t in TOOLS if t != 'AG2_combined'}}
    if 'cadd' in x:
        base, nb = cv_combo(x, ['cadd']); both, _ = cv_combo(x, ['cadd', 'AG2_combined'])
        r['cadd_plus_AG2'] = dict(cadd_alone=base, cadd_plus_ag2=both, n=nb)
        if 'spliceai' in x:
            b2, n2 = cv_combo(x, ['cadd', 'spliceai']); b3, _ = cv_combo(x, ['cadd', 'spliceai', 'AG2_combined'])
            r['cadd_spliceai_plus_AG2'] = dict(cadd_spliceai=b2, plus_ag2=b3, n=n2)
    res[label] = r
x = d[d.gene != 'TERC']; g = x[x.gene.isin(x[x.y == 1].gene.unique())].copy()
res['within_gene_excluding_TERC'] = {t: round(roc_auc_score(g.y[g[t].notna()], g.groupby('gene')[t].rank(pct=True)[g[t].notna()]), 3) for t in TOOLS}
# which pathogenic variants does each tool catch at a 5% false-positive rate (threshold = 95th percentile of matched benign)?
caught = []
for t in TOOLS:
    thr = d.loc[(d.y == 0) & d[t].notna(), t].quantile(.95)
    pos = d[(d.y == 1)]
    caught.append(dict(tool=t, threshold=round(float(thr), 4), caught=int((pos[t] > thr).sum()), scored=int(pos[t].notna().sum())))
res['caught_at_5pct_fpr'] = caught
P = d[d.y == 1][['gene', 'hgvs', 'ccls', 'dist_exon_boundary'] + TOOLS].copy()
for t in TOOLS: P[t + '_flag'] = P[t] > [c['threshold'] for c in caught if c['tool'] == t][0]
P.to_csv('results/pathogenic_variants_by_tool.csv', index=False)
json.dump(res, open('results/tool_comparison.json', 'w'), indent=1)
print(json.dumps(res, indent=1))
