---
title: "New species in transplant stool"
author: Vik Dhillon
pubDatetime: 2026-12-06T09:00:00-08:00
slug: new-species-in-transplant-stool
type: note
draft: false
takeaways:
  - "**Two candidate new species so far.** From 8 of 60 samples, two Lachnospiraceae genomes passed every check I have run."
  - "**Most genomes are known.** 220 of 223 scored genomes match an existing species, and a third flagged genome turned out to be known too."
  - "**Work in progress.** One candidate is weak, and nothing here links an organism to a clinical outcome."
description: "A hunt for undescribed gut bacteria in stool from stem cell transplant patients: two candidates from the first 8 of 60 samples."
---

I am looking for bacterial species with no genome in any public catalogue, in stool from patients who received an allogeneic hematopoietic stem cell transplant (HSCT). These patients have an unusual gut ecosystem: conditioning chemotherapy and broad-spectrum antibiotics wipe out most of the normal community within days, and what regrows is not always what was there before.

This is a work in progress. As of 5 December, 8 of the 60 samples I selected are finished, and every number below is for those 8.

![From genome bins to candidate new species](/figures/hsct_h01_funnel.webp)

## Where things stand

The 8 samples gave 539 genome bins, 223 of them good enough to score. 220 match a species that already has a genome. **Two genomes survived every check I have run and are candidate new species**, both Lachnospiraceae (a large family of gut Clostridia): `SRR14092332.bin.55` and `SRR14092348.bin.10`. A third flagged genome, `SRR14092348.bin.54`, turned out to be a known species once I compared it with SPIRE.

These are inferences from assembled genomes, not formal species descriptions. The transplant setting is background, not a finding: nothing here links these organisms to any clinical outcome.

|                                                        | Genomes |
| ------------------------------------------------------ | ------: |
| Samples finished                                       | 8 of 60 |
| Genome bins assembled                                  |     539 |
| Scored (at least 50% complete, under 10% contaminated) |     223 |
| Known species                                          |     220 |
| Borderline (94 to 96%)                                 |       0 |
| Candidate new species (passed outside checks)          |       2 |
| Waiting on a reference genome download                 |       1 |

![Scored genomes per sample](/figures/hsct_h02_per_sample.webp)

## The samples

| Run                                                         | Patient  | Day vs transplant | Depth (Gb) | Bins | Scored | Known | Borderline | Candidate |
| ----------------------------------------------------------- | -------- | ----------------: | ---------: | ---: | -----: | ----: | ---------: | --------: |
| [SRR13697172](https://www.ncbi.nlm.nih.gov/sra/SRR13697172) | 668      |              -862 |        7.3 |   79 |     32 |    32 |          0 |         0 |
| [SRR13221824](https://www.ncbi.nlm.nih.gov/sra/SRR13221824) | FMT.0009 |               147 |        3.5 |   45 |     18 |    18 |          0 |         0 |
| [SRR14092332](https://www.ncbi.nlm.nih.gov/sra/SRR14092332) | 2105     |                -7 |        6.3 |   73 |     25 |    24 |          0 |         1 |
| [SRR14092318](https://www.ncbi.nlm.nih.gov/sra/SRR14092318) | FMT.0009 |                -6 |        5.5 |   53 |     28 |    28 |          0 |         0 |
| [SRR14092333](https://www.ncbi.nlm.nih.gov/sra/SRR14092333) | 2105     |                -8 |        6.5 |   67 |     32 |    32 |          0 |         0 |
| [SRR13221820](https://www.ncbi.nlm.nih.gov/sra/SRR13221820) | FMT.0050 |               -10 |        4.2 |   53 |     20 |    19 |          0 |         0 |
| [SRR14092180](https://www.ncbi.nlm.nih.gov/sra/SRR14092180) | FMT.0061 |                36 |        6.3 |   79 |     33 |    33 |          0 |         0 |
| [SRR14092348](https://www.ncbi.nlm.nih.gov/sra/SRR14092348) | 1042     |                -9 |        9.3 |   90 |     35 |    34 |          0 |         1 |

The cohort is the Memorial Sloan Kettering allo-HSCT stool collection (BioProjects PRJNA545312 and PRJNA491657): 417 shotgun runs from 49 patients, with host reads already removed by the submitters. Sample IDs are patient-level, and patients with an `FMT.` prefix took part in an autologous FMT trial. Day 0 is the day of transplant.

## How I looked

1. **Pick samples blind to novelty.** I profiled every run with sylph against the 6,461 MGnify human-gut species representatives (395 profiles). Profiling can only see species that are already catalogued, so it cannot tell me which samples hold new ones. I fixed the rule before assembling any transplant bin: at least 3 Gb, at least 60 species seen, ranked by species count, with at most 2 samples per patient. That gave 60 samples from 37 patients. Three larger runs (over 12 Gb) are set aside for now because their reads would not fit on my disk.
2. **Assemble and bin.** MEGAHIT (single sample, no co-assembly), MetaBAT2 and CheckM2. Only bins that are at least 50% complete and under 10% contaminated are scored.
3. **Screen against the gut catalogue.** Mash against all 286,621 genomes of MGnify human-gut v3.0.
4. **Screen against GTDB.** 12 marker proteins are searched against GTDB R232 representatives, and the closest ten genomes are aligned with skani.
5. **Call.** Known means at least 96% ANI to any reference, borderline means 94 to 96%, and a candidate is under 94% and medium quality.
6. **Outside checks before reporting.** Every candidate is compared with the SPIRE v1 catalogue (all representatives of its family, from the bulk archive) and with every NCBI genome of its genus. A bin that matches either at 96% or better is called known, whatever the first pass said. That is what happened to `bin.54`.

![How the samples were chosen](/figures/hsct_h05_selection.webp)

The thresholds were fixed before scoring. Most genomes should match known species, and they do:

![Identity of the known genomes to their nearest reference](/figures/hsct_h03_identity.webp)

## The two candidates

|                                          | `SRR14092332.bin.55`                    | `SRR14092348.bin.10`                                  |
| ---------------------------------------- | --------------------------------------- | ----------------------------------------------------- |
| Family, nearest genus                    | Lachnospiraceae, _Allocoprococcus_-like | Lachnospiraceae, _Hominisplanchenecus_-like           |
| Patient, day                             | 2105, day −7 (conditioning)             | 1042, day −9 (conditioning)                           |
| Quality                                  | 71.0% complete, 6.7% contaminated       | 58.0% complete, 3.5% contaminated                     |
| Size, GC                                 | 2.70 Mb, 44%                            | 2.04 Mb, 48%                                          |
| Catalogue (Mash)                         | 84.6% to _A. massiliensis_              | 88.1% to its closest catalogue genome                 |
| GTDB marker search                       | 93.0% protein identity over 7 markers   | 96.0% protein identity over 6 markers                 |
| skani vs GTDB shortlist                  | no alignment                            | 83.5% ANI over 19% of the bin                         |
| SPIRE v1 Lachnospiraceae representatives | no hit (0 of 2,729)                     | 83.6% ANI over 14% of the bin (2,742 representatives) |
| NCBI genus genomes                       | no hit (0 of 332 _Allocoprococcus_)     | 83.5% ANI over 19% (54 _Hominisplanchenecus_)         |
| Strength                                 | stronger                                | weaker (see below)                                    |

![Best match for each flagged genome](/figures/hsct_h04_candidate_evidence.webp)

**The caveats.** Both are single-sample assemblies, with no read re-mapping and no GTDB-Tk yet. `bin.10` is the weaker call. It is only 58% complete, and its alignments cover under 20% of the bin, so the 83% ANI figure rests on little sequence. Its marker-protein identity (96% over 6 markers) is higher than that, so it may be a divergent strain of an already-described species with a fragmentary assembly, rather than a new species. More markers, from a better bin or from the same organism in another sample, would settle it.

Both were found in **pre-transplant** samples, before conditioning, when diversity is at its highest. That fits how I chose the samples, since the selection rule favours diverse ones, and it should not be read as a transplant effect.

## What transplant does to the gut

Profiling all 395 samples let me check the textbook picture before looking for anything new:

![Gut diversity around transplant](/figures/hsct_h06_diversity_collapse.webp)

The median is 75 species per sample in the 30 days before transplant and 18 in days 5 to 20 after it, and 47 of the 123 samples in that window are over 50% _Enterococcus_. Individual patients show the usual pattern: collapse within a week, _Enterococcus_ or Proteobacteria takeover, then a slow return of Clostridia. A few exceptions I am tracking as hypotheses only are _Phocaeicola_ persisting while Clostridia are absent in one patient, and recovery without FMT in another. The public metadata has no outcomes, so I cannot link any organism to graft-versus-host disease or survival.

## What I have not done yet

- Re-bin with read mapping and run GTDB-Tk on both candidates.
- Look for each candidate organism in other samples from the same patient and in other cohorts.
- Run the remaining 52 samples and the three large runs.
- Search the undersampled-population and other hematology cohorts.
