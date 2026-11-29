#!/usr/bin/env python3
"""Builds the fixed ClinVar variant set for the myeloid predisposition benchmark.

    python3 build_variants.py <clinvar.vcf.gz> <gencode.v46 feather> <out.csv.gz>

Rules, fixed before any variant is scored:
  genes      hereditary myeloid neoplasm and bone-marrow-failure genes (GENES below)
  variants   SNVs and indels up to 20 bp whose ClinVar consequence is NOT protein-changing and NOT a canonical
             (+/-1,2) splice site: intronic, UTR, synonymous, upstream, non-coding transcript
  labels     P/LP and B/LB need at least one review star and no conflict; VUS kept separately
  sets       positives      every noncoding P/LP
             benign_matched up to 10 B/LB per positive from the same consequence class and distance-to-exon bin
             benign_random  500 random noncoding B/LB
             vus            every noncoding VUS with at least one star
             control_canon  150 random canonical-splice P/LP and every canonical-splice B/LB (sanity check)
"""
import gzip, re, sys
import numpy as np, pandas as pd

VCF, GTF, OUT = sys.argv[1:4]
SEED = 20261128
GENES = ['RUNX1', 'CEBPA', 'GATA2', 'DDX41', 'ANKRD26', 'ETV6', 'SAMD9', 'SAMD9L', 'TP53', 'TERT', 'TERC', 'RTEL1', 'DKC1',
         'SRP72', 'MECOM', 'ERCC6L2', 'MBD4', 'SBDS', 'ELANE', 'CSF3R', 'GATA1', 'CBL', 'PAX5', 'IKZF1', 'NPM1']
PROTEIN = {'missense_variant', 'nonsense', 'frameshift_variant', 'inframe_deletion', 'inframe_insertion', 'inframe_indel',
           'stop_lost', 'start_lost', 'initiator_codon_variant'}
CANON = {'splice_donor_variant', 'splice_acceptor_variant'}

def cls(sig):
    if 'Conflicting' in sig: return 'conflict'
    if re.match(r'^(Pathogenic|Likely_pathogenic|Pathogenic/Likely_pathogenic)(\||;|,|$)', sig): return 'P/LP'
    if re.match(r'^(Benign|Likely_benign|Benign/Likely_benign)(\||;|,|$)', sig): return 'B/LB'
    if sig.startswith('Uncertain_significance'): return 'VUS'
    return 'other'

rows = []
with gzip.open(VCF, 'rt') as f:
    for line in f:
        if line[0] == '#': continue
        c, p, vid, ref, alt, _, _, info = line.rstrip('\n').split('\t')[:8]
        if alt == '.' or len(ref) > 21 or len(alt) > 21: continue
        d = dict(x.split('=', 1) for x in info.split(';') if '=' in x)
        genes = [g.split(':')[0] for g in d.get('GENEINFO', '').split('|') if g]
        hit = [g for g in genes if g in GENES]
        if not hit: continue
        mc = {x.split('|')[1] for x in d.get('MC', '').split(',') if '|' in x}
        if not mc or mc & PROTEIN: continue
        rev = d.get('CLNREVSTAT', '')
        rows.append(dict(chrom='chr' + c, pos=int(p), ref=ref, alt=alt, clinvar_id=vid, gene=hit[0], genes_all='/'.join(genes),
                         cls=cls(d.get('CLNSIG', '')), clnsig=d.get('CLNSIG', ''), review=rev,
                         stars=0 if re.search('no_assertion|no_classification|no_interpretation', rev) else
                               (2 if 'multiple_submitters,_no_conflicts' in rev else (3 if 'expert_panel' in rev else (4 if 'practice_guideline' in rev else 1))),
                         consequence=';'.join(sorted(mc)), canonical_splice=bool(mc & CANON), hgvs=d.get('CLNHGVS', '')))
V = pd.DataFrame(rows)
V = V[V['chrom'].isin([f'chr{i}' for i in list(range(1, 23)) + ['X']])]
print(f'{len(V):,} non-protein-changing variants in {V.gene.nunique()} genes')

# distance to the nearest exon boundary of any protein-coding / lncRNA transcript of the variant's gene
g = pd.read_feather(GTF, columns=['Chromosome', 'Feature', 'Start', 'End', 'gene_name', 'transcript_type'])
ex = g[(g.Feature == 'exon') & g.gene_name.isin(GENES)]
bounds = {k: np.unique(np.concatenate([grp.Start.to_numpy(), grp.End.to_numpy() - 1])) for k, grp in ex.groupby('gene_name')}
exon_iv = {k: grp[['Start', 'End']].to_numpy() for k, grp in ex.groupby('gene_name')}
def dist(r):
    b = bounds.get(r.gene); iv = exon_iv.get(r.gene)
    if b is None: return np.nan, False
    p0 = r.pos - 1
    inside = bool(((iv[:, 0] <= p0) & (p0 < iv[:, 1])).any())
    return int(np.min(np.abs(b - p0))), inside
dd = V.apply(dist, axis=1, result_type='expand'); V['dist_exon_boundary'] = dd[0]; V['in_exon'] = dd[1]
def ccls(r):
    c = r.consequence
    if r.canonical_splice: return 'canonical_splice'
    if 'synonymous' in c: return 'synonymous'
    if '5_prime_UTR' in c: return '5UTR'
    if '3_prime_UTR' in c: return '3UTR'
    if 'non-coding_transcript' in c and not 'intron' in c: return 'noncoding_exon'
    if 'intron' in c: return 'intron'
    return 'other'
V['ccls'] = V.apply(ccls, axis=1)
V['dbin'] = pd.cut(V['dist_exon_boundary'].fillna(1e9), [-1, 2, 10, 50, 200, 1e10], labels=['0-2', '3-10', '11-50', '51-200', '>200']).astype(str)

rng = np.random.default_rng(SEED)
nc = V[~V.canonical_splice]
pos = nc[(nc.cls == 'P/LP') & (nc.stars >= 1)].assign(set='positive')
ben = nc[(nc.cls == 'B/LB') & (nc.stars >= 1)]
matched = []
for (cc, db), grp in pos.groupby(['ccls', 'dbin']):
    pool = ben[(ben.ccls == cc) & (ben.dbin == db)]
    k = min(len(pool), 10 * len(grp))
    if k: matched.append(pool.sample(n=k, random_state=int(rng.integers(1e9))))
bm = pd.concat(matched).assign(set='benign_matched')
br = ben.drop(index=bm.index, errors='ignore').sample(n=min(500, len(ben)), random_state=SEED).assign(set='benign_random')
vus = nc[(nc.cls == 'VUS') & (nc.stars >= 1)].assign(set='vus')
can = V[V.canonical_splice]
cp = can[(can.cls == 'P/LP') & (can.stars >= 1)]
cc_ = pd.concat([cp.sample(n=min(150, len(cp)), random_state=SEED).assign(set='control_canon'),
                 can[(can.cls == 'B/LB') & (can.stars >= 1)].assign(set='control_canon')])
OUTV = pd.concat([pos, bm, br, vus, cc_]).drop_duplicates(['chrom', 'pos', 'ref', 'alt', 'set'])
OUTV = OUTV[['set', 'cls', 'gene', 'chrom', 'pos', 'ref', 'alt', 'clinvar_id', 'clnsig', 'stars', 'consequence', 'ccls',
             'dist_exon_boundary', 'dbin', 'in_exon', 'hgvs', 'genes_all']]
OUTV.to_csv(OUT, index=False, compression='gzip')
print(OUTV.groupby(['set', 'cls']).size().to_string())
print('\npositives by class and distance bin:'); print(pos.groupby(['ccls', 'dbin']).size().to_string())
print('\npositives by gene:', pos.gene.value_counts().to_dict())
print(f'\nunique variants to score: {OUTV.drop_duplicates(["chrom", "pos", "ref", "alt"]).shape[0]:,}')
