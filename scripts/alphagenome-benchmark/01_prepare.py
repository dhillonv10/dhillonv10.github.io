#!/usr/bin/env python3
"""Step 1. Cut every public cohort down to the CpGs that have AlphaGenome 2 predictions.

Inputs (raw/): GEO series matrices GSE40279, GSE35069, GSE58477; TCGA-LAML 450k from UCSC Xena.
Atlas bundle: clock/array_cpgs.csv.gz (which CpGs were predicted) and clock/predicted_beta.npz.
Output (data/): one float32 matrix per cohort (samples x CpGs) plus sample tables.
"""
import gzip, sys, re
from pathlib import Path
import numpy as np, pandas as pd

BUNDLE, RAW, OUT = Path(sys.argv[1]), Path('raw'), Path('data')
OUT.mkdir(exist_ok=True)
arr = pd.read_csv(BUNDLE / 'clock/array_cpgs.csv.gz')
probes = arr['probe'].tolist(); pos = {p: i for i, p in enumerate(probes)}
print(f'{len(probes):,} CpGs with predictions')

def num(x):
    try: return float(x)
    except ValueError: return np.nan

def geo(name):
    """Sample-level betas for our CpGs from a GEO series matrix, plus the per-sample header fields."""
    meta, skip = {}, 0
    with gzip.open(RAW / name, 'rt') as f:
        for skip, line in enumerate(f):
            if line.startswith('!Sample_'):
                k, *v = line.rstrip('\n').split('\t'); meta.setdefault(k[8:], []).append([x.strip('"') for x in v])
            if line.startswith('!series_matrix_table_begin'): break
        header = next(f).rstrip('\n').split('\t')[1:]
        X = np.full((len(header), len(probes)), np.nan, dtype=np.float32)
        for line in f:
            if line[0] == '!': break
            pid, _, rest = line.partition('\t'); pid = pid.strip('"')
            j = pos.get(pid)
            if j is None: continue
            X[:, j] = np.array([num(x) for x in rest.rstrip('\n').split('\t')], dtype=np.float32)
    S = pd.DataFrame({'gsm': [h.strip('"') for h in header]})
    for k, rows in meta.items():
        for r in rows:
            if len(r) != len(S): continue
            if k == 'characteristics_ch1' and ':' in r[0]: S[r[0].split(':')[0].strip()] = [x.split(':', 1)[1].strip() if ':' in x else x for x in r]
            elif k in ('title', 'source_name_ch1'): S[k] = r
    return X, S

# healthy whole blood with ages (Hannum et al. 2013)
X, S = geo('GSE40279_series_matrix.txt.gz')
S['age'] = pd.to_numeric(S[[c for c in S.columns if c.lower().startswith('age')][0]], errors='coerce')
np.save(OUT / 'hannum_X.npy', X); S.to_csv(OUT / 'hannum_samples.csv', index=False)
print('GSE40279', X.shape, 'age', S['age'].min(), '-', S['age'].max(), 'missing CpG frac', float(np.isnan(X).mean()))

# sorted blood cells from six donors (Reinius et al. 2012)
X, S = geo('GSE35069_series_matrix.txt.gz')
S['cell_type'] = S['source_name_ch1']; S['donor'] = S['title'].str.extract(r'_(\d+)$')[0]
np.save(OUT / 'reinius_X.npy', X); S.to_csv(OUT / 'reinius_samples.csv', index=False)
print('GSE35069', X.shape, S['cell_type'].value_counts().to_dict(), 'donors', sorted(S['donor'].unique()))

# CN-AML blasts and normal marrow CD34+ cells (Qu et al. 2014)
X, S = geo('GSE58477_series_matrix.txt.gz')
S['group'] = np.where(S['source_name_ch1'].str.contains('leuk', case=False), 'AML', 'CD34+')
agec = [c for c in S.columns if c.lower().startswith('age')]
S['age'] = pd.to_numeric(S[agec[0]], errors='coerce') if agec else np.nan
np.save(OUT / 'qu_X.npy', X); S.to_csv(OUT / 'qu_samples.csv', index=False)
print('GSE58477', X.shape, S['group'].value_counts().to_dict(), 'ages known', int(S['age'].notna().sum()))

# TCGA-LAML (probes in rows, samples in columns)
with gzip.open(RAW / 'TCGA_LAML_450k.tsv.gz', 'rt') as f:
    header = f.readline().rstrip('\n').split('\t')[1:]
    X = np.full((len(header), len(probes)), np.nan, dtype=np.float32)
    for line in f:
        pid, _, rest = line.partition('\t'); j = pos.get(pid)
        if j is None: continue
        X[:, j] = np.array([num(x) for x in rest.rstrip('\n').split('\t')], dtype=np.float32)
clin = pd.read_csv(RAW / 'clin.tsv', sep='\t').set_index('sampleID'); surv = pd.read_csv(RAW / 'surv.tsv', sep='\t').set_index('sample')
S = pd.DataFrame({'sample': header})
S['age'] = S['sample'].map(clin['age_at_initial_pathologic_diagnosis'])
S['pb_blast'] = S['sample'].map(clin['lab_procedure_blast_cell_outcome_percentage_value'])
S['bm_blast'] = S['sample'].map(clin['lab_procedure_bone_marrow_blast_cell_outcome_percent_value'])
S['pb_monocyte'] = S['sample'].map(clin['lab_procedure_monocyte_result_percent_value'])
S['fab'] = S['sample'].map(clin['leukemia_french_american_british_morphology_code'])
S['cyto_risk'] = S['sample'].map(clin['acute_myeloid_leukemia_calgb_cytogenetics_risk_category'])
S['gender'] = S['sample'].map(clin['gender'])
S['os'] = S['sample'].map(surv['OS']); S['os_time'] = S['sample'].map(surv['OS.time'])
np.save(OUT / 'tcga_X.npy', X); S.to_csv(OUT / 'tcga_samples.csv', index=False)
print('TCGA-LAML', X.shape, 'age known', int(S['age'].notna().sum()), 'survival known', int(S['os_time'].notna().sum()),
      'missing CpG frac', float(np.isnan(X).mean()), 'FAB', S['fab'].value_counts().to_dict())
