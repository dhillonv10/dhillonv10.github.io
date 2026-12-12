---
title: "Twelve questions on the noise scaling law"
author: Vik Dhillon
pubDatetime: 2026-12-11T09:00:00-08:00
slug: noise-scaling-twelve-follow-up-questions
type: benchmark
draft: false
takeaways:
  - "**Real batch effects cap capacity.** Donor effects cut capacity by about 0.5 bits and leave low-depth information untouched, a ceiling and not added noise."
  - "**The curve shape is not universal.** The slope is a third, reproducible parameter, and the paper's robustness ranking confounds noise sensitivity with capacity."
  - "**Train deep, apply shallow.** Inference noise causes 78 to 100% of the loss, and pooling cells beats one cell at the same total depth in 23 of 24 comparisons."
description: "Twelve follow-up tests of a published measurement noise scaling law for cellular representation learning."
---

**Follow-up to:** Gowri, Sadalski, Raviv, Yin, Rosenfeld & Klein, _A measurement noise scaling law for cellular representation learning_,
Nature Machine Intelligence 8, 1802–1811 (2026). doi:10.1038/s42256-026-01332-7.

Each question below follows the same structure: the question, the main answer, then what we did, with the evidence, a figure, and
fit diagnostics for every curve shown.

**The law under study.** For a representation learned from data at signal-to-noise ratio $\eta$ (for scRNA-seq, $\eta\propto\text{UMIs per cell}$, $u$),
the mutual information (MI) between the representation and an auxiliary signal follows

$$
I(u)=I_{\max}-\tfrac12\log_2\!\left[\frac{u/\bar u+1}{u/\bar u+2^{-2I_{\max}}}\right]
$$

with two parameters: _capacity_ $I_{\max}$ (bits at infinite depth) and _noise sensitivity_ $\bar u$ (the depth at which the model gains $\tfrac12$ bit;
lower $\bar u$ means more noise-robust).

**Where the questions come from.** Q1–Q4 are open questions the authors list in their Discussion. Q5–Q12 are follow-ups that the paper's
design raises but does not test.

**Data and methods, in brief.**

- _Reanalysis (Q4, Q5, Q7, Q8):_ the authors' released results (github.com/g-kl/noise-scaling):
  200 curves = 4 datasets × 5 models (PCA, random projection, scVI, Geneformer, STATE) × 10 training-set sizes × 10 depths, 1–3 seeds each.
  PBMC cell-type MI rows were excluded; the paper uses protein MI.
- _New experiments (Q1, Q2, Q3, Q6, Q9–Q12):_ a CPU pipeline that mirrors the paper. Binomial thinning of raw UMI counts to 6 depths
  (10, 30, 100, 300, 1,000 UMI/cell and full depth); 2,000 highly variable genes; PCA (16 components on log-normalized, z-scored data) and scVI
  (16-d latent); MI estimated with the authors' estimator (`latentmi`, 50 epochs); the law fit by nonlinear least squares.
  - **PBMC CITE-seq** (Hao et al. 2021; 161,764 cells; 8 donors, 13 lanes): 20,000 training / 6,000 test cells. Signal = log1p
    protein counts (224 antibodies).
  - **LARRY** (Weinreb et al. 2020; 130,887 cells; 3,321 clones with both early and day-6 cells).
  - **van Galen et al. 2019 AML** (41,090 cells, 23 samples; 3,598 cells with direct mutation calls).
  - Full depth over the 2,000 genes is 1,433 UMI/cell for PBMC, 563 for LARRY and 410 for AML.
- _GPU experiments (Q9):_ a factorial on an L4 GPU.

## Answers at a glance

| #   | Question                       | Answer in one line                                                                                                                                                                            |
| --- | ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Population-level targets       | Pooling $k$ cells beats one cell at $k\times$ depth (23/24 comparisons, up to +0.67 bits); pooling 16 cells raises capacity by 1.6 bits                                                       |
| 2   | Real batch effects             | Donor effects cut capacity by ~0.5 bits and leave low-depth MI untouched — a ceiling, not added noise                                                                                         |
| 3   | Priors / auxiliary information | Labels (scANVI) halve $\bar u$ and win below ~50 UMI, but cost 0.38 bits of capacity; every prior trades capacity for robustness                                                              |
| 4   | Why the scalar law fits        | Signal spread across modes with sensitivities spanning 1–2 decades is indistinguishable from one channel                                                                                      |
| 5   | Cells vs depth                 | Joint law $I(N,u)$; $\bar u$ grows as $N^{0.35\text{--}0.37}$ for learned models; go to max depth by $10^{3}\text{--}10^{4}$ cells                                                            |
| 6   | Training vs inference noise    | Inference noise causes 78–100% of the loss; train deep, apply shallow                                                                                                                         |
| 7   | Extrapolation                  | Trust $I_{\max}$ once 80% of the plateau is observed; 9/20 headline fits, including all spatial ones, are ±15–20%                                                                             |
| 8   | Curve shape                    | Not universal: a third, reproducible slope parameter $a$ (dataset × model explain 59%)                                                                                                        |
| 9a  | Tokenization vs architecture   | Architecture: swapping MLP → transformer gives 2.7× lower $\bar u$ and −0.38 bits capacity; rank tokens do not add robustness                                                                 |
| 9b  | Large pretrained models        | Scale wins: Geneformer 316M (fine-tuned) beats scVI by +0.25 to +0.60 bits at every depth (measured); the 10M model loses from 30 UMI up                                                      |
| 9c  | Is Geneformer more robust?     | Not as trained in the paper: scVI ≥ Geneformer at 39/40 depth points in its released data; $\bar u$ conflates robustness with capacity (large pretrained Geneformer is a different story, 9b) |
| 10  | Denoising                      | No: kNN smoothing moves MI by $\le 0.15$ bits and does not lower $\bar u$; it hurts at 10 UMI                                                                                                 |
| 11  | Realistic noise                | Law holds ($R^2$ 0.94–0.996); doublets cost ~0.4 bits of capacity at any depth; ambient RNA and capture bias $\le 0.18$ bits                                                                  |
| 12  | Disease (AML genotype)         | Capacity-limited, not noise-limited: saturates by 10–30 UMI at 0.15–0.37 bits                                                                                                                 |

**How to read the diagnostics tables.** Every measured curve is fitted with the noise law. The tables give:

- the fitted capacity $I_{\max}$ and noise sensitivity $\bar u$;
- $R^2$ and RMSE of the fit;
- the fraction of the fitted plateau reached at the deepest measured depth.

From Q7, values $\ge 0.8$ mean $I_{\max}$ is a reliable estimate (median error $\approx 4$%); below 0.5 it is an extrapolation.

---

## Q1. Does a population-level target escape the single-cell noise limit? Can more cells substitute for more depth?

**Question.** _Authors' open question: "whether noisy measurements can still support an accurate representation of a population, even when they cannot
support an accurate representation of individuals … increasing the cell number, not only per-cell sequencing depth, would offer a route to
higher effective sensitivity for population tasks."_

### Main answer

**Yes, and pooling cells is better than buying depth.** When the target is a property of a population (here, a clone's fate), averaging the
representations of $k$ cells sequenced at depth $u$ carries _more_ information than one cell sequenced at $k \cdot u$ (23 of 24 equal-budget
comparisons across LARRY and PBMC). Pooling raises the capacity ceiling, by up to 1.6 bits for 16 cells, because it averages out
cell-to-cell biological variability that no amount of sequencing depth can remove. On LARRY it also lowers noise sensitivity (scVI $\bar u$ 57 → 24
UMI); on PBMC $\bar u$ stays roughly unchanged. For population-level questions, the right budget unit is total UMIs across cells, and spreading them
across cells beats concentrating them in one.

### What we did

![Figure Q1](/figures/ns_FigQ1.webp)
_Figure Q1. Pooling cells for population-level targets. **a**, LARRY: MI between the mean embedding of $k$ early sister cells and the clone's day-6 fate composition (solid scVI, dotted PCA; lines are noise-law fits). **b**, PBMC: MI between the mean embedding of $k$ cells of the same donor × fine cell type and their mean protein profile. **c**, Equal-budget test: $k$ cells at depth $u$ (y) versus one cell at $k \cdot u$ (x). Points above the diagonal mean pooling wins._

#### Evidence — LARRY clonal fate

Design: $X$ = mean embedding of $k$ early (day 2/4) sister cells; $Y$ = the clone's day-6 fate composition (fractions across 8 annotated types:
undifferentiated, monocyte, neutrophil, basophil, mast, megakaryocyte, erythroid, eosinophil). $Y$ is fixed and measured at full depth, so only $X$
is noisy. Sample size was capped at 2,000 for every $k$, so that MI-estimator bias does not depend on $k$. Models were trained on 20,000
non-test cells.

| model | $k$ cells pooled | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | MI at 10 / 30 / 100 / 300 UMI |
| ----- | ---------------- | ----------------- | ------------------- | ----------------------------- |
| PCA   | 1                | 1.26              | 24.6                | 0.67 / 0.90 / 1.07 / 1.22     |
| PCA   | 2                | 1.39              | 17.3                | 0.88 / 1.05 / 1.25 / 1.39     |
| PCA   | 4                | 1.62              | 16.9                | 1.04 / 1.32 / 1.49 / 1.60     |
| scVI  | 1                | 1.47              | 57.2                | 0.48 / 0.89 / 1.17 / 1.39     |
| scVI  | 2                | 1.63              | 37.1                | 0.66 / 1.27 / 1.36 / 1.57     |
| scVI  | 4                | 1.80              | 24.0                | 1.03 / 1.42 / 1.74 / 1.68     |

**Equal-budget comparison.** $k$ cells at depth $u$ vs one cell at $k \cdot u$ (single-cell curve interpolated in log depth):

| model | $k$ | $u$ | pooled $k$ cells | one cell at $k \cdot u$ | gain  |
| ----- | --- | --- | ---------------- | ----------------------- | ----- |
| PCA   | 2   | 10  | 0.88             | 0.82                    | +0.06 |
| PCA   | 2   | 30  | 1.05             | 1.00                    | +0.05 |
| PCA   | 2   | 100 | 1.25             | 1.16                    | +0.09 |
| PCA   | 4   | 10  | 1.04             | 0.94                    | +0.10 |
| PCA   | 4   | 30  | 1.32             | 1.09                    | +0.23 |
| PCA   | 4   | 100 | 1.49             | 1.25                    | +0.24 |
| scVI  | 2   | 10  | 0.66             | 0.74                    | −0.08 |
| scVI  | 2   | 30  | 1.27             | 1.05                    | +0.22 |
| scVI  | 2   | 100 | 1.36             | 1.31                    | +0.05 |
| scVI  | 4   | 10  | 1.03             | 0.96                    | +0.07 |
| scVI  | 4   | 30  | 1.42             | 1.21                    | +0.21 |
| scVI  | 4   | 100 | 1.74             | 1.40                    | +0.34 |

Pooling wins in 11 of 12 comparisons. The gain grows with $k$ and with depth: at high depth, a single cell's information is capped by its own
biological stochasticity, which pooling averages away. The one loss (scVI, $k = 2$, 10 UMI) is at the depth where scVI embeddings are least stable.

The paper's own clonal-MI protocol (one early sister vs one late sister) on the same data reproduces the paper's behaviour: $I_{\max}$ 1.70 (PCA),
1.99 (scVI); $\bar u$ 170 and 203 UMI.

#### Evidence — PBMC CITE-seq (pool $k$ cells of the same donor × fine cell type; MI with the pooled protein profile)

Design: from the ~140,000 non-training cells, cells were grouped by donor × celltype.l3 (57 types × 8 donors) and randomly partitioned into
groups of $k$. $X$ = mean embedding, $Y$ = mean log1p protein. 8,000 groups per condition (equal $n$ across $k$). Models trained on the usual 20,000 cells.

| model | $k$ | 10   | 30   | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ | $\bar u$ |
| ----- | --- | ---- | ---- | ---- | ---- | ----- | ----- | ---------- | -------- |
| PCA   | 1   | 1.52 | 2.10 | 2.50 | 2.95 | 3.61  | 3.75  | 3.76       | 336      |
| PCA   | 4   | 2.28 | 2.73 | 3.17 | 3.86 | 4.54  | 4.56  | 4.71       | 459      |
| PCA   | 16  | 2.83 | 3.36 | 3.98 | 4.67 | 5.15  | 5.20  | 5.37       | 444      |
| scVI  | 1   | 1.32 | 1.99 | 2.54 | 3.20 | 3.68  | 3.79  | 3.97       | 522      |
| scVI  | 4   | 2.19 | 2.81 | 3.70 | 4.40 | 4.78  | 4.74  | 5.07       | 576      |
| scVI  | 16  | 2.90 | 3.64 | 4.62 | 5.12 | 5.33  | 5.32  | 5.56       | 354      |

Equal-budget comparison — $k$ cells at $u$ vs one cell at $k \cdot u$:

| model | $k$ | $u$ | pooled | one cell at $k \cdot u$ | gain  |
| ----- | --- | --- | ------ | ----------------------- | ----- |
| PCA   | 4   | 10  | 2.28   | 2.20                    | +0.08 |
| PCA   | 4   | 30  | 2.73   | 2.58                    | +0.15 |
| PCA   | 4   | 100 | 3.17   | 3.11                    | +0.06 |
| PCA   | 4   | 300 | 3.86   | 3.68                    | +0.18 |
| PCA   | 16  | 10  | 2.83   | 2.70                    | +0.13 |
| PCA   | 16  | 30  | 3.36   | 3.21                    | +0.15 |
| scVI  | 4   | 10  | 2.19   | 2.12                    | +0.07 |
| scVI  | 4   | 30  | 2.81   | 2.65                    | +0.16 |
| scVI  | 4   | 100 | 3.70   | 3.31                    | +0.39 |
| scVI  | 4   | 300 | 4.40   | 3.73                    | +0.67 |
| scVI  | 16  | 10  | 2.90   | 2.82                    | +0.08 |
| scVI  | 16  | 30  | 3.64   | 3.39                    | +0.25 |

Pooling wins all 12 PBMC comparisons. Across both datasets it wins 23 of 24. The largest effect is on capacity: pooling 16 cells raises
$I_{\max}$ by 1.6 bits for both models, information about a population's average protein state that single cells cannot reach at any depth. On
PBMC, $\bar u$ does not fall with pooling (it does on LARRY). The gain here is mainly a higher ceiling rather than earlier saturation.

#### Implication

Assays aimed at population-level readouts (perturbation responses, clone fates, pseudobulk states) should be designed around cell number,
not per-cell depth. The noise-law parameters for such tasks should be fit on pooled representations; the single-cell curve
overstates how much depth they need.

---

### Fit diagnostics

| curve              | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| ------------------ | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| LARRY scVI $k = 1$ | 1.47              | 57                  | 0.996 | 0.022       | 0.96                        |
| LARRY scVI $k = 2$ | 1.63              | 37                  | 0.945 | 0.079       | 0.97                        |
| LARRY scVI $k = 4$ | 1.80              | 24                  | 0.971 | 0.047       | 0.98                        |
| LARRY PCA $k = 1$  | 1.26              | 25                  | 0.958 | 0.046       | 0.98                        |
| LARRY PCA $k = 2$  | 1.39              | 17                  | 0.940 | 0.049       | 0.99                        |
| LARRY PCA $k = 4$  | 1.62              | 17                  | 0.992 | 0.019       | 0.99                        |
| PBMC scVI $k = 1$  | 3.97              | 522                 | 0.994 | 0.071       | 0.94                        |
| PBMC PCA $k = 1$   | 3.76              | 336                 | 0.950 | 0.177       | 0.96                        |
| PBMC scVI $k = 4$  | 5.07              | 576                 | 0.995 | 0.071       | 0.95                        |
| PBMC PCA $k = 4$   | 4.71              | 459                 | 0.950 | 0.194       | 0.96                        |
| PBMC scVI $k = 16$ | 5.56              | 354                 | 0.989 | 0.098       | 0.97                        |
| PBMC PCA $k = 16$  | 5.37              | 444                 | 0.985 | 0.109       | 0.96                        |

---

## Q2. Do real batch effects follow the same law?

**Question.** _Authors' open question: "Our observations have thus far focused on measurement noise that is independent across cells and genes … We found that
simulated batch effects follow the same logarithmic scaling law … but the study of real-world batch effects is left for future work."_

### Main answer

**Real batch effects follow the same curve shape, but they act as a capacity ceiling, not as extra noise.** This is the opposite of the paper's
simulation, where a batch effect lowered the effective SNR (raising $\bar u$). With real donor batch effects, MI at low depth is unchanged and only
high-depth MI is lost: $I_{\max}$ drops by about 0.5 bits and $\bar u$ moves down, not up. Batch correction by covariate recovers only a quarter of the loss.

### What we did

![Figure Q2](/figures/ns_FigQ2.webp)
_Figure Q2. Real donor batch effects. **a, b**, Protein MI for PCA and scVI trained on a random cell split or on six donors and tested on two unseen donors; scVI is also shown with sequencing lane as a covariate. **c**, Fitted capacity $I_{\max}$ per condition.\_

#### Evidence — PBMC CITE-seq, train on 6 donors, test on 2 unseen donors (P7, P8)

Protein MI (bits) by depth (UMI/cell):

| condition                              | 10   | 30   | 100  | 300  | 1,000 | full (1,433) | $I_{\max}$ | $\bar u$ |
| -------------------------------------- | ---- | ---- | ---- | ---- | ----- | ------------ | ---------- | -------- |
| PCA, random split                      | 1.38 | 1.95 | 2.34 | 2.81 | 3.38  | 3.47         | 3.48       | 277      |
| PCA, held-out donors                   | 1.41 | 2.00 | 2.38 | 2.47 | 2.95  | 3.20         | **3.00**   | **110**  |
| scVI, random split                     | 1.25 | 1.97 | 2.52 | 3.01 | 3.48  | 3.57         | 3.67       | 353      |
| scVI, held-out donors                  | 1.26 | 1.96 | 2.35 | 2.79 | 3.12  | 3.14         | **3.18**   | **169**  |
| scVI + lane covariate, held-out donors | 1.24 | 1.91 | 2.47 | 2.78 | 3.28  | 3.21         | 3.31       | 212      |
| scVI + lane covariate, random split    | 1.25 | 1.92 | 2.39 | 2.82 | 3.15  | 3.28         | 3.28       | 207      |

- Up to 100 UMI/cell the held-out-donor curves sit within 0.05–0.17 bits of the random split. From 300 UMI upward they fall 0.3–0.4 bits behind.
- Fitted to the law: capacity loss −0.48 bits (PCA), −0.49 (scVI); $\bar u$ falls 2.5× (PCA) and 2.1× (scVI).
- Lane as a scVI covariate recovers +0.13 bits of capacity (3.18 → 3.31). On the random split the covariate _costs_ 0.39 bits (3.67 → 3.28),
  because lanes are partly confounded with donors, so conditioning on lane also removes real biological signal.

#### Why the paper's simulation gave the opposite answer

The paper's simulation added structured noise that scales with measurement noise, so it shifted the curve sideways. A real donor effect is a
fixed, depth-independent mismatch between the training and test distributions. It does not matter when Poisson noise dominates (low depth) and
caps what can be read out when it does not (high depth). In the law this appears as lower $I_{\max}$, not higher $\bar u$.

#### Implication

Benchmarks that fit noise-scaling parameters on random cell splits overestimate the capacity that transfers to new donors by about 0.5 bits on
this task. Deeper sequencing does not close a donor gap; at full depth held-out donors are already on the plateau. Capacity reported in noise
benchmarks should be measured on held-out donors or batches.

---

### Fit diagnostics

| curve                           | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| ------------------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| PCA random split                | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |
| PCA held-out donors             | 3.00              | 110                 | 0.914 | 0.173       | 0.98                        |
| scVI random split               | 3.67              | 353                 | 0.993 | 0.070       | 0.96                        |
| scVI held-out donors            | 3.18              | 169                 | 0.986 | 0.080       | 0.98                        |
| scVI + lane covariate, held-out | 3.31              | 212                 | 0.987 | 0.083       | 0.97                        |
| scVI + lane covariate, random   | 3.28              | 207                 | 0.989 | 0.075       | 0.97                        |

---

## Q3. Are models with priors or auxiliary information more noise-robust?

**Question.** _Authors' open question: "we have not considered models that incorporate external priors, or that use auxiliary information during model
training. Such models may show greater resilience to noise."_

### Main answer

**Yes, a model given auxiliary labels is more noise-robust, but it pays in capacity, and the same trade-off appears for every prior we
tested.** scANVI (scVI plus cell-type labels) has 2.1× lower noise sensitivity than scVI ($\bar u$ 166 vs 353 UMI) and carries more information at
the shallowest depth (+0.19 bits at 10 UMI/cell). Its capacity is 0.38 bits lower (3.29 vs 3.67), and from 100 UMI upward it carries less
information than plain scVI. A prior pulls the representation toward what the prior already knows, which helps when data are too sparse to
learn structure and hurts when they are rich enough to reveal structure beyond it.

### What we did

![Figure Q3](/figures/ns_FigQ3.webp)
_Figure Q3. Models given auxiliary information. **a**, Protein MI for scVI, scANVI (trained with cell-type labels), scVI with a lane covariate, and PCA. **b**, scANVI minus scVI at each depth._

#### Evidence — PBMC CITE-seq, protein MI (bits), same split and pipeline

| model                        | prior / auxiliary information                            | 10       | 30       | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ | $\bar u$ |
| ---------------------------- | -------------------------------------------------------- | -------- | -------- | ---- | ---- | ----- | ----- | ---------- | -------- |
| scVI                         | none                                                     | 1.25     | 1.97     | 2.52 | 3.01 | 3.48  | 3.57  | 3.67       | 353      |
| scANVI                       | cell-type labels (celltype.l2, 31 types) during training | **1.44** | **2.00** | 2.49 | 2.86 | 3.19  | 3.33  | 3.29       | **166**  |
| scVI + lane covariate        | technical covariate                                      | 1.25     | 1.92     | 2.39 | 2.82 | 3.15  | 3.28  | 3.28       | 207      |
| Geneformer V1-10M, zero-shot | pretrained on ~30M cells                                 | —        | —        | —    | —    | —     | 2.63  | 2.61       | 56       |
| PCA                          | none                                                     | 1.38     | 1.95     | 2.34 | 2.81 | 3.38  | 3.47  | 3.48       | 277      |

(The labels are cell types, not proteins, so the auxiliary signal stays independent of what the model was given.)

- scANVI wins below ~50 UMI/cell and loses above it; the curves cross between 30 and 100 UMI.
- Every prior lowers $\bar u$ _and_ $I_{\max}$ together: labels (scANVI), a technical covariate (lane), and large-scale pretraining (Geneformer, Q9b).

#### Implication

Priors are worth using when the data are below the crossover depth (here ~50 UMI/cell, typical of very shallow or spatial assays) and cost
information above it. Because a prior lowers $\bar u$ partly by lowering $I_{\max}$, $\bar u$ on its own overstates the benefit (see Q9c).

---

### Fit diagnostics

| curve       | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| ----------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| scVI        | 3.67              | 353                 | 0.993 | 0.070       | 0.96                        |
| scANVI      | 3.29              | 166                 | 0.980 | 0.093       | 0.98                        |
| scVI + lane | 3.28              | 207                 | 0.989 | 0.075       | 0.97                        |
| PCA         | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |

---

## Q4. Why does a one-dimensional Gaussian channel describe high-dimensional, non-Gaussian count data?

**Question.** _Authors' open question: "The model we introduce to derive the law is exact for scalar Gaussian channels, yet it fits high-dimensional
biological data surprisingly well — why remains unclear."_

### Main answer

**Because biological signal is spread across many latent modes whose noise sensitivities span roughly 1–2 orders of magnitude, and that
superposition is mathematically indistinguishable from a single channel.** The scalar law makes one structural prediction: the width of the
S-curve in log-depth is fixed by $I_{\max}$. A multi-mode channel with the same total capacity departs from this in a predictable direction:

- many modes of _equal_ sensitivity give a steeper curve;
- modes whose sensitivities are _widely spread_ give a shallower one;
- a spread of 1–2 decades makes the two effects cancel.

Biological data sit near that balance, which is why the law fits. Departures are measured by a slope exponent $a$ ($\eta\propto u^a$; $a=1$ for the
scalar law), and $a$ reads out the spectrum: $a>1$ means concentrated signal or few discrete classes; $a<1$ means widely spread sensitivities.

### What we did

![Figure Q4](/figures/ns_FigQ4.webp)
_Figure Q4. Why a scalar channel fits. **a**, Exponent $a$ fitted to exact multi-mode Gaussian channels (total capacity 3 bits) versus the spread of the modes' noise sensitivities. **b**, Exponent $a$ for discrete auxiliary labels with $K$ classes. **c**, Simulated Poisson-sampled cells (2,000 genes, Anscombe transform, PCA) for four latent structures; lines are fits of the scalar law._

#### Evidence 1 — exact multi-mode Gaussian channels

Sum of $k$ independent scalar channels, $I=\sum_i \tfrac12\log_2\frac{s_i+v_i+1/\eta}{v_i+1/\eta}$, with total capacity fixed at 3 bits and mode noise
levels $v_i$ log-spaced over $D$ decades. The scalar law with free exponent $a$ was fit to each exact curve:

| modes $k$ | $D = 0$ (equal) | $D = 2$ | $D = 4$ | $D = 6$ |
| --------- | --------------- | ------- | ------- | ------- |
| 1         | 1.00            | 1.00    | 1.00    | 1.00    |
| 2         | 1.18            | 0.66    | 0.35    | 0.21    |
| 5         | 1.24            | 0.86    | 0.53    | 0.35    |
| 10        | 1.25            | 0.92    | 0.58    | 0.40    |
| 50        | 1.26            | 0.95    | 0.62    | 0.43    |

Equal-sensitivity modes saturate at $a = 1.26$. A spread of about 2 decades gives $a \approx 0.92\text{--}0.95$, i.e. the scalar law. A power-law signal
spectrum ($s_i\propto i^{-\alpha}$, 50 modes) gives $a=1.25\to1.03$ as $\alpha$ goes $0.5\to3$, with $R^2>0.9999$ throughout.

#### Evidence 2 — discrete auxiliary signals

For a $K$-level discrete input through a Gaussian channel, MI was computed by numerical integration: $K = 2 \to a = 1.38$;
$K = 4 \to 1.16$; $K = 8 \to 1.00$; $K = 32 \to 0.96$. Few discrete classes give a steeper curve because MI saturates exponentially once the classes separate.

#### Evidence 3 — simulated Poisson-sampled cells

2,000 genes, log-linear dependence on a k-dimensional latent, Poisson sampling at 12 depths (3–30,000 UMI), PCA representation, Gaussian MI
via canonical correlations, auxiliary signal = noisy copy of the latent (total MI 2–4 bits):

| latent structure          | preprocessing             | $R^2$ of scalar law       | fitted $a$             |
| ------------------------- | ------------------------- | ------------------------- | ---------------------- |
| 5 equal modes             | log1p / Anscombe / linear | 0.961 / 0.970 / 0.962     | 1.94 / 1.81 / 1.77     |
| 5 modes, 1-decade spread  | log1p / Anscombe / linear | 0.995 / **0.999** / 0.995 | 0.87 / **0.97** / 0.87 |
| 10 modes, 2-decade spread | log1p / Anscombe / linear | 0.986 / 0.995 / 0.993     | 0.81 / 0.88 / 0.84     |

The scalar law fits Poisson data almost exactly ($R^2$ 0.995–0.999) when sensitivities are spread over 1–2 decades, and fails visibly
($R^2 \approx 0.96$, $a \approx 1.8\text{--}1.9$) when signal is concentrated in equal modes. The variance-stabilizing (Anscombe) transform gives the cleanest
correspondence; Poisson counting noise itself is consistent with $\eta\propto\text{UMI}$.

#### Evidence 4 — the real data sit where the theory says

Released curves (Q8): median $a = 1.02$; 10th–90th percentile 0.82–1.40. By dataset: LARRY 1.22 (clonal fate is a few sharp modes → $a > 1$),
Shendure 0.85 (developmental time spread over many programs → $a < 1$). Non-transcriptomic curves: Caltech101 all-class 0.96;
ESM2 0.85–0.92; TissueMNIST 0.53–0.59 (image features of very different sensitivities).

#### Implication

The two-parameter law is the special case $a = 1$. The general law has three parameters, and the third, $a$, is diagnostic. It tells you whether
a task's information is concentrated ($a > 1$, steep, all-or-nothing in depth) or distributed across signals of very different strength
($a < 1$, shallow, gaining slowly over many decades of depth). See `FigS1.webp`, panel c.

---

### Fit diagnostics

| curve                                  | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| -------------------------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| Poisson sim: 1 latent mode             | 0.38              | 17                  | 0.985 | 0.013       | 1.00                        |
| Poisson sim: 5 equal modes             | 1.98              | 307                 | 0.969 | 0.134       | 1.00                        |
| Poisson sim: 5 modes, 1-decade spread  | 1.91              | 1635                | 0.999 | 0.025       | 0.98                        |
| Poisson sim: 10 modes, 2-decade spread | 2.41              | 6638                | 0.995 | 0.059       | 0.95                        |

---

## Q5. What is the joint cells × depth law, and how should a fixed sequencing budget be split?

**Question.** _Follow-up: the paper fits cell-number scaling and noise scaling separately on a 10 × 10 grid, but never joins them, so it cannot answer the
practical question: for a fixed budget, more cells or deeper sequencing?_

### Main answer

$$
\begin{aligned}
I(N,u)&=\mathrm{law}\big(u;\,I_{\max}(N),\,\bar u(N)\big),\\
I_{\max}(N)&=I_\infty-\Delta I\,(N/100)^{-s},\qquad \bar u(N)=u_0\,(N/100)^{b}
\end{aligned}
$$

- **Allocation rule:** sequence every cell to the deepest available depth until you have about $10^{3}\text{--}10^{4}$ cells, then add cells.
- **Linear models (PCA, random projection):** depth is all that matters.
- **Learned models (scVI, Geneformer):** there is a genuine trade-off, but its optimum also moves to maximum depth by $10^{3}\text{--}10^{4}$ cells.
- **The finding that changes the paper's model comparison:** noise sensitivity $\bar u$ is not a property of the model alone; it grows with cell
  number as a power law.

### What we did

![Figure Q5](/figures/ns_FigQ5.webp)
_Figure Q5. Joint cells × depth law. **a**, Noise sensitivity $\bar u$ versus training-set size $N$ on PBMC (authors' released results). **b**, Iso-MI contours of the five-parameter joint law for PBMC scVI; dotted lines are fixed total-UMI budgets; orange is the budget-optimal split. **c**, MI achieved at each budget with the optimal split, all budget in depth, or all budget in cells._

#### Evidence 1 — $\bar u$ depends on $N$

Paper-law fits per training-set size, PBMC protein MI:

| model             | $\bar u$ at $N = 10^{2}$ | $\bar u$ at $N = 10^{5}$ | power law $\bar u \propto N^{b}$ | $I_{\max}$ at $10^{2} \to 10^{5}$ |
| ----------------- | ------------------------ | ------------------------ | -------------------------------- | --------------------------------- |
| Geneformer        | 63                       | 879                      | $b = 0.37$                       | 1.9 → 3.8                         |
| scVI              | 1,029                    | 4,861                    | $b = 0.35$                       | 3.1 → 5.2                         |
| PCA               | 3,435                    | 5,017                    | $b = 0.02$                       | 3.7 → 4.1                         |
| Random projection | 4,874                    | 5,145                    | $b = 0.00$                       | 3.1 → 3.2                         |

Learned models trade robustness for capacity as $N$ grows. With few cells they learn only the strongest, most noise-robust modes. With more
cells they also learn weaker modes that need deeper data to read out, so capacity rises and so does $\bar u$. The paper's statement that Geneformer
is the most noise-robust model is therefore a statement about a particular $N$. At $N = 10^{2}$ Geneformer's $\bar u$ is 16× lower than scVI's; at $10^{5}$ it is 5.5× lower.

#### Evidence 2 — the joint law

Five parameters per dataset × model $(I_\infty,\Delta I,s,u_0,b)$ fit to the whole grid:

| dataset  | model      | $R^2$, joint (5 params) | $R^2$, 10 independent fits (20 params) |
| -------- | ---------- | ----------------------- | -------------------------------------- |
| PBMC     | PCA        | 0.991                   | 0.991                                  |
| PBMC     | scVI       | 0.974                   | 0.983                                  |
| PBMC     | Geneformer | 0.847                   | 0.853                                  |
| LARRY    | PCA        | 0.983                   | 0.984                                  |
| LARRY    | scVI       | 0.974                   | 0.982                                  |
| MERFISH  | PCA        | 0.984                   | 0.985                                  |
| MERFISH  | scVI       | 0.965                   | 0.983                                  |
| Shendure | PCA        | 0.975                   | 0.975                                  |
| Shendure | scVI       | 0.987                   | 0.993                                  |
| Shendure | Geneformer | 0.988                   | 0.993                                  |

AICc prefers the joint law for PCA in all datasets; for scVI and Geneformer the independent fits win by a small margin, because their
N-dependence is not a pure power law (e.g. scVI's $\bar u$ on PBMC is flat up to 5×$10^{3}$ cells, then jumps).

#### Evidence 3 — budget-optimal allocation

For budget $B = N \times u$ (total UMIs) inside the observed range, the $N$ that maximizes $I(N,B/N)$:

| dataset / model   | $B = 10^{6}$                      | $B = 10^{7}$        | $B = 10^{8}$   |
| ----------------- | --------------------------------- | ------------------- | -------------- |
| PBMC / PCA        | 130 cells × 7,985 UMI (max depth) | 1,300 × 7,985       | 13,000 × 7,985 |
| PBMC / scVI       | 620 × 1,624                       | 3,600 × 2,777       | 21,000 × 4,750 |
| PBMC / Geneformer | 1,700 × 595                       | 8,700 × 1,149       | 47,000 × 2,142 |
| LARRY / scVI      | 660 × 1,515                       | 3,900 × 2,547 (max) | 39,000 × 2,547 |
| Shendure / scVI   | 410 × 2,432 (max)                 | 4,000 × 2,489       | 40,000 × 2,474 |

What maximum depth costs versus maximum cells at $B = 10^{7}$ (PBMC, scVI): 3.62 bits at the optimum, 3.49 at maximum depth, 2.39 at maximum cells.
Putting the budget into cells is the expensive mistake. Iso-MI contours and optimal paths for every dataset × model are in
`FigS3.webp`.

#### Implication

Benchmarks that compare models' noise robustness must fix $N$, or report $\bar u(N)$. For experimental design, depth is the scarce resource up to about
$10^{4}$ cells for single-cell-level tasks. For population-level tasks the answer flips (Q1).

---

### Fit diagnostics

This question reanalyses the authors' released results, so the diagnostics are the joint-law fit quality in the table above ($R^2$ of the 5-parameter joint law vs 20 independent fits).

---

## Q6. Is the damage done by training on noisy data, or by embedding noisy inputs?

**Question.** _Follow-up: in the paper every model is trained and evaluated at the same depth, so the two are confounded. The answer decides whether
pretraining on deep data rescues shallow assays._

### Main answer

**Most of the loss comes from noisy inputs at inference, not noisy training.**

- At 100 UMI/cell, noisy inputs cost 0.9–1.0 bits; noisy training costs 0.25 bits for PCA and 0.07 for scVI.
- At 300 UMI and above, training noise costs scVI nothing measurable.
- **Training depth sets the ceiling:** train at 30 UMI and capacity is capped at ~2.5 bits however deep the test data are; train at full depth and it is 3.6.
- **Practical rule:** a model trained on deep data and applied to shallow data does as well as, or better than, a model trained at the matched depth, at every depth tested.

### What we did

![Figure Q6](/figures/ns_FigQ6.webp)
_Figure Q6. Training noise versus inference noise (PBMC). **a, b**, Protein MI for models trained at 30, 300 or full depth and evaluated at every test depth, with the matched (train = test depth) curve dashed. **c**, Information lost relative to full depth, split into the part due to noisy inputs and the part due to noisy training._

#### Evidence — PBMC CITE-seq: train at one depth, embed the test set at every depth

Protein MI (bits):

| model | trained at | test 10 | 30   | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ (along test depth) | $\bar u$ |
| ----- | ---------- | ------- | ---- | ---- | ---- | ----- | ----- | ----------------------------- | -------- |
| PCA   | 30         | 1.51    | 1.95 | 2.15 | 2.28 | 2.47  | 2.54  | 2.45                          | 33       |
| PCA   | 300        | 1.59    | 2.06 | 2.54 | 2.81 | 2.98  | 2.99  | 3.00                          | 78       |
| PCA   | 1,433      | 1.45    | 2.05 | 2.59 | 3.12 | 3.44  | 3.47  | 3.56                          | 233      |
| PCA   | matched    | 1.38    | 1.95 | 2.34 | 2.81 | 3.38  | 3.47  | 3.48                          | 277      |
| scVI  | 30         | 1.47    | 1.97 | 2.27 | 2.38 | 2.63  | 2.66  | 2.60                          | 47       |
| scVI  | 300        | 1.44    | 2.07 | 2.65 | 3.01 | 3.39  | 3.49  | 3.51                          | 215      |
| scVI  | 1,433      | 1.39    | 2.06 | 2.59 | 3.00 | 3.46  | 3.57  | 3.61                          | 269      |
| scVI  | matched    | 1.25    | 1.97 | 2.52 | 3.01 | 3.48  | 3.57  | 3.67                          | 353      |

#### Decomposition

Total loss at test depth $u$ is $I(\text{full},\text{full})-I(\text{matched},u)$. It splits into:

- inference noise: $I(\text{full},\text{full})-I(\text{full},u)$;
- training noise: $I(\text{full},u)-I(\text{matched},u)$.

| model | test depth | total loss | from inference noise | from training noise |
| ----- | ---------- | ---------- | -------------------- | ------------------- |
| PCA   | 30         | 1.52       | 1.42 (93%)           | 0.10                |
| PCA   | 100        | 1.13       | 0.88 (78%)           | 0.25                |
| PCA   | 300        | 0.66       | 0.35 (53%)           | 0.31                |
| scVI  | 30         | 1.60       | 1.51 (94%)           | 0.09                |
| scVI  | 100        | 1.05       | 0.98 (93%)           | 0.07                |
| scVI  | 300        | 0.56       | 0.57 (100%)          | −0.01               |

- scVI extracts nearly its full capacity from 300-UMI training data (3.49 vs 3.57 bits on deep inputs); PCA does not (2.99 vs 3.47).
  Learned models are better at learning structure from shallow data.
- Models trained at very low depth reach higher MI at very low test depth (PCA trained at 30: 1.51 bits at 10 UMI, vs 1.38 matched). A model fit
  to shallow data emphasizes the few modes visible at shallow depth.

#### Implication

This is the quantitative case for foundation models in noisy biology: pretrain on the deepest data available and apply to shallow assays. The
noise law's capacity term is set mainly by the training depth; its sensitivity term mainly by the inference depth. Q9b tests whether large
pretrained models realize this.

---

### Fit diagnostics

| curve                | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| -------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| PCA trained at 30    | 2.45              | 33                  | 0.952 | 0.076       | 0.99                        |
| PCA trained at 300   | 3.00              | 78                  | 0.991 | 0.049       | 0.99                        |
| PCA trained at 1433  | 3.56              | 233                 | 0.994 | 0.059       | 0.97                        |
| PCA matched          | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |
| scVI trained at 30   | 2.60              | 47                  | 0.971 | 0.071       | 0.99                        |
| scVI trained at 300  | 3.51              | 215                 | 0.991 | 0.068       | 0.97                        |
| scVI trained at 1433 | 3.61              | 269                 | 0.987 | 0.089       | 0.97                        |
| scVI matched         | 3.67              | 353                 | 0.993 | 0.070       | 0.96                        |

---

## Q7. Can the fitted law be used to extrapolate to deeper sequencing, and are the paper's depth requirements trustworthy?

**Question.** _Follow-up: depth downsampling can only go down, so $I_{\max}$ and UMI90 (the depth needed for 90% of $I_{\max}$) are extrapolations whenever the
observed curve has not saturated. The paper reports both for every model and task.\_

### Main answer

**Yes, once the observed curve has reached 80% of its plateau; below 50% the extrapolation is meaningless.** Among candidate
functional forms the paper's law extrapolates best. Applied to the paper's 20 headline fits:

- 11 are solid.
- 9, including all 5 spatial (MERFISH) values, are extrapolations accurate to about ±15–20%. The spatial UMI90s (980–5,947 UMI) lie 3–16×
  beyond the deepest measured level (367 UMI). The qualitative conclusion "spatial is noise-limited" stands; the specific numbers are loose.

### What we did

![Figure Q7](/figures/ns_FigQ7.webp)
_Figure Q7. When extrapolated capacity can be trusted (authors' released results). **a**, Error in $I_{\max}$ when the deepest levels are hidden, versus the fraction of $I_{\max}$ reached at the deepest level still used (median and IQR; 940 holdouts). **b**, Example: MERFISH scVI fitted with all levels or with the top 2 or 4 hidden. **c**, The paper's 20 headline fits: fraction reached versus how far UMI90 lies beyond the deepest measured depth; colour is the verdict, shape the model.\_

#### Evidence 1 — the rule

For each released curve, the top $k = 1\text{--}5$ depth levels were hidden, the law refit, and the $I_{\max}$ error measured against the full-curve fit
(940 holdouts):

| fraction of $I_{\max}$ reached at deepest observed depth | n   | median $I_{\max}$ error | 90th-percentile error |
| -------------------------------------------------------- | --- | ----------------------- | --------------------- |
| < 50%                                                    | 407 | 91%                     | 470%                  |
| 50–60%                                                   | 127 | 21%                     | 181%                  |
| 60–70%                                                   | 127 | 14%                     | 106%                  |
| 70–80%                                                   | 104 | 10%                     | 146%                  |
| **80–90%**                                               | 106 | **4%**                  | **21%**               |
| **> 90%**                                                | 69  | **3%**                  | **10%**               |

#### Evidence 2 — the paper's form extrapolates best

Median $I_{\max}$ error with the top 2 levels hidden: paper law 11%; paper law with free exponent 22%; Hill/logistic-in-log-depth 17%;
Gompertz-in-log-depth 33%. Held-out MI RMSE at $k = 2$: 0.130 bits (paper) vs 0.136–0.178.

#### Evidence 3 — the paper's headline fits

Each curve at the largest $N$:

| dataset  | model        | $I_{\max}$ | UMI90  | deepest observed UMI | reached | verdict  |
| -------- | ------------ | ---------- | ------ | -------------------- | ------- | -------- |
| PBMC     | Geneformer   | 3.78       | 1,264  | 8,100                | 0.98    | reliable |
| PBMC     | PCA          | 4.10       | 6,525  | 8,100                | 0.92    | reliable |
| PBMC     | Random proj. | 3.19       | 9,084  | 8,100                | 0.89    | reliable |
| PBMC     | scVI         | 5.18       | 4,624  | 8,100                | 0.93    | reliable |
| PBMC     | STATE        | 4.00       | 3,199  | 8,100                | 0.95    | reliable |
| LARRY    | Geneformer   | 1.31       | 2,245  | 2,580                | 0.91    | reliable |
| LARRY    | PCA          | 1.90       | 7,130  | 2,580                | 0.78    | ±15–20%  |
| LARRY    | Random proj. | 0.53       | 10,695 | 2,580                | 0.69    | ±15–20%  |
| LARRY    | scVI         | 1.86       | 1,835  | 2,580                | 0.93    | reliable |
| LARRY    | STATE        | 2.02       | 12,941 | 2,580                | 0.67    | ±15–20%  |
| MERFISH  | Geneformer   | 1.55       | 980    | 367                  | 0.78    | ±15–20%  |
| MERFISH  | PCA          | 3.30       | 5,947  | 367                  | 0.51    | ±15–20%  |
| MERFISH  | Random proj. | 0.70       | 1,436  | 367                  | 0.70    | ±15–20%  |
| MERFISH  | scVI         | 2.56       | 1,256  | 367                  | 0.75    | ±15–20%  |
| MERFISH  | STATE        | 2.22       | 2,893  | 367                  | 0.59    | ±15–20%  |
| Shendure | Geneformer   | 2.04       | 840    | 2,500                | 0.96    | reliable |
| Shendure | PCA          | 1.20       | 3,283  | 2,500                | 0.87    | reliable |
| Shendure | Random proj. | 0.80       | 7,296  | 2,500                | 0.76    | ±15–20%  |
| Shendure | scVI         | 2.47       | 737    | 2,500                | 0.97    | reliable |
| Shendure | STATE        | 2.24       | 2,000  | 2,500                | 0.92    | reliable |

#### Evidence 4 — UMI90 is form-dependent outside the reliable zone

Across five plausible sigmoid forms fit to the same full curves, UMI90 differs by a median 1.3 decades (90th percentile 4.5 decades) and $I_{\max}$ by a
median 34%. Model rankings by $I_{\max}$ are stable across forms on PBMC and LARRY (Kendall $\tau$ 0.6–1.0) but not on MERFISH and Shendure under the Gompertz form
($\tau$ 0 and −0.2), driven by the unsaturated PCA curves.

#### Implication

Report the fraction-of-plateau-reached alongside every $I_{\max}$ and UMI90. Treat values below 0.8 as bounds, not estimates. See `FigS2.webp`, panel b.

---

### Fit diagnostics

This question is itself a diagnostic of the law: the holdout table above gives the extrapolation error for 940 hidden-level refits.

---

## Q8. Does the data actually support the paper's specific curve shape?

**Question.** _Follow-up: the paper supports its functional form with goodness of fit ($R^2 = 0.967$ across 233 curves), but other sigmoids could fit 10-point
curves equally well._

### Main answer

**No, not as a universal two-parameter law. The data support the law on average, but each dataset and model has its own reproducible slope.**

- Goodness of fit cannot distinguish the paper's shape from other sigmoids.
- The theory's one testable structural prediction, slope exponent $a = 1$, holds for the median curve ($a = 1.02$). It is violated in a
  systematic way: deviations reproduce across independent training seeds, and dataset × model explains 59% of them.
- The correct form adds a third parameter, $a$, whose meaning Q4 supplies.

### What we did

![Figure Q8](/figures/ns_FigQ8.webp)
_Figure Q8. Is the curve shape identified? **a**, Number of the 200 released curves for which each functional form is best by AICc (median leave-one-depth-out RMSE in brackets). **b**, Free slope exponent $a$ by dataset and model (median and IQR across training-set sizes). **c**, a estimated on independent training seeds._

#### Evidence 1 — shape is not identified by goodness of fit

Six forms fit to all 200 curves:

| form                          | params | median $R^2$ | best by AICc (curves) | best by leave-one-level-out CV | median CV RMSE (bits) |
| ----------------------------- | ------ | ------------ | --------------------- | ------------------------------ | --------------------- |
| paper law                     | 2      | 0.979        | 47                    | 35                             | 0.074                 |
| paper law + free exponent $a$ | 3      | 0.985        | 17                    | 11                             | 0.072                 |
| Michaelis–Menten              | 2      | 0.976        | 33                    | 21                             | 0.084                 |
| Hill (≡ logistic in log $u$)  | 3      | 0.984        | 36                    | 42                             | 0.074                 |
| Gompertz in log $u$           | 3      | 0.986        | 67                    | 91                             | 0.069                 |

#### Evidence 2 — the slope deviations are real

Exponent $a$ fit separately for each training seed, for every curve with a well-determined $a$:

- Seed-to-seed agreement of log $a$: Spearman $\rho = 0.48\text{--}0.83$ across the five seed pairs; pooled $\rho = 0.71$ over 273 curve pairs.
- 70% of the variance in log $a$ is between curves (reproducible), 30% is seed noise.
- Two-way ANOVA of log $a$ on dataset × model:

| term            | F    | p           |
| --------------- | ---- | ----------- |
| dataset         | 52.9 | $<10^{-10}$ |
| model           | 19.4 | $<10^{-10}$ |
| dataset × model | 23.4 | $<10^{-10}$ |
| model $R^2$     | 0.59 |             |

Median $a$ by model: scVI 1.17, STATE 1.08, PCA 1.03, Geneformer 0.96, random projection 0.95.
By dataset: LARRY 1.22, MERFISH 1.06, PBMC 0.95, Shendure 0.85.

#### Implication

Use the three-parameter law

$$
I(u)=I_{\max}-\tfrac12\log_2\!\left[\frac{(u/\bar u)^a+1}{(u/\bar u)^a+2^{-2I_{\max}}}\right]
$$

Report $a$, because it carries information about
the task (Q4). The universal collapse in the paper's Fig. 2e holds for $a=1$; with $a$ free, the collapse becomes a family indexed by $a$.
See `FigS1.webp`, panels a–b.

---

### Fit diagnostics

This question is itself a diagnostic of the law: the AICc / cross-validation table and the seed-reproducibility analysis above.

---

## Q9. Is transformer noise-robustness from tokenization or architecture? Do large pretrained models escape the noise limit?

**Question.** _Follow-up: the paper finds Geneformer (a transformer on rank tokens) more noise-robust but lower in capacity than scVI (a VAE on counts),
but architecture and input encoding are confounded, and only small models trained from scratch were tested._

### Main answer

**Q9a — tokenization vs architecture.** Architecture and training objective, not tokenization. Holding the input encoding fixed and swapping an MLP autoencoder for a
transformer reproduces Geneformer's profile: 2.7× lower $\bar u$ and 0.38 bits less capacity. Holding the architecture fixed and swapping
expression values for Geneformer's rank tokens changes little: in the MLP, rank tokens make the model slightly _more_ noise-sensitive
($\bar u$ 154 vs 115). Rank-encoded PCA on CPU agrees ($\bar u$ 1,233 vs 277). The transformer's low $\bar u$ also comes with a real absolute advantage at the
very shallowest depths: it carries more information than the MLP at 10 and 30 UMI/cell. It falls behind from ~50 UMI upward, and it is below
scVI at every depth.

The fourth cell of the factorial, a transformer on expression values (scGPT-style masked value prediction), failed to train: its MI is
nearly flat at 0.7–1.1 bits across a 100-fold range of depth. So the summary line the notebook prints ("main effects … ARCHITECTURE") is
computed with a broken cell and should not be quoted. The answer above rests on the three working cells plus the CPU rank-PCA control.

**Q9b — large pretrained models.** Yes. At sufficient scale, a pretrained transformer escapes the trade-off and beats scVI at every depth. Geneformer V2-316M, fine-tuned for
one epoch on the noisy cells, carries **+0.25 to +0.60 bits more information than scVI trained on the task, at every depth from 10 UMI/cell to
full depth** (measured). Its capacity is higher ($I_{\max}$ 3.98 vs 3.81) and its noise sensitivity lower ($\bar u$ 264 vs 431). Zero-shot, with no
training on this dataset, the 316M model beats scVI by +0.04 to +0.42 bits up to 1,000 UMI and matches it at full depth (−0.02).

Scale is what matters:

- **10M:** loses to scVI from 30 UMI upward (capacity 2.65–2.73 bits);
- **104M:** beats scVI up to 300 UMI and ties it above;
- **316M:** beats it everywhere.

Fine-tuning adds +0.07 to +0.15 bits of capacity at every size.

This revises the earlier CPU-only answer, which tested only the 10M model and concluded that pretraining "relocates the curve but does not
escape it". That is true for the small model and false for the large one. It also fits Q6: pretraining on deep data sets the capacity, so a
model pretrained on ~100M cells reaches a ceiling no task-specific model trained on 20,000 cells can.

**Q9c — Is Geneformer actually more noise-robust than scVI?** **Not as the paper trained it. In the paper's own released results, scVI carries at least as much information as Geneformer at 39 of 40
dataset × depth points (the exception is a tie), including the shallowest depths.** (A large _pretrained_ Geneformer is a different
story and does beat scVI at every depth; see Q9b.) The paper's conclusion that "transformer-based models are
more noise robust but less performant than variational autoencoders" holds only in a relative sense: Geneformer reaches its own, lower,
plateau at fewer UMIs. $\bar u$ ranks Geneformer as more robust because of how $\bar u$ and $I_{\max}$ are coupled in the law, not because Geneformer
extracts more information from noisy data.

### What we did

![Figure Q9](/figures/ns_FigQ9.webp)
_Figure Q9. Tokenization, architecture and pretraining. **a**, GPU 2×2 factorial trained from scratch at each depth: {transformer, MLP autoencoder} × {rank tokens, expression values}, with scVI. The value transformer failed to train. **b**, PCA on log-normalized counts versus PCA on Geneformer's rank encoding (CPU). **c**, Pretrained Geneformer at three scales, fine-tuned (green) and zero-shot (grey), against scVI trained on the task (GPU). **d**, scVI minus Geneformer at each depth in the authors' released results (largest training set per dataset)._

#### Q9a — tokenization vs architecture

##### Evidence — GPU factorial, PBMC protein MI, trained from scratch at each depth (L4 GPU; 2 seeds)

Measured MI (bits), averaged over seeds, from the notebook outputs, with law fits from the notebook's final cell:

| model                               | encoding          | 10       | 30       | 100  | 300  | 1,000 | $I_{\max}$ | $\bar u$        |
| ----------------------------------- | ----------------- | -------- | -------- | ---- | ---- | ----- | ---------- | --------------- |
| MLP autoencoder                     | expression values | 1.03     | 1.61     | 2.21 | 2.44 | 2.55  | 2.69       | 115             |
| MLP autoencoder                     | rank tokens       | 0.91     | 1.62     | 2.15 | 2.41 | 2.63  | 2.77       | 154             |
| Transformer (Geneformer-style MLM)  | rank tokens       | **1.14** | **1.71** | 2.04 | 2.24 | 2.33  | 2.39       | **58**          |
| Transformer (scGPT-style value MLM) | expression values | 0.67     | 0.82     | 0.78 | 0.86 | 1.07  | 0.98       | 10 (degenerate) |
| scVI (reference)                    | counts            | 1.27     | 1.98     | 2.54 | 3.08 | 3.58  | 3.81       | 428             |

- **Architecture effect** (rank tokens, transformer vs MLP): $\bar u$ 58 vs 154 (2.7× lower), $I_{\max}$ 2.39 vs 2.77 (−0.38 bits). The transformer leads by
  +0.23 bits at 10 UMI and +0.09 at 30, then trails by −0.11 at 100, −0.17 at 300 and −0.30 at 1,000.
- **Encoding effect** (MLP, rank vs values): $\bar u$ 154 vs 115, $I_{\max}$ 2.77 vs 2.69. Small, and in the direction of _less_ robustness for rank tokens.
- **CPU control** (PCA, rank vs log-normalized): $\bar u$ 1,233 vs 277, $I_{\max}$ 4.02 vs 3.48 (table below). Rank encoding raises capacity and noise sensitivity.

| model                         | 10   | 30   | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ | $\bar u$ |
| ----------------------------- | ---- | ---- | ---- | ---- | ----- | ----- | ---------- | -------- |
| PCA, log-normalized counts    | 1.38 | 1.95 | 2.34 | 2.81 | 3.38  | 3.47  | 3.48       | 277      |
| PCA, Geneformer rank encoding | 0.75 | 1.55 | 2.21 | 2.74 | 3.40  | 3.64  | 4.02       | 1,233    |

Why the value transformer failed: with per-cell quantile bins and no positional information, predicting a masked bin from the other genes is
a weak training signal, and the embedding learns little beyond which genes are detected. Its training log would confirm this. A fair value-based transformer needs a different objective (for example, scGPT's expression-reconstruction head);
that cell of the design remains open.

#### Q9b — large pretrained models

##### Evidence — PBMC protein MI (measured), Geneformer tokenization over all genes, depth in 2,000-gene-equivalent UMI/cell

One fine-tuning seed per model. scVI is the mean of 2 seeds from the same GPU run. $I_{\max}$ and $\bar u$ are law fits (standard errors 0.04–0.11 bits for $I_{\max}$).

| model                                | 10       | 30       | 100      | 300      | 1,000    | 1,433    | $I_{\max}$ | $\bar u$ |
| ------------------------------------ | -------- | -------- | -------- | -------- | -------- | -------- | ---------- | -------- |
| scVI trained on the task (reference) | 1.27     | 1.98     | 2.54     | 3.08     | 3.58     | 3.67     | 3.81       | 431      |
| Geneformer V1-10M, zero-shot         | 1.46     | 1.78     | 2.25     | 2.46     | 2.71     | 2.64     | 2.65       | 62       |
| Geneformer V1-10M, fine-tuned        | 1.56     | 1.88     | 2.25     | 2.62     | 2.71     | 2.77     | 2.73       | 60       |
| Geneformer V2-104M, zero-shot        | 1.52     | 2.23     | 2.75     | 3.14     | 3.45     | 3.46     | 3.52       | 173      |
| Geneformer V2-104M, fine-tuned       | 1.93     | 2.37     | 2.98     | 3.20     | 3.50     | 3.69     | 3.59       | 121      |
| Geneformer V2-316M, zero-shot        | 1.51     | 2.12     | 2.90     | 3.50     | 3.62     | 3.66     | 3.83       | 273      |
| **Geneformer V2-316M, fine-tuned**   | **1.87** | **2.26** | **2.95** | **3.45** | **3.84** | **3.92** | **3.98**   | 264      |

Difference from scVI (bits):

| model               | 10    | 30    | 100   | 300   | 1,000 | 1,433 |
| ------------------- | ----- | ----- | ----- | ----- | ----- | ----- |
| V2-316M, fine-tuned | +0.60 | +0.28 | +0.42 | +0.37 | +0.26 | +0.25 |
| V2-316M, zero-shot  | +0.24 | +0.14 | +0.36 | +0.42 | +0.04 | −0.02 |
| V2-104M, fine-tuned | +0.66 | +0.39 | +0.44 | +0.12 | −0.08 | +0.02 |
| V1-10M, fine-tuned  | +0.29 | −0.10 | −0.29 | −0.46 | −0.87 | −0.91 |

At 300 UMI the 316M zero-shot model edges out the fine-tuned one (3.50 vs 3.45). With one seed, that 0.05-bit gap is within run-to-run
noise; the fine-tuned model is ahead at the other five depths. Curves are in `Fig1.webp`, panel d.

**$\bar u$ gets the ordering backwards here too (Q9c).** Across the three Geneformers, $\bar u$ ranks the 10M model as the most noise-robust (62 vs 273 for 316M).
Yet the 10M model carries less information than the 316M model at every depth. Bigger models raise both $I_{\max}$ and $\bar u$ while extracting more
information everywhere, the clearest case of $\bar u$ tracking capacity rather than robustness.

#### Q9c — Is Geneformer actually more noise-robust than scVI?

##### Why $\bar u$ conflates robustness with capacity

At low depth the law is linear:

$$
I(u)\approx\frac{u}{\bar u}\cdot\frac{1-2^{-2I_{\max}}}{2\ln 2}
$$

so two models with identical low-depth performance get different $\bar u$ if their capacities differ: the lower-capacity model gets the lower $\bar u$. $\bar u$
measures where a model saturates relative to its own ceiling, not how much it extracts at a given depth.

##### Evidence — paper's released data, largest training set per dataset

MI (bits) at each depth; the difference is scVI − Geneformer:

| dataset             | 10    | ~20   | ~40   | ~100  | ~200  | ~400  | ~900  | ~1,800 | ~3,800 | max   |
| ------------------- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | ------ | ------ | ----- |
| PBMC (protein)      | −0.01 | +0.09 | +0.13 | +0.08 | +0.59 | +0.32 | +0.52 | +0.76  | +1.02  | +1.09 |
| LARRY (clonal)      | +0.00 | +0.10 | +0.19 | +0.34 | +0.40 | +0.39 | +0.40 | +0.39  | +0.53  | +0.59 |
| MERFISH (spatial)   | +0.16 | +0.20 | +0.28 | +0.33 | +0.43 | +0.42 | +0.57 | +0.61  | +0.63  | +0.71 |
| Shendure (temporal) | +0.22 | +0.23 | +0.26 | +0.32 | +0.46 | +0.43 | +0.30 | +0.29  | +0.50  | +0.52 |

(MERFISH and Shendure use their own depth grids, 10–367 and 10–2,500 UMI; columns are the 10 depth levels in order.)

Ranking models by $\bar u$ versus by MI averaged over the three shallowest depths:

| dataset  | most robust by $\bar u$ (paper's metric) | most information at shallow depth        |
| -------- | ---------------------------------------- | ---------------------------------------- |
| PBMC     | Geneformer > STATE > PCA > scVI > RP     | scVI > Geneformer > STATE > PCA > RP     |
| LARRY    | Geneformer > scVI > RP > PCA > STATE     | scVI > Geneformer > STATE > RP > PCA     |
| MERFISH  | **RP** > Geneformer > scVI > STATE > PCA | scVI > Geneformer > PCA > STATE > **RP** |
| Shendure | Geneformer > scVI > PCA > STATE > RP     | scVI > Geneformer > STATE > PCA > RP     |

On MERFISH, $\bar u$ ranks random projection, which learns nothing, as the most noise-robust model, though it carries the least information at
shallow depth. Across all training-set sizes, scVI ≥ Geneformer at 313 of 400 points (78%); Geneformer wins mainly at small $N$ and
shallow depth, where scVI is data-starved (consistent with Q5: scVI's $\bar u$ rises with $N$).

##### Implication

To choose a model for shallow data, compare MI at the target depth directly, or report a capacity-free sensitivity such as the depth needed
to reach a fixed number of bits. $\bar u$ should be read as "saturates early relative to its own ceiling", and always alongside $I_{\max}$. Our new
results (scANVI, pretrained Geneformer, held-out donors) show the same pattern: lower $\bar u$ comes with lower $I_{\max}$.

---

### Fit diagnostics

| curve                                       | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| ------------------------------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| GPU factorial: Transformer, rank tokens     | 2.40              | 58                  | 0.992 | 0.040       | 0.99                        |
| GPU factorial: Transformer, values (failed) | 0.99              | 11                  | 0.592 | 0.100       | 1.00                        |
| GPU factorial: MLP AE, rank tokens          | 2.77              | 150                 | 0.992 | 0.059       | 0.97                        |
| GPU factorial: MLP AE, values               | 2.68              | 113                 | 0.996 | 0.039       | 0.98                        |
| GPU factorial: scVI                         | 3.81              | 431                 | 0.993 | 0.070       | 0.95                        |
| PCA log-normalized                          | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |
| PCA rank encoding                           | 4.02              | 1233                | 0.994 | 0.080       | 0.89                        |
| scVI (GPU run)                              | 3.81              | 431                 | 0.993 | 0.070       | 0.95                        |
| Geneformer V1-10M fine-tuned                | 2.73              | 60                  | 0.955 | 0.096       | 0.99                        |
| Geneformer V1-10M zero-shot                 | 2.65              | 62                  | 0.963 | 0.087       | 0.99                        |
| Geneformer V2-104M fine-tuned               | 3.59              | 121                 | 0.968 | 0.111       | 0.98                        |
| Geneformer V2-104M zero-shot                | 3.52              | 173                 | 0.996 | 0.043       | 0.98                        |
| Geneformer V2-316M fine-tuned               | 3.98              | 264                 | 0.980 | 0.109       | 0.97                        |
| Geneformer V2-316M zero-shot                | 3.83              | 273                 | 0.993 | 0.066       | 0.97                        |

---

## Q10. Does denoising or preprocessing raise the effective SNR?

**Question.** _Follow-up: kNN smoothing, metacells and imputation are standard practice for shallow data; the paper does not test whether they move a dataset
along the noise curve._

### Main answer

**No. Denoising by pooling each cell with its nearest neighbours does not raise the effective SNR for single-cell targets.** Averaging each cell's
counts with its 5 or 20 nearest neighbours (found on the noisy data itself) before PCA changes protein MI by at most 0.15 bits at any depth,
raises capacity by only 0.04–0.12 bits, and leaves noise sensitivity unchanged or slightly worse ($\bar u$ 277 → 292 → 320). kNN smoothing borrows
counts from cells that look similar _in the noisy data_. Those neighbours share the cell's broad type, which the representation already captured,
not its individual protein state, which is the information being lost. Smoothing cannot create information the measurement does not contain.
Contrast Q1: pooling cells known to share the _target_ (same donor and fine type) adds 1.6 bits of capacity.

### What we did

![Figure Q10](/figures/ns_FigQ10.webp)
_Figure Q10. Denoising by kNN smoothing (PBMC, PCA). **a**, Protein MI with each cell's counts averaged over its 5 or 20 nearest neighbours before PCA. **b**, Change relative to no smoothing._

#### Evidence — PBMC CITE-seq, PCA, protein MI (bits)

| preprocessing         | 10   | 30   | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ | $\bar u$ |
| --------------------- | ---- | ---- | ---- | ---- | ----- | ----- | ---------- | -------- |
| none                  | 1.38 | 1.95 | 2.34 | 2.81 | 3.38  | 3.47  | 3.48       | 277      |
| kNN pooling, $k = 5$  | 1.29 | 1.98 | 2.41 | 2.84 | 3.32  | 3.54  | 3.52       | 292      |
| kNN pooling, $k = 20$ | 1.24 | 2.03 | 2.51 | 2.85 | 3.46  | 3.54  | 3.60       | 320      |

- At 10 UMI/cell smoothing _hurts_ (−0.09 and −0.14 bits): neighbours found on near-empty profiles are poorly matched, so averaging mixes
  cells of different states.
- From 30 to 100 UMI it helps slightly (+0.03 to +0.17 bits), the only window where neighbour identification is good enough to average out
  some sampling noise while the cell's own profile is still sparse.
- At full depth it adds 0.07 bits.

#### Implication

Metacell or kNN smoothing is not a substitute for depth when the question is about individual cells. Where it appears to help in practice,
the readout is effectively a population-level one, and Q1 is the right framing for it: decide explicitly which cells share the target, and pool those.

---

### Fit diagnostics

| curve                     | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| ------------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| PCA no smoothing          | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |
| PCA kNN pooling, $k = 5$  | 3.52              | 292                 | 0.971 | 0.132       | 0.96                        |
| PCA kNN pooling, $k = 20$ | 3.60              | 320                 | 0.976 | 0.125       | 0.96                        |

---

## Q11. Does the law hold for realistic noise beyond Poisson thinning?

**Question.** _Follow-up: binomial thinning is the cleanest possible noise model. Real data also carry ambient RNA, doublets and gene-specific capture biases
that vary by batch._

### Main answer

**Yes. The law holds for all three realistic noise sources, fitting as well as for pure Poisson thinning ($R^2$ 0.94–0.996 vs 0.96–0.99).
Like real batch effects (Q2), these noise sources mainly lower the capacity ceiling rather than raise noise sensitivity.** Doublets are by far
the most damaging (−0.4 to −0.45 bits of capacity, lost at every depth); ambient RNA costs little and mostly at low depth; batch-varying gene
capture bias costs almost nothing.

### What we did

![Figure Q11](/figures/ns_FigQ11.webp)
_Figure Q11. Realistic noise sources (PBMC). **a, b**, Protein MI with Poisson thinning only, or with 10% ambient RNA, 10% doublets, or lane-specific gene capture bias added. **c**, Change in fitted capacity._

#### Evidence — PBMC CITE-seq, protein MI (bits)

Corruptions were applied to the full-depth counts of training and test cells, before thinning to each depth:

- **ambient10:** 10% of each cell's molecules replaced by draws from the dataset-wide ambient profile;
- **doublet10:** 10% of cells summed with a random partner cell (the protein label stays the first cell's);
- **capture_bias:** each sequencing lane gets its own per-gene capture efficiency (log-normal, sd 0.5), applied by binomial thinning.

| model | noise               | 10   | 30   | 100  | 300  | 1,000 | 1,433 | $I_{\max}$ | $\bar u$ | $R^2$ |
| ----- | ------------------- | ---- | ---- | ---- | ---- | ----- | ----- | ---------- | -------- | ----- |
| PCA   | Poisson only        | 1.38 | 1.95 | 2.34 | 2.81 | 3.38  | 3.47  | 3.48       | 277      | 0.959 |
| PCA   | + ambient 10%       | 1.23 | 1.92 | 2.32 | 2.65 | 3.28  | 3.41  | 3.40       | 278      | 0.956 |
| PCA   | + doublets 10%      | 1.17 | 1.66 | 2.15 | 2.49 | 2.98  | 3.09  | **3.07**   | 214      | 0.967 |
| PCA   | + lane capture bias | 1.31 | 2.00 | 2.20 | 2.73 | 3.35  | 3.35  | 3.39       | 256      | 0.937 |
| scVI  | Poisson only        | 1.25 | 1.97 | 2.52 | 3.01 | 3.48  | 3.57  | 3.67       | 353      | 0.993 |
| scVI  | + ambient 10%       | 1.15 | 1.85 | 2.40 | 2.86 | 3.32  | 3.39  | 3.49       | 322      | 0.994 |
| scVI  | + doublets 10%      | 1.10 | 1.63 | 2.23 | 2.58 | 3.07  | 3.19  | **3.22**   | 283      | 0.984 |
| scVI  | + lane capture bias | 1.23 | 1.91 | 2.50 | 2.95 | 3.40  | 3.40  | 3.52       | 295      | 0.996 |

- **Doublets:** a 10% doublet rate costs 0.41 (PCA) and 0.45 (scVI) bits of capacity and 0.15–0.43 bits at every depth. A doublet's profile
  is a mixture whose protein label belongs to only one of its cells, so this information is lost however deep the sequencing.
- **Ambient RNA:** the loss is largest at the shallowest depth (−0.15 bits PCA, −0.10 scVI at 10 UMI), where contaminating molecules are a large
  share of a cell's few counts; at full depth it is 0.06–0.18 bits.
- **Capture bias:** batch-specific gene efficiencies cost at most 0.17 bits. Both models absorb a fixed per-gene, per-lane rescaling almost
  entirely, PCA through z-scoring and scVI through gene-specific dispersion.
- **Noise sensitivity:** $\bar u$ never increases. Every realistic corruption lowers it (277 → 214–278 for PCA; 353 → 283–322 for scVI), the
  same ceiling-lowering pattern as held-out donors in Q2.

#### Implication

The law remains a valid description of noise scaling in real data. But the dominant non-Poisson losses (doublets, donor effects) are depth-independent
ceilings that only better experimental design or computational removal can fix; deeper sequencing cannot. Doublet removal is worth
about 0.4 bits per 10% doublet rate on this task, close to what tripling depth from 300 to 1,000 UMI/cell buys (+0.47 to +0.57 bits).

---

### Fit diagnostics

| curve                      | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| -------------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| PCA Poisson thinning only  | 3.48              | 277                 | 0.959 | 0.152       | 0.96                        |
| PCA + 10% ambient RNA      | 3.40              | 278                 | 0.956 | 0.159       | 0.96                        |
| PCA + 10% doublets         | 3.07              | 214                 | 0.967 | 0.125       | 0.97                        |
| PCA + lane capture bias    | 3.39              | 256                 | 0.937 | 0.185       | 0.97                        |
| scVI Poisson thinning only | 3.67              | 353                 | 0.993 | 0.070       | 0.96                        |
| scVI + 10% ambient RNA     | 3.49              | 322                 | 0.994 | 0.064       | 0.96                        |
| scVI + 10% doublets        | 3.22              | 283                 | 0.984 | 0.095       | 0.96                        |
| scVI + lane capture bias   | 3.52              | 295                 | 0.996 | 0.052       | 0.96                        |

---

## Q12. Does the law hold for a disease task, and is genotype readout noise-limited?

**Question.** _Follow-up: all of the paper's auxiliary signals come from healthy tissue. For disease work, the question is whether a clinically relevant
label can be read from expression, and whether deeper sequencing would help._

### Main answer

**The law holds, and genotype readout in AML is not noise-limited at all; it is capacity-limited.**

- Mutation status carries 0.32–0.37 bits within a patient and 0.15–0.23 bits conditional on patient.
- It saturates by about 10–30 UMI per cell ($\bar u \approx 1\text{--}10$ UMI), a full order of magnitude below every healthy-tissue task in the paper ($\bar u \approx 100\text{--}5,000$).
- Deeper sequencing will not improve per-cell genotype calling from expression. The ceiling is how strongly the mutant clone's expression
  program differs from wild-type cells of the same type.

### What we did

![Figure Q12](/figures/ns_FigQ12.webp)
_Figure Q12. AML genotype (van Galen et al. 2019). **a**, MI between the representation and per-cell mutation status within patient AML556. **b**, The same conditional on patient across six patients. **c**, Fitted noise sensitivity $\bar u$ for the AML genotype task and the healthy-tissue tasks from the authors' released results (largest training set, PCA and scVI)._

#### Evidence — van Galen et al. 2019, Seq-Well, 23 samples

Label: mutant transcript detected (from targeted genotyping) vs only wild-type transcripts detected, among 3,598 genotyped cells. This label is
independent of the expression profile; the expression-based malignant/normal prediction was deliberately not used, because it would be
circular. Two analyses:

- within the largest patient, AML556 (1,568 cells);
- conditional on patient, $I(Z;M\mid P)=I(Z;M,P)-I(Z;P)$, across the 6 patients with $\ge 30$ mutant and $\ge 30$ wild-type cells (2,948 cells).

Models were trained on 20,000 non-test cells; MI is the average of 2 estimator seeds.

| model | analysis               | 10   | 30   | 100  | 300  | full (410) | $I_{\max}$ | $\bar u$ |
| ----- | ---------------------- | ---- | ---- | ---- | ---- | ---------- | ---------- | -------- |
| PCA   | AML556                 | 0.22 | 0.24 | 0.31 | 0.32 | 0.32       | 0.32       | 6.8      |
| scVI  | AML556                 | 0.23 | 0.30 | 0.36 | 0.37 | 0.37       | 0.37       | 8.8      |
| PCA   | conditional on patient | 0.13 | 0.18 | 0.14 | 0.17 | 0.13       | 0.15       | 0.7      |
| scVI  | conditional on patient | 0.11 | 0.22 | 0.17 | 0.25 | 0.23       | 0.23       | 10.2     |

- 0.37 bits corresponds to separating mutant from wild-type cells well above chance but far from perfectly. The binary label's entropy in AML556
  is 0.80 bits, so expression recovers about 45% of it.
- scVI beats PCA by 0.05–0.10 bits at every depth. The gain comes from capacity, not noise robustness.
- The conditional analysis is noisier (the MI difference of two estimates), but shows the same saturation.

#### Implication

For clonal or genotype-resolved questions in cancer, sequencing depth beyond ~100 UMI/cell buys nothing per cell. Resources should go to more
cells (Q1: pooling helps population-level readouts), better genotyping coverage, or models with more capacity. Disease labels can sit in a
completely different regime of the noise law from the healthy-tissue tasks used to benchmark models.

---

### Fit diagnostics

The conditional-on-patient PCA curve is flat ($R^2$ 0.03): mutation information is the same at every depth, so the law has no transition to fit. That is the finding, not a fitting failure.

| curve                 | $I_{\max}$ (bits) | $\bar u$ (UMI/cell) | $R^2$ | RMSE (bits) | fraction of plateau reached |
| --------------------- | ----------------- | ------------------- | ----- | ----------- | --------------------------- |
| AML AML556 PCA        | 0.32              | 7                   | 0.850 | 0.016       | 0.99                        |
| AML AML556 scVI       | 0.37              | 9                   | 0.987 | 0.006       | 0.98                        |
| AML cond_patient PCA  | 0.15              | 1                   | 0.032 | 0.021       | 1.00                        |
| AML cond_patient scVI | 0.23              | 10                  | 0.668 | 0.029       | 0.98                        |

---

## Data sources

Public datasets used (downloaded, not redistributed here):

- PBMC CITE-seq (Hao et al. 2021; scvi-tools data release);
- LARRY in vitro (Weinreb et al. 2020; kleintools.hms.harvard.edu);
- van Galen et al. 2019 AML (GEO GSE116256);
- the authors' released noise-scaling results (github.com/g-kl/noise-scaling).
