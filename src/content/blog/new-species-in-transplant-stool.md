---
title: "New species in transplant stool"
author: Vik Dhillon
pubDatetime: 2026-12-08T09:00:00-08:00
slug: new-species-in-transplant-stool
type: note
draft: false
takeaways:
  - "**Five candidate new species.** From 60 assembled stool metagenomes, 6 bins passed every check, all Lachnospiraceae."
  - "**Two appear after engraftment.** In patient 653, species E and D are undetectable on days -6 and +18, then present on days +22 and +26."
  - "**Genome-only inference.** These are not formal species descriptions, and nothing links them to a clinical outcome."
description: "Five candidate undescribed gut bacteria assembled from 60 stem cell transplant stool metagenomes, two of them appearing after engraftment."
---

![How close each genome is to its nearest known relative](/figures/hsct_h00_nearest_relative.webp)

## Summary

We looked for bacterial species that have no genome in any public catalogue, in stool from patients who received an allogeneic hematopoietic stem cell transplant (HSCT). These patients are an unusual gut ecosystem. Conditioning chemotherapy and broad-spectrum antibiotics remove most of the normal community within days, and what regrows is not always what was there before.

- We assembled 60 stool metagenomes (30 from before transplant, 27 from day +10 or later, 3 in between) and recovered 2,688 genome bins. 1,041 bins were complete and clean enough to score, and 1,029 of them match a species that already has a genome.
- **6 bins passed every check we ran, and they represent 5 distinct candidate new species.** All are Lachnospiraceae, a large family of gut Clostridia. Three came from pre-transplant stool (species A to C) and two from stool taken 22 and 26 days after transplant in a single patient (species D and E).
- The most interesting finding is in the post-engraftment stool. Two candidate species were assembled from patient 653 after the systemic antibiotic courses had ended, and one of them (species E) was recovered independently from two separate stools four days apart (99.98% ANI between the two bins).
- These are inferences from assembled genomes, not formal species descriptions. The transplant context is background. Nothing here links these organisms to any clinical outcome.

![From bins to candidates](/figures/hsct_h01_funnel.webp)

|                                                        |                Genomes |
| ------------------------------------------------------ | ---------------------: |
| Samples assembled and scored                           |               60 of 82 |
| Genome bins assembled                                  |                  2,688 |
| Scored (at least 50% complete, under 10% contaminated) |                  1,041 |
| Known species                                          |                  1,029 |
| Borderline (94 to 96% ANI)                             |                      5 |
| Candidate bins that passed the outside checks          | 6 (5 distinct species) |
| Waiting on a reference genome download                 |                      1 |

![Scored genomes per sample](/figures/hsct_h02_per_sample.webp)

## What we did

**1. Cohort.** The Memorial Sloan Kettering allogeneic HSCT stool collection (BioProjects PRJNA545312 and PRJNA491657): 417 shotgun runs from 49 patients, with host reads already removed by the submitters. Sample IDs are patient-level. Patients with an `FMT.` prefix took part in an autologous fecal microbiota transplant trial. Day 0 is the transplant.

**2. Profiling, to choose samples without looking for novelty.** Every run was profiled with sylph against the 6,461 MGnify human-gut species representatives (395 profiles). Profiling can only see species that are already catalogued, so it cannot tell us which samples hold new ones. That is why it is safe to use for picking samples.

**3. Two sample-selection rules, both written down before any bin was assembled.**

- _Queue 1, the first run._ At least 3 Gb of sequence, at least 60 species in the profile, ranked by species count, at most two samples per patient. It was meant to be blind to timing, but it turned out to favour pre-transplant stool, which is the most diverse (44 of the 60 selected samples were from before day 0).
- _Queue 2, the post-engraftment run._ Day +10 or later, at least 30 species, between 3 and 10 Gb of sequence, at most two samples per patient, ranked by species count. Only 35 samples passed, so all 35 were used and the thresholds were not loosened. Eight of them had already been assembled in queue 1.
- Three runs over 12 Gb were excluded in advance because the reads would not fit on the disk of the machine used. 19 further samples failed at the read-conversion step for the same reason (see Limits).

![How samples were chosen](/figures/hsct_h05_selection.webp)

**4. Assemble and bin.** Each sample was assembled on its own (no co-assembly) with MEGAHIT (k = 27, 55, 83; contigs of at least 1 kb), binned with MetaBAT2 (contigs of at least 1.5 kb), and each bin was scored with CheckM2. Only bins at least 50% complete and under 10% contaminated ("medium quality or better") were taken forward.

**5. Compare with known genomes.** Mash against all 286,621 genomes of the MGnify human-gut catalogue (v3.0). Then 12 marker proteins were searched against GTDB release 232 representatives, and the closest ten genomes were aligned with skani to get average nucleotide identity (ANI).

**6. Call each bin.** Known means at least 96% ANI to any reference. Borderline means 94 to 96%. Candidate means under 94% and medium quality or better. The thresholds were fixed before scoring. Most genomes are expected to match known species, and they do:

![Identity of known genomes](/figures/hsct_h03_identity.webp)

**7. Outside checks before reporting.** The reference sets in step 5 have gaps, so a pipeline candidate can simply be a known species they lack. Of the 14 bins the pipeline called candidates, 8 turned out to be known. Every candidate was therefore compared with the SPIRE v1 catalogue (all representatives of its family, from the bulk archive) and with every NCBI genome of its genus. A bin at 96% ANI or more to either was recorded as known and dropped. Only bins below 94% in every check are reported as candidates.

**8. Are two candidates the same species?** All validated bins were compared pairwise with skani (`--slow`). Only two are related (99.98% ANI), which is why 6 bins are 5 species.

**9. Do the candidates appear in the patients' other samples?** Reads from the patient's other shotgun samples (7 million reads each) were mapped onto each candidate genome with minimap2. Only alignments of at least 97% identity, at least 100 bp long and covering at least 70% of the read were kept. Read counts alone mislead, because close relatives cross-map. The test is **breadth**, the share of the genome covered by at least one read. An organism that is truly present covers a share of its genome that fits its depth, while cross-mapping puts reads on a small share of it (about 2% for the pre-transplant candidates and at most 0.5% for the post-engraftment ones). Unrelated patients' samples served as controls.

**10. Patient background.** Transplant type, disease and drug exposure come from the public metadata tables of the cohort (figshare 12016983 and 12016986). Outcomes such as graft-versus-host disease, relapse and survival are not public.

## Samples

| Run                                                         | Patient  | Day vs transplant |  Depth (Gb) | Selected by         | Bins | Scored | Known | Borderline | Candidate |
| ----------------------------------------------------------- | -------- | ----------------: | ----------: | ------------------- | ---: | -----: | ----: | ---------: | --------: |
| [SRR13697172](https://www.ncbi.nlm.nih.gov/sra/SRR13697172) | 668      |              −862 |         7.3 | Pre-transplant rule |   79 |     32 |    32 |          0 |         0 |
| [SRR13221824](https://www.ncbi.nlm.nih.gov/sra/SRR13221824) | FMT.0009 |              +147 |         3.5 | Both                |   45 |     18 |    18 |          0 |         0 |
| [SRR14092332](https://www.ncbi.nlm.nih.gov/sra/SRR14092332) | 2105     |                −7 |         6.3 | Pre-transplant rule |   73 |     25 |    24 |          0 |         1 |
| [SRR14092318](https://www.ncbi.nlm.nih.gov/sra/SRR14092318) | FMT.0009 |                −6 |         5.5 | Pre-transplant rule |   53 |     28 |    28 |          0 |         0 |
| [SRR14092333](https://www.ncbi.nlm.nih.gov/sra/SRR14092333) | 2105     |                −8 |         6.5 | Pre-transplant rule |   67 |     32 |    32 |          0 |         0 |
| [SRR13221820](https://www.ncbi.nlm.nih.gov/sra/SRR13221820) | FMT.0050 |               −10 |         4.2 | Pre-transplant rule |   53 |     20 |    19 |          0 |         0 |
| [SRR14092180](https://www.ncbi.nlm.nih.gov/sra/SRR14092180) | FMT.0061 |               +36 |         6.3 | Both                |   79 |     33 |    33 |          0 |         0 |
| [SRR14092348](https://www.ncbi.nlm.nih.gov/sra/SRR14092348) | 1042     |                −9 |         9.3 | Pre-transplant rule |   90 |     35 |    34 |          0 |         1 |
| [SRR14092287](https://www.ncbi.nlm.nih.gov/sra/SRR14092287) | FMT.0114 |               −23 |         4.7 | Pre-transplant rule |   65 |     23 |    23 |          0 |         0 |
| [SRR13697171](https://www.ncbi.nlm.nih.gov/sra/SRR13697171) | 668      |              −857 |         3.4 | Pre-transplant rule |   42 |      9 |     9 |          0 |         0 |
| [SRR13697183](https://www.ncbi.nlm.nih.gov/sra/SRR13697183) | 2065     |                −3 |         3.3 | Pre-transplant rule |   45 |      9 |     9 |          0 |         0 |
| [SRR14092278](https://www.ncbi.nlm.nih.gov/sra/SRR14092278) | FMT.0187 |                −5 |         5.4 | Pre-transplant rule |   49 |     27 |    27 |          0 |         0 |
| [SRR14092173](https://www.ncbi.nlm.nih.gov/sra/SRR14092173) | FMT.0066 |                −2 |         4.6 | Pre-transplant rule |   47 |     20 |    20 |          0 |         0 |
| [SRR14092294](https://www.ncbi.nlm.nih.gov/sra/SRR14092294) | FMT.0106 |               −15 |         7.3 | Pre-transplant rule |   64 |     30 |    30 |          0 |         0 |
| [SRR14092272](https://www.ncbi.nlm.nih.gov/sra/SRR14092272) | 1042     |                −8 |         6.3 | Pre-transplant rule |   59 |     21 |    20 |          1 |         0 |
| [SRR14092281](https://www.ncbi.nlm.nih.gov/sra/SRR14092281) | FMT.0136 |                −3 |         5.1 | Pre-transplant rule |   58 |     19 |    19 |          0 |         0 |
| [SRR14092186](https://www.ncbi.nlm.nih.gov/sra/SRR14092186) | 1252     |               +85 |         5.7 | Both                |   56 |     18 |    18 |          0 |         0 |
| [SRR14092236](https://www.ncbi.nlm.nih.gov/sra/SRR14092236) | 1110     |               +10 |         5.7 | Both                |   68 |     26 |    26 |          0 |         0 |
| [SRR14092326](https://www.ncbi.nlm.nih.gov/sra/SRR14092326) | 2142     |                −7 |         5.5 | Pre-transplant rule |   65 |     27 |    26 |          0 |         1 |
| [SRR14092296](https://www.ncbi.nlm.nih.gov/sra/SRR14092296) | FMT.0103 |               −13 |         4.9 | Pre-transplant rule |   36 |     17 |    17 |          0 |         0 |
| [SRR13697093](https://www.ncbi.nlm.nih.gov/sra/SRR13697093) | FMT.0077 |                −6 |         3.8 | Pre-transplant rule |   44 |     15 |    15 |          0 |         0 |
| [SRR14092292](https://www.ncbi.nlm.nih.gov/sra/SRR14092292) | FMT.0107 |               −20 |         4.6 | Pre-transplant rule |   55 |     22 |    22 |          0 |         0 |
| [SRR14092327](https://www.ncbi.nlm.nih.gov/sra/SRR14092327) | 2142     |                −8 |         6.2 | Pre-transplant rule |   65 |     25 |    25 |          0 |         0 |
| [SRR13697224](https://www.ncbi.nlm.nih.gov/sra/SRR13697224) | FMT.0064 |               −10 |         3.6 | Pre-transplant rule |   46 |     18 |    18 |          0 |         0 |
| [SRR14092277](https://www.ncbi.nlm.nih.gov/sra/SRR14092277) | FMT.0187 |                −2 |         3.8 | Pre-transplant rule |   39 |     15 |    15 |          0 |         0 |
| [SRR14092205](https://www.ncbi.nlm.nih.gov/sra/SRR14092205) | 1252     |                −6 |         7.3 | Pre-transplant rule |   49 |     21 |    21 |          0 |         0 |
| [SRR13221825](https://www.ncbi.nlm.nih.gov/sra/SRR13221825) | FMT.0035 |               +53 |         3.7 | Both                |   45 |     23 |    22 |          1 |         0 |
| [SRR13697221](https://www.ncbi.nlm.nih.gov/sra/SRR13697221) | FMT.0064 |               +39 |         4.3 | Both                |   36 |     14 |    13 |          1 |         0 |
| [SRR14092253](https://www.ncbi.nlm.nih.gov/sra/SRR14092253) | 1105     |                −3 |         5.6 | Pre-transplant rule |   42 |     15 |    15 |          0 |         0 |
| [SRR14092298](https://www.ncbi.nlm.nih.gov/sra/SRR14092298) | FMT.0099 |               −13 |         5.5 | Pre-transplant rule |   39 |     14 |    14 |          0 |         0 |
| [SRR13697153](https://www.ncbi.nlm.nih.gov/sra/SRR13697153) | 1203     |                +1 |         3.5 | Pre-transplant rule |   56 |     17 |    17 |          0 |         0 |
| [SRR13221827](https://www.ncbi.nlm.nih.gov/sra/SRR13221827) | FMT.0020 |               +40 |         3.4 | Both                |   44 |     19 |    19 |          0 |         0 |
| [SRR13221826](https://www.ncbi.nlm.nih.gov/sra/SRR13221826) | FMT.0035 |               −21 |         3.9 | Pre-transplant rule |   37 |     16 |    16 |          0 |         0 |
| [SRR13697111](https://www.ncbi.nlm.nih.gov/sra/SRR13697111) | 1110     |                +6 |         4.1 | Pre-transplant rule |   42 |     18 |    18 |          0 |         0 |
| [SRR13697085](https://www.ncbi.nlm.nih.gov/sra/SRR13697085) | FMT.0092 |              +194 |         4.3 | Both                |   52 |     22 |    22 |          0 |         0 |
| [SRR14092282](https://www.ncbi.nlm.nih.gov/sra/SRR14092282) | FMT.0120 |               +36 |         4.2 | Both                |   55 |     26 |    26 |          0 |         0 |
| [SRR13697218](https://www.ncbi.nlm.nih.gov/sra/SRR13697218) | FMT.0066 |                +6 |         3.3 | Pre-transplant rule |   28 |      9 |     9 |          0 |         0 |
| [SRR14092291](https://www.ncbi.nlm.nih.gov/sra/SRR14092291) | FMT.0111 |                −7 |         4.1 | Pre-transplant rule |   40 |     15 |    15 |          0 |         0 |
| [SRR14092303](https://www.ncbi.nlm.nih.gov/sra/SRR14092303) | FMT.0094 |               +35 |         4.4 | Both                |   42 |     16 |    16 |          0 |         0 |
| [SRR13697226](https://www.ncbi.nlm.nih.gov/sra/SRR13697226) | FMT.0034 |               −28 |         3.0 | Pre-transplant rule |   33 |     11 |    11 |          0 |         0 |
| [SRR14092297](https://www.ncbi.nlm.nih.gov/sra/SRR14092297) | FMT.0099 |               +49 |         6.8 | Both                |   55 |     19 |    19 |          0 |         0 |
| [SRR13221829](https://www.ncbi.nlm.nih.gov/sra/SRR13221829) | FMT.0010 |               +40 |         3.4 | Both                |   23 |      7 |     7 |          0 |         0 |
| [SRR13697131](https://www.ncbi.nlm.nih.gov/sra/SRR13697131) | FMT.0111 |                −8 |         3.4 | Pre-transplant rule |   31 |     11 |    11 |          0 |         0 |
| [SRR14092183](https://www.ncbi.nlm.nih.gov/sra/SRR14092183) | FMT.0039 |                −6 |         3.1 | Pre-transplant rule |   43 |     15 |    15 |          0 |         0 |
| [SRR13697092](https://www.ncbi.nlm.nih.gov/sra/SRR13697092) | FMT.0091 |                −4 |         3.1 | Pre-transplant rule |   19 |     12 |    12 |          0 |         0 |
| [SRR13697173](https://www.ncbi.nlm.nih.gov/sra/SRR13697173) | 653      |               +26 | 4.357593774 | Post-engraftment    |   54 |     22 |    19 |          1 |         2 |
| [SRR13221831](https://www.ncbi.nlm.nih.gov/sra/SRR13221831) | FMT.0034 |               +28 | 4.827017591 | Post-engraftment    |   40 |     14 |    13 |          1 |         0 |
| [SRR13697174](https://www.ncbi.nlm.nih.gov/sra/SRR13697174) | 653      |               +22 | 4.823844027 | Post-engraftment    |   35 |     19 |    18 |          0 |         1 |
| [SRR13697214](https://www.ncbi.nlm.nih.gov/sra/SRR13697214) | FMT.0066 |               +15 |  3.77398685 | Post-engraftment    |   23 |     11 |    11 |          0 |         0 |
| [SRR13697068](https://www.ncbi.nlm.nih.gov/sra/SRR13697068) | 1042     |              +326 | 3.252710455 | Post-engraftment    |   37 |     11 |    11 |          0 |         0 |
| [SRR13697179](https://www.ncbi.nlm.nih.gov/sra/SRR13697179) | 2065     |               +13 |  4.37833464 | Post-engraftment    |   37 |      7 |     7 |          0 |         0 |
| [SRR13221823](https://www.ncbi.nlm.nih.gov/sra/SRR13221823) | FMT.0009 |               +40 | 3.510854808 | Post-engraftment    |   24 |      7 |     7 |          0 |         0 |
| [SRR13221817](https://www.ncbi.nlm.nih.gov/sra/SRR13221817) | FMT.0001 |               +58 | 3.491063563 | Post-engraftment    |   21 |      9 |     9 |          0 |         0 |
| [SRR14092334](https://www.ncbi.nlm.nih.gov/sra/SRR14092334) | 2065     |               +12 | 5.291650092 | Post-engraftment    |   27 |      7 |     7 |          0 |         0 |
| [SRR13697150](https://www.ncbi.nlm.nih.gov/sra/SRR13697150) | 1203     |               +11 | 4.032387697 | Post-engraftment    |   19 |      6 |     6 |          0 |         0 |
| [SRR13697201](https://www.ncbi.nlm.nih.gov/sra/SRR13697201) | 668      |               +62 | 3.940464829 | Post-engraftment    |   28 |     11 |    11 |          0 |         0 |
| [SRR13697078](https://www.ncbi.nlm.nih.gov/sra/SRR13697078) | FMT.0093 |               +39 |  3.26222454 | Post-engraftment    |   26 |     13 |    13 |          0 |         0 |
| [SRR13221819](https://www.ncbi.nlm.nih.gov/sra/SRR13221819) | FMT.0050 |               +76 | 3.443852258 | Post-engraftment    |   27 |      9 |     9 |          0 |         0 |
| [SRR13697149](https://www.ncbi.nlm.nih.gov/sra/SRR13697149) | 1203     |               +12 |  4.67796273 | Post-engraftment    |   21 |      5 |     5 |          0 |         0 |
| [SRR14092238](https://www.ncbi.nlm.nih.gov/sra/SRR14092238) | 1105     |               +26 | 4.532945265 | Post-engraftment    |   16 |      6 |     6 |          0 |         0 |

## The 5 candidate species

Species A to C come from pre-transplant stool and D and E from post-engraftment stool. "No hit" means the genome did not align well enough to any reference to give an ANI at all, which is stronger than a low number.

|     | Nearest genus                    | Bin                  | Patient, day | Completeness / contamination | Size, GC     | SPIRE v1 Lachnospiraceae reps                              | NCBI genus genomes                                                                                                                                       |
| --- | -------------------------------- | -------------------- | ------------ | ---------------------------- | ------------ | ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A   | _Allocoprococcus_-like           | `SRR14092332.bin.55` | 2105, day −7 | 71.0% / 6.7%                 | 2.70 Mb, 44% | no hit (0 of 2,729 Lachnospiraceae reps)                   | no hit (0 of 332 Allocoprococcus genomes)                                                                                                                |
| B   | _Hominisplanchenecus_-like       | `SRR14092348.bin.10` | 1042, day −9 | 58.0% / 3.5%                 | 2.04 Mb, 48% | 83.6% ANI over 14% of the bin (2,742 Lachnospiraceae reps) | 83.5% ANI over 19% of the bin (54 Hominisplanchenecus genomes)                                                                                           |
| C   | _Choladousia_-like               | `SRR14092326.bin.35` | 2142, day −7 | 57.4% / 0.8%                 | 1.63 Mb, 49% | 81.8% ANI over 20% of the bin (2,742 Lachnospiraceae reps) | 89.8% ANI over 80% of the bin (19 Choladousia genomes, incl. 5 Ca. Choladousia sp. from 2026-11; bin only 57% complete)                                  |
| D   | CABSEG01 sp. (placeholder genus) | `SRR13697173.bin.83` | 653, day +26 | 99.5% / 1.3%                 | 3.04 Mb, 48% | 82.4% ANI over 39% of the bin (2,742 Lachnospiraceae reps) | no NCBI genomes exist under the GTDB placeholder genus CABSEG01, so no genus-level NCBI check was possible (closest GTDB rep GCA_902476645.1, 82.7% ANI) |
| E   | _Novisyntrophococcus_-like       | `SRR13697173.bin.50` | 653, day +26 | 86.0% / 0.0%                 | 2.78 Mb, 54% | no hit (0 of 2,742 Lachnospiraceae reps)                   | no hit (0 of 7 Novisyntrophococcus genomes; genus is sparsely sampled)                                                                                   |
| E   | _Novisyntrophococcus_-like       | `SRR13697174.bin.4`  | 653, day +22 | 92.4% / 0.0%                 | 3.07 Mb, 54% | no hit (0 of 2,742 Lachnospiraceae reps)                   | no hit (0 of 7 Novisyntrophococcus genomes; genus is sparsely sampled)                                                                                   |

![Best match for each validated bin](/figures/hsct_h04_candidate_evidence.webp)

**How strong is each call?**

- **D is the strongest genome.** `SRR13697173.bin.83` is 99.5% complete with 1.3% contamination, and its closest relative is a distant 82% ANI. NCBI holds no genomes under its placeholder genus name (CABSEG01), so the genus-level check was not possible, but SPIRE (2,742 representatives) found nothing closer.
- **E is the cleanest novelty call and has two independent assemblies.** `bin.50` (86% complete, day +26) and `bin.4` (92% complete, day +22) share 99.98% ANI. Neither aligns to anything in SPIRE or to the 7 public NCBI _Novisyntrophococcus_ genomes. The genus is sparsely sampled, so "no hit" partly reflects how few genomes exist.
- **A is the strongest pre-transplant call.** `SRR14092332.bin.55` is 71% complete and aligns to nothing in SPIRE (0 of 2,729) or among 332 NCBI _Allocoprococcus_ genomes.
- **B and C are weaker.** Both are only about 57 to 58% complete. For B, the alignments cover under 20% of the bin, so the 83% ANI figure rests on little sequence, and its marker-protein identity (96% over 6 markers) is higher, so it may be a divergent strain of a described species with a fragmentary assembly. For C (_Choladousia_-like, `SRR14092326.bin.35`, patient 2142), the nearest NCBI genome is 89.8% ANI over 80% of the bin, close enough that further _Choladousia_ genomes (five new ones appeared in 2026-11) could change the call.

## Post-engraftment stool (patient 653)

Patient 653 received a cord-blood transplant for Hodgkin disease. Stool was sequenced on days −6, +18, +22 and +26. We assembled days +22 and +26. Species E was assembled from both of those stools, and species D from the day +26 stool. Sample H (day +26) was led by _Clostridium innocuum_ (about 17% of reads) and sample G (day +22) by _Lacticaseibacillus paracasei_ (about 13%), and both were far more diverse (54 and 59 species) than the earlier samples (22 to 32 species).

The public drug table shows the following exposure. Oral vancomycin ran from day −7 to +13, TMP-SMX from day −7 to −2, ciprofloxacin from day −2 to +2, piperacillin-tazobactam from day +2 to +5 and cefepime from day +5 to +11. Topical bacitracin continued to day +22. The two assembled stools fall 9 and 13 days after the last systemic antibacterial course.

![Patient 653, post-engraftment candidates](/figures/hsct_h08_patient653_candidates.webp)

### Read mapping across patient 653's samples

Only four shotgun samples exist for this patient, and two of them (days +22 and +26) are the ones the genomes came from. We mapped all four, plus six control samples from other patients, onto the three bins. Cells show breadth of coverage and mean depth.

| Sample                                   | Role    | bin.83 (species D) | bin.50 (species E) | bin.4 (species E) |
| ---------------------------------------- | ------- | ------------------ | ------------------ | ----------------- |
| 653A (patient 653, day −6)               | Target  | 0.0% (0.00x)       | 0.0% (0.00x)       | 0.0% (0.00x)      |
| 653F (patient 653, day +18)              | Target  | 0.0% (0.00x)       | 0.0% (0.00x)       | 0.0% (0.00x)      |
| 653G (patient 653, day +22)              | Target  | 30.1% (0.46x)      | 98.7% (6.32x)      | 99.0% (6.40x)     |
| 653H (patient 653, day +26)              | Target  | 72.1% (1.50x)      | 92.3% (3.04x)      | 92.6% (3.27x)     |
| SRR14092318 (patient FMT.0009, day −6)   | Control | 0.2% (0.01x)       | 0.0% (0.00x)       | 0.2% (0.01x)      |
| SRR13221824 (patient FMT.0009, day +147) | Control | 0.2% (0.02x)       | 0.0% (0.00x)       | 0.2% (0.01x)      |
| 1042A (patient 1042, day −9)             | Control | 0.3% (0.01x)       | 0.1% (0.00x)       | 0.2% (0.00x)      |
| 2105B (patient 2105, day −7)             | Control | 0.4% (0.03x)       | 0.1% (0.00x)       | 0.5% (0.01x)      |
| SRR13697172 (patient 668, day −862)      | Control | 0.2% (0.00x)       | 0.1% (0.00x)       | 0.3% (0.02x)      |
| SRR13697131 (patient FMT.0111, day −8)   | Control | 0.1% (0.00x)       | 0.0% (0.00x)       | 0.1% (0.00x)      |

![Read mapping, patient 653](/figures/hsct_h09_patient653_mapping.webp)

**What the mapping shows.**

- **Species E (bins 50 and 4) is absent early and abundant later.** On day −6 and day +18 it is not detectable (0.01 to 0.04% of the bin covered). On day +22 reads cover 99% of the genome at about 6x depth (roughly 2.5 to 2.8% of all reads), and on day +26 they cover 92 to 93% at about 3x (roughly 1.2 to 1.4% of reads). Because the same genome is covered this completely in two stools, the two assemblies are very likely the same organism, in line with the 99.98% ANI between the bins.
- **Species D (bin.83) follows the same pattern at lower abundance.** It is not detectable on day −6 or day +18 (0.00%). On day +22 reads already cover 30% of the genome at 0.46x, which is too thin to assemble, and by day +26 they cover 72% at 1.5x (about 0.65% of reads), enough to assemble a near-complete genome. So species D was probably already present on day +22, at about a third of its day +26 abundance.
- **The controls stay at background.** In the six control samples from other patients the three bins cover at most 0.5% of their length. The signal in patient 653 is therefore specific to that patient and is not cross-mapping from relatives.

**What it does and does not tell us.** Both organisms appeared between day +18 and day +22, and both were still present on day +26. Species D had risen by then, while species E had fallen back to about half its day +22 depth. The day +18 stool is a low-diversity sample (22 species), and the cohort tables list no stool at all on days +19 to +21, so we cannot tell whether they were absent on day +18 or simply below what 7 million reads can detect. Where they came from (regrowth from a very low level, a new source, or something else) is an open question that these four samples cannot answer. Stools from days +5, +7, +12, +36 and +39 were collected, but only as 16S amplicons, which cannot be mapped to a genome.

## Pre-transplant candidates: Do they persist?

We mapped reads from every shotgun sample of the two source patients (40 samples, 7 million reads each) back onto genomes A and B.

![Candidate genome coverage over time](/figures/hsct_h07_timeline.webp)

- **Species A (bin.55), patient 2105:** Clearly present. Genome coverage of 15 to 47% (about 0.35 to 0.9x) in all six pre-transplant samples, steady through antibiotic exposure up to day 0. There are no later samples from this patient. In patient 1042 and the controls it stays at background, so it looks specific to patient 2105.
- **Species B (bin.10), patient 1042:** Present before transplant, gone after. Coverage is 38% on day −9 (the sample it was assembled from) and 10 to 25% on days −8 to −2, falls to background by day 0 and reads vanish by day 4, after conditioning and the cefepime and meropenem courses. Low signal for weeks, then a return on days 326 and 343 (10% and 28%), absent by day 350. In days −7 to −2 depth rises while breadth falls, which suggests part of that signal is a related strain.
- **Species B in patient 2105** (6 to 8% breadth at 0.2x) fits a relative rather than the organism itself, and species A in patient 1042 never exceeds 1.7% (background).
- **Species C** was not mapped.

## Transplant context (profiling work)

Profiling all 395 samples let us check the textbook picture before looking for anything new:

![Diversity around transplant](/figures/hsct_h06_diversity_collapse.webp)

Median species per sample is 75 in the 30 days before transplant and 18 on days 5 to 20 after it. 47 of 123 samples in that window are over 50% _Enterococcus_. Individual patients show the usual pattern (collapse within a week, _Enterococcus_ or Proteobacteria takeover, slow Clostridia return), plus a few exceptions that remain hypotheses only.

## Limits

- **Genome-only inference.** All candidates are metagenome-assembled genomes from single-sample assemblies. None has had GTDB-Tk classification, rRNA recovery or re-binning with read mapping. Bins 83 and 4 are high in completeness, but no rRNA or tRNA genes were recovered, so they do not meet the strict MIMAG high-quality standard.
- **Absent from the references we checked is not absent from science.** The newest public MAG collections have not been searched.
- **Failed samples.** 19 samples failed at the read-conversion step (fasterq-dump reported its disk limit exceeded) on the machine used, and three more runs were excluded in advance as too large. They are not in these results, and they are the obvious targets for an HPC run. The failures fell mostly on the larger runs (a few were only 4 to 7 Gb), so they remove some of the deepest samples. We have no reason to think they bias which species are found, but we have not tested that.
- **Association only.** Patient context is background. No outcomes are public, and each post-engraftment finding comes from a single patient.
- **Mapping is a subsample.** 7 million reads per sample and a 97% identity cutoff.

## What we have not done yet

- Re-bin with read mapping and run GTDB-Tk on all five candidates, and search recent public MAG collections.
- Co-assemble or re-bin patient 653's two post-engraftment stools together to get a single better genome for species E.
- Map reads for species C.
- Look for each candidate organism in other cohorts.
- Run the 19 failed samples and the three large runs on the HPC.
- Search the undersampled-population and other heme cohorts.
