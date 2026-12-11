---
title: "Handing a half-finished thought to a different model"
author: Vik Dhillon
pubDatetime: 2026-12-12T09:00:00-08:00
slug: handing-a-thought-to-a-different-model
type: plato
draft: false
takeaways:
  - "**Latent handover works across model families.** One linear map per pair lets a receiver with a different tokenizer, never shown the prompt, keep 91.6% of its own accuracy across all 42 pairs of seven models. Two controls that pass no information score 0%."
  - "**A shared space, and one fit to join.** Going through one hub keeps 95% of the pairwise result, and a model the hub never saw joins with one fit and loses about 1%."
  - "**Both models' knowledge comes through, but no free lunch.** The receiver answers 42% of facts only the sender knows, yet in none of 42 pairs does handover beat the better model alone."
description: "Seven model families, seven tokenizers: one model's hidden states, handed to another that never sees the prompt, still answer at 92% of its own accuracy."
---

_Seven model families, seven tokenizers, one linear map per model. The receiving model never sees the prompt, and still answers at 92% of its own accuracy._

![Handover between two model families](/figures/kp3_fig00_method.webp)
_Figure 0. The setup. The sender (here Mistral-7B) reads the prompt with its own tokenizer, up to 55% of its depth. We line up its tokens with the receiver's tokens through the characters they cover, translate the states with one linear map, and write them into the receiver (here Gemma-2-9B) at 55% of its depth. The receiver's input is only its start token, so everything it knows about the prompt comes through the handed-over states. Right: the shared hub. Each model has one map into a common space, and a new model joins with a single fit._

## 1. What inspired this

**Plato's Key.** Hazy Research's _Plato's Key_ showed that the "key" a model builds for a subject (its hidden state at the subject's last token) can be moved into a different model with a rotation and a scale, and the receiving model will use it as if it were its own. That is a strong hint that very different models arrange what they know in nearly the same way, up to a change of coordinates.

**Our first post** ([Nine LLMs, one key space](/posts/nine-llms-one-key-space/)) turned that pairwise trick into a single shared space. There is one map per model into a hub, instead of one per pair, and we showed we could even build it without paired data.

**Our second post** ([Inside the shared key space](/posts/inside-the-shared-key-space/)) went further, from single keys to whole sequences. A small Qwen model read a prompt and handed _all_ its hidden states into the middle of a bigger Qwen model, which finished the job. That only worked because every Qwen model cuts text into the same tokens. We ended that post with the obvious open problem: **can this work between models that don't share a tokenizer?**

**Universal Neuralese.** Around the same time, a public project (["Universal Neuralese"](https://github.com/ayan-bandyopadhyay/neuralese-swarms)) claimed latent communication between models, which pushed us to try. When we read the code, several of its comparisons were hard to interpret without the controls you'd want, such as a text baseline, a no-information floor, or a check that the plumbing is exact. So we decided to build those controls in from the start.

## 2. What we attempted

**The question.** Can model S read a prompt, hand its middle-layer hidden states to model T from a different family, and have T finish the job as if it had read the prompt itself?

We made the test deliberately strict:

- **T never sees the prompt.** Its input ids are its start token, repeated once per position, so its own lower layers compute nothing about the prompt. Everything T knows about the prompt arrives through S's translated states.
- **No neural translator.** The maps are closed-form linear fits. A small learned correction is a separate, clearly marked add-on.
- **Every pair.** We used seven families and all 42 ordered sender-receiver pairs, not a hand-picked pair.

**What would count as success:**

1. Handover gets most of T's own accuracy.
2. Two controls that carry no information about the prompt get nothing.
3. T's own saved states, fed through the same machinery, reproduce T's own answers.

We also asked three follow-up questions. Whose knowledge does the answer come from? Does one shared space work as well as per-pair maps? Can a new model join that space cheaply?

## 3. What we did

|                            |                                                                                                                                                                                  |
| -------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Models** (base versions) | Mistral-7B-v0.1, Llama-3.1-8B, Qwen2.5-7B, Gemma-2-9B, Falcon3-7B, Granite-3.1-8B, DeepSeek-LLM-7B. Seven tokenizers, widths from 3,072 to 4,096, 28 to 42 layers.               |
| **Task**                   | CounterFact facts ("The mother tongue of Danielle Darrieux is" → "French"), split by subject: 4,000 prompts to fit the maps, 600 to choose settings, 3,000 to test.              |
| **Metric**                 | First-token accuracy, reported as **retention**: handover accuracy as a share of the receiver's accuracy when it reads the text itself. Intervals are 95% bootstraps over facts. |
| **Hardware**               | One MacBook (M4, 128 GB). About 16 hours end to end.                                                                                                                             |

The receivers' own test accuracy ranges from 16.4% (Falcon) to 24.5% (Llama), with a mean of 20.9%. These are base models answering open-ended facts with a single token, so the absolute numbers are low. What matters is the ratio.

## 4. How we did it

**Step 1: line up the tokens through characters.** Mistral splits "Danielle" into _Daniel + le_; Gemma keeps it whole. Every tokenizer can report which characters each token covers. For each of the receiver's tokens, we take the sender's state at the token that covers the same last character. We also tried averaging all the sender's tokens since the receiver's previous token; it made no difference (Figure 5). The last position of the prompt, where the answer is predicted, always lines up exactly.

**Step 2: translate with one linear map.** For each pair, we fitted a map from the sender's states to the receiver's states at the matching positions, on about 28,000 aligned token states from the 4,000 fitting prompts. We tried two kinds:

- **Rotation + scale**, the map from Plato's Key.
- **Least squares** (ridge regression), with the regularization chosen on held-out states.

**Step 3: write the states into the receiver.** We overwrite the receiver's states at one layer with the translated ones and let its remaining layers run. The receiver's start position gets its own start state. We tried handing over at 25%, 40% and 55% of each model's depth, chose 55% on the validation facts, and used that one setting for every pair.

**Step 4: the shared hub.** We built a common space by generalized Procrustes over all seven models, at the ends of words, which are the same characters for every tokenizer. That gives about 19,700 matched points per model, in 3,072 dimensions. Each model then has one map into the hub and one out of it, so handing over from A to B is "A into hub, hub out to B": 7 models need 14 maps instead of 42.

**Step 5: a new model.** For each model in turn, we rebuilt the hub without it, then attached it with one fit and measured every handover to and from it.

**Step 6: a learned correction (add-on).** For four pairs, we trained a small correction on top of the closed-form map: a low-rank map, rank 64. It is trained through the frozen receiver to match the receiver's own next-token predictions.

**Controls.**

- **Ceiling:** the receiver reads the text itself.
- **Floor 1:** every position gets the receiver's average state. The receiver learns only how long the prompt is.
- **Floor 2:** a random rotation with the right scale and centres, a map of the same shape that was never fitted.
- **Sanity check:** the receiver's own saved states, fed through the same hook, must reproduce its own answers.
- **Sender alone:** just ask the sender.
- **Whose knowledge:** accuracy on facts only the sender knows, and on facts only the receiver knows.

## 5. Results

### 5.1 The handover works, across every pair

**One-line answer:** a different model family finishes the job from translated states at **91.6% [89.1, 93.9]** of its own accuracy. With no information passed, it gets **0%**.

![Headline](/figures/kp3_fig01_headline.webp)
_Figure 1. Retention by condition, as a share of the receiver's accuracy when reading the text. Mean over 42 pairs and 3,000 test facts. Lines are 95% intervals._

- With the pairwise least-squares map, handover gets 19.2% against the receivers' 20.9% reading the text.
- Rotation + scale, the map from Plato's Key, gets 88.6%.
- Both floors get 0.0%. With the average state, the receiver agrees with its own answer 0.1% of the time. With handover, it agrees 75% of the time.
- The gap between the receiver's answer distribution and its own (KL divergence) is 0.38 with handover and about 5 with the floors.

![Every pair](/figures/kp3_fig02_pairs.webp)
_Figure 2. Every sender (rows) and receiver (columns). Left: pairwise maps. Right: through the shared hub._

- The weakest pair is Falcon → Llama at 70%. The strongest is Llama → Falcon at 111%.
- Every row is far above the floors.
- Falcon's column is above 100% for every sender. Falcon is the weakest model on its own (16.4%), so being handed a stronger model's states makes it better than it is reading the text. That is the first hint of the next section.

**Conclusion:** handing over hidden states between model families with different tokenizers works, with nothing more than character alignment and a linear map.

### 5.2 Whose knowledge comes through

**One-line answer:** both models'. The receiver answers 42% of the facts only the sender knows, and 39% of the facts only it knows.

![Whose knowledge](/figures/kp3_fig03_knowledge.webp)
_Figure 3. Left: handover accuracy, split by which model answers the fact correctly on its own (pooled over 42 pairs). Right: each model averaged over its six partners, as sender and as receiver, ordered from weakest to strongest._

We split the test facts by who knows them on their own:

| Who knows the fact | Facts  | Handover gets it right               |
| ------------------ | ------ | ------------------------------------ |
| Both models        | 19,614 | **85%**                              |
| Only the sender    | 6,762  | **42%** (the receiver alone gets 0%) |
| Only the receiver  | 6,762  | **39%** (the sender alone gets 0%)   |
| Neither            | 92,862 | 2%                                   |

So the receiver is not just echoing the sender, and it is not ignoring the sender. At 55% depth, the sender has already pulled up part of the answer, and the receiver's remaining layers can still add what it knows itself.

The right panel shows the same thing through model strength:

- **As a sender**, a model's retention tracks how good it is on its own (correlation +0.94): from Llama (102%) down to Falcon (75%).
- **As a receiver**, the pattern flips (−0.92): weak models gain from strong senders, and strong models lose a little from weak ones.

**Conclusion:** handover carries knowledge, not only the prompt. The answer is a blend of what both models know.

### 5.3 One shared space, and plugging in a new model

**One-line answer:** one map per model costs about 5% relative to per-pair maps. A model the hub never saw joins with one fit and loses about 1%.

![Hub](/figures/kp3_fig04_hub.webp)
_Figure 4. Left: every pair, through the hub against the pair's own map. Right: ratios of correct answers, with 95% intervals._

- **Through the hub vs per-pair maps:** 95.0% [94.0, 96.0] with least squares, and 96.8% [95.9, 97.5] with rotation + scale. For this, 7 models need 14 maps instead of 42.
- **New sender:** a model left out of the hub and attached with one fit keeps 99.2% [98.9, 99.5] of the full hub's accuracy when it sends.
- **New receiver:** 98.5% [98.1, 99.0] when it receives.
- In absolute terms, the hub gets 87.1% of the receivers' own accuracy, and a newly attached model gets 86.4% as a sender and 85.8% as a receiver.

**Conclusion:** the "one key space" result from the first post carries over from single keys to whole sequences, across tokenizers. Adding a model is a single fit, and it can then hand over to and receive from every other model.

### 5.4 Diagnostics: is the machinery doing what we think?

**One-line answer:** yes. The hook reproduces each model's own run to within 1 answer in 600, the handover depth matters, and the maps are far from perfect yet good enough.

![Diagnostics](/figures/kp3_fig05_diagnostics.webp)
_Figure 5. Top left: sanity check. Top right: validation retention by handover depth, map and alignment. Bottom left: how much of the receiver's state the maps predict. Bottom right: hub map quality per model, in the hub and attached later._

- **Sanity check (top left).** Feeding each model's own saved states through the same hook, with only start tokens as input, reproduces its own answers on 99.8% to 100% of validation facts, at all three depths. The worst case is 1 disagreement in 600, from 16-bit rounding. So the handover machinery itself loses nothing, and every gap we report comes from translation.
- **Depth (top right).** Handing over later works better: retention rises from 78% (least squares at 25% depth) to 89% (at 55%). Early on, rotation beats least squares; later, least squares wins. The two alignment rules are indistinguishable.
- **Map fit (bottom left).** The least-squares maps predict only 57% to 63% of the variance in the receiver's states, and rotation + scale only 30% to 38%. Yet the receiver still recovers about 90% of its accuracy. Much of what the maps miss doesn't matter for the answer.
- **Hub fit (bottom right).** Each model's map into the hub predicts 84% to 91% of the hub coordinates. A model attached after the hub was built loses 3 to 5 points going in, and 5 to 9 points coming out.

**Conclusion:** the results are not an artifact of the plumbing, and the choices we made (depth, map type) were made on validation facts, not on the test set.

### 5.5 Limits: no free lunch, and a learned correction

**One-line answer:** handover never beats the better of the two models answering alone. A small learned correction closes the remaining gap in two of four pairs.

![Limits](/figures/kp3_fig06_limits.webp)
_Figure 6. Left: handover accuracy for every pair against the better of the two models on its own (circles) and against their average (squares). Right: four pairs with a rank-64 correction trained through the frozen receiver._

- **No free lunch.** In 0 of 42 pairs does handover beat the better of the two models answering on their own. On average it is 1.8 points below the _average_ of the two. The blend of knowledge from 5.2 is real, but the handover also loses some of each model's own.
- **Learned correction.** On top of the closed-form map:

| Pair            | Closed-form map | + learned correction | Receiver reads the text |
| --------------- | --------------- | -------------------- | ----------------------- |
| Mistral → Llama | 22.8%           | **24.4%**            | 24.5%                   |
| Gemma → Qwen    | 17.5%           | **19.2%**            | 19.2%                   |
| Llama → Mistral | 23.4%           | 23.4%                | 22.6%                   |
| Qwen → Gemma    | 19.4%           | 19.7%                | 21.4%                   |

The correction fully closes the gap for Mistral → Llama and Gemma → Qwen. Llama → Mistral already beat Mistral's own accuracy without it. Qwen → Gemma barely moved. Each test number is ±1.5 points (95%), and each pair is a single training run, so treat this as suggestive.

**Conclusion:** handover is a way for models to communicate without text, at close to the receiver's own quality. It is not a way to get more than either model knows.

## 6. How this relates to other work

- **Plato's Key** (Hazy Research): single subject keys moved between models with rotation and scale. We start from their map and extend it to whole sequences, across tokenizers.
- **The Platonic Representation Hypothesis** (Huh et al., 2024): the broader claim that models converge on similar representations. Our results are one concrete, operational test of it.
- **Model stitching** (Lenc & Vedaldi, 2015; Bansal et al., 2021) and **transferring features between language models with affine maps** (Chen et al., 2025): these stitch models with the same tokenizer, mostly within a family.
- **Cache-to-Cache** (Fu et al., ICLR 2026) is the closest work. It passes one model's KV cache into another model, including across tokenizers. It lines up tokens by decoding each receiver token to text and re-encoding it with the sender's tokenizer, and it trains a neural fuser. In C2C the receiver still reads the prompt, and the sender's cache is added on top of its own. That setup, with training, does beat single models.

  Ours differs in four ways: the maps are closed-form, the receiver gets no text at all, it all runs through one shared space a new model can join with a single fit, and every result comes with explicit floors, a sanity check and a "whose knowledge" analysis. The two approaches answer different questions. C2C asks how much a second model can add. We ask whether a model can run on a different model's thoughts alone.

- **CacheFuse** (Khare, 2026): a training-free blend of two models' caches. It needs the same tokenizer and the same cache shape. It reports that fully replacing the receiver's cache collapses to near chance in most pairs; we find that full replacement works across families once the states are translated.
- **Cross-tokenizer distillation** (ALM; Minixhofer et al., 2025) aligns text chunks across tokenizers to match likelihoods. That is the same alignment problem, used for training rather than at run time.

## 7. What this does not show

- **One kind of task.** Everything here is single-token answers to factual prompts. We planned a second test on Wikipedia text, comparing the receiver's next-token predictions at every position, but it did not run because of a library version conflict on our machine. Whether handover holds up for free text, longer prompts, reasoning or generation is open.
- **Base models, 7 to 9B, one size class.** We have not tested instruction-tuned models, very different sizes, or other architectures.
- **No speed-up.** At 55% depth, a handover costs about as much compute as the receiver reading the text itself (0.7× to 1.9× per pair). The point is communication, not saving compute.
- **First-token accuracy.** This is a narrow measure. Agreement with the receiver's own answer (75%) and the KL divergence (0.38) say the answer distribution is close, but not identical.
- **The learned correction** was tried on 4 pairs, with one run each.

## 8. What's next

1. **Generation and longer contexts:** let the receiver keep writing after a handover, and score whole answers rather than the first token.
2. **Earlier handovers that save compute**, especially from small senders into large receivers, now that we know depth matters.
3. **Combining models on purpose.** Section 5.2 shows the blend happens; the next step is to make it add up, so that a handover beats the better model rather than landing between the two.
4. **The full matrix through the hub** with dozens of models, including instruction-tuned and code models, using one fit per new model.

## Thanks

To Hazy Research for _Plato's Key_, which started all of this. To the authors of Cache-to-Cache and CacheFuse, whose work helped us place ours. And to the Universal Neuralese project, for pushing us to try this with proper controls.
