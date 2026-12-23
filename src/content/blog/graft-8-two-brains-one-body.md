---
title: "GRAFT-8: Two brains, one body"
author: Vik Dhillon
pubDatetime: 2026-12-23T09:00:00-08:00
slug: graft-8-two-brains-one-body
type: feature
cover: /figures/g8_F2_scorecard.webp
draft: false
takeaways:
  - "The network can make the choice itself. One added attention head, with weights written down from a single direction, tells every position whether an image came earlier, and gating MedGemma's layers with it reproduces the GRAFT-7 switch from inside the network."
  - "Keeping both image encoders makes the model scan-aware. Photos go through Gemma 3 untouched, scans go through MedGemma, and radiology reaches 79.7% on the test set against Gemma 3's 52.2%."
  - "A topic gate removes the leftover cost. After a scan, a direction at layer 8 opens MedGemma for radiology questions and keeps it shut for math, so GSM8K with a scan in the prompt returns to 85.0% against Gemma 3's 87.5% (within noise)."
description: "Letting Gemma 3 decide for itself when to use MedGemma's layers: for scans only, and only when the text is about the scan."
---

All runs on a 4-core cloud CPU, no GPU. No training of weights: every added part is written down in closed form from activations, the same stated departure from Ray's rules as in GRAFT-6 and GRAFT-7. The plan and its pass marks were fixed before any result was seen.

## What we wanted

GRAFT-7's switch gave Gemma 3 MedGemma's radiology skill (52.2% to 80.1% on held-out questions) while leaving text-only prompts exactly unchanged. But the switch was a rule written outside the network. It read token ids and turned MedGemma's layers on from the first image onward.

GRAFT-8 asks three things of the network itself:

1. Can it make that choice from its own hidden states?
2. Can it make the choice for scans only, and leave everyday photos to Gemma 3?
3. Can it avoid the cost the switch left behind, when the text after a scan is not about the scan?

## Summary

|                                                   | Gemma 3   | GRAFT-7 switch | H2: two eyes + head    | H3: + topic gate                  | MedGemma |
| ------------------------------------------------- | --------- | -------------- | ---------------------- | --------------------------------- | -------- |
| Radiology, VQA-RAD test (251, each scored once)   | 52.2      | 80.1           | 79.7                   | **77.3**                          | 81.3     |
| Everyday photos, POPE (200)                       | 84.0      | 82.0           | 84.0                   | **84.0** (margins identical)      | 83.5     |
| MedQA / MMLU-Pro (100 each, letters)              | 46 / 27   | –              | 46 / 27 (identical)    | gate shut, as H2                  | –        |
| GSM8K written out, no image (20)                  | 70.0      | –              | 70.0, identical text   | gate shut, as H2                  | –        |
| GSM8K written out, photo in prompt (20)           | 80.0      | –              | 80.0, identical text   | gate shut, as H2                  | –        |
| GSM8K written out, scan in prompt                 | 87.5 (80) | –              | 72.5 (40; −10.0 ± 7.0) | **85.0** (80; −2.5 ± 3.1)         | –        |
| Math probe, no image / photo, change from Gemma 3 | 0 / 0     | 0 / −0.048     | 0 / 0                  | **0 / 0** (identical per problem) | –        |
| Math probe, scan in prompt, change from Gemma 3   | 0         | –              | −0.043 ± 0.008         | **+0.013 ± 0.002**                | –        |

Radiology and photo questions are yes/no, so chance is 50%. The math probe is the mean log-probability per token a model gives to Gemma 3's own correct GSM8K solutions (48 problems, 40 with an image). GSM8K answers are greedy, at most 512 new tokens. Scan rows are paired with Gemma 3 on the same problems and scans; H2 was run on problems 1-40, where Gemma 3 scored 82.5. "Gate shut, as H2" means H3 differs from H2 only in text after a scan. Without a scan, both are exactly Gemma 3.

![Figure F2](/figures/g8_F2_scorecard.webp)
_Scorecard for Gemma 3, the GRAFT-7 switch, H2, H3 and MedGemma._

## Part 1: can Gemma 3 tell that an image came earlier?

The most direct idea is to look for the signal already inside Gemma 3. Hidden states (input to layers 0, 2, …, 16) were collected for 428 texts, each run with and without an image, and one direction per layer was fitted in closed form (ridge LDA) on 60% of the texts.

![Figure F1](/figures/g8_F1_detector.webp)
_How well a direction in Gemma 3's hidden state detects that an image came earlier, by layer._

On held-out text positions the direction is useless at layer 0, where no attention has run yet, and reaches 97.0% at layer 12. Between layers 2 and 16 it reads 92-97%. It fails where it matters most: long text far from the image (MMLU 0.91 at layer 12, 0.80 at layer 8).

Gating MedGemma's layers with these directions (route A) made it worse. The gates were mushy (0.4-0.8) after the image, and reached 1.0 on text-only prompts. Once a partial gate changes a layer's output, the next layers' states leave the conditions the directions were fitted in. Route A scored 64.5% on radiology practice (the built head below gets 74.5, Gemma 3 57.5) and moved the math probe on prompts with no image at all from −0.0325 to −0.049. A direction found in Gemma 3's hidden state is not good enough to gate with.

## Part 2: a built head

Image tokens themselves are trivial to spot. At layer 0, one mean-difference direction puts every image token above 404 and every text token below 123. One attention head turns that into "an image came at or before this position":

- The query is constant, the key is that layer-0 score times 10, and the value is 1 for image tokens and 0 otherwise, plus a sink with score 0.
- The output at position $i$ is the softmax-weighted mean of the values over positions up to $i$. It is about 1 once any image token is in view, and it does not fade with distance, because the image tokens' keys dominate the softmax. The largest value seen on text-only prompts was $1.5 \times 10^{-14}$.

All of MedGemma's layers 0-16 are gated by this head: each wrapped module outputs Gemma 3's result plus $g$ times the difference between MedGemma's result and Gemma 3's. When $g$ is below $10^{-4}$ the MedGemma copy is not run at all, so the output is exactly Gemma 3's.

This version (H) reproduced the switch from inside the network. Radiology practice scored 74.5 against the switch's 75.0, POPE 82.5 against 82.0, text-only prompts were identical per problem, and it even reproduced the switch's photo side effect (probe −0.112 against −0.113).

## Part 3: scans only, with two eyes

A photo still went through MedGemma's layers in that version, and that is the side effect we wanted to remove. A second direction at layer 0 separates scan image tokens from photo image tokens (99.5% of held-out tokens). Making the head fire on scans only was not enough, though. A photo still went through MedGemma's image encoder, and POPE fell to 51%. GRAFT-7 had already shown that MedGemma's eye is effectively a different encoder (104% relative weight change).

So H2 keeps both eyes.

![Figure F4](/figures/g8_F4_scan_or_photo.webp)
_One direction at layer 0 separates held-out scans from everyday photos. The gate opens above 0.5._

Both encoders look at every image. The scan readout over MedGemma's image tokens gives one decision per image, sharpened by one neuron, $\sigma(40(r - 0.5))$. That decision picks which eye's output enters the brain and scales the head. A photo goes through Gemma 3's eye and opens nothing. A scan goes through MedGemma's eye and opens layers 0-16. In every scored run the gate opened on all 451 scans and on none of the 200 photos.

H2 is Gemma 3 for text and photos, with the same answers, the same margins and the same generated text word for word. On scans it is MedGemma-level: 79.7% on the radiology test, scored once. Paired, H2 beats Gemma 3 by 27.5 ± 4.1 points, trails the GRAFT-7 switch by 0.4 ± 1.3 and trails MedGemma by 1.6 ± 1.8.

## Part 4: the cost H2 leaves, and narrowing it

One cost remains. With a scan in the prompt and a math question after it, H2 shifts the probe by −0.043 ± 0.008 and loses 10.0 ± 7.0 GSM8K points (40 problems). Image tokens of a scan always keep MedGemma's layers 0-16, so the variants below differ only in what the text after the scan gets.

![Figure F3](/figures/g8_F3_narrowing.webp)
_Radiology practice accuracy and math-probe change for each way of narrowing what text after a scan receives._

| Text after a scan gets                                   | Radiology practice (200) | Math probe next to a scan, change |
| -------------------------------------------------------- | ------------------------ | --------------------------------- |
| layers 0-16, all parts (H2)                              | 74.5                     | −0.043                            |
| layers 8-16, all parts (H2_t8)                           | 75.5                     | −0.028                            |
| attention only, layers 0-16                              | 68.0                     | −0.010                            |
| attention only, layers 8-16                              | 67.0                     | −0.0005                           |
| layers 8-16, only where the text is about the image (H3) | **75.5**                 | **+0.013**                        |
| nothing (Gemma 3)                                        | 57.5                     | 0                                 |

Cutting MedGemma's parts by layer or by kind is a trade-off, because the parts that answer a radiology question after the image are mostly the parts that cost math. H2_t8, picked by a rule fixed in advance, scored 77.7 on the radiology test and 75.0 on GSM8K with a scan (−7.5 ± 5.5), both within noise of H2. Cutting by what the text is turns out not to be a trade-off.

## Part 5: is this text about the image?

![Figure F6](/figures/g8_F6_topic_gate.webp)
_Share of tokens after a scan where the topic gate is open or shut, by kind of text._

In H2_t8, text positions use only Gemma 3 in layers 0-7. So the input to layer 8 at a text position does not depend on any text gate, and a decision read there cannot feed back into itself. The route-A failure cannot happen.

One direction at that point, fitted in closed form on 270 texts that each follow a radiology image, gives a gate $\sigma(8(\text{score} - b)/s)$. The fitting texts were 120 radiology questions, 50 math questions with Gemma 3's own solutions, 50 MedQA and 50 MMLU, with no image or question from any scored set and none of the probe's solutions. At text positions after a scan, layers 8-16 use MedGemma with gate equal to head times topic, and image tokens keep it as before.

On held-out texts the gate is open on 99.3% of radiology-question tokens and at the answer position of all 46 questions. It is shut on 99.96% of math solution tokens and at the answer position of all 62 math, MedQA and MMLU prompts.

![Figure F5](/figures/g8_F5_gsm8k_generated.webp)
_GSM8K answers written out: change from Gemma 3 with no image, a photo, and a scan, for each variant._

H3 is the final model:

- Radiology practice is 75.5, the same as H2_t8. On the radiology test, scored once, it gets 77.3: +25.1 ± 4.1 over Gemma 3, one question behind H2_t8, and 2.4 ± 2.1 behind H2.
- GSM8K written out with a scan, 80 problems, gives 85.0 against Gemma 3's 87.5 (−2.5 ± 3.1). On problems 1-40, where H2 lost 10 points, H3 is 2.5 above Gemma 3 and 12.5 ± 7.3 above H2.
- The math probe next to a scan moves by +0.013 ± 0.002, slightly better than Gemma 3. The math text runs on Gemma 3 alone but sees the scan through MedGemma's eye, which seems to unsettle it less than Gemma 3's own view of a scan.
- POPE is 84.0, and the no-image and photo probes are identical to Gemma 3.

## Pass marks

Fixed before any result, for phases 1-6:

1. Detector at least 95% held-out, no category below 90%: not met as a set of layers (met at layer 12 alone). Answered instead by the built head.
2. Gated model keeps at least 90% of the switch's radiology gain on the test (+25.1 or more): met by H2, +27.5 ± 4.1 (99%).
3. Text-only GSM8K within 1 point of Gemma 3: met with zero difference, generated text identical on 20 of 20.
4. Math with a photo no worse than −0.016 on the probe: met, 0.000, generated text identical on 20 of 20.
5. Everything logged: met.

Phase 7 (H3) was added later, with its own pass marks fixed before it ran:

1. Radiology test at least 90% of the switch's gain: met, exactly at the line. Gemma 3 gets 131 right, the switch 201 (+70), H3 194 (+63, 90.0%).
2. GSM8K with a scan, 80 problems, H3 minus Gemma 3 at least −2.5: met, exactly at the line (−2.5 ± 3.1).
3. Math probe next to a scan at least −0.010: met, +0.013 ± 0.002.
4. No image and photo unchanged: met, identical per problem on the probe, POPE margins identical.

## What it costs to carry

Gemma 3 is 4.3 billion numbers. On top of it sit a second copy of MedGemma's layers 0-16 (1.6 billion), a second eye and nerve (0.42 billion), and the head and topic gate (three directions of 2,560 numbers and a handful of constants). Text-only and photo prompts run at Gemma 3's speed. A scan doubles the work in layers 0-16 for the image, and in layers 8-16 for text about it.

## Limits

- Images are yes/no answers only, with one radiology set (VQA-RAD) and one photo set (POPE).
- MedGemma's model card lists VQA-RAD among its datasets, so its scores and the grafted models' may include recall.
- Each image run has 200-251 questions, and differences under about 5 points are within noise. GSM8K generation is 20-80 problems per condition and capped at 512 tokens, so its absolute numbers are below a full-length run. Comparisons are paired.
- H3 meets two of its pass marks exactly at the line. It gives up about 2.4 radiology points against H2 (within noise) to remove the math cost.
- The topic gate was fitted on four kinds of text after a scan. Other text (a medical question that refers to the image indirectly, a long report, a second image) is untested. One image per prompt throughout.
- The head and the topic gate's placement are written down, not found. GRAFT-8 shows a network can carry the switch, not that Gemma 3 already has it. The topic direction itself is found in Gemma 3's states.
- The weight-file mapping (phase 5c) changed only where the weights sit in memory. The first radiology margins and a generated answer were checked equal before and after.
