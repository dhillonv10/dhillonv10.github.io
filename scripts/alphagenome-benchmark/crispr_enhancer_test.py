#!/usr/bin/env python3
"""Test: do the atlas's predicted element-to-gene links agree with CRISPR interference screens in K562?

Ground truth: EngreitzLab CRISPR benchmark (K562, GRCh38; Nasser 2021, Gasperini 2019, Schraivogel 2020), restricted to
element-gene pairs whose gene is an atlas locus and whose element lies in that locus window.
Score: AlphaGenome 2 sequence attribution to the gene (|gradient x input|) summed over the element, in the K562 state.
Controls: the same score in a mismatched state (T cell) and distance to the TSS (closer = more likely functional).
"""
import json, sys
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score
B = sys.argv[1]
T = pd.read_csv('raw/crispr_K562.tsv.gz', sep='\t'); T['functional'] = T.Regulated.astype(str).str.upper().isin(['TRUE', '1'])
man = json.load(open(f'{B}/manifest.json')); conds = [c['label'] for c in man['conditions']]; loci = {l['gene']: l for l in man['loci']}
rows = []
for g, grp in T[T.measuredGeneSymbol.isin(loci)].groupby('measuredGeneSymbol'):
    j = json.load(open(f'{B}/loci/{g}.json')); a = np.load(f'{B}/loci/{g}.npz')
    tr = j['wide_tracks']
    if 'grad' not in tr: continue
    ti = tr.index('grad'); k = np.log1p(a['wide_scale'][ti]) / 255
    grad = np.expm1(a['wide_q'][:, ti, :].astype(float) * k)          # states x bins
    for r in grp.itertuples():
        s, e = int(r.chromStart), int(r.chromEnd)
        if r.chrom != j['chrom'] or s < j['start'] or e > j['end']: continue
        b0, b1 = (s - j['start']) // j['wide_bin'], (e - 1 - j['start']) // j['wide_bin'] + 1
        row = dict(gene=g, element=f'{r.chrom}:{s}-{e}', functional=bool(r.functional), distance=abs(float(r.distanceToTSS)), dataset=r.Dataset)
        for c in conds: row[f'grad_{c}'] = float(grad[conds.index(c), b0:b1].sum())
        rows.append(row)
D = pd.DataFrame(rows)
print(f'{len(D)} element-gene pairs at {D.gene.nunique()} atlas loci, {int(D.functional.sum())} functional')
def summ(d, label):
    y = d.functional.astype(int)
    if y.nunique() < 2: return
    out = {'n': len(d), 'functional': int(y.sum()), 'base_rate': round(y.mean(), 3)}
    for name, s in (('distance (closer)', -d.distance), ('AG2 K562', d['grad_K562']), ('AG2 T cell (mismatched)', d['grad_T cell']),
                    ('AG2 HSC', d['grad_HSC'])):
        out[name] = f'AUROC {roc_auc_score(y, s):.2f}, AUPRC {average_precision_score(y, s):.2f}'
    print(label, json.dumps(out, indent=1))
summ(D, 'all loci'); summ(D[D.gene == 'MYC'], 'MYC only'); summ(D[D.gene != 'MYC'], 'other loci')
# rank-based: within each gene, is the functional element ranked higher by AG2 than by distance?
rng = np.random.default_rng(1); y = D.functional.astype(int).to_numpy(); bs = []
for _ in range(2000):
    i = rng.integers(0, len(D), len(D))
    if len(set(y[i])) == 2: bs.append(roc_auc_score(y[i], D['grad_K562'].to_numpy()[i]) - roc_auc_score(y[i], -D.distance.to_numpy()[i]))
print(f'AG2 K562 minus distance, AUROC difference {np.mean(bs):+.3f} [{np.quantile(bs, .025):+.3f}, {np.quantile(bs, .975):+.3f}]')
D.to_csv('crispr_enhancer_test.csv', index=False)
