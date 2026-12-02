---
title: "Where can you trust AlphaGenome 2 in leukemia?"
subtitle: "Ten tests against public data, from blood methylation to germline variants in myeloid predisposition genes"
author: Vik Dhillon
pubDatetime: 2026-11-29T09:00:00-08:00
slug: alphagenome-2-leukemia-benchmark
type: benchmark
draft: false
takeaways:
  - "**It reads normal blood regulation well.** Predicted methylation matches measurement in sorted blood cells (r = 0.95 over 56,203 CpGs), predicted expression tracks measured RNA (Spearman 0.78–0.85), and for 549 fine-mapped blood eQTLs the predicted direction is right 74% of the time, and 99% of the time when the model is confident."
  - "**It is useful for germline variants in myeloid predisposition genes.** On 49 pathogenic and 427 position-matched benign noncoding variants it reaches AUROC 0.89, ahead of SpliceAI (0.70), Pangolin (0.76) and conservation (0.75), level with CADD (0.88), and it raises CADD to 0.92 when the two are combined."
  - "**It does not read the leukemic state.** It gets the direction of AML methylation changes right but predicts them far too small, and no clock built on its output, or any published clock, keeps its age signal in AML blasts."
description: "An independent benchmark of AlphaGenome 2 in blood and leukemia: what the model gets right, where it fails, and what that means for germline variant interpretation in MDS and AML"
---

AlphaGenome 2 predicts what a stretch of DNA does in a given cell type: how much each gene is expressed, where chromatin is open, which histone marks sit where, and how methylated each CpG is. Unlike its predecessor, which predicted a fixed panel of tissues, it predicts for one chosen cell state at a time, and that state can be defined by single-cell RNA data from a patient.

That makes it tempting for leukemia, where the questions are about specific cell types and specific variants. But the model is a few weeks old, its own benchmarks are general, and the only way to know where to trust it in blood disease is to test it against measurements it was not built from.

This post is that test. Ten benchmarks, all on public data, each with a simple baseline and fixed before the scores were looked at. They sort into three groups, and the groups turn out to be the story:

- **Normal blood regulation.** Does the model reproduce measured methylation, expression, enhancer activity and eQTL effects in blood cells?
- **Variants in the germline and in rearrangements.** Can it tell disease-causing sequence changes from harmless ones in genes that cause familial MDS and AML?
- **The leukemic state itself.** Does it capture how leukemic cells differ from normal ones, and can that be used to build an epigenetic clock?

The short answer: AlphaGenome 2 is a good model of **what sequence does**, and a poor model of **what leukemia does to a cell**. Most of the clinical value sits in the first.

| Test                                 | Ground truth                     | Result                                      | Baseline                 |
| ------------------------------------ | -------------------------------- | ------------------------------------------- | ------------------------ |
| Methylation levels                   | Sorted blood cells, 450k array   | r = 0.95                                    |                          |
| Cell-type differences in methylation | Same                             | right direction at 92% of differential CpGs | chance 50%               |
| Gene expression                      | Human Protein Atlas immune cells | Spearman 0.78–0.85                          |                          |
| Enhancer–gene links                  | CRISPRi screens in K562          | AUROC 0.99                                  | distance 0.71            |
| Blood eQTL direction                 | Fine-mapped eQTLs, ~1,000 donors | 74% correct, 99% when confident             | other cell type 61%      |
| Known pathogenic regulatory variants | ClinVar, literature              | top 1–21% of all possible changes           | benign at chance         |
| ClinVar noncoding variants           | ClinVar, matched benign          | AUROC 0.89                                  | SpliceAI 0.70, CADD 0.88 |
| inv(3) enhancer hijacking            | Known biology                    | MECOM up 4–25×                              | scrambled enhancer       |
| AML methylation changes              | AML blasts vs CD34+ cells        | direction 79%, size far too small           |                          |
| Epigenetic clocks in AML             | TCGA-LAML, GSE58477              | no age signal                               |                          |

## How the tests were run

Everything used the public AlphaGenome API with a 1 Mb sequence window and the model's built-in blood conditions: bone-marrow stem and progenitor cells, mature blood cells, and leukemia lines such as K562. For the AML tests, the model was also conditioned on single-cell RNA from AML patients and healthy donors in the same study (van Galen et al., 2019), so that leukemic and normal cells came from the same protocol.

Ground truth came from measurements the model was not trained to reproduce directly: sorted-cell methylation arrays, immune-cell RNA atlases, CRISPR interference screens, fine-mapped eQTLs, ClinVar, and patient methylation cohorts. Every comparison has a baseline that needs no model at all, such as distance to a gene or chance, and confidence intervals come from bootstrapping over variants or CpGs. The predictions behind these tests are browsable in the [Myeloid Atlas](/myeloid-atlas/).

## Methylation in blood cells

The first question is whether the model's newest output, CpG methylation, means anything. Predictions for 56,203 CpGs on the 450k array were compared with measured methylation in six sorted blood cell types from the same donors (Reinius et al., 2012).

![Predicted against measured methylation in sorted blood cells](/figures/agb_methylation.webp)

- **Levels are right.** Correlation is 0.92–0.95 in every cell type, and calibration lies on the diagonal for five of the six.
- **Neutrophils are the exception.** The model has no measured neutrophil methylation to learn from, and it shows: neutrophil predictions are systematically too low across the middle of the range, even though the correlation is still 0.92.
- **Imputed marrow states are nearly as good.** For bone-marrow monocytes, B cells and T cells, where methylation was never measured, correlation with their blood counterparts is 0.93–0.95.

A high correlation for methylation is partly easy: most CpGs are either fully methylated or fully unmethylated in every cell type. The harder test is the next one.

## Differences between blood cell types

If the model only learned which CpGs are generally high or low, it would get levels right and differences wrong. So the test here is the difference between two cell types at each CpG, predicted against measured, for all 15 pairs of the six blood cell types.

![Predicted against measured methylation differences between blood cell types](/figures/agb_celltype_differences.webp)

- **The direction of change is right** at a median 92% of CpGs that clearly differ (measured difference above 0.2), and 95% for monocytes against B cells.
- **Neutrophil pairs are the weakest**, at 71–88%, consistent with the calibration problem above.

This is the result that matters for leukemia work: the model does know which CpGs mark which blood lineage.

## Gene expression

Predicted expression for about 650 genes in the atlas windows was compared with RNA-seq of sorted immune cells from the Human Protein Atlas.

![Predicted against measured gene expression in four blood cell types](/figures/agb_expression.webp)

- **Rank correlation is 0.78–0.85** in monocytes, B cells and CD4 T cells, with the bulk RNA readout slightly ahead of the single-cell one.
- **Neutrophils are again the weakest** (0.62–0.71).

## Enhancer–gene links against CRISPR screens

Atlas predictions include which DNA elements the model thinks control each gene, from input attributions. CRISPR interference screens in K562 cells (Nasser et al., 2021; Gasperini et al., 2019; Schraivogel et al., 2020) tested whether silencing an element actually changes the gene. Seventy-three tested element–gene pairs fall inside atlas loci; ten are functional.

![Enhancer predictions against CRISPR interference screens](/figures/agb_crispr.webp)

- **Conditioned on K562, the model separates functional from non-functional elements almost perfectly** (AUROC 0.99, precision–recall 0.93), against 0.71 for distance to the gene.
- **The cell state matters.** Conditioned on stem cells or T cells instead, the same sequence gives 0.73.

Two caveats keep this from being the headline. The set is small and dominated by MYC, and K562 is one of the model's training cell lines: it has seen K562 chromatin and expression, though never these CRISPR results.

## Direction of effect for blood eQTLs

The most direct test of a sequence model is whether it predicts which way a real variant moves a gene. The eQTL Catalogue provides statistically fine-mapped eQTLs in sorted or single-cell blood populations. I took every variant with a posterior inclusion probability of at least 0.9 (very likely causal) from OneK1K monocytes, B cells, CD4 and CD8 T cells (about 1,000 donors) and BLUEPRINT monocytes, 549 variant–gene pairs in all, and scored each in the matched cell type and in one other.

![Predicted direction of fine-mapped blood eQTLs, matched and mismatched cell types](/figures/agb_eqtl.webp)

- **The direction is right for 74% of variants** (95% interval 70–77%) in the matched cell type.
- **Confidence is informative.** In the top fifth of predicted effect sizes, 99% are right.
- **The cell type matters.** In a mismatched blood cell type, accuracy drops to 61%, and the paired difference is large (Wilcoxon p ≈ 10⁻²³).
- **The size of the effect is barely predicted** (rank correlation 0.17 between predicted and measured magnitude).

## Known pathogenic regulatory variants

The rest of the benchmark moves to the clinical question: variants in genes that cause familial MDS and AML. The first test uses three regulatory elements where the mechanism is known and the direction of effect is opposite: a broken enhancer in GATA2 intron 4 (GATA2 deficiency), a broken silencer in the ANKRD26 5′UTR (thrombocytopenia 2), and the activating TERT promoter hotspots. Every possible single-base change in each element was scored, and the known variants ranked against all of them. The megakaryocyte state is the model's closest available condition, lung megakaryocytes. A [previous post](/posts/ai-model-non-coding-variants-inherited-blood-cancers/) looks at these elements in more depth; here they serve as a sanity check before the larger test.

![Known pathogenic variants ranked among every possible change in three regulatory elements](/figures/agb_known_variants.webp)

- **All three directions are right.** The GATA2 variant ranks at 0.93–0.98, the ANKRD26 variants at a median 0.79–0.90, and the TERT hotspots at 0.99, in every cell state tested.
- **Benign and common variants sit near the middle** (median rank about 0.5).
- **ANKRD26 fails in monocytes** (0.54), where the gene's silencing mechanism does not operate.

## Classifying noncoding variants in predisposition genes

This is the test with the most direct clinical use. Germline testing for familial MDS and AML returns noncoding variants in genes such as RUNX1, GATA2, DDX41, ANKRD26, ETV6 and TP53 that are usually reported as uncertain. The question is whether AlphaGenome 2 can tell pathogenic ones from benign ones better than the tools laboratories already use.

From ClinVar, I took every noncoding pathogenic or likely pathogenic variant with at least one review star in 25 predisposition and marrow-failure genes, excluding protein-changing and canonical splice-site variants. Benign variants were then matched to them on consequence class and distance to the nearest exon, so that no tool can win just by noticing which variants sit near exons. TERC is reported separately below, because all its variants in this set are pathogenic. That leaves 49 pathogenic against 427 benign. The AlphaGenome score combines the predicted splicing change and the predicted change in expression of the variant's own gene, taking the larger across four blood conditions with measured splicing data. Every other tool was scored on the same variants.

![Pathogenic against matched benign noncoding variants in myeloid predisposition genes](/figures/agb_clinvar.webp)

- **AlphaGenome 2 reaches AUROC 0.89**, against 0.49 for distance to the exon. That near-chance distance baseline shows the matching worked.
- **It clearly beats the splicing tools.** It is 0.18 ahead of SpliceAI (interval 0.10–0.27) and 0.12 ahead of Pangolin (0.06–0.20).
- **It is level with CADD** (0.88; difference +0.03, interval −0.03 to +0.11). CADD's public lookup scores only 438 of the 476 variants, mostly missing indels, so that comparison uses CADD's subset.
- **It adds to existing tools.** Cross-validated, CADD alone gives 0.87 and CADD plus AlphaGenome 2 gives 0.92. CADD plus SpliceAI gives 0.84, and adding AlphaGenome 2 lifts it to 0.92.
- **The gain over AlphaGenome 1 is small** (+0.03, interval 0.00 to +0.07).

Why it beats the splicing tools is the interesting part. Scored on expression alone, the model reaches 0.90; scored on splicing alone, 0.84. Many of these pathogenic variants do not touch splicing at all: they sit in promoters, 5′UTRs and enhancers and change how much of the gene is made, as the ANKRD26 variants do. A splicing model cannot see those.

The result holds up to the two obvious checks. Ranking each variant only against others in the same gene, which removes any advantage from knowing that some genes carry more pathogenic variants, gives 0.84 for AlphaGenome 2 and 0.88 for CADD. Including TERC lowers AlphaGenome 2 to 0.83 against CADD's 0.89, because most pathogenic TERC variants act on the structure of the telomerase RNA, which this model does not predict. As a sanity check, all 150 canonical splice-site pathogenic variants are flagged at a threshold that passes 95% of benign variants.

## Enhancer hijacking in inv(3)

Inversion 3 and t(3;3) move a GATA2 enhancer next to MECOM, switching on EVI1 and producing one of the highest-risk AML subtypes. Junction sequences were built from representative breakpoints and predicted against the same DNA in its normal position, and against a copy with the moved enhancer scrambled.

![Predicted MECOM activation and GATA2 loss after inv(3)](/figures/agb_inv3.webp)

- **MECOM goes up in every cell state**, by 4× in monocytes to 25× in granulocyte–monocyte progenitors.
- **About half the increase depends on the enhancer itself.** Scrambling it removes 43–63% of the increase on a log scale. The rest comes from the new sequence context.
- **The GATA2 allele left behind loses expression**, to 12–31% of normal in stem and progenitor states, including AML stem-like cells, but much less in monocytes (77%). That matches the GATA2 haploinsufficiency seen in these patients.

The breakpoints are representative, not from patients. The next step for this test is published patient breakpoints compared with measured EVI1 expression.

## Methylation changes in AML

The last two tests ask about the leukemic state rather than the sequence. Methylation predicted for AML cell states was compared with methylation measured in cytogenetically normal AML blasts against normal marrow CD34+ cells (Qu et al., 2014; 62 patients and 10 donors).

![Predicted against measured methylation changes in AML](/figures/agb_aml_methylation.webp)

- **The direction is mostly right.** At 2,388 CpGs that clearly change in AML, predicted AML states move the right way at 79%, and progenitor-like AML cells at 85%.
- **The size is not.** The regression slope of predicted on measured change is 0.06: the model predicts a small fraction of the change seen in patients.
- **Much of the signal is differentiation, not leukemia.** The difference between normal monocytes and normal stem cells predicts the AML change at 75%. A protocol control, healthy cells profiled in the same study against the model's reference stem cells, sits at chance (51%).

The model knows that leukemic cells resemble immature, partly differentiated blood cells. It does not reproduce the large, disease-specific methylation changes of AML, which come from DNMT3A, TET2 and IDH mutations acting on the whole genome rather than from local sequence.

## Epigenetic clocks in AML

The original motivation for this project was a clock: if the model can say which CpGs are sensitive to cell state, removing them might give a clock that measures age rather than blast composition. Elastic-net clocks were trained on 656 healthy blood samples (Hannum et al., 2013) with and without that filter, and tested in purified cell types and in two AML cohorts.

![Clock sensitivity to cell type and age signal in AML](/figures/agb_clocks.webp)

- **The filter does not help.** Spread of predicted age across purified cell types of the same donor is 6.1 years with the filter, 4.9 with all CpGs and 6.5 for a random half. Filtering on measured variability (4.0) does better.
- **No clock keeps its age signal in AML.** Correlation with chronological age is at most 0.16 in TCGA-LAML and 0.35 in GSE58477, for every clock including Horvath, Hannum and PhenoAge.
- **The reason is biological.** The best single age CpG, in ELOVL2, correlates 0.86 with age in healthy blood and 0.15 in AML blasts.

This is a clean negative: model predictions cannot rescue an age signal that leukemia has already erased.

## What this means in practice

1. **For germline variant interpretation in familial MDS/AML, AlphaGenome 2 is worth adding.** It performs like CADD, better than splicing-only tools, and it catches variants that change expression rather than splicing. It belongs alongside existing scores as a research triage tool, not as evidence for classification.
2. **For questions about normal blood regulation, it can be trusted in direction.** Which way a variant moves a gene, which lineage a CpG marks, and which element controls a gene in a given cell type are all predicted reliably. How much is not.
3. **For questions about the leukemic state, it is the wrong tool.** AML-specific methylation and epigenetic age are outside what a sequence model can see.

## Limits

- **The variant test is small.** There are 49 pathogenic variants after excluding TERC. Curators may also have used some of these tools when classifying them in ClinVar, which can flatter any predictor.
- **K562 is in the model's training data**, which helps it in the CRISPR test.
- **Neutrophil predictions are unreliable** throughout, because the model has no measured neutrophil methylation and little measured neutrophil data of any kind.
- **The rearrangements use representative breakpoints**, not patient ones.
- **The AlphaGenome terms of use** restrict model output to non-commercial research and exclude clinical use. Everything here is research, and no prediction in this post should inform the care of a patient.

## Data

All inputs are public: AlphaGenome 2 (API, November 2026), ClinVar (22 November 2026 release), gnomAD v4, CADD v1.7, SpliceAI and Pangolin (Broad lookup service), phyloP 100-way, Human Protein Atlas immune-cell RNA, GSE35069 (Reinius 2012), GSE40279 (Hannum 2013), GSE58477 (Qu 2014), GSE116256 (van Galen 2019), TCGA-LAML (UCSC Xena), eQTL Catalogue fine-mapping (OneK1K, BLUEPRINT), and the EngreitzLab K562 CRISPR benchmark. The predictions are browsable in the [Myeloid Atlas](/myeloid-atlas/). AlphaGenome output is subject to the AlphaGenome Output Terms of Use.
