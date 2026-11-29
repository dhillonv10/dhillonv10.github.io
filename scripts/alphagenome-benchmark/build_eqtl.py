#!/usr/bin/env python3
"""Builds the fixed blood eQTL variant set (eQTL Catalogue, SuSiE fine-mapping).

Rules fixed before scoring:
  * datasets: OneK1K CD14 monocyte, naive B, naive CD4 T, naive CD8 T (single-cell, ~1,000 donors); BLUEPRINT monocyte (bulk)
  * one variant per credible set: the highest-PIP SNV, kept only if PIP >= 0.9 (likely causal), protein-coding gene,
    variant within 400 kb of the gene's TSS (so gene and variant fit in one 1 Mb window)
  * up to 250 per dataset, chosen at random (seeded), not by effect size
  * each variant is scored in the matched AlphaGenome 2 blood condition and in one other blood cell type
Ground truth: sign of the fine-mapped effect (beta of the ALT allele).
"""
import sys, numpy as np, pandas as pd
GTF = sys.argv[1]; OUT = sys.argv[2]; SEED = 20261129
DS = {'QTD000609': ('OneK1K', 'CD14 monocyte', 'UBERON:0000178_CL:0001054', 'UBERON:0000178_CL:0000788'),
      'QTD000608': ('OneK1K', 'naive B cell',  'UBERON:0000178_CL:0000788', 'UBERON:0000178_CL:0001054'),
      'QTD000612': ('OneK1K', 'naive CD4 T cell', 'UBERON:0000178_CL:0000895', 'UBERON:0000178_CL:0001054'),
      'QTD000615': ('OneK1K', 'naive CD8 T cell', 'UBERON:0000178_CL:0000900', 'UBERON:0000178_CL:0001054'),
      'QTD000021': ('BLUEPRINT', 'monocyte', 'UBERON:0000178_CL:0001054', 'UBERON:0000178_CL:0000788')}
g = pd.read_feather(GTF, columns=['Chromosome', 'Feature', 'Start', 'End', 'Strand', 'gene_id', 'gene_name', 'gene_type'])
g = g[(g.Feature == 'gene') & (g.gene_type == 'protein_coding')].copy(); g['gid'] = g.gene_id.str.split('.').str[0]
g['tss'] = np.where(g.Strand == '+', g.Start, g.End - 1); G = g.drop_duplicates('gid').set_index('gid')
rng = np.random.default_rng(SEED); rows = []
for ds, (study, cell, cond, other) in DS.items():
    cs = pd.read_csv(f'raw/{ds}.cs.tsv.gz', sep='\t')
    top = cs.sort_values('pip', ascending=False).drop_duplicates('cs_id')
    top = top[top.pip >= 0.9]
    v = top.variant.str.split('_', expand=True); top = top.assign(chrom=v[0], pos=v[1].astype(int), ref=v[2], alt=v[3])
    top = top[(top.ref.str.len() == 1) & (top.alt.str.len() == 1)]
    top = top[top.gene_id.isin(G.index)]
    top = top.assign(gene=top.gene_id.map(G.gene_name), tss=top.gene_id.map(G.tss), gchrom=top.gene_id.map(G.Chromosome))
    top = top[(top.gchrom == top.chrom) & ((top.pos - 1 - top.tss).abs() <= 400_000)]
    n0 = len(top); top = top.sample(n=min(250, len(top)), random_state=int(rng.integers(1e9)))
    print(f'{ds} {study} {cell}: {n0} likely-causal eQTLs, {len(top)} kept')
    rows.append(top.assign(dataset=ds, study=study, cell=cell, cond_matched=cond, cond_other=other)[
        ['dataset', 'study', 'cell', 'cond_matched', 'cond_other', 'chrom', 'pos', 'ref', 'alt', 'rsid', 'gene_id', 'gene', 'tss', 'pip', 'beta', 'se', 'z']])
E = pd.concat(rows); E.to_csv(OUT, index=False, compression='gzip')
print(len(E), 'rows;', E.drop_duplicates(['chrom', 'pos', 'ref', 'alt', 'gene_id']).shape[0], 'unique variant-gene pairs;',
      'positive effects', round((E.beta > 0).mean(), 2))
