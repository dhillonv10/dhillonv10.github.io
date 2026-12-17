---
title: "RNALoop: a looped RNA language model"
author: Vik Dhillon
pubDatetime: 2026-12-17T09:00:00-08:00
slug: rnaloop-looped-rna-language-model
type: note
draft: false
takeaways:
  - "A looped 4.4M-active-parameter model matches EVA-21M. On the seven assays with verified labels, RNALoop-1x-RP scores 0.335 mean absolute Spearman against EVA-21M's 0.334, and the looped models beat an identically trained dense stack on 13 of 13 assays for the signed metric."
  - "Both new mechanisms were clean nulls. Loop-aware routing and the base-pair state did not help, and the pair state did not learn secondary structure."
  - "Six of EVA's thirteen non-coding assays ship one more label than they have sequences, so which label belongs to which variant cannot be verified. Models and code are on Hugging Face."
description: "A looped RNA language model trained on a laptop, matched against EVA-21M, plus a label-alignment problem in the benchmark."
---

## Why this question

RNA language models are increasingly judged by one test: give the model a deep mutational scan — thousands of
variants of one RNA, each with a measured activity — score every variant by how likely the model finds it, and
correlate that ranking with the measurements. No fine-tuning, no labels. If a model has learned what functional
RNA looks like, damaging variants should look less likely.

EVA (Huang et al., _Nature Machine Intelligence_, 2026) made this concrete by releasing a benchmark of 13
non-coding RNA scans and 5 mRNA scans, along with per-assay scores for 15 published models — from 0.5M-parameter
RNABERT up to 40-billion-parameter Evo2. Their smallest model, EVA-21M, has only 6.5M _active_ parameters
(it uses a mixture of experts), which makes it a target you can realistically train against on one machine.

We wanted to know whether a different way of spending compute could get there on a laptop budget. The idea
was a looped transformer: instead of stacking many independent layers, apply one small block stack over and
over, and let the number of passes be chosen at inference time. RNA is a reasonable place to try this. Secondary
structure is a global constraint problem: whether base $i$ pairs with base $j$ constrains what everything else
can pair with. The algorithms that predict structure work by iterative refinement, and a loop looks more like
that than a fixed stack does.

## What we built

![RNALoop architecture](/figures/rl_fig01_architecture.webp)

Each RNALoop model is a short prelude, a shared core applied $L$ times, and a short coda. The core's weights
are reused on every pass, and the prelude's output is re-added each time so deep loops don't drift. During
training the loop count is sampled per step between 1 and 8; at inference you pass whatever $L$ you like. One
checkpoint, many depths.

Every block copies EVA-21M's shape — $d=256$, 8 heads, a mixture-of-experts feed-forward with 8 experts and top-2
routing — and the training recipe follows EVA's: next-nucleotide prediction mixed with span infilling, an
RNA-type token, reverse-complement augmentation.

We also tested two ideas of our own, each on its own ablation arm so its effect could be measured in isolation:

- **R, loop-aware routing.** A shared core does the same thing on pass 1 and pass 8, which is the standard
  objection to weight sharing. We let the expert router see which pass it is on, so one set of weights can
  specialise by stage.
- **P, a base-pair state.** Each nucleotide keeps a probability distribution over which earlier nucleotide it
  pairs with, _or none_ — a hard "at most one partner" constraint built into the computation — seeded with
  Watson–Crick energies and refined on every pass. It looks only upstream, so the model stays causal.

The family is eight models arranged as a ladder:

| member              | what it is                                                 | active params |
| ------------------- | ---------------------------------------------------------- | ------------: |
| D6                  | six independent layers — the dense control                 |          8.7M |
| 2xL2                | looped core, trained at a fixed $L = 2$ — same depth as D6 |          5.8M |
| 2x                  | looped core, L sampled 1–8 — the plain baseline            |          5.8M |
| 2x-R / 2x-P / 2x-RP | plain core + routing / + pair state / + both               |      5.8–5.9M |
| 4x-RP / 1x-RP       | both mechanisms, wider and smaller cores                   |   8.8M / 4.4M |

Every model saw the same corpus (1.96M sequences, 1.1 G nucleotides sampled from OpenRNA v1), the same 0.87 G
tokens, and — through per-step seeding — the same batch at every step. Initial weights were seeded by parameter
name, so two arms share identical starting values for everything they have in common. A difference between two
rows is the mechanism, not the data or the draw.

The run took 218 hours on one Apple-silicon MacBook Pro.

## How we scored it

Beyond EVA's benchmark itself, we added four things most model papers don't report:

1. **Both absolute and signed correlation.** EVA's headline metric averages the _absolute_ Spearman across
   assays. That gives full credit to a model that ranks variants backwards. We report the signed mean next to it.
2. **An untrained floor.** The same architecture, untrained, scored the same way. If a published number is near
   that floor, it is not distinguishable from noise.
3. **Paired statistics.** Every model is scored on the same assays, so model-versus-model comparisons bootstrap
   the per-assay _differences_ and add a sign test, rather than eyeballing two overlapping intervals.
4. **Non-neural baselines and a 14th assay.** GC content, sequence length and ViennaRNA folding energy, plus RNU4-2
   saturation genome editing: 435 variants of a spliceosomal RNA with a measured growth phenotype and no clinical
   judgement in the label.

## What went wrong

Most of what we learned came from things breaking. In order of how much they would have cost us:

**The architecture had already been published.** A literature check at the start found no looped RNA language
model. Eco-RNA (arXiv 2610.13106) appeared in October 2026, mid-project, with the same prelude / shared core /
coda layout and a similar fixed-depth control. So our looped-versus-dense comparison is a replication, and we
say so. What remained new was the benchmark, the objective, the mixture of experts and the two mechanisms.

**One of our mechanisms could never have learned.** We had initialised the pair state's output gate at zero, so
each ablation arm would start identical to the baseline. A five-minute smoke test showed the problem: after 58
steps the routing embedding had moved by 0.16 while the pair gate had moved by 0.0004, and structural agreement
had dropped _below_ its untrained value. With the gate at zero, every gradient into the module is multiplied by
zero. Ten days of training would have returned "the pair state doesn't help", when the truth was that it was
switched off. We changed the initial gate to 0.1.

**Resuming would have replayed the same data.** The training loop drew batches from one random stream that
restarted from the beginning on every resume. On a laptop that sleeps, each restart would have re-fed the opening
batches, and arms that were interrupted would have seen different data from arms that weren't. A code review
caught it before the main run; batches are now seeded by step number.

**Two headline numbers came from a depth the model never trained at.** The report picked each arm's best loop
count, and for two arms that was $L = 16$ — beyond the training range of 1–8. It inflated one arm by 0.022. Best
$L$ is now restricted to the trained range, and the $L = 16$ points are shown only as extrapolation.

**A claim survived until we used the right test.** The first report said looped-beats-dense "holds" at matched
depth, based on a positive delta. A paired bootstrap put the interval across zero. We also initially read the
mechanisms' small signed gains as real; the paired test said none of them resolve. Every verdict in the report
now comes from the paired test.

**The benchmark's labels don't line up.** Every one of our eight models ranked one ribozyme assay backwards,
while none of fifteen published models did. Tracing it led to EVA's released files: six of the thirteen
non-coding assays carry exactly one more label than sequences — for example 1,954 labels for 1,953 sequences.
EVA's own scoring script refuses to run on that mismatch. Their reproduction script covers only one assay, and
their documentation says the sequence-to-label pairing "is not established". Their published numbers for these
assays were computed on 1,954 sequences, a version of the data that isn't public.

![Label alignment diagnostic](/figures/rl_fig07_label_alignment.webp)

Our loader had silently dropped the _last_ label. In a mutagenesis library, more mutations should mean lower
fitness. Dropping the _first_ label fits that better on four of the six assays and never worse, so that is
the alignment we use. It is better supported, not verified. Fixing it didn't need retraining: model scores don't
depend on labels, so we rescored both alignments in one pass and report every number both ways. It also didn't
explain the backwards ribozyme assay, which stays reversed under either alignment. That one remains open.

## Results

### Against the published field, like for like

![Field comparison on the 7 verified assays](/figures/rl_fig02_verified_field.webp)

The fair comparison uses the seven assays whose labels line up, with published numbers taken from EVA's own
per-assay file. There our best member, RNALoop-1x-RP (4.4M active parameters) scores 0.335 mean |Spearman|
against EVA-21M's 0.334. Only EVA-1.4B (0.513) and Evo2-7B (0.353) are higher. On the _signed_ metric EVA-21M
is clearly ahead, +0.324 against our best +0.261. Some of our absolute score comes from assays ranked in the
wrong direction, and that's the honest way to read the tie.

### Looping beats a dense stack

![Looped members against the dense control](/figures/rl_fig04_looped_vs_dense.webp)

Against the dense six-layer control, trained identically, the looped members are ahead across the board. The
clearest case is `RNALoop-4x-RP` on signed correlation: +0.126 (paired 95% CI +0.068 to +0.193), ahead on 13 of
13 assays. Several comparisons on the absolute metric resolve under both label alignments.

The strict matched-depth version is less convincing. `2xL2` is looped and runs at exactly the dense control's
depth, and its +0.035 doesn't resolve on 13 assays. Neither does the difference between training with a fixed
and a sampled loop count. Thirteen assays is a small benchmark, and deltas of a few hundredths sit inside its
noise.

### Test-time compute

![Accuracy against loop count](/figures/rl_fig03_test_time_compute.webp)

Hold the weights fixed and vary only the number of passes. Six of seven looped members improve from $L = 1$ to a
peak at $L = 2\text{--}4$ and decline after, and the pattern continues past the trained range. More passes help up to a
point. Treat this as a consistent pattern across members, not a tested effect for any one of them.

### The two new mechanisms: a clean null

![Mechanisms against the plain core](/figures/rl_fig05_mechanisms.webp)

Against the plain looped core, neither loop-aware routing nor the pair state resolves, alone or combined, on
either metric. We checked that this isn't a dead-module artefact: by the end of training, the routing embedding,
the pair gate and the pairing table had all moved far from their starting values. The mechanisms were used, and
they didn't help on this benchmark.

![Pairing probe](/figures/rl_fig06_pairing_probe.webp)

The pair state also didn't learn secondary structure. Compared with ViennaRNA's predicted folds, its pairings
agree _less_ after training (F1 0.000–0.011) than the Watson–Crick table it started from (0.045). Training
repurposed the module for something else. Whatever that is, it isn't base pairing, and the structural motivation
in our design isn't supported by this run.

### RNU4-2: measured function

![RNU4-2](/figures/rl_fig08_rnu42.webp)

On the 435 RNU4-2 variants, scored against measured cell growth rather than clinical labels, `RNALoop-4x-RP`
reaches |Spearman| 0.307. That's above ViennaRNA's folding-energy change (0.237) and above RiNALMo at 651M
parameters (0.189). It is one assay, but the labels carry no conservation-based judgement, which is exactly what
inflates language-model scores on clinical datasets.

### GC content beats everyone on mRNA

![mRNA assays](/figures/rl_fig09_mrna_gc.webp)

On EVA's five mRNA assays, a model that only counts G and C scores 0.366 — higher than every language model in
the comparison, including EVA-1.4B at 0.310. Any mRNA result on this benchmark should be read against that
baseline.

![Per-assay heatmap](/figures/rl_fig10_assay_heatmap.webp)

The per-assay view shows where the family is weak. `Chen 2019 pepper` is ranked backwards by most models,
published ones included. `Michael 2014 tRNA` is where the dense control and the looped models differ most.

## What we'd claim, and what we wouldn't

**Supported:** a 4.4M-active-parameter looped model matching EVA-21M on the comparable assays; looped models
beating an identically trained dense stack, most strongly 13 of 13 on the signed metric; a consistent
test-time-compute curve; a strong result on RNU4-2; GC content as the bar to beat on mRNA; and a label-alignment
problem in a widely used benchmark.

**Not supported:** that loop-aware routing or the pair state help; that the pair state learns structure; that
weight tying beats independent layers at strictly matched depth; or that ours is the first looped RNA model.

**Still open:** we haven't checked whether benchmark sequences, or close relatives, appear in the training
corpus. OpenRNA contains natural tRNAs and ribozymes, and this applies to EVA as well. Each model's loop count
was also chosen on the benchmark it is scored on, which flatters the looped members slightly.

## Try it

Weights, model definition, the full report and every number behind these figures are at
[huggingface.co/dhillonv10/RNALoop](https://huggingface.co/dhillonv10/RNALoop). Loading a model and scoring
variants takes a few lines, shown in the model card.

_References:_ EVA — Huang et al., _Nature Machine Intelligence_ 8:1697–1717 (2026). Eco-RNA — arXiv:2610.13106.
MoEUT — Csordás et al., NeurIPS 2024. ERNIE-RNA — _Nature Communications_ 16:10076 (2025). RNU4-2 saturation
genome editing — _Nature_ 654:429–436 (2026).
