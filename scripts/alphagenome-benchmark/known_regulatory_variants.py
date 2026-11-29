#!/usr/bin/env python3
"""Test: does AlphaGenome 2 get the direction of known disease-causing regulatory variants right?

Uses the saturation mutagenesis already in the atlas bundle (every single-base change in each region, six cell states).
Expected directions come from the literature, not from the model:
  GATA2 intron 4 (+9.5 kb) enhancer   loss of GATA2 expression (GATA2 deficiency)                 expect down
  ANKRD26 5'UTR (thrombocytopenia 2)  loss of RUNX1/FLI1 repression, ANKRD26 overexpression        expect up
  TERT promoter C228T / C250T         new ETS binding site, TERT activation                       expect up
Score = predicted log fold change of the target gene. Each known variant is ranked against every other possible
single-base change in the same region (percentile in the expected direction; 0.5 = no better than chance).
Controls: ClinVar Benign/Likely benign and gnomAD variants in the same regions.
"""
import json, sys
import numpy as np, pandas as pd
B = sys.argv[1]
ism = pd.read_csv(f'{B}/variants/ism.csv.gz'); cv = pd.read_csv(f'{B}/variants/clinvar.csv.gz'); gn = pd.read_csv(f'{B}/variants/gnomad.csv.gz')
cvs = cv[(cv.ref.str.len() == 1) & (cv.alt.str.len() == 1)].copy()
ok = ~cvs.germline.str.contains('Conflict', na=False)
cvs['cls'] = np.where(cvs.germline.str.contains('athogenic', na=False) & ok, 'P/LP', np.where(cvs.germline.str.contains('enign', na=False) & ok, 'B/LB', 'other'))
TESTS = {'R00_GATA2': ('GATA2 intron 4 enhancer', -1, None), 'R01_ANKRD26': ("ANKRD26 5'UTR", +1, None),
         'R02_TERT': ('TERT promoter', +1, [(1295113, 'G', 'A', 'C228T'), (1295135, 'G', 'A', 'C250T')])}
out = []
for reg, (name, sign, fixed) in TESTS.items():
    d = ism[ism.region == reg]
    P = (pd.DataFrame([dict(pos=p, ref=r, alt=a, label=t) for p, r, a, t in fixed]) if fixed else
         cvs[(cvs.region == reg) & (cvs.cls == 'P/LP')][['pos', 'ref', 'alt', 'title']].rename(columns={'title': 'label'}))
    B_ = cvs[(cvs.region == reg) & (cvs.cls == 'B/LB')]; G = gn[(gn.region == reg) & (gn.ref.str.len() == 1) & (gn.alt.str.len() == 1)]
    for c in d.condition.unique():
        dc = d[d.condition == c].set_index(['pos', 'ref', 'alt']); pct = (dc.expr_target * sign).rank(pct=True)
        look = lambda df, s: [s.get((r.pos, r.ref, r.alt), np.nan) for r in df.itertuples()]
        raw = np.array(look(P, dc.expr_target), float)
        out.append(dict(test=name, condition=c, n_known=len(P), median_percentile=float(np.nanmedian(look(P, pct))),
                        frac_right_direction=float(np.mean(np.sign(raw) == sign)), mean_lfc=float(np.nanmean(raw)),
                        benign_median_percentile=float(np.nanmedian(look(B_, pct))) if len(B_) else None, n_benign=len(B_),
                        gnomad_median_percentile=float(np.nanmedian(look(G, pct))) if len(G) else None, n_gnomad=len(G)))
R = pd.DataFrame(out); R.to_csv('known_regulatory_variants.csv', index=False)
pd.set_option('display.width', 200); print(R.round(3).to_string(index=False))
