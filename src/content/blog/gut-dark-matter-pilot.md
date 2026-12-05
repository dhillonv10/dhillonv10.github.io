---
title: "Gut dark matter: a pilot hunt for new bacterial species in under-sampled stool"
author: Vik Dhillon
pubDatetime: 2026-12-05T09:00:00-08:00
slug: gut-dark-matter-pilot
type: note
draft: false
takeaways:
  - "**Almost everything was already known.** Of 212 gut genomes recovered from seven stool metagenomes (rural Cameroon and Indian tribal communities), 208 matched a species that already has a genome in a public catalogue. That is the expected result, and it shows the screen is not inventing novelty. Known does not mean named: 158 of the 208 only have a placeholder ID."
  - "**Two genomes look like candidate new species.** The stronger is a Muribaculaceae genome sharing only about 82% ANI with anything I could find, well below the 95% species line. The weaker is a Coprococcus relative at about 90%. Both come from one Cameroon stool sample each."
  - "**The outside checks mattered.** Comparing against SPIRE and NCBI genomes changed two of the four genomes the pipeline first flagged. Screening against the gut catalogue and GTDB alone would have overstated novelty. Seven samples is a pilot, and a bin is not an isolate."
description: "Seven public stool metagenomes, 212 scored gut genomes, 208 known species and two candidate new ones, with every outside check reported."
---

This is a pilot hunt for bacterial species that have no genome in the reference catalogues, in stool from populations the catalogues undersample. I took seven public stool metagenomes, four from children in rural Bokito, Cameroon and three from Indian tribal communities, and put every genome I could recover through the same strict screen.

![From 528 genome bins to two candidate new species](/figures/gdm_01_funnel.webp)

**The result in short.** The seven samples gave 528 genome bins, 212 of them good enough to score. 208 are species that already have a genome in a public catalogue. Two sit on the species line (94 to 96% identity). **Two have no species-level match anywhere I looked and are candidate new species: `SRR37316371.bin.135`, the stronger one, and `SRR37316347.bin.142`.**

|                                                        | Genomes |
| ------------------------------------------------------ | ------: |
| Samples                                                |       7 |
| Genome bins assembled                                  |     528 |
| Scored (at least 50% complete, under 10% contaminated) |     212 |
| Known species                                          |     208 |
| Borderline (94 to 96%)                                 |       2 |
| Candidate new species                                  |       2 |

All 212 genomes, and what each one matched, are in a table on GitHub: **[every genome I checked](https://github.com/dhillonv10/dhillonv10.github.io/blob/main/data/gut-dark-matter/SPECIES_CHECKED.md)**.

## What I did

A metagenome is stool DNA from many organisms at once. Assembling it and sorting the pieces gives genome "bins", each one an approximate genome of one species. The question for each bin is whether its species already has a genome somewhere.

1. **Assemble and bin.** Reads are assembled with MEGAHIT, contigs of 1.5 kb or more are binned with MetaBAT2, and each bin is graded with CheckM2. Only bins that are at least 50% complete and under 10% contaminated are scored.
2. **Screen against the gut catalogue.** Each bin is sketched with Mash and compared with all 286,621 genomes of the MGnify human-gut catalogue v3.0.
3. **Screen against GTDB.** For bins without a clear catalogue match, 12 universal marker proteins are searched against GTDB R232 representatives, and the ten closest genomes are aligned with skani.
4. **Call.** _Known_ means 96% identity or better to any reference. _Borderline_ means the best match is 94 to 96%. _Candidate_ means under 91% sketch identity to every catalogue genome and under 94% ANI to every shortlisted genome. Around 95% ANI is the usual line between species.
5. **Outside checks.** Before anything is called a candidate, I also align it against the SPIRE v1 catalogue representatives for its family or order, and against NCBI genomes from its group that are missing from GTDB.

I wrote the thresholds down before scoring any Cameroon bin.

## The samples

| Run                                                         | Population       | Depth (Gb) | Bins | Scored | Known | Borderline | Candidate |
| ----------------------------------------------------------- | ---------------- | ---------: | ---: | -----: | ----: | ---------: | --------: |
| [SRR37316371](https://www.ncbi.nlm.nih.gov/sra/SRR37316371) | Cameroon, Bokito |        9.3 |  133 |     53 |    52 |          0 |         1 |
| [SRR37316347](https://www.ncbi.nlm.nih.gov/sra/SRR37316347) | Cameroon, Bokito |       12.0 |  112 |     52 |    50 |          1 |         1 |
| [SRR37316345](https://www.ncbi.nlm.nih.gov/sra/SRR37316345) | Cameroon, Bokito |        9.3 |   95 |     40 |    40 |          0 |         0 |
| [SRR37316340](https://www.ncbi.nlm.nih.gov/sra/SRR37316340) | Cameroon, Bokito |        8.8 |   99 |     38 |    37 |          1 |         0 |
| [SRR33675873](https://www.ncbi.nlm.nih.gov/sra/SRR33675873) | India, Telangana |        6.4 |   40 |     13 |    13 |          0 |         0 |
| [SRR33675835](https://www.ncbi.nlm.nih.gov/sra/SRR33675835) | India, Ladakh    |        4.1 |   31 |     13 |    13 |          0 |         0 |
| [SRR33675897](https://www.ncbi.nlm.nih.gov/sra/SRR33675897) | India, Warli     |        6.7 |   18 |      3 |     3 |          0 |         0 |

The projects are PRJNA1422631 (Cameroon) and PRJNA1266865 (India). SRR37316347 was assembled from the first 30 million of its 40.1 million read pairs (75%) because the full set ran out of memory, so low-abundance genomes in that sample may be missing or less complete.

![Genomes recovered per sample, graded by quality](/figures/gdm_02_genomes_per_sample.webp)

![Sequencing depth against genomes recovered](/figures/gdm_05_depth_vs_yield.webp)

![Completeness against contamination for all 528 bins](/figures/gdm_03_quality.webp)

## Positive control: most genomes should be known, and are

208 of the 212 scored genomes (98%) match an existing species, most at 98 to 99% identity. That is what human gut samples should look like, and it shows the screen is not inventing novelty.

![Identity of each genome to its nearest known relative](/figures/gdm_04_identity.webp)

Known does not mean named. 158 of the 208 known genomes match species that have only a placeholder ID in the catalogues, such as `CAG-791 sp000431495`. They are catalogued, but nobody has given them a name.

![Named species against placeholder-only species, per sample](/figures/gdm_07_named_vs_placeholder.webp)

![Bacterial families of the scored genomes](/figures/gdm_06_families.webp)

## The stronger candidate: `SRR37316371.bin.135`

|                                    |                                                     |
| ---------------------------------- | --------------------------------------------------- |
| Sample                             | Cameroon, Bokito (SRR37316371)                      |
| Quality                            | 69.0% complete, 0.6% contaminated (medium quality)  |
| Size, GC                           | 1.88 Mb, 45%                                        |
| Closest lineage                    | Bacteroidota › Muribaculaceae › CALZFJ01            |
| Closest GTDB genome                | CALZFJ01 sp964459845, 81.6% ANI over 34% of the bin |
| Best gut-catalogue sketch identity | 81.5% (MGYG000865792)                               |
| Marker protein identity            | 96.5% (6 markers)                                   |

Its nearest relatives are far below the species line, so the outside checks were the real test:

- **NCBI.** I aligned it (skani, slow mode) against all 5,466 Muribaculaceae genomes at NCBI that are absent from GTDB R232, including every 2025 and 2026 deposit. None produced a reportable alignment. A control against its nearest GTDB genome reproduced the 81.6% ANI.
- **SPIRE Muribaculaceae.** I aligned it against 476 of the 479 SPIRE-assembled Muribaculaceae species representatives (3 could not be downloaded). The best match was 81.5% ANI over 19% of the bin, to an _Avimuribaculum_ cluster, far below the 95% species line. The other 231 SPIRE Muribaculaceae clusters are represented by NCBI genomes already covered above.
- **SPIRE, rest of Bacteroidales.** I aligned it against SPIRE representatives from the rest of Bacteroidales (5,948 of 5,978; 30 could not be downloaded). No reportable alignment.

![Genome size and GC content of all scored genomes, with the unmatched ones marked](/figures/gdm_08_size_gc.webp)

## The weaker candidate: `SRR37316347.bin.142`

|                                          |                                                          |
| ---------------------------------------- | -------------------------------------------------------- |
| Sample                                   | Cameroon, Bokito (SRR37316347)                           |
| Quality                                  | 60.0% complete, 4.9% contaminated (medium quality)       |
| Size, GC                                 | 1.86 Mb, 43%                                             |
| Closest lineage                          | Bacillota › Lachnospiraceae › Coprococcus_C              |
| Closest genome in the pipeline shortlist | Coprococcus_C sp900553925, 90.5% ANI over 54% of the bin |
| Best gut-catalogue sketch identity       | 92.3% (MGYG000897818)                                    |

- **Fuller gut-catalogue alignment.** Best was 90.7% ANI over 36% of the bin.
- **Coprococcus.** 18 SPIRE _Coprococcus_ representatives gave no match, and the best of all NCBI _Coprococcus_ genomes was 89.3%.
- **SPIRE Lachnospiraceae.** Across all 2,729 SPIRE v1 Lachnospiraceae species representatives, the best was 90.4% ANI over 65% of the bin. Only seven aligned at all, and they are one block of neighbouring unnamed clusters (`spire_v1_095_000125062` to `…068`). Its nearest relatives are an unnamed genus-level group already in SPIRE, and none is within species range.

The SPIRE web server went down after 1,325 of those 2,729 genomes. The other 1,404 came from SPIRE's bulk representatives archive, an 87 GB tar file that I read with parallel range requests so that only the needed members were kept. None of them aligned, and a self-comparison control run in the same batch returned 100%.

Treat it as weaker than the first candidate. It is only just medium quality, and it comes from the sample that was assembled from 75% of its reads.

## Two cases the outside check changed

The pipeline first flagged four genomes. The SPIRE comparison changed two of them:

- **`SRR37316345.bin.74`, overturned to known.** It has no species-level match in the gut catalogue (141 _Anaerostipes hadrus_ genomes aligned, best 90.2% ANI) or in GTDB R232 (all 20 _Anaerostipes_ species, best 89.2%). But it matches a SPIRE v1 genome at 97.9% ANI over 66% of the bin (`spire_mag_02890600`, the representative of an unnamed cluster of 4 genomes). So it is a species that SPIRE already has, without a name, and that is missing from both of my screening references.
- **`SRR37316347.bin.77`, moved to borderline.** It sits at 94.97% ANI to an unnamed SPIRE _Gemmiger_ genome (`spire_mag_02290129`), after 1,110 of 1,125 SPIRE _Gemmiger_ and Ruminococcaceae representatives and 1,947 NCBI _Gemmiger_ genomes were compared. 15 SPIRE genomes could not be downloaded.

Screening against the gut catalogue and GTDB alone would have overstated novelty. The other borderline genome, `SRR37316340.bin.5`, is at 95.97% to a _Butyribacter_ genome.

## What a candidate does not show yet

- **It is a bin, not an isolate.** A genome bin from one sample can be chimeric or missing parts.
- **Binning depth is crude.** I took depth for binning from assembly k-mer coverage in a single sample, which is weaker than mapping reads across several samples.
- **The sketch is coarse near the line.** The catalogue comparison uses a 1,000-hash sketch. It is reliable well above or well below 95%, and less so near it.
- **The search was not exhaustive.** Genomes filed under other orders, and catalogues other than MGnify, GTDB, SPIRE and NCBI, were not searched.
- **Next steps before calling anything new:** re-bin with read mapping, run GTDB-Tk, check the 16S gene and other single-copy genes, and look for the same genome in other samples.
- **Seven samples is a pilot.** It says nothing about how often new species turn up in these populations.

## All the genomes

Every one of the 212 scored genomes is listed on GitHub with its sample, quality, closest reference and identity. The file also has the four genomes that did not match, and the species that turned up in more than one genome (the most widespread is _Succinivibrio_ sp000431835, in five genomes from five samples): **[every genome I checked](https://github.com/dhillonv10/dhillonv10.github.io/blob/main/data/gut-dark-matter/SPECIES_CHECKED.md)**.
