---
title: "GRAFT-6: Cherry-picking a skill out of MedGemma"
author: Vik Dhillon
pubDatetime: 2026-12-10T09:00:00-08:00
slug: graft-6-cherry-picking-a-skill-out-of-medgemma
type: feature
cover: /figures/g6_F2_medical_vs_math.webp
draft: false
takeaways:
  - "**Two skills from two donors fit in one model.** A Gemma 3 that carries MedGemma's layers 0-16 and TranslateGemma's change in layers 17-33 keeps 92% of MedGemma's medical gain and 91% of TranslateGemma's translation gain, on test sets scored once."
  - "**There is no clean cherry-pick.** No edit we found keeps the full medical gain with arithmetic intact. The best trade keeps 77% of the gain for 1 point of math on the test set, where the published merge loses 9 points."
  - "**The medical skill sits in the early MLPs, but it is not small.** About 60% of the gain fits in under 20% of the weights. Getting to 80% takes about a third of them."
description: "Moving MedGemma's medical knowledge into Gemma 3 by copying weights, with no training: how much of the gain survives, and what it costs in math."
---

**In short.** Ray Ding showed that MedGemma's medical ability can be merged into Gemma 3 with a fixed recipe and no training, by changing nearly every weight. We asked what he left open: which weights carry the skill, what the merge costs elsewhere, and whether a second donor can be added. A gradient-based blame map puts the medical gain in the MLPs of layers 0-16 and spreads the math damage over all MLPs. Copying only layers 0-16 keeps 82% of the gain from 41% of the weights. Adding TranslateGemma's change to the other half of the network gives a working two-skill composite. Every edit that helps medicine costs some arithmetic, the size target was missed, and two early results reversed when the question sets grew. All of it is measured below.

## 1. What we set out to do

GRAFT-1 to GRAFT-5 compiled small hand-written programs into a model's weights. The programs were things like counting the fruits in a list. They were useful for learning the mechanics, but nobody needs a language model to count fruit.

This post asks the next question. A fine-tuned model holds a real skill, learned from data, somewhere in its weights. Can that skill be lifted out and put into another model the way a compiled program can, with an account of what was changed and a way to undo it?

The test case is MedGemma, Google's medical fine-tune of Gemma 3. Before running anything we wrote down five features to build, each with a pass mark:

1. **Clean cherry-pick.** MedQA at least as good as the published merge, with GSM8K within 2 points of Gemma 3.
2. **Small accountable graft.** At least 80% of the medical gain from under 20% of the weights, with a ledger of every tensor changed and a bit-exact undo.
3. **Blame map.** A per-block map of where the gain and the damage come from, built from a few reads of the model and checked by at most five swaps.
4. **Composite.** One Gemma 3 with MedGemma's medical skill and TranslateGemma's translation skill, each at 80% or more of its single graft, with math at Gemma 3 level.
5. **CPU only, fully logged.**

Two of these passed, three passed in part. Section 5 has the scorecard.

## 2. Inspiration and background

The starting point is Ray Ding's [Weight-Space Programming at Scale](https://ray-invnt.github.io/blog/weight-space-programming-at-scale/). Among other things, he builds a merge of MedGemma into Gemma 3 from a short recipe: the image encoder and the MLPs of layers 0-16 are taken from MedGemma in full, and every other tensor in the language model is moved halfway. No gradients, no fitting. The merged model keeps most of MedGemma's medical score and gives back part of the arithmetic that MedGemma lost in fine-tuning.

That recipe changes nearly every weight in the model (99.4% by his count). It answers "can the skill be moved" but leaves three things open:

- Which of those weights matter? A recipe that touches everything cannot say.
- What does the merge cost on skills it was not meant to touch?
- Can skills from two different fine-tunes be combined in one model?

Before building on his result we rebuilt his merge from the recipe and checked it against the digest he published. It matches bit for bit across all 883 tensors, so the "Ray's merge" rows below are his exact artifact, not our approximation of it.

We depart from his rules in two places, and both should be read as departures. His rules allow no gradients and no closed-form fits to activations. Our blame map uses gradients to read the model, and our input filter is fitted to activation statistics. Neither trains a weight: every number that ends up in the edited model is copied from a donor or is a donor's change passed through a fixed linear filter.

## 3. How we planned to do it

**Models.** Three public 4B models: Gemma 3 (the model being edited), MedGemma and TranslateGemma (the donors). All three share an architecture with 34 layers and 3.88 billion language-model weights. Everything ran on four CPU cores with 15 GB of memory.

**Measurement.** Four yardsticks:

- _MedQA_ for medicine and _MMLU-Pro_ (non-medical subjects) for general knowledge, both scored on the answer letter.
- _GSM8K_ for arithmetic word problems, scored on a generated worked solution.
- _Translation_ from English into Swahili, Bengali and Amharic on NTREX sentences, scored with chrF, plus the share of Amharic output that is written in the right script.

Decoding is greedy throughout. This is not Ray's protocol, which uses reasoning and sampling, so our absolute numbers are not comparable with his. All comparisons here are between models run the same way.

**Practice and test.** Every decision was made on practice questions. The test questions were scored once per model at the end, after the edits were frozen.

**Three tools.**

- _A blame map._ For each question we read gradients at Gemma 3, at the halfway point, and at MedGemma, and use them to estimate how much each block's change moves the right answer. One block is the attention or the MLP of one layer, so there are 68 blocks plus the embedding and the final norm.
- _Whole-block grafts._ Copy a set of layers from MedGemma and leave everything else as Gemma 3.
- _An input-filtered graft._ Pass a donor's change through a linear filter fitted so that the change acts on inputs that look medical and is suppressed on inputs that look like math or general text.

**Working rule.** Quick checks on a few dozen questions while an idea is changing, larger sets only for edits that have settled. Section 4 shows why the larger sets were needed.

## 4. What we actually accomplished

### The blame map

![Figure F5](/figures/g6_F5_blame_map.webp)
_Figure F5. Estimated credit of each block for MedGemma's change. Blue: medical (MedQA right-answer margin). Orange: math (log-probability of Gemma 3's own correct GSM8K solutions). The shaded band is layers 0-16._

The map is clear at the coarse level. On MedQA, the MLPs of layers 0-16 carry more than the whole gain (+2.38 against a measured total of +2.12). The later MLPs sum to a loss (-0.57), attention is negative overall (-1.14), and the last layer's MLP is the single most harmful block. Ray's recipe treats MLPs 0-16 as special; the map agrees with him, from the model's own gradients.

Math looks different. The damage is small per block and spread across nearly every MLP, early and late. There is no block to leave out that would spare arithmetic. That turned out to be the central obstacle of the project.

We checked the map with five swaps, which was the budget set in feature 3.

![Figure F6](/figures/g6_F6_map_vs_swaps.webp)
_Figure F6. Five swaps. Horizontal: the map's prediction for the swapped set. Vertical: the measured change in MedQA accuracy._

The three sets the map scored positive all helped (+4.3 to +6.3 points of a possible +10). The two it scored negative did nothing measurable. So the map sorts good sets from bad ones. It does not rank within the good ones: its two hand-picked selections, predicted to beat MLPs 0-16, both came in slightly below it. The map is a coarse guide to where a skill lives. It is not a tool for choosing individual blocks.

### Whole blocks

The simplest edit that follows from the map is to copy layers 0-16 whole, attention and MLP, and leave the rest of Gemma 3 alone, embedding included. That is 41% of the language-model weights.

![Figure F7](/figures/g6_F7_window_scan.webp)
_Figure F7. Left: an eight-layer window slid across the early layers. Right: a prefix grown from the bottom._

On practice data, layers 0-16 recover MedGemma's medical score. Shorter prefixes give less, and no eight-layer window reaches the full gain. The best window is layers 2-9.

![Figure F3](/figures/g6_F3_gain_vs_weights.webp)
_Figure F3. Share of MedGemma's gain against share of weights changed. The shaded corner is the feature 2 target._

Feature 2 asked for 80% of the gain from under 20% of the weights. Layers 2-9 are 19.4% of the weights and carry 60% of the gain. Reaching 80% takes layers 0-12, about a third of the weights. The target was missed.

The accounting half of feature 2 was built for the layers 2-9 graft: a ledger listing all 104 changed tensors (755 million weights) with a hash before and after, a check that every other tensor is bit-identical to Gemma 3, and an undo that restores the original model exactly. All three checks pass.

### The input filter

Since leaving blocks out does not protect math, we tried to make the graft selective by input instead. The filter is fitted per layer from the statistics of what each layer sees on medical questions against what it sees on math and general text.

![Figure F8](/figures/g6_F8_filter_strength.webp)
_Figure F8. MLPs 0-16 with the filter at increasing strength. Left: medical score. Right: how far the model drifts from Gemma 3's own math solutions._

The filter does what it was built to do. At a light setting the medical score holds and the math drift halves. Past that, medical gain and math damage fall together. We also tried amplifying the filtered change and filtering attention as well as the MLPs. Both made things worse. One setting went forward to the test stage: MLPs 0-16, strength 0.3, called the _filtered graft_ below.

### The composite

TranslateGemma's change to Gemma 3 is small, about 1% per tensor, and the blame map says the late layers do nothing for medicine. So the composite puts the two donors in different halves of the network: MedGemma's layers 0-16, and TranslateGemma's change added to layers 17-33. On practice data the medical score matched the medical graft alone and translation matched TranslateGemma. Applying TranslateGemma's change to every layer instead cost extra math, so the split version went forward.

### Two results that reversed

![Figure F9](/figures/g6_F9_small_vs_large_samples.webp)
_Figure F9. The same edits on small and then larger practice sets._

Two things we believed at the midpoint were wrong.

- On 96 math questions the layers 0-16 graft looked 5 points better than Ray's merge, and the filtered graft looked as good as Gemma 3. On 200 questions the first gap vanished and the filtered graft was 6.5 points below Gemma 3.
- On 300 medical questions the layers 2-9 graft looked like it kept 90% of the gain, which would have passed feature 2. On 800 it kept 60%.

Both corrections are in the log on the day they happened. The lesson is that 100 questions cannot support a 5-point claim, and the test-stage numbers below should be read with their error bars for the same reason.

## 5. Performance of the graft

These are the test-set numbers. Each model was scored once.

![Figure F1](/figures/g6_F1_test_results.webp)
_Figure F1. Test results. The dashed line in each panel is unedited Gemma 3._

| Model             | Weights changed | MedQA (400) | Share of MedGemma's gain | MMLU-Pro (400) | GSM8K (200) | chrF sw / bn / am  | Amharic in right script |
| ----------------- | --------------- | ----------- | ------------------------ | -------------- | ----------- | ------------------ | ----------------------- |
| Gemma 3           | 0%              | 47.2        | 0%                       | 24.0           | 89.5        | 53.7 / 45.8 / 7.8  | 43%                     |
| MedGemma          | 100%            | 57.0        | 100%                     | 29.2           | 76.5        | 56.7 / 47.3 / 6.2  | 39%                     |
| TranslateGemma    | 100%            | not run     | not run                  | not run        | not run     | 56.6 / 48.1 / 12.9 | 68%                     |
| Ray's merge       | 99.4%           | 58.2        | 113%                     | 29.5           | 80.5        | 58.5 / 48.0 / 8.6  | 46%                     |
| Layers 0-16 graft | 41%             | 55.2        | 82%                      | 28.0           | 84.5        | 53.4 / 46.5 / 5.1  | 29%                     |
| Filtered graft    | 34%             | 54.8        | 77%                      | 28.0           | 88.5        | 53.5 / 46.4 / 6.2  | 37%                     |
| Composite         | 41% + 53%       | 56.2        | 92%                      | 29.5           | 84.0        | 57.1 / 47.8 / 11.8 | 66%                     |

One standard error is about 2.5 points on MedQA, 2.2 on MMLU-Pro and 2.2 to 3.0 on GSM8K. Differences of 2 to 3 points between edited models are inside the noise.

![Figure F2](/figures/g6_F2_medical_vs_math.webp)
_Figure F2. Medical score against math score. The shaded corner is the feature 1 target. No model is in it._

Figure F2 is the result of the project in one picture. Every edited model sits on a line running from Gemma 3 (good math, weak medicine) to MedGemma (the reverse). Ray's merge is at the medical end. The filtered graft is at the math end. Nothing reaches the corner.

**Medicine.** Ray's merge keeps the most (58.2, slightly above MedGemma itself). The layers 0-16 graft keeps 82% of the gain from 41% of the weights, and the composite keeps 92%.

**Math.** On the 200 test questions the layers 0-16 graft and the composite are 4 points above Ray's merge. We do not claim that gap. Pooled with the 200 practice questions the three are level (82.0, 81.5, 81.0 against 91.2 for Gemma 3). The filtered graft is the only edit that is clearly better on math: 87.5 pooled, about 4 points below Gemma 3 and 6 above Ray's merge.

**Translation.**

![Figure F4](/figures/g6_F4_composite_translation.webp)
_Figure F4. Translation out of English for the single grafts and the composite._

The composite recovers 91% of TranslateGemma's gain in mean chrF. Amharic is where the skill shows most clearly. Gemma 3 writes less than half of its Amharic output in the right script, the medical graft alone makes that worse (29%), and the composite brings it to 66%, level with TranslateGemma. In Swahili and Bengali the picture is less clean, because MedGemma and Ray's merge also beat Gemma 3 there without any translation donor.

**General knowledge.** Every edit, MedGemma included, scores 4 to 5.5 points above Gemma 3 on the non-medical MMLU-Pro questions. We did not expect that and have not explained it.

**Scorecard.**

| Feature                    | Verdict            | Detail                                                                                                              |
| -------------------------- | ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| 1. Clean cherry-pick       | Partial            | Filtered graft: 77% of the gain, 1 point of math on test, about 4 pooled. Full gain with math intact: not achieved. |
| 2. Small accountable graft | Partial            | Ledger, identity check and bit-exact undo pass. Size target missed: under 20% of weights gives 60% of the gain.     |
| 3. Blame map               | Pass, coarse level | Sorts helpful block sets from unhelpful ones in five swaps. Cannot rank within the helpful ones.                    |
| 4. Composite               | Pass, except math  | 92% of the medical gain, 91% of the translation gain. Math is 5.5 points below Gemma 3.                             |
| 5. CPU only, logged        | Pass               | Four cores, every step logged with its reasoning.                                                                   |

## 6. Where it breaks

- **Math cost is real and we could not remove it.** On the 200 practice questions the layers 0-16 graft gets 29 wrong that Gemma 3 got right. Ray's merge loses 24, and 15 are the same questions. Reading the outputs, these are reasoning errors, not cut-off answers or formatting.
- **Ray's merge is still the best medical model here.** Our grafts change fewer weights and say which ones. They do not beat it on MedQA.
- **The skill is not compact.** The map locates it in the early MLPs, but that is half the depth of the network. A real fine-tune does not hand over a small patch the way a compiled program does.
- **Images were not tested.** MedGemma is a multimodal model and much of its value is in reading scans. Everything here is text, and the grafts keep Gemma 3's image encoder.
- **Letter scoring is a narrow test of medicine.** MedQA by answer letter says nothing about whether the edited model reasons well in free text.
- **Sample sizes are modest.** 200 to 400 questions per test, scored once, on one model family.

The next step we would take is the math side: the damage is spread thinly over every MLP, which is exactly the pattern a per-block choice cannot fix and a better input filter might.

## Appendix: process

**Compute.** Four CPU cores and 15 GB of memory, for a model family that needs most of that just to load. The worker was killed for memory at least seven times. The fixes were to merge large tensors in chunks, drop the image encoder for text runs, cache generated answers per batch, and make every job resume from where it stopped.

**Scoring fix.** Gemma 3 opens about a third of its multiple-choice answers with a bracket, which made first-token letter scoring noisy. Prefilling the bracket fixed it, and all baselines were re-scored.

**Log.** About 35 steps, each with what was run, why, and the result, including the wrong turns in Section 4.

**Rule departures, restated.** The blame map reads gradients and the input filter is fitted to activation statistics. Ray's rules allow neither. No weight in any edited model was trained.
