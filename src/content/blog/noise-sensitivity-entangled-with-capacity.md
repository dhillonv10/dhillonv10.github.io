---
title: "Noise sensitivity is entangled with capacity"
subtitle: "A Matters Arising on the measurement noise scaling law for cellular representation learning"
author: Vik Dhillon
pubDatetime: 2026-12-07T09:00:00-08:00
publishAfter: 2026-12-07T09:00:00-08:00
slug: noise-sensitivity-entangled-with-capacity
type: note
draft: false
takeaways:
  - "**The robustness ranking in the original paper reflects capacity, not robustness.** Noise sensitivity (ū) is entangled with a model's capacity, so models that carry less information get a better, “more robust” score. Across all four datasets, the variational autoencoder carries at least as much information as the transformer trained from scratch at every sequencing depth."
  - "**The slope of the law is a third parameter**, reproducible across training seeds and specific to dataset and model."
  - "**Real batch effects lower capacity, not effective signal-to-noise.** Information loss from held-out donors appears at high depth, where deeper sequencing cannot close the gap."
description: "Reanalysing a published noise scaling law: why its robustness ranking tracks capacity, and what real batch effects do."
---

**Matters Arising** on: Gowri, G., Sadalski, I., Raviv, D., Yin, P., Rosenfeld, J. & Klein, A. M. A measurement noise scaling law for cellular
representation learning. _Nat. Mach. Intell._ **8**, 1802–1811 (2026). https://doi.org/10.1038/s42256-026-01332-7

Gowri et al.¹ show that the information a learned representation of single-cell data carries about an auxiliary signal follows a two-parameter
law in measurement signal-to-noise ratio:

- **capacity**, I_max;
- **noise sensitivity**, η̄ (written ū when expressed in UMIs per cell).

They use the two parameters to benchmark models, concluding that "transformer-based models are more noise robust but less performant than
variational autoencoders", and they list open questions about why a scalar Gaussian channel fits high-dimensional data and how real batch
effects behave.

Reanalysing the authors' released results (200 noise-scaling curves) and adding experiments with their estimator, we report three findings:

1. As defined, η̄ is entangled with capacity, so the robustness ranking in the paper does not reflect which model extracts more information
   from noisy data. η̄ also depends on training-set size.
2. The law's slope is a third, reproducible, dataset- and model-specific parameter. A multi-mode channel calculation explains both why the
   scalar law fits and what its departures measure.
3. Real donor batch effects lower capacity rather than effective SNR, the opposite of the simulated batch effects in ref. 1.

## 1. η̄ measures saturation relative to a model's own ceiling, not robustness

At low SNR the law is linear,

```
I(u) ≈ (u/ū)(1 − 2^(−2 I_max)) / (2 ln 2),
```

so two models with identical low-depth performance receive different ū if their capacities differ, and the lower-capacity model is assigned
the lower, "more robust", ū.

In the released results¹, at the largest training set for each dataset, scVI carries at least as much information as Geneformer at 39 of 40
dataset × depth points (Fig. 1a). The remaining point is a 0.01-bit difference at 10 UMI per cell. The scVI advantage at the shallowest
three depths is 0.07–0.24 bits on every dataset. Yet ū ranks Geneformer as more robust than scVI on all four datasets.

On the spatial dataset, ū ranks random projection, which learns nothing, as the most robust model of all, although it carries the least
information at shallow depth (Fig. 1b). Geneformer's earlier saturation is real, but it is saturation toward a lower ceiling: at no depth does
Geneformer extract more information than scVI. A practitioner choosing a model for shallow data on the basis of η̄ would choose the model that
performs worse at that depth.

ū is also not a property of the model alone. On PBMC protein MI it grows with training-set size as N^0.37 for Geneformer and N^0.35 for scVI,
but N^0.02 for PCA (Fig. 1c). Geneformer's ū rises 14-fold between 10² and 10⁵ training cells. Learned models first capture the strongest,
most noise-robust modes and, given more cells, add weaker modes that need deeper data. Model comparisons by η̄ therefore depend on the cell
number at which they are made.

The same entanglement appears in interventions we tested on PBMC CITE-seq (methods below), which lower ū and I_max together: cell-type
labels during training (scANVI: ū 166 vs 353 UMI for scVI; I_max 3.29 vs 3.67 bits) and held-out donors (section 3). Model scale shows the
coupling in the other direction. Across pretrained Geneformer models of 10M, 104M and 316M parameters, ū rises from 62 to 273 UMI as I_max
rises from 2.65 to 3.83 bits, so η̄ ranks the smallest model as the most robust. Yet the 316M model carries more information than the 10M
model at every depth. Fine-tuned for one epoch, it exceeds scVI at every depth from 10 UMI per cell to full depth, by 0.25–0.60 bits (Fig. 1d).

We suggest benchmarks report information at a stated depth, or the depth required to reach a fixed number of bits, alongside I_max, and fix the
training-set size when comparing η̄.

![Figure 1](/figures/ns_Fig1.webp)
_Figure 1. η̄ is entangled with capacity. a, Difference in auxiliary MI between scVI and Geneformer at each depth, at the largest training set of each dataset in ref. 1; positive values favour scVI. b, Noise sensitivity ū versus MI averaged over the three shallowest depths, for every model and dataset in ref. 1; colour = model, shape = dataset. Lower ū does not correspond to more information at shallow depth. c, ū versus training-set size N (PBMC protein MI), with power-law exponents. d, PBMC protein MI for pretrained Geneformer (10M, 104M and 316M parameters, each fine-tuned for one epoch on the noisy training cells) and scVI trained on the task; points are measurements, lines are fits of the law, and legend values are fitted ū. Depth is in 2,000-gene-equivalent UMIs per cell._

## 2. The slope of the law is a third parameter, and it explains why the scalar law fits

The authors ask why a law that is exact for a scalar Gaussian channel fits high-dimensional data. Goodness of fit cannot settle this: across the
200 released curves, three-parameter sigmoids fit as well as the paper's form (median R² 0.979–0.986), and a Gompertz form is preferred by AICc
for more curves (67 vs 47).

The scalar law does make one testable structural prediction: the width of the transition in log-SNR is fixed by I_max. We tested it by
allowing a free exponent, η ∝ u^a (a = 1 for the scalar law).

- **On average the theory holds:** median a = 1.02.
- **Individual curves depart from it reproducibly:** a estimated from independent training seeds agrees (Spearman ρ = 0.71, 273 curve pairs),
  70% of its variance is reproducible, and dataset × model explains 59% of it (two-way ANOVA, p < 10⁻¹⁰).
- **The departures are systematic:** scVI curves are steeper (median a = 1.17) than Geneformer's (0.96), and clonal curves (1.22) steeper than
  temporal ones (0.85) (Fig. 2a).

**Explanation.** A sum of k independent Gaussian channels with the same total capacity reproduces the scalar law only when the modes'
noise sensitivities are spread over about one to two decades. Modes of equal sensitivity give a steeper curve (a → 1.26); widely spread
sensitivities give a shallower one (a ≈ 0.4–0.6 for a 4–6-decade spread; Fig. 2b). Discrete targets steepen the curve further (a = 1.38 for two
classes).

Poisson-sampled synthetic cells agree: the scalar law fits (R² = 0.995–0.999) when latent sensitivities span 1–2 decades, and fails
(R² ≈ 0.96) when they are equal.

The scalar law therefore fits because biological signal is typically distributed across modes of moderately spread sensitivity. The exponent
a is a readout of that spectrum, informative about the task rather than a nuisance. We recommend reporting the three-parameter law,

```
I(u) = I_max − ½ log₂[((u/ū)^a + 1)/((u/ū)^a + 2^(−2 I_max))].
```

![Figure 2](/figures/ns_Fig2.webp)
_Figure 2. The slope exponent and real batch effects. a, Exponent a (η ∝ UMI^a) fitted to each released curve; median and interquartile range across training-set sizes, by dataset and model. b, Exponent a of exact multi-mode Gaussian channels (total capacity 3 bits) versus the spread of mode sensitivities; the band is the 10th–90th percentile of a in the released data. c, PBMC protein MI for PCA and scVI with a random cell split or with two held-out donors; lines are fits of the law, and legend values are fitted capacities._

## 3. Real batch effects lower capacity, not effective SNR

The authors simulated structured batch noise and found it lowered the effective SNR (shifting η̄), leaving real batch effects for future work.
We trained PCA and scVI on six PBMC CITE-seq donors² and evaluated on two unseen donors, at six depths (Fig. 2c).

- **Low depth is unaffected:** up to 100 UMI per cell, information about protein abundance matched the random-split control within 0.17 bits.
- **High depth loses 0.3–0.4 bits.**
- **In the law, the curve is capped rather than shifted:** I_max fell by 0.48 bits (PCA) and 0.49 bits (scVI), and ū decreased (277 → 110 and
  353 → 169 UMI) rather than increased.
- **A lane covariate recovers only 0.13 bits** of the lost capacity.

A fixed train–test distribution mismatch is invisible while Poisson noise dominates and caps information once it does not. Simulated ambient RNA, doublets and lane-specific capture bias behave alike: the law still fits (R² 0.94–0.996), none raises ū, and a 10% doublet rate costs 0.4 bits of capacity at every depth. Deeper sequencing
cannot close the gap, and capacity estimated on random cell splits overstates transferable capacity by about half a bit on this task.

## Conclusion

The noise scaling law of Gowri et al.¹ is a valuable organizing principle. Using its parameters for model benchmarking and experimental design
requires three adjustments:

1. read η̄ jointly with I_max and at fixed training-set size;
2. fit the slope as a third parameter;
3. estimate capacity on held-out batches.

Under these, the data support a different practical conclusion from the paper's. Across all four datasets in ref. 1, the variational
autoencoder extracts at least as much information as the transformer trained from scratch at every sequencing depth. A large pretrained
transformer exceeds both at every depth, an advantage η̄ ranks in the wrong direction.

## Methods

**Reanalysis.** Released results from github.com/g-kl/noise-scaling (`analysis/final_results/collect_mi_results.csv`); PBMC cell-type MI rows
excluded, as in ref. 1. Laws were fit by bounded nonlinear least squares (scipy `curve_fit`) to all seeds of a curve. The seed-level exponent
analysis used curves with ≥ 8 depth levels and a standard error of a below 0.5.

**Theory.** Exact MI of sums of independent Gaussian channels, with total capacity fixed at 3 bits and mode noise levels log-spaced over D
decades. Discrete inputs used numerical integration. Synthetic cells: 2,000 genes with log-linear dependence on a k-dimensional latent,
Poisson-sampled at 12 depths; PCA; Gaussian MI from canonical correlations.

**Experiments.** PBMC CITE-seq² (161,764 cells; 2,000 highly variable genes): 20,000 training and 6,000 test cells; binomial thinning of
UMI counts to 10, 30, 100, 300 and 1,000 UMI per cell and full depth (1,433 UMI). Models:

- PCA, 16 components;
- scVI, 16-d latent;
- scANVI with celltype.l2 labels;
- pretrained Geneformer V1-10M, V2-104M and V2-316M, zero-shot and after one epoch of masked-gene fine-tuning on the training cells (GPU).

MI with log1p protein counts was estimated with the authors' estimator (`latentmi`). Batch experiment: training on donors P1–P6, testing on P7–P8.

## Data availability

All datasets are public and are those used in ref. 1.

## References

1. Gowri, G. et al. A measurement noise scaling law for cellular representation learning. _Nat. Mach. Intell._ **8**, 1802–1811 (2026).
2. Hao, Y. et al. Integrated analysis of multimodal single-cell data. _Cell_ **184**, 3573–3587 (2021).
3. Lopez, R., Regier, J., Cole, M. B., Jordan, M. I. & Yosef, N. Deep generative modeling for single-cell transcriptomics. _Nat. Methods_ **15**, 1053–1058 (2018).
4. Theodoris, C. V. et al. Transfer learning enables predictions in network biology. _Nature_ **618**, 616–624 (2023).
5. Xu, C. et al. Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models. _Mol. Syst. Biol._ **17**, e9620 (2021).
