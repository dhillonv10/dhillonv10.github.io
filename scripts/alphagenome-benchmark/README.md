# AlphaGenome 2 leukemia benchmark

Code behind the post "Where can you trust AlphaGenome 2 in leukemia?" (`src/content/blog/alphagenome-2-leukemia-benchmark.md`).
Figures are written to `public/figures/agb_*.webp` by `make_figures.py`.

| Script | Test |
|---|---|
| `build_variants.py`, `analyze_scores.py`, `fetch_comparators.py`, `compare_tools.py` | ClinVar noncoding variants vs SpliceAI, Pangolin, CADD, phyloP, AlphaGenome 1 |
| `build_eqtl.py` | Fine-mapped blood eQTL set (eQTL Catalogue) |
| `crispr_enhancer_test.py` | Enhancer–gene links vs K562 CRISPRi screens |
| `known_regulatory_variants.py` | GATA2, ANKRD26, TERT known pathogenic regulatory variants |
| `01_prepare.py`, `02_analysis.py` | Epigenetic clocks |
| `style.py`, `make_figures.py` | Figures |

Model scores come from two Colab notebooks (atlas builder and variant benchmark) run against the AlphaGenome API.
Paths in the scripts point at the working directories used when the benchmark was run; adjust them to rerun.
AlphaGenome output is for non-commercial research only and is not for clinical use (AlphaGenome Output Terms of Use).
