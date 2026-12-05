# Every genome we checked, and what it matched

Supporting table for the [gut dark-matter pilot](https://www.opsbug.com/posts/gut-dark-matter-pilot/) post on opsbug.com.

Seven public stool metagenomes (rural Cameroon children, PRJNA1422631; Indian tribal communities, PRJNA1266865) were assembled and binned into 528 genome bins. 212 of those passed the quality bar (at least 50% complete, under 10% contaminated) and were compared against the MGnify human-gut catalogue v3.0 (286,621 genomes) and GTDB R232. This file lists all 212, including the ones that turned out to be species that already exist.

| Outcome | Genomes |
|---|---:|
| Known species (≥96% identity to a reference) | 208 |
| Borderline (94–96%) | 2 |
| Candidate new species (outside checks complete) | 2 |

The 208 known genomes cover 155 distinct species. 158 of them match a species that has a catalogue entry but only a placeholder name (for example `CAG-791 sp000431495`), so it is catalogued but has never been formally described.

## How to read the tables

- **Quality**: HQ is ≥90% complete and <5% contaminated; MQ is ≥50% and <10% (CheckM2).
- **Identity**: percent identity to the closest reference. `catalogue sketch` is a size-corrected Mash identity against all 286,621 catalogue genomes; `skani ANI` is a full alignment, run whenever the sketch was below 96%.
- **Reference**: the genome it matched. MGYG IDs link to MGnify, GCA/GCF IDs to NCBI.
- Species and lineage names follow GTDB taxonomy as used by each catalogue.

## The four that did not match

| Genome | Sample | Quality | Closest relative found | Identity | Status |
|---|---|---|---|---:|---|
| `SRR37316371.bin.135` | Cameroon, Bokito | MQ, 69% / 0.6% | CALZFJ01 (Muribaculaceae) | 81.62% | **candidate new species** |
| `SRR37316347.bin.142` | Cameroon, Bokito | MQ, 60% / 4.9% | Coprococcus_C (Lachnospiraceae) | 90.51% | **candidate new species** |
| `SRR37316347.bin.77` | Cameroon, Bokito | MQ, 60% / 4.8% | Gemmiger (Ruminococcaceae) | 94.97% | **borderline** |
| `SRR37316340.bin.5` | Cameroon, Bokito | MQ, 54% / 0.3% | Butyribacter (Lachnospiraceae) | 95.97% | **borderline** |

`SRR37316345.bin.74` is not in this list: the pipeline flagged it, but it matched an unnamed SPIRE Anaerostipes genome at 97.9% and is counted as known. Details of each case are in the [post](https://www.opsbug.com/posts/gut-dark-matter-pilot/).

## Species seen in more than one genome

| Species | Family | Genomes | Samples |
|---|---|---:|---:|
| Succinivibrio sp000431835 | Succinivibrionaceae | 5 | 5 |
| Alloprevotella sp900539625 | Bacteroidaceae | 4 | 4 |
| Prevotella sp000436035 | Bacteroidaceae | 4 | 4 |
| Anthropogastromicrobium sp934292725 | Lachnospiraceae | 3 | 3 |
| Cryptobacteroides sp000433355 | UBA932 | 3 | 3 |
| Cryptobacteroides sp900545245 | UBA932 | 3 | 3 |
| Eshraghiella crossota | Lachnospiraceae | 3 | 3 |
| Limisoma sp000437795 | Muribaculaceae | 3 | 3 |
| Ruminococcoides intestinihominis | Acutalibacteraceae | 3 | 3 |
| Ruminococcus_C sp000433635 | Ruminococcaceae | 3 | 3 |
| Ruminococcus_C sp900545285 | Ruminococcaceae | 3 | 3 |
| UMGS363 sp900543105 | Ruminococcaceae | 3 | 3 |
| Vescimonas sp003487665 | Oscillospiraceae | 3 | 3 |
| Anaerotardibacter sp965147435 | Eggerthellaceae | 2 | 2 |
| Bacteroides_F pectinophilus | Lachnospiraceae | 2 | 2 |
| CAG-177 sp003514385 | Acutalibacteraceae | 2 | 2 |
| CAG-488 sp000434915 | Acutalibacteraceae | 2 | 2 |
| CAG-632 sp902464345 | Lachnospiraceae | 2 | 2 |
| Campylobacter_D sp900539255 | Campylobacteraceae | 2 | 2 |
| Catenibacterium sp900764565 | Coprobacillaceae | 2 | 2 |
| Cryptobacteroides sp000435075 | UBA932 | 2 | 2 |
| Cryptobacteroides sp934725575 | UBA932 | 2 | 2 |
| Dialister sp934178345 | Dialisteraceae | 2 | 2 |
| Duodenibacillus sp900544255 | Burkholderiaceae_F | 2 | 2 |
| Eubacterium_R sp000436835 | Acutalibacteraceae | 2 | 2 |
| Gemmiger qucibialis | Ruminococcaceae | 2 | 2 |
| PeH17 sp000435055 | CAG-138 | 2 | 2 |
| Prevotella hominis | Bacteroidaceae | 2 | 2 |
| Prevotella intestinihominis | Bacteroidaceae | 2 | 2 |
| Prevotella sp000436915 | Bacteroidaceae | 2 | 2 |
| Prevotella sp003447235 | Bacteroidaceae | 2 | 2 |
| Roseburia inulinivorans | Lachnospiraceae | 2 | 2 |
| Roseburia sp900546625 | Lachnospiraceae | 2 | 2 |
| UBA1829 sp900549045 | UBA1829 | 2 | 2 |
| Vescimonas fastidiosa | Oscillospiraceae | 2 | 2 |
| WG-1 sp900539665 | Succinivibrionaceae | 2 | 2 |

## All scored genomes, by sample

### SRR37316371 · Cameroon, Bokito

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR37316371), 9.3 billion bases. Assembly: 75,855 contigs ≥1.5 kb, 337 Mb, N50 5,897 bp. 133 bins, 53 scored: 52 known, 1 candidate new species.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.125` | HQ | 94.5 | 3.0 | 1.98 | CAG-177 sp003514385 | Bacillota › Acutalibacteraceae | 97.8 | [MGYG000890247](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000890247) | catalogue sketch | known |
| `bin.3` | MQ | 65.8 | 3.6 | 1.84 | CAG-488 sp000434915 | Bacillota › Acutalibacteraceae | 97.9 | [MGYG000879278](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000879278) | catalogue sketch | known |
| `bin.102` | HQ | 92.1 | 0.2 | 2.04 | Eubacterium_R sp900540235 | Bacillota › Acutalibacteraceae | 98.7 | [MGYG000907912](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000907912) | catalogue sketch | known |
| `bin.120` | MQ | 67.5 | 0.1 | 0.77 | Fimenecus sp004556705 | Bacillota › Acutalibacteraceae | 98.8 | [MGYG000840859](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000840859) | catalogue sketch | known |
| `bin.167` | MQ | 63.0 | 0.0 | 1.07 | Ruminococcoides intestinihominis | Bacillota › Acutalibacteraceae | 97.2 | [MGYG000907774](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000907774) | skani ANI vs MGnify | known |
| `bin.67` | MQ | 69.4 | 0.7 | 2.14 | UBA11524 sp000437595 | Bacillota › Aristaeellaceae | 98.0 | [MGYG000860120](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000860120) | catalogue sketch | known |
| `bin.4` | MQ | 76.2 | 2.3 | 2.21 | Ventricola sp900542395 | Bacillota › Aristaeellaceae | 98.1 | [MGYG000850410](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000850410) | catalogue sketch | known |
| `bin.136` | HQ | 91.0 | 2.9 | 2.32 | Butyricicoccus_A intestinisimiae | Bacillota › Butyricicoccaceae | 98.4 | [MGYG000906745](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000906745) | catalogue sketch | known |
| `bin.82` | MQ | 51.8 | 1.3 | 0.97 | PeH17 sp000435055 | Bacillota › CAG-138 | 98.1 | [MGYG000893868](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000893868) | catalogue sketch | known |
| `bin.7` | HQ | 91.5 | 0.1 | 2.16 | Dialister sp934178345 | Bacillota › Dialisteraceae | 97.1 | [MGYG000899225](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000899225) | catalogue sketch | known |
| `bin.106` | MQ | 72.5 | 3.5 | 2.16 | Anthropogastromicrobium sp934292725 | Bacillota › Lachnospiraceae | 98.4 | [MGYG000830259](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000830259) | catalogue sketch | known |
| `bin.203` | MQ | 63.6 | 0.1 | 1.50 | Bacteroides_F pectinophilus | Bacillota › Lachnospiraceae | 98.1 | [MGYG000861565](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000861565) | catalogue sketch | known |
| `bin.8` | MQ | 74.2 | 6.5 | 2.27 | CAG-590 sp000431135 | Bacillota › Lachnospiraceae | 98.2 | [MGYG000855770](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000855770) | catalogue sketch | known |
| `bin.60` | MQ | 93.9 | 7.5 | 2.63 | Coprococcus sp900548215 | Bacillota › Lachnospiraceae | 98.2 | [MGYG000878711](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000878711) | catalogue sketch | known |
| `bin.26` | MQ | 52.7 | 6.5 | 1.52 | Coprococcus_C sp022174665 | Bacillota › Lachnospiraceae | 97.6 | [MGYG000866714](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000866714) | skani ANI vs MGnify | known |
| `bin.14` | MQ | 85.7 | 3.6 | 2.17 | Eshraghiella crossota | Bacillota › Lachnospiraceae | 98.6 | [MGYG000137701](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000137701) | catalogue sketch | known |
| `bin.104` | HQ | 91.3 | 0.3 | 2.46 | Eshraghiella sp000431815 | Bacillota › Lachnospiraceae | 97.3 | [MGYG000838706](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000838706) | catalogue sketch | known |
| `bin.43` | MQ | 86.7 | 2.0 | 2.59 | Lachnospira eligens_A | Bacillota › Lachnospiraceae | 97.7 | [MGYG000846983](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000846983) | catalogue sketch | known |
| `bin.198` | HQ | 95.5 | 2.0 | 2.49 | Lachnospira hominis | Bacillota › Lachnospiraceae | 98.8 | [MGYG000840833](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000840833) | catalogue sketch | known |
| `bin.155` | MQ | 80.2 | 7.1 | 1.48 | Mediterraneibacter sp934309345 | Bacillota › Lachnospiraceae | 97.3 | [MGYG000859890](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000859890) | catalogue sketch | known |
| `bin.66` | MQ | 62.4 | 2.4 | 1.80 | Roseburia inulinivorans | Bacillota › Lachnospiraceae | 97.3 | [MGYG000904648](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000904648) | catalogue sketch | known |
| `bin.111` | MQ | 70.2 | 3.4 | 2.14 | Roseburia sp900543445 | Bacillota › Lachnospiraceae | 98.0 | [MGYG000161208](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000161208) | catalogue sketch | known |
| `bin.200` | MQ | 83.4 | 2.4 | 2.23 | Roseburia sp900546625 | Bacillota › Lachnospiraceae | 97.5 | [MGYG000844627](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000844627) | catalogue sketch | known |
| `bin.139` | MQ | 53.2 | 2.3 | 1.60 | Roseburia sp905209075 | Bacillota › Lachnospiraceae | 97.9 | [MGYG000140379](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000140379) | catalogue sketch | known |
| `bin.114` | MQ | 70.5 | 2.5 | 1.51 | Vescimonas fastidiosa | Bacillota › Oscillospiraceae | 98.0 | [MGYG000917856](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000917856) | catalogue sketch | known |
| `bin.61` | MQ | 84.0 | 1.1 | 1.60 | Angelakisella sp900547385 | Bacillota › Ruminococcaceae | 96.3 | [MGYG000859080](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000859080) | catalogue sketch | known |
| `bin.49` | MQ | 84.8 | 1.1 | 1.95 | Angelakisella sp934524965 | Bacillota › Ruminococcaceae | 98.2 | [MGYG000871493](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000871493) | catalogue sketch | known |
| `bin.1` | MQ | 81.3 | 4.0 | 2.14 | Gemmiger qucibialis | Bacillota › Ruminococcaceae | 98.5 | [MGYG000886349](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000886349) | catalogue sketch | known |
| `bin.83` | MQ | 64.7 | 2.1 | 1.14 | Ruminococcus sp934481385 | Bacillota › Ruminococcaceae | 99.3 | [MGYG000905793](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000905793) | catalogue sketch | known |
| `bin.182` | MQ | 87.2 | 0.0 | 1.56 | Ruminococcus_C sp000433635 | Bacillota › Ruminococcaceae | 98.2 | [MGYG000830167](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000830167) | catalogue sketch | known |
| `bin.91` | MQ | 67.8 | 1.3 | 1.52 | Ruminococcus_C sp900545285 | Bacillota › Ruminococcaceae | 99.0 | [MGYG000839309](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000839309) | catalogue sketch | known |
| `bin.141` | MQ | 82.8 | 0.3 | 2.24 | UMGS363 sp900543105 | Bacillota › Ruminococcaceae | 97.3 | [MGYG000854656](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000854656) | catalogue sketch | known |
| `bin.99` | MQ | 51.6 | 0.2 | 0.65 | CAG-628 sp934085635 | Bacillota_I › UBA660 | 98.1 | [MGYG000874955](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000874955) | catalogue sketch | known |
| `bin.13` | MQ | 80.9 | 9.7 | 1.74 | CAJLIR01 sp905206805 | Bacillota_I › UBA660 | 97.7 | [MGYG000846607](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000846607) | catalogue sketch | known |
| `bin.179` | MQ | 58.7 | 0.2 | 1.69 | Alloprevotella sp900539625 | Bacteroidota › Bacteroidaceae | 98.0 | [MGYG000864209](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000864209) | catalogue sketch | known |
| `bin.29` | MQ | 54.3 | 2.6 | 2.17 | Prevotella hominis | Bacteroidota › Bacteroidaceae | 96.1 | [MGYG000289071](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000289071) | skani ANI vs MGnify | known |
| `bin.181` | MQ | 61.1 | 3.3 | 1.95 | Prevotella sp000436035 | Bacteroidota › Bacteroidaceae | 97.8 | [MGYG000835374](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000835374) | catalogue sketch | known |
| `bin.142` | MQ | 63.5 | 2.8 | 2.20 | Prevotella sp900552515 | Bacteroidota › Bacteroidaceae | 97.4 | [MGYG000867778](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000867778) | catalogue sketch | known |
| `bin.135` | MQ | 69.0 | 0.6 | 1.88 | CALZFJ01 sp964459845 | Bacteroidota › Muribaculaceae | 81.6 | [GCA_964459845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964459845.1/) | skani ANI vs GTDB | **candidate new species** |
| `bin.174` | MQ | 77.4 | 1.0 | 2.02 | Limisoma sp000437795 | Bacteroidota › Muribaculaceae | 98.5 | [MGYG000031732](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000031732) | catalogue sketch | known |
| `bin.55` | MQ | 73.3 | 3.2 | 1.86 | Parabacteroides sp900549585 | Bacteroidota › Tannerellaceae | 98.9 | [MGYG000877416](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877416) | catalogue sketch | known |
| `bin.71` | MQ | 54.5 | 0.9 | 1.55 | Cryptobacteroides sp000434935 | Bacteroidota › UBA932 | 97.3 | [MGYG000893724](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000893724) | catalogue sketch | known |
| `bin.2` | MQ | 69.3 | 0.8 | 2.37 | Cryptobacteroides sp900545245 | Bacteroidota › UBA932 | 97.1 | [MGYG000134153](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000134153) | catalogue sketch | known |
| `bin.153` | MQ | 55.8 | 0.9 | 1.97 | Cryptobacteroides sp934725575 | Bacteroidota › UBA932 | 96.4 | [GCA_934725575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_934725575.1/) | skani ANI vs GTDB | known |
| `bin.36` | MQ | 83.6 | 0.1 | 1.69 | Stercorousia sp001765415 | Cyanobacteriota › Gastranaerophilaceae | 98.4 | [MGYG000867132](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000867132) | catalogue sketch | known |
| `bin.201` | MQ | 51.4 | 1.9 | 1.05 | Stercorousia sp934717855 | Cyanobacteriota › Gastranaerophilaceae | 98.3 | [MGYG000831983](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000831983) | catalogue sketch | known |
| `bin.129` | MQ | 63.4 | 1.2 | 1.03 | Avelusimicrobium alvi | Elusimicrobiota › Elusimicrobiaceae | 99.6 | [MGYG000838986](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000838986) | catalogue sketch | known |
| `bin.195` | MQ | 55.6 | 8.6 | 1.05 | JAFUYI01 sp900542055 | Pseudomonadota › CAG-239 | 98.1 | [MGYG000877427](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877427) | catalogue sketch | known |
| `bin.137` | MQ | 78.3 | 3.4 | 1.33 | UBA11549 sp900768185 | Pseudomonadota › CAG-977 | 99.0 | [MGYG000002648](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000002648) | catalogue sketch | known |
| `bin.87` | HQ | 93.3 | 0.2 | 3.94 | ECMA0423 sp047199055 | Pseudomonadota › Enterobacteriaceae | 99.7 | [MGYG000057933](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000057933) | catalogue sketch | known |
| `bin.68` | MQ | 75.5 | 1.8 | 0.67 | Enterousia sp900550565 | Pseudomonadota › Rs-D84 | 98.6 | [MGYG000835566](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000835566) | catalogue sketch | known |
| `bin.110` | MQ | 79.6 | 2.2 | 1.86 | Succinivibrio sp000431835 | Pseudomonadota › Succinivibrionaceae | 98.7 | [MGYG000053426](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000053426) | catalogue sketch | known |
| `bin.148` | HQ | 93.9 | 0.3 | 2.12 | Brachyspira aalborgi | Spirochaetota › Brachyspiraceae | 97.7 | [MGYG000877778](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877778) | catalogue sketch | known |

### SRR37316347 · Cameroon, Bokito

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR37316347), 12.0 billion bases. Assembly: 67,079 contigs ≥1.5 kb, 282 Mb, N50 5,441 bp. Assembled from the first 30 million of 40.1 million read pairs (the full set ran out of memory). 112 bins, 52 scored: 50 known, 1 borderline, 1 candidate new species.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.59` | MQ | 76.6 | 2.4 | 1.31 | Anaerotardibacter sp965147435 | Actinomycetota › Eggerthellaceae | 96.6 | [MGYG000899691](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000899691) | skani ANI vs MGnify | known |
| `bin.136` | HQ | 94.9 | 3.4 | 2.05 | CAG-177 sp000431775 | Bacillota › Acutalibacteraceae | 99.0 | [MGYG000188822](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000188822) | catalogue sketch | known |
| `bin.25` | MQ | 68.4 | 2.1 | 1.64 | CAG-488 sp000434915 | Bacillota › Acutalibacteraceae | 97.9 | [MGYG000879278](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000879278) | catalogue sketch | known |
| `bin.96` | MQ | 61.7 | 2.5 | 1.06 | Eubacterium_R sp000433975 | Bacillota › Acutalibacteraceae | 99.1 | [MGYG000828465](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000828465) | catalogue sketch | known |
| `bin.38` | MQ | 78.7 | 9.0 | 2.16 | Eubacterium_R sp000436835 | Bacillota › Acutalibacteraceae | 97.1 | [MGYG000843043](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000843043) | catalogue sketch | known |
| `bin.20` | MQ | 74.7 | 2.2 | 1.58 | Eubacterium_R sp900539325 | Bacillota › Acutalibacteraceae | 97.2 | [MGYG000877241](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877241) | catalogue sketch | known |
| `bin.75` | HQ | 99.9 | 1.1 | 2.07 | Ruminococcoides intestinihominis | Bacillota › Acutalibacteraceae | 98.5 | [MGYG000837907](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000837907) | catalogue sketch | known |
| `bin.112` | MQ | 68.4 | 0.9 | 1.77 | UBA10281 sp900767815 | Bacillota › Borkfalkiaceae | 97.6 | [MGYG000905970](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000905970) | catalogue sketch | known |
| `bin.131` | HQ | 92.8 | 0.2 | 1.94 | PeH17 sp000435055 | Bacillota › CAG-138 | 98.1 | [MGYG000885067](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000885067) | catalogue sketch | known |
| `bin.145` | HQ | 97.2 | 0.0 | 1.57 | CAG-349 sp003539515 | Bacillota › CAG-917 | 98.7 | [MGYG000841461](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000841461) | catalogue sketch | known |
| `bin.11` | MQ | 71.7 | 0.9 | 1.32 | CAG-475 sp963656415 | Bacillota › CAG-917 | 97.9 | [MGYG000260582](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000260582) | catalogue sketch | known |
| `bin.63` | MQ | 89.3 | 0.2 | 2.15 | Dialister sp934178345 | Bacillota › Dialisteraceae | 96.2 | [MGYG000912609](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000912609) | catalogue sketch | known |
| `bin.88` | MQ | 87.5 | 8.4 | 3.55 | Anthropogastromicrobium sp934292725 | Bacillota › Lachnospiraceae | 98.3 | [MGYG000877282](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877282) | catalogue sketch | known |
| `bin.81` | MQ | 76.2 | 3.3 | 1.94 | Bacteroides_F pectinophilus | Bacillota › Lachnospiraceae | 98.1 | [MGYG000861565](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000861565) | catalogue sketch | known |
| `bin.9` | HQ | 94.1 | 0.8 | 2.54 | CAG-632 sp902464345 | Bacillota › Lachnospiraceae | 99.0 | [MGYG000000627](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000000627) | catalogue sketch | known |
| `bin.44` | MQ | 100.0 | 5.6 | 2.41 | Coprococcus sp000433075 | Bacillota › Lachnospiraceae | 97.7 | [MGYG000909392](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000909392) | catalogue sketch | known |
| `bin.142` | MQ | 60.0 | 4.9 | 1.86 | Coprococcus_C sp900553925 | Bacillota › Lachnospiraceae | 90.5 | [MGYG000897818](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000897818) | skani ANI vs MGnify | **candidate new species** |
| `bin.140` | MQ | 69.2 | 4.1 | 1.78 | Jutongia sp934351255 | Bacillota › Lachnospiraceae | 98.4 | [MGYG000836781](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000836781) | catalogue sketch | known |
| `bin.28` | MQ | 85.2 | 0.7 | 1.97 | Oribacterium sp937927445 | Bacillota › Lachnospiraceae | 97.7 | [GCA_937927445.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937927445.1/) | skani ANI vs GTDB | known |
| `bin.118` | MQ | 74.9 | 4.1 | 1.97 | Otoolea fessa | Bacillota › Lachnospiraceae | 97.8 | [MGYG000835825](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000835825) | catalogue sketch | known |
| `bin.110` | MQ | 76.2 | 0.1 | 1.96 | Roseburia faecis | Bacillota › Lachnospiraceae | 98.3 | [MGYG000842310](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000842310) | catalogue sketch | known |
| `bin.18` | MQ | 86.8 | 9.2 | 2.91 | Roseburia sp900552085 | Bacillota › Lachnospiraceae | 98.0 | [MGYG000864869](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000864869) | catalogue sketch | known |
| `bin.91` | MQ | 63.6 | 0.4 | 1.92 | Roseburia sp900753715 | Bacillota › Lachnospiraceae | 98.4 | [MGYG000877008](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000877008) | catalogue sketch | known |
| `bin.125` | HQ | 98.3 | 1.3 | 2.62 | Roseburia_C amylophila | Bacillota › Lachnospiraceae | 98.5 | [MGYG000890246](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000890246) | catalogue sketch | known |
| `bin.83` | MQ | 64.8 | 1.9 | 1.66 | CAG-103 sp900543625 | Bacillota › Oscillospiraceae | 97.2 | [MGYG000128782](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000128782) | skani ANI vs MGnify | known |
| `bin.13` | MQ | 78.9 | 0.3 | 1.67 | F23-B02 sp003533405 | Bacillota › Oscillospiraceae | 98.2 | [MGYG000004486](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000004486) | catalogue sketch | known |
| `bin.52` | MQ | 79.7 | 1.6 | 1.96 | CAG-115 sp934481445 | Bacillota › Ruminococcaceae | 98.1 | [MGYG000861482](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000861482) | catalogue sketch | known |
| `bin.70` | MQ | 74.4 | 1.5 | 1.81 | Faecalibacterium sp934548045 | Bacillota › Ruminococcaceae | 98.1 | [MGYG000851957](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000851957) | catalogue sketch | known |
| `bin.102` | HQ | 99.8 | 2.5 | 2.33 | Hominimerdicola sp900539095 | Bacillota › Ruminococcaceae | 96.4 | [MGYG000106742](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000106742) | skani ANI vs MGnify | known |
| `bin.49` | MQ | 86.6 | 4.4 | 2.34 | Hominimerdicola sp934476685 | Bacillota › Ruminococcaceae | 97.8 | [MGYG000845823](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000845823) | catalogue sketch | known |
| `bin.108` | MQ | 82.7 | 0.0 | 1.79 | Ruminococcus_C sp000433635 | Bacillota › Ruminococcaceae | 98.7 | [MGYG000830167](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000830167) | catalogue sketch | known |
| `bin.93` | MQ | 71.1 | 1.8 | 1.65 | Ruminococcus_C sp900545285 | Bacillota › Ruminococcaceae | 98.5 | [MGYG000839309](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000839309) | catalogue sketch | known |
| `bin.122` | HQ | 92.5 | 0.1 | 2.49 | UMGS363 sp900543105 | Bacillota › Ruminococcaceae | 97.6 | [MGYG000910837](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000910837) | catalogue sketch | known |
| `bin.77` | MQ | 60.4 | 4.8 | 2.19 | unnamed SPIRE cluster spire_v1_095_000657882 | Bacillota › Ruminococcaceae | 95.0 | spire_mag_02290129 | skani ANI vs SPIRE | **borderline** |
| `bin.79` | HQ | 100.0 | 0.4 | 2.21 | Anaerovibrio sp900548165 | Bacillota › Selenomonadaceae | 97.8 | [MGYG000900153](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000900153) | catalogue sketch | known |
| `bin.31` | MQ | 75.3 | 4.5 | 1.74 | Catenibacterium sp900764565 | Bacillota_I › Coprobacillaceae | 97.5 | [MGYG000896368](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000896368) | catalogue sketch | known |
| `bin.135` | HQ | 91.9 | 3.1 | 1.47 | CAG-1000 sp934102215 | Bacillota_I › UBA660 | 98.4 | [MGYG000880876](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000880876) | catalogue sketch | known |
| `bin.124` | MQ | 69.5 | 0.2 | 1.76 | Alloprevotella sp900539625 | Bacteroidota › Bacteroidaceae | 98.1 | [MGYG000004329](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000004329) | catalogue sketch | known |
| `bin.99` | HQ | 91.0 | 1.4 | 2.44 | Alloprevotella sp900541575 | Bacteroidota › Bacteroidaceae | 98.2 | [MGYG000045668](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000045668) | catalogue sketch | known |
| `bin.12` | MQ | 74.2 | 1.1 | 2.16 | Prevotella sp000434975 | Bacteroidota › Bacteroidaceae | 97.2 | [MGYG000898715](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000898715) | catalogue sketch | known |
| `bin.105` | MQ | 71.6 | 7.2 | 2.62 | Prevotella sp000436035 | Bacteroidota › Bacteroidaceae | 97.9 | [MGYG000853548](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000853548) | catalogue sketch | known |
| `bin.127` | MQ | 88.8 | 1.4 | 2.65 | Cryptobacteroides sp000432515 | Bacteroidota › UBA932 | 97.2 | [MGYG000902740](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000902740) | catalogue sketch | known |
| `bin.55` | MQ | 59.9 | 2.1 | 1.83 | Cryptobacteroides sp000435075 | Bacteroidota › UBA932 | 97.5 | [MGYG000904151](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000904151) | catalogue sketch | known |
| `bin.116` | MQ | 82.4 | 5.0 | 2.60 | Cryptobacteroides sp900545245 | Bacteroidota › UBA932 | 97.1 | [MGYG000191809](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000191809) | catalogue sketch | known |
| `bin.54` | HQ | 97.0 | 0.6 | 3.41 | Cryptobacteroides sp934725575 | Bacteroidota › UBA932 | 96.7 | [MGYG000913499](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000913499) | skani ANI vs MGnify | known |
| `bin.103` | MQ | 80.5 | 1.3 | 1.30 | Duodenibacillus sp900544255 | Pseudomonadota › Burkholderiaceae_F | 98.5 | [MGYG000880296](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000880296) | catalogue sketch | known |
| `bin.144` | HQ | 98.1 | 0.2 | 1.45 | RUG410 sp934277545 | Pseudomonadota › CAG-239 | 98.5 | [MGYG000878050](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000878050) | catalogue sketch | known |
| `bin.104` | MQ | 53.3 | 0.0 | 0.79 | UBA2903 sp900768875 | Pseudomonadota › CAG-977 | 98.7 | [MGYG000052566](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000052566) | catalogue sketch | known |
| `bin.60` | HQ | 99.5 | 0.1 | 1.73 | SFHR01 sp934271525 | Pseudomonadota › Rhodocyclaceae | 99.7 | [MGYG000829107](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000829107) | catalogue sketch | known |
| `bin.17` | HQ | 90.7 | 0.7 | 2.71 | Succinivibrio sp000431835 | Pseudomonadota › Succinivibrionaceae | 98.9 | [MGYG000245267](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000245267) | catalogue sketch | known |
| `bin.138` | MQ | 84.8 | 0.1 | 2.35 | WG-1 sp900539665 | Pseudomonadota › Succinivibrionaceae | 99.5 | [MGYG000073928](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000073928) | catalogue sketch | known |
| `bin.76` | MQ | 54.2 | 0.7 | 1.99 | UBA1829 sp900549045 | Verrucomicrobiota › UBA1829 | 98.9 | [MGYG000097004](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000097004) | catalogue sketch | known |

### SRR37316345 · Cameroon, Bokito

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR37316345), 9.3 billion bases. Assembly: 51,478 contigs ≥1.5 kb, 230 Mb, N50 6,167 bp. 95 bins, 40 scored: 40 known.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.91` | MQ | 69.7 | 2.0 | 1.47 | Anaerotardibacter sp965147435 | Actinomycetota › Eggerthellaceae | 96.1 | [MGYG000899691](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000899691) | skani ANI vs MGnify | known |
| `bin.10` | MQ | 87.6 | 0.8 | 1.96 | Phascolarctobacterium_A sp022718015 | Bacillota › Acidaminococcaceae | 97.7 | [MGYG000876132](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000876132) | catalogue sketch | known |
| `bin.114` | HQ | 98.3 | 0.7 | 1.92 | Ruminococcoides intestinihominis | Bacillota › Acutalibacteraceae | 98.4 | [MGYG000837907](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000837907) | catalogue sketch | known |
| `bin.89` | HQ | 96.6 | 2.1 | 1.74 | CAG-492 sp000434335 | Bacillota › CAG-508 | 99.3 | [MGYG000834847](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000834847) | catalogue sketch | known |
| `bin.131` | HQ | 99.5 | 1.9 | 2.68 | CAG-632 sp902464345 | Bacillota › Lachnospiraceae | 99.3 | [MGYG000000627](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000000627) | catalogue sketch | known |
| `bin.33` | HQ | 100.0 | 0.8 | 2.74 | CAG-791 sp000431495 | Bacillota › Lachnospiraceae | 97.6 | [MGYG000823704](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000823704) | catalogue sketch | known |
| `bin.76` | MQ | 70.0 | 1.4 | 1.88 | Coprococcus_C sp934318045 | Bacillota › Lachnospiraceae | 97.6 | [MGYG000003458](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000003458) | catalogue sketch | known |
| `bin.29` | MQ | 84.5 | 0.7 | 2.32 | Lachnospira rogosae | Bacillota › Lachnospiraceae | 99.0 | [MGYG000847516](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000847516) | catalogue sketch | known |
| `bin.122` | MQ | 51.4 | 1.7 | 1.41 | Roseburia sp900546625 | Bacillota › Lachnospiraceae | 97.0 | [MGYG000865776](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000865776) | skani ANI vs MGnify | known |
| `bin.36` | MQ | 50.6 | 1.4 | 1.45 | UBA11957 sp934394565 | Bacillota › Lachnospiraceae | 97.8 | [MGYG000873776](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000873776) | catalogue sketch | known |
| `bin.74` | MQ | 80.5 | 8.0 | 2.16 | unnamed SPIRE cluster spire_v1_095_000112826 | Bacillota › Lachnospiraceae | 97.9 | spire_mag_02890600 | skani ANI vs SPIRE | known |
| `bin.85` | MQ | 61.4 | 3.5 | 1.21 | Hominicoprocola fusiformis | Bacillota › Oscillospiraceae | 98.7 | [MGYG000150593](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000150593) | catalogue sketch | known |
| `bin.30` | MQ | 67.1 | 4.7 | 1.68 | Vescimonas sp003487665 | Bacillota › Oscillospiraceae | 98.0 | [MGYG000899439](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000899439) | catalogue sketch | known |
| `bin.61` | MQ | 54.2 | 0.8 | 1.27 | Faecalibacterium prausnitzii_E | Bacillota › Ruminococcaceae | 97.5 | [MGYG000874577](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000874577) | catalogue sketch | known |
| `bin.110` | MQ | 51.7 | 0.3 | 1.45 | Gemmiger formicilis | Bacillota › Ruminococcaceae | 97.5 | [MGYG000897351](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000897351) | catalogue sketch | known |
| `bin.128` | MQ | 83.3 | 5.0 | 2.35 | Gemmiger qucibialis | Bacillota › Ruminococcaceae | 98.3 | [MGYG000886349](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000886349) | catalogue sketch | known |
| `bin.72` | MQ | 84.0 | 3.2 | 1.77 | Ruminococcus_C sp000433635 | Bacillota › Ruminococcaceae | 98.1 | [MGYG000830167](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000830167) | catalogue sketch | known |
| `bin.101` | MQ | 69.7 | 1.7 | 1.01 | Streptococcus salivarius | Bacillota › Streptococcaceae | 98.4 | [MGYG000227667](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000227667) | catalogue sketch | known |
| `bin.69` | MQ | 71.1 | 1.2 | 2.07 | Catenibacterium sp900764565 | Bacillota_I › Coprobacillaceae | 97.2 | [MGYG000896368](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000896368) | catalogue sketch | known |
| `bin.53` | MQ | 54.6 | 2.1 | 1.38 | Holdemanella sp900556915 | Bacillota_I › Erysipelotrichaceae | 97.5 | [MGYG000865419](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000865419) | catalogue sketch | known |
| `bin.26` | MQ | 59.5 | 0.2 | 1.55 | Alloprevotella sp900539625 | Bacteroidota › Bacteroidaceae | 98.2 | [MGYG000893664](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000893664) | catalogue sketch | known |
| `bin.32` | MQ | 55.6 | 2.5 | 1.55 | Prevotella intestinihominis | Bacteroidota › Bacteroidaceae | 98.3 | [MGYG000823546](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000823546) | catalogue sketch | known |
| `bin.11` | MQ | 82.6 | 0.4 | 2.69 | Prevotella pectinovora | Bacteroidota › Bacteroidaceae | 98.4 | [MGYG000835545](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000835545) | catalogue sketch | known |
| `bin.42` | MQ | 71.9 | 1.1 | 2.84 | Prevotella sp000436035 | Bacteroidota › Bacteroidaceae | 97.7 | [MGYG000853548](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000853548) | catalogue sketch | known |
| `bin.34` | MQ | 86.9 | 0.1 | 2.74 | Prevotella sp000436915 | Bacteroidota › Bacteroidaceae | 97.2 | [MGYG000840148](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000840148) | catalogue sketch | known |
| `bin.68` | HQ | 94.3 | 0.7 | 2.24 | Prevotella sp003447235 | Bacteroidota › Bacteroidaceae | 98.7 | [MGYG000848453](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000848453) | catalogue sketch | known |
| `bin.21` | MQ | 53.1 | 8.7 | 1.63 | Prevotella sp900546575 | Bacteroidota › Bacteroidaceae | 97.1 | [MGYG000018384](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000018384) | skani ANI vs MGnify | known |
| `bin.125` | MQ | 53.0 | 5.0 | 1.79 | Prevotella sp900557405 | Bacteroidota › Bacteroidaceae | 97.8 | [MGYG000197773](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000197773) | catalogue sketch | known |
| `bin.73` | MQ | 76.6 | 4.2 | 2.30 | Prevotella sp963587495 | Bacteroidota › Bacteroidaceae | 97.1 | [GCA_963587495.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963587495.1/) | skani ANI vs GTDB | known |
| `bin.20` | MQ | 52.3 | 2.7 | 1.35 | Limisoma sp000437795 | Bacteroidota › Muribaculaceae | 98.7 | [MGYG000277950](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000277950) | catalogue sketch | known |
| `bin.126` | HQ | 96.1 | 0.2 | 2.85 | Sodaliphilus sp004557565 | Bacteroidota › Muribaculaceae | 97.6 | [MGYG000208697](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000208697) | catalogue sketch | known |
| `bin.1` | MQ | 54.5 | 0.1 | 1.74 | Cryptobacteroides sp000433355 | Bacteroidota › UBA932 | 98.3 | [MGYG000844519](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000844519) | catalogue sketch | known |
| `bin.108` | HQ | 95.3 | 0.1 | 2.61 | Cryptobacteroides sp000435075 | Bacteroidota › UBA932 | 97.9 | [MGYG000911899](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000911899) | catalogue sketch | known |
| `bin.64` | HQ | 99.9 | 0.2 | 1.96 | Campylobacter_D sp900539255 | Campylobacterota › Campylobacteraceae | 98.3 | [MGYG000853560](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000853560) | catalogue sketch | known |
| `bin.48` | HQ | 94.8 | 2.4 | 1.89 | Zag111 sp002103105 | Cyanobacteriota › Gastranaerophilaceae | 98.4 | [MGYG000848015](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000848015) | catalogue sketch | known |
| `bin.60` | HQ | 93.2 | 0.3 | 1.99 | Zag111 sp003258735 | Cyanobacteriota › Gastranaerophilaceae | 98.7 | [MGYG000866783](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000866783) | catalogue sketch | known |
| `bin.115` | MQ | 62.1 | 0.0 | 0.65 | Enterousia sp900546225 | Pseudomonadota › Rs-D84 | 96.5 | [MGYG000914175](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000914175) | skani ANI vs MGnify | known |
| `bin.109` | MQ | 62.8 | 0.1 | 1.22 | Succinivibrio sp000431835 | Pseudomonadota › Succinivibrionaceae | 98.8 | [MGYG000076010](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000076010) | catalogue sketch | known |
| `bin.63` | MQ | 87.8 | 0.0 | 2.38 | WG-1 sp900539665 | Pseudomonadota › Succinivibrionaceae | 99.7 | [MGYG000104646](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000104646) | catalogue sketch | known |
| `bin.75` | MQ | 67.4 | 0.2 | 1.69 | Treponema_D succinifaciens | Spirochaetota › Treponemataceae | 98.8 | [MGYG000896303](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000896303) | catalogue sketch | known |

### SRR37316340 · Cameroon, Bokito

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR37316340), 8.8 billion bases. Assembly: 46,899 contigs ≥1.5 kb, 212 Mb, N50 6,531 bp. 99 bins, 38 scored: 37 known, 1 borderline.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.92` | MQ | 52.7 | 0.0 | 0.89 | Eubacterium_R sp000436835 | Bacillota › Acutalibacteraceae | 98.0 | [MGYG000841478](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000841478) | catalogue sketch | known |
| `bin.74` | MQ | 54.4 | 2.5 | 1.02 | Eubacterium_R sp900772705 | Bacillota › Acutalibacteraceae | 96.9 | [GCA_900772705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900772705.1/) | skani ANI vs GTDB | known |
| `bin.51` | MQ | 78.8 | 1.0 | 1.53 | Anaerotignum_A faecicola | Bacillota › Anaerotignaceae | 98.0 | [MGYG000012508](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000012508) | catalogue sketch | known |
| `bin.57` | MQ | 50.4 | 0.4 | 1.21 | Agathobaculum butyriciproducens | Bacillota › Butyricicoccaceae | 97.0 | [MGYG000824680](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000824680) | catalogue sketch | known |
| `bin.71` | MQ | 84.5 | 0.4 | 2.56 | Acetatifactor acetigignens | Bacillota › Lachnospiraceae | 97.6 | [MGYG000876936](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000876936) | catalogue sketch | known |
| `bin.47` | MQ | 93.9 | 7.2 | 3.87 | Anthropogastromicrobium sp934292725 | Bacillota › Lachnospiraceae | 98.2 | [MGYG000823260](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000823260) | catalogue sketch | known |
| `bin.64` | MQ | 51.7 | 9.9 | 2.32 | Blautia_A wexlerae | Bacillota › Lachnospiraceae | 98.1 | [MGYG000857821](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000857821) | skani ANI vs MGnify | known |
| `bin.5` | MQ | 54.1 | 0.3 | 1.48 | Butyribacter sp022766515 | Bacillota › Lachnospiraceae | 96.0 | [GCA_022766515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022766515.1/) | skani ANI vs GTDB | **borderline** |
| `bin.97` | MQ | 56.8 | 0.5 | 1.90 | CAG-882 sp900545175 | Bacillota › Lachnospiraceae | 98.2 | [MGYG000859720](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000859720) | catalogue sketch | known |
| `bin.53` | MQ | 56.2 | 0.1 | 1.60 | Coprococcus_C sp900539705 | Bacillota › Lachnospiraceae | 97.3 | [MGYG000835534](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000835534) | catalogue sketch | known |
| `bin.110` | MQ | 76.8 | 7.9 | 2.48 | Dorea_A sp019421265 | Bacillota › Lachnospiraceae | 97.7 | [MGYG000904320](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000904320) | catalogue sketch | known |
| `bin.121` | MQ | 61.3 | 2.3 | 1.14 | Eshraghiella crossota | Bacillota › Lachnospiraceae | 98.7 | [MGYG000859937](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000859937) | catalogue sketch | known |
| `bin.107` | MQ | 89.6 | 2.4 | 2.30 | Lachnospira intestinalis | Bacillota › Lachnospiraceae | 98.5 | [MGYG000834832](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000834832) | catalogue sketch | known |
| `bin.90` | MQ | 62.3 | 0.5 | 1.78 | Lachnospira sp934358235 | Bacillota › Lachnospiraceae | 98.5 | [MGYG000869429](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000869429) | catalogue sketch | known |
| `bin.29` | MQ | 88.8 | 1.9 | 3.09 | Roseburia intestinalis | Bacillota › Lachnospiraceae | 98.5 | [MGYG000853202](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000853202) | catalogue sketch | known |
| `bin.86` | MQ | 64.4 | 1.4 | 1.91 | Roseburia inulinivorans | Bacillota › Lachnospiraceae | 97.6 | [MGYG000908834](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000908834) | catalogue sketch | known |
| `bin.99` | MQ | 56.3 | 0.0 | 1.56 | Roseburia sp900548765 | Bacillota › Lachnospiraceae | 98.0 | [MGYG000909225](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000909225) | catalogue sketch | known |
| `bin.104` | MQ | 80.9 | 5.8 | 2.72 | Roseburia sp934320555 | Bacillota › Lachnospiraceae | 97.7 | [MGYG000848736](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000848736) | catalogue sketch | known |
| `bin.44` | MQ | 65.4 | 5.5 | 1.55 | Hominicoprocola sp003522105 | Bacillota › Oscillospiraceae | 98.8 | [MGYG000033905](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000033905) | catalogue sketch | known |
| `bin.89` | HQ | 99.5 | 0.3 | 2.52 | Ruminiclostridium_E siraeum | Bacillota › Ruminococcaceae | 97.7 | [MGYG000833635](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000833635) | catalogue sketch | known |
| `bin.11` | MQ | 53.6 | 2.0 | 1.36 | Ruminococcus_C sp900545285 | Bacillota › Ruminococcaceae | 98.5 | [MGYG000894329](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000894329) | catalogue sketch | known |
| `bin.43` | MQ | 81.2 | 2.0 | 2.27 | UMGS363 sp900543105 | Bacillota › Ruminococcaceae | 97.1 | [MGYG000910837](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000910837) | catalogue sketch | known |
| `bin.38` | MQ | 68.6 | 0.0 | 1.82 | Alloprevotella sp900539625 | Bacteroidota › Bacteroidaceae | 97.9 | [MGYG000153174](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000153174) | catalogue sketch | known |
| `bin.35` | MQ | 50.9 | 0.1 | 1.49 | Alloprevotella sp900542795 | Bacteroidota › Bacteroidaceae | 98.2 | [MGYG000895934](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000895934) | catalogue sketch | known |
| `bin.55` | MQ | 51.9 | 0.0 | 1.50 | Phocaeicola sp000434735 | Bacteroidota › Bacteroidaceae | 97.6 | [MGYG000851388](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000851388) | catalogue sketch | known |
| `bin.100` | MQ | 86.2 | 0.0 | 2.77 | Physcousia sp900543815 | Bacteroidota › Bacteroidaceae | 98.3 | [MGYG000149381](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000149381) | catalogue sketch | known |
| `bin.123` | MQ | 62.4 | 7.3 | 2.01 | Prevotella intestinihominis | Bacteroidota › Bacteroidaceae | 97.9 | [MGYG000823546](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000823546) | catalogue sketch | known |
| `bin.116` | MQ | 51.8 | 0.3 | 1.50 | Prevotella merdae | Bacteroidota › Bacteroidaceae | 98.6 | [MGYG000913461](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000913461) | catalogue sketch | known |
| `bin.49` | MQ | 67.5 | 5.5 | 2.45 | Prevotella sp000436035 | Bacteroidota › Bacteroidaceae | 97.7 | [MGYG000906155](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000906155) | skani ANI vs MGnify | known |
| `bin.61` | HQ | 90.9 | 1.7 | 2.74 | Prevotella sp000436915 | Bacteroidota › Bacteroidaceae | 98.0 | [MGYG000842054](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000842054) | catalogue sketch | known |
| `bin.76` | MQ | 50.8 | 1.1 | 1.29 | Prevotella sp002265625 | Bacteroidota › Bacteroidaceae | 98.4 | [MGYG000916753](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000916753) | catalogue sketch | known |
| `bin.33` | MQ | 71.8 | 0.1 | 1.70 | Prevotella sp003447235 | Bacteroidota › Bacteroidaceae | 98.9 | [MGYG000917407](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000917407) | catalogue sketch | known |
| `bin.62` | MQ | 80.7 | 0.5 | 2.57 | Prevotella sp900543975 | Bacteroidota › Bacteroidaceae | 97.9 | [MGYG000096790](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000096790) | catalogue sketch | known |
| `bin.80` | MQ | 62.7 | 3.5 | 2.00 | Prevotella sp900548745 | Bacteroidota › Bacteroidaceae | 98.1 | [MGYG000917489](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000917489) | catalogue sketch | known |
| `bin.12` | HQ | 94.1 | 3.1 | 3.07 | Cryptobacteroides sp000433355 | Bacteroidota › UBA932 | 98.3 | [MGYG000852727](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000852727) | catalogue sketch | known |
| `bin.81` | MQ | 83.1 | 0.5 | 2.70 | Cryptobacteroides sp900545245 | Bacteroidota › UBA932 | 96.8 | [MGYG000028832](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000028832) | skani ANI vs MGnify | known |
| `bin.23` | MQ | 51.4 | 0.0 | 1.09 | Campylobacter_D sp900539255 | Campylobacterota › Campylobacteraceae | 98.0 | [MGYG000177922](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000177922) | catalogue sketch | known |
| `bin.19` | HQ | 100.0 | 4.6 | 2.32 | Duodenibacillus sp900544255 | Pseudomonadota › Burkholderiaceae_F | 98.7 | [MGYG000907088](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000907088) | catalogue sketch | known |

### SRR33675873 · India, Telangana

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR33675873), 6.4 billion bases. Assembly: 17,869 contigs ≥1.5 kb, 82 Mb, N50 6,806 bp. 40 bins, 13 scored: 13 known.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.18` | MQ | 54.5 | 0.0 | 1.21 | CAMEON01 sp003150135 | Bacillota › CAG-272 | 99.0 | [MGYG000823694](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000823694) | catalogue sketch | known |
| `bin.34` | MQ | 62.0 | 1.3 | 1.53 | Eshraghiella crossota | Bacillota › Lachnospiraceae | 98.3 | [MGYG000900441](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000900441) | catalogue sketch | known |
| `bin.33` | MQ | 50.6 | 0.3 | 1.39 | Roseburia rectalis | Bacillota › Lachnospiraceae | 99.2 | [MGYG000024555](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000024555) | catalogue sketch | known |
| `bin.66` | MQ | 57.7 | 7.2 | 1.96 | CAG-170 sp002404795 | Bacillota › Oscillospiraceae | 98.0 | [MGYG000867157](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000867157) | catalogue sketch | known |
| `bin.21` | MQ | 51.5 | 0.2 | 1.05 | Vescimonas fastidiosa | Bacillota › Oscillospiraceae | 98.0 | [MGYG000214765](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000214765) | catalogue sketch | known |
| `bin.29` | MQ | 78.0 | 1.8 | 1.63 | Vescimonas sp003487665 | Bacillota › Oscillospiraceae | 98.5 | [MGYG000865846](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000865846) | catalogue sketch | known |
| `bin.52` | MQ | 54.8 | 0.7 | 0.96 | CAG-568 sp000434395 | Bacillota_I › CAG-288 | 99.0 | [MGYG000864119](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000864119) | catalogue sketch | known |
| `bin.67` | MQ | 60.9 | 8.1 | 2.40 | Prevotella hominis | Bacteroidota › Bacteroidaceae | 97.2 | [MGYG000091607](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000091607) | catalogue sketch | known |
| `bin.12` | MQ | 52.0 | 0.1 | 1.48 | Prevotella sp002251385 | Bacteroidota › Bacteroidaceae | 98.5 | [MGYG000165345](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000165345) | catalogue sketch | known |
| `bin.69` | MQ | 59.9 | 0.8 | 1.49 | Limisoma sp000437795 | Bacteroidota › Muribaculaceae | 99.3 | [MGYG000146518](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000146518) | catalogue sketch | known |
| `bin.27` | MQ | 52.4 | 0.1 | 0.97 | Duodenibacillus massiliensis | Pseudomonadota › Burkholderiaceae_F | 99.7 | [MGYG000071942](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000071942) | catalogue sketch | known |
| `bin.54` | MQ | 78.4 | 1.7 | 2.00 | Succinivibrio sp000431835 | Pseudomonadota › Succinivibrionaceae | 98.9 | [MGYG000911488](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000911488) | catalogue sketch | known |
| `bin.9` | MQ | 61.0 | 0.3 | 1.96 | UBA1829 sp900549045 | Verrucomicrobiota › UBA1829 | 99.3 | [MGYG000097004](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000097004) | catalogue sketch | known |

### SRR33675835 · India, Ladakh

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR33675835), 4.1 billion bases. Assembly: 17,332 contigs ≥1.5 kb, 63 Mb, N50 4,136 bp. 31 bins, 13 scored: 13 known.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.44` | MQ | 53.4 | 0.1 | 1.01 | Bifidobacterium adolescentis | Actinomycetota › Bifidobacteriaceae | 98.9 | [MGYG000836634](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000836634) | catalogue sketch | known |
| `bin.31` | MQ | 80.3 | 4.5 | 1.82 | Bifidobacterium infantis | Actinomycetota › Bifidobacteriaceae | 99.0 | [MGYG000194810](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000194810) | catalogue sketch | known |
| `bin.3` | MQ | 69.9 | 1.1 | 1.50 | CAG-177 sp003514385 | Bacillota › Acutalibacteraceae | 98.6 | [MGYG000037756](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000037756) | catalogue sketch | known |
| `bin.37` | MQ | 80.5 | 1.1 | 1.34 | Eubacterium_R sp900539775 | Bacillota › Acutalibacteraceae | 99.5 | [MGYG000221728](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000221728) | catalogue sketch | known |
| `bin.25` | MQ | 79.3 | 0.9 | 1.53 | Ligilactobacillus ruminis | Bacillota › Lactobacillaceae | 99.2 | [MGYG000872796](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000872796) | catalogue sketch | known |
| `bin.21` | MQ | 78.4 | 3.7 | 1.48 | Hominicoprocola sp900317525 | Bacillota › Oscillospiraceae | 98.2 | [MGYG000891428](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000891428) | catalogue sketch | known |
| `bin.4` | MQ | 79.7 | 2.6 | 1.52 | Vescimonas sp003487665 | Bacillota › Oscillospiraceae | 98.4 | [MGYG000261239](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000261239) | catalogue sketch | known |
| `bin.12` | MQ | 70.3 | 0.7 | 1.57 | UBA4951 sp900540385 | Bacillota_I › CAG-826 | 97.5 | [MGYG000836059](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000836059) | catalogue sketch | known |
| `bin.22` | MQ | 78.7 | 2.4 | 1.42 | Catenibacterium mitsuoka | Bacillota_I › Coprobacillaceae | 98.8 | [MGYG000834216](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000834216) | catalogue sketch | known |
| `bin.43` | MQ | 75.5 | 0.1 | 2.00 | Prevotella sp002299635 | Bacteroidota › Bacteroidaceae | 99.2 | [MGYG000864011](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000864011) | catalogue sketch | known |
| `bin.20` | MQ | 78.7 | 0.6 | 2.57 | Cryptobacteroides sp000433355 | Bacteroidota › UBA932 | 99.1 | [MGYG000836363](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000836363) | catalogue sketch | known |
| `bin.2` | HQ | 95.1 | 0.2 | 0.70 | Nanoperiomorbus sp958399925 | Patescibacteriota › Saccharimonadaceae | 98.3 | [MGYG000821435](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000821435) | catalogue sketch | known |
| `bin.19` | MQ | 89.6 | 1.3 | 1.78 | Succinivibrio sp000431835 | Pseudomonadota › Succinivibrionaceae | 99.1 | [MGYG000053426](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000053426) | catalogue sketch | known |

### SRR33675897 · India, Warli

[SRA run](https://www.ncbi.nlm.nih.gov/sra/SRR33675897), 6.7 billion bases. Assembly: 2,802 contigs ≥1.5 kb, 18 Mb, N50 13,141 bp. 18 bins, 3 scored: 3 known.

| Genome | Quality | Compl. % | Contam. % | Mb | Closest species | Phylum › Family | Identity % | Reference | Compared by | Call |
|---|---|---:|---:|---:|---|---|---:|---|---|---|
| `bin.3` | MQ | 86.4 | 1.4 | 1.44 | Allisonella histaminiformans | Bacillota › Dialisteraceae | 98.9 | [MGYG000907538](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000907538) | catalogue sketch | known |
| `bin.10` | HQ | 90.7 | 0.6 | 2.36 | Enterococcus faecalis | Bacillota › Enterococcaceae | 99.1 | [MGYG000253540](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000253540) | catalogue sketch | known |
| `bin.5` | MQ | 52.5 | 0.0 | 0.82 | Weissella paramesenteroides | Bacillota › Lactobacillaceae | 99.9 | [MGYG000849598](https://www.ebi.ac.uk/metagenomics/genomes/MGYG000849598) | catalogue sketch | known |

