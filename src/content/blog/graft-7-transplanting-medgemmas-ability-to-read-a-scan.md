---
title: "GRAFT-7: Transplanting MedGemma's ability to read a scan"
author: Vik Dhillon
pubDatetime: 2026-12-14T09:00:00-08:00
slug: graft-7-transplanting-medgemmas-ability-to-read-a-scan
type: feature
cover: /figures/g7_F2_transplant_performance.webp
draft: false
takeaways:
  - "The transplant works. Copying MedGemma's image encoder, projector and language-model layers 0-16 into Gemma 3 takes radiology accuracy from 52.2% to 81.3%, equal to MedGemma, and no part works alone."
  - "No single set of weights is both clean and useful. Without an image the transplant costs 5 points on arithmetic, and every weight-only attempt was either clean with no gain or useful with the math drift."
  - "A switch is clean. Using MedGemma's layers 0-16 only from the first image onward reaches 80.1% on radiology and leaves prompts without an image identical to Gemma 3, but math asked next to a photo still drifts."
description: "Copying MedGemma's radiology skill into Gemma 3 with no training, and a switch that keeps text-only behaviour unchanged."
---

All runs on a 4-core cloud CPU, no GPU. No training of weights.

## Summary

|                                                       | Gemma 3 | Switch, attention only for text | Switch         | Transplant | MedGemma |
| ----------------------------------------------------- | ------- | ------------------------------- | -------------- | ---------- | -------- |
| Radiology, VQA-RAD test (251, each scored once)       | 52.2    | 69.7                            | 80.1           | 81.3       | 81.3     |
| Everyday photos, POPE (200)                           | 84.0    | 83.5                            | 82.0           | 83.0       | 83.5     |
| Math probe, no image (48 problems)                    | −0.0325 | −0.0325                         | −0.0325        | −0.0962    | –        |
| Math probe, photo in prompt (40), change from Gemma 3 | 0       | −0.016 ± 0.005                  | −0.048 ± 0.008 | not run    | –        |

Yes/no questions throughout, so chance is 50%. The math probe is the log-probability per token that a model gives to Gemma 3's own correct GSM8K solutions; it is not an accuracy.

## Part 1: where the skill lives

![Figure F1](/figures/g7_F1_which_parts.webp)

Practice questions (200). The eye and nerve alone give nothing (54.0 against 57.5 for Gemma 3). The brain layers alone give about half the gain (66.5), and the whole brain gives no more than layers 0-16 (67.0). All three parts together match MedGemma (75.0 against 74.0).

MedGemma's eye differs from Gemma 3's by 104% in relative weight change, so it is effectively a different encoder. The nerve differs by 51%.

## Part 2: the transplant

MedGemma's eye, nerve and brain layers 0-16, copied into Gemma 3: 437 eye tensors (417 million weights), 2 nerve tensors (3 million), 221 brain tensors (1,605 million), 47% of the model. Undo restores Gemma 3 bit for bit.

![Figure F2](/figures/g7_F2_transplant_performance.webp)

| Model                                                                    | Radiology test (251)       | Everyday photos (200) |
| ------------------------------------------------------------------------ | -------------------------- | --------------------- |
| Gemma 3                                                                  | 52.2                       | 84.0                  |
| Eye + nerve only                                                         | not run (54.0 on practice) | 50.0                  |
| Brain layers 0-16 only                                                   | 67.7                       | not run               |
| Transplant                                                               | 81.3                       | 83.0                  |
| Three-skill composite (transplant + TranslateGemma change, layers 17-33) | 81.3                       | 82.0                  |
| MedGemma                                                                 | 81.3                       | 83.5                  |

Paired differences on the radiology test, in points with one standard error:

- transplant minus MedGemma: 0.0 ± 1.1
- transplant minus Gemma 3: +29.1 ± 4.1
- brain layers alone minus Gemma 3: +15.5 ± 4.6
- eye and nerve added on top of brain layers: +13.5 ± 2.8
- composite minus transplant: 0.0 ± 0.8

### Yes bias

![Figure F3](/figures/g7_F3_yes_bias.webp)

Gemma 3 answers yes to 67% of radiology test questions; 47% are truly yes. Every graft that includes brain layers 0-16 removes the bias. The bias is not the whole gain: a threshold-free score (AUC, practice) goes from 0.636 for Gemma 3 to 0.830 for the transplant.

### A small-sample result that did not hold

![Figure F4](/figures/g7_F4_small_vs_large.webp)

On 60 questions the eye and nerve alone looked 10 points better than Gemma 3. On 200 they were 3.5 points worse.

## Part 3: side effects of the transplant

![Figure F5](/figures/g7_F5_side_effects.webp)

| Ability                      | Change from Gemma 3 | Source                     |
| ---------------------------- | ------------------- | -------------------------- |
| Radiology images             | +29.1 ± 4.1         | measured on the transplant |
| Everyday photos              | −1.0 ± 2.5          | measured on the transplant |
| Medical text (MedQA test)    | +8.0 ± 2.7          | GRAFT-6 layers 0-16 graft  |
| General knowledge (MMLU-Pro) | +4.0 ± 1.8          | GRAFT-6 layers 0-16 graft  |
| Arithmetic (GSM8K test)      | −5.0 ± 2.7          | GRAFT-6 layers 0-16 graft  |

The text rows are carried over because the transplant's text outputs are exactly equal to the GRAFT-6 graft on three probe prompts: without an image the eye and nerve are never used. Pooled over 400 math questions in GRAFT-6 the cost was 9 points.

## Part 4: trying to transplant it cleanly

### Where the gain sits, position by position

![Figure F6](/figures/g7_F6_where_gain_sits.webp)

Here MedGemma's layers are used only at chosen token positions (practice, 200). Image positions alone: 60.5. Adding MedGemma's attention at text positions: 70.0. Adding all of layers 2-16 at text positions: 75.0, the full transplant. Text positions do not need the change in layers 0-7 (74.5 with layers 8-16 only).

The math drift comes from the same place: layers 8-16 at text positions (probe −0.0912), mostly their MLPs (−0.0822; attention only −0.0515).

### Weight-only edits

![Figure F7](/figures/g7_F7_weight_only_frontier.webp)

| Attempt                                                                         | Radiology practice | Text-only math probe | Verdict                                                |
| ------------------------------------------------------------------------------- | ------------------ | -------------------- | ------------------------------------------------------ |
| MedGemma eye + nerve only                                                       | 54.0               | −0.0325              | clean, no gain                                         |
| Eye + a nerve refitted to Gemma 3's token space                                 | 56.5               | −0.0325              | clean, no gain (fit explains 18% of held-out variance) |
| Eye + nerve + attention of layers 0-16                                          | 60.0               | −0.0577              | small gain, leaks                                      |
| Eye + nerve + GRAFT-6 filtered graft                                            | 67.0               | −0.065               | gain, leaks                                            |
| Image-vs-text filter, λ=1                                                       | 69.0               | −0.0930              | gain, leaks almost fully                               |
| Image-token filter, $\lambda=100$ (100 questions; Gemma 3 scores 51.0 on these) | 57.0               | −0.0335              | nearly clean, a third of the image-position gain       |
| Strictest filter, $\lambda=10^6$                                                | 54.0               | −0.0326              | clean, no gain                                         |
| "Text looks at image" projection (100 questions)                                | 51.0               | −0.0503              | worse on both                                          |

The filters are closed-form fits to activation statistics, the same departure from Ray's rules as in GRAFT-6.

Why none works: the gain needs MedGemma's weights at ordinary text positions once an image is present, and the drift comes from those same weights on the same kind of input. A fixed linear map cannot treat "text after an image" differently from "text with no image".

### The switch

Gemma 3's weights, plus MedGemma's eye, nerve and a second copy of brain layers 0-16. Each token position uses the second copy if it is at or after the first image in the prompt. This is a rule applied while the model runs, not one set of weights, and it stores 1.6 billion extra numbers.

![Figure F8](/figures/g7_F8_switch_performance.webp)

- Radiology test: 80.1. Switch minus Gemma 3 +27.9 ± 4.0; switch minus transplant −1.2 ± 1.3.
- Everyday photos: 82.0. Switch minus Gemma 3 −2.0 ± 2.7.
- Text only: the largest per-problem difference from Gemma 3 on the math probe is exactly 0. The GRAFT-6 text costs do not apply to prompts without an image. GSM8K itself was not rerun.

![Figure F9](/figures/g7_F9_switch_math_side_effect.webp)

What remains: math asked next to a photo shifts by −0.048 on the probe, about as much as under the transplant. A narrower switch, where text after the image gets only MedGemma's attention and not its MLPs, cuts that to −0.016 and keeps about 60% of the radiology gain (69.7 on the test; +17.5 ± 3.8 over Gemma 3).

## Scorecard against the pass marks

1. Swap table: six of eight combinations at 200 questions, all eight at 60.
2. Location: met at the level of parts and token positions. No blame map inside the eye.
3. Smallest transplant with arithmetic within 2 points of Gemma 3: not met as a weight edit. Met for prompts without an image by the switch, which is not a weight edit.
4. Three-skill composite: image results in; text results carried over from GRAFT-6, not rerun on these exact weights.
5. Cloud CPU only, fully logged: met.

## Limits

- Only yes/no answers are scored. One medical image set, radiology only; one everyday-photo set.
- MedGemma's model card lists VQA-RAD among its datasets, so its score may include recall.
- 200 to 251 questions per run, so differences under about 5 points are within noise; some weight-only attempts were scored on 100.
- The math side-effect numbers for the switch are a log-probability probe. No GSM8K accuracy run with an image in the prompt.
- The switch triggers on any image, not only medical ones.
