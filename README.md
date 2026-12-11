# Phylogenomic Clustering of Danish _Listeria monocytogenes_ 

## Overview
This project performs a core-genome SNP phylogenetic analysis of Danish _Listeria monocytogenes_ isolates using publicly available whole-genome sequencing data from the European Nucleotide Archive (ENA)

Starts with Illumina NextSeq paired-end reads, the workflow downloads sequencing data, performs read quality control and preprocessing, assemble de novo genomes, assigns seven-locus MLST classifications (ST, CC and lineage), identifies core-genome SNPs, infers a phylogenetic tree, and integrates isolate metadata for visualization and summary analyses. 

The analysis investigates: 
- Whether isolates from similar sources cluster phylogenetically.
- Whether closely related isolates occur across similar or multiple sampling years.
- Whether phylogenetic clustering correspond to MLST classifications. 

### Dataset 
The dataset consists of __104 Danish _L. monocytogenes_ isolates__ selected from ENA project: 
[PRJEB56155](https://www.ebi.ac.uk/ena/browser/view/PRJEB56155). Recorded sampling years range from __1989-2018__, with 21 isolates having unknknown source and year.


| Source | Number of isolates |
|----------|----------:|
| Food | 65 |
| Production environment | 13 |
| Human | 5 |
| Unknown | 21 |
| __Total__ | __104__ |


#### Metadata
Metadata obtained from supplementary material associated with _Ivanova M, Kragh ML, Szarvas J, Tosun ES, Holmud NF, Gmeiner A, et al. Large-scale phenotypic and genomic analysis of Listeria monocytogenes reveals diversity in the sensitivity to quaternary ammonium compounds but not to peracetic acid. Appl Environ Microbiol. 2025 Apr 1;91(4). doi:10.1128/aem.01829-24 PubMed PMID: 40035557._ file "`data/Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx` (worksheet `Table S1`)"
Accession number list `data/acc.txt` has been created manually from metadata. 

### Workflow
```text
acc.txt -> download_fastq.sh -> raw paired-end FASTQ
                                   |
                                   v
                                fastp.sh
                                   |
                                   v
                             trimmed FASTQ
                                   |
                                   v
                                spades.sh
                                   |
                                   v
                                assemblies
                                   |
              +--------------------+--------------------+
              |                    |                    |
              v                    v                    v
         qc_spades.sh           mlst.sh               snp.sh
              |                    |                    |
       assembly statistics    MLST results       core SNP alignment
                                   |                    |
                                   |                    v
                                   |                 tree.sh
                                   |                    |
                                   |               snp_tree.newick
                                   |                    |
                                   +---------+----------+
                                             |
                              metadata integration / iTOL
```

#### Post workflow analysis:
|  `metadata_plots.py` | produces dataset overview figures. |
| `validation_qc_mlst.py` | compares MLST assignments against the source metadata |
|  `summarize_mlst.py` | generates report tables |


### Project Structure
The project organization was structured as: 

```text
phylogenomic_clustering/
│
├── data/
|   ├── raw/                 # downloaded FASTQ; usually not committed
|   ├── trimmed/             # processed FASTQ; usually not committed
|   ├── assemblies/          # SPAdes outputs; usually not committed
|   ├── snps/                # per-isolate Snippy outputs
│   ├── acc.txt
│   └── Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx
│
├── scripts/
│   ├── download_fastq.sh
│   ├── fastp.sh
│   ├── spades.sh
│   ├── qc_spades.sh
│   ├── mlst.sh
│   ├── snp.sh
│   ├── tree.sh
|   ├── download_snippy.sh
│   ├── metadata_plots.py
│   ├── prepare_iTOL_metadata.py
│   ├── validation_qc_mlst.py
│   └── summarize_mlst.py
│
├── figures/
│
├── res/                     # selected small results and summary tables
│
└── README.md
```

### Software
The project uses the listed software and tools.

| Software | Purpose |
|----------|---------|
| [fastp](https://github.com/OpenGene/fastp) | Read quality control and preprocessing |
| [SPAdes](https://github.com/ablab/spades) | De novo genome assembly |
| [SeqKit](https://bioinf.shenwei.me/seqkit/) | Assembly statistics and quality assessment |
| [BLAST+](https://www.ncbi.nlm.nih.gov/books/NBK279690/) | MLST allele identification using BLASTN |
| [Pasteur MLST database](https://bigsdb.pasteur.fr/listeria/) | Allele profiles and MLST classification |
| [Snippy](https://github.com/tseemann/snippy) | Reference-based SNP identification |
| [snippy-core](https://github.com/tseemann/snippy) | Core-genome alignment generation |
| [FastTree](https://morgannprice.github.io/fasttree/) | Approximate maximum-likelihood phylogenetic inference |
| [Python](https://docs.python.org/3/) | Metadata processing, validation and summarization |
| [pandas](https://pandas.pydata.org/docs/) | Tabular data processing and analysis |
| [Matplotlib](https://matplotlib.org/stable/) | Data visualization |
| [seaborn](https://seaborn.pydata.org/) | Statistical data visualization |
| [R](https://www.r-project.org/) | Generation of iTOL annotation files |
| [table2itol](https://github.com/mgoeker/table2itol) | Conversion of metadata tables into iTOL annotation files |
| [iTOL](https://itol.embl.de/) | Phylogenetic tree visualization and metadata annotation |
| [SLURM](https://slurm.schedmd.com/documentation.html) | HPC batch job scheduling |
| [Conda](https://docs.conda.io/) | Software environment management |

The workflow also uses standard shell utilities including `bash`, `curl`, `wget`, `awk`, and `sed`. Python scripts may require additional packages such as `openpyxl` to read Excel files.

## Reproducing the Analysis
The bioinformatic workflow was performed on the Technical University of Denmark's (DTU's) High Performance Computing (HPC) infrastructure, using SLURM batch scripts. Metadata processing, validation and visualization were performed using python and R. 

### Execution Order
The scripts should be executed in the following order: 

| Step | Script | Purpose |
|------|--------|---------|
| 0 | `download_fastq.sh` | Download paired-end sequencing reads from ENA |
| 1 | `fastp.sh` | Quality control and read preprocessing |
| 2 | `spades.sh` | De novo genome assembly |
| 2b | `qc_spades.sh` | Assembly quality assessment |
| 3 | `mlst.sh` | MLST classification |
| 4 | `snp.sh` | Core-genome SNP identification and alignment |
| 5 | `tree.sh` | Phylogenetic tree inference |
| 6 | `prepare_iTOL_metadata.py` | Prepare metadata for tree annotation |
| 7 | `validation_qc_mlst.py` | Validate MLST assignments |
| 8 | `summarize_mlst.py` | Generate MLST summary tables |
| 9 | `metadata_plots.py` | Generate dataset overview figures |

The MLST and SNP analyses run independently after assembly and can be run seperately. 

### Running SLURM Scripts

Batch scripts can be submitted using: 

```bash
sbatch scripts/download_fastq.sh
```

Subsequent scripts can be submitted in the same way after their required input files have been generated. 

### Important Considerations

1. Update all hardcoded input/output paths for your system, including the reference FASTA, MLST files, and Conda environment.
2. Load/install the software and dependencies recorded above.
3. Obtain the exact MLST allele FASTA files and profile table used in the analysis; keep their filenames and provenance.
4. Download reference assembly **GCF_000196035.1** and point `snp.sh` to the corresponding genomic FASTA.
5. Ensure directories exist and the output from each stage is available to the next stage.
6. Check SLURM resource settings for the available cluster. For example, `qc_spades.sh` requests one CPU but invokes SeqKit with eight threads.
7. Run `tree.sh` from the directory containing `core.aln`, or change the script to use an absolute input path.
8. Inspect job logs and validate downloaded/read and assembly files before downstream analysis.

## Pipeline Steps

### Step 0: Download Sequencing Data

| Item | Description |
|---|---|
| Script | `download_fastq.sh` |
| Software | Bash, curl, wget, awk, sed |
| Input | `data/acc.txt` (one accession in the first field of each line) |
| Output | `data/raw/ERRxxxx_1.fastq.gz` and `ERRxxxx_2.fastq.gz` |
| Execution | SLURM batch job |

The script does the following: 
1. Reads isolate accession numbers from acc.txt.
2. Queries the ENA API.
3. Retrieves associated run accessions.
4. Retrieves FASTQ download links.
5. Downloads paired-end FASTQ files.

Which ends up outputting the paired-end reads as "ERRxxxx_1.fastq.gz" and "ERRxxxx_2.fastq.gz" for each accession number. 

Note: The script does **not** perform a checksum-based integrity check, so downloaded file integrity should be checked separately when reproducing the analysis.


### Step 1: Quality Control and Read Pre-processing

| Item | Description |
|---|---|
| Script | `fastp.sh` |
| Software | fastp |
| Input | `data/raw/ERRxxxx_1.fastq.gz`, `ERRxxxx_2.fastq.gz` |
| Output | `data/trimmed/ERRxxxx_trim_1.fastq.gz`, `ERRxxxx_trim_2.fastq.gz` |
| Reports | Per-isolate HTML and JSON QC reports |
| Execution | SLURM batch job |

[`fastp`](https://github.com/OpenGene/fastp) performs both Quality Control (QC) and pre-processing in a single pass. The parameters used for `fastp` not included as default are listed below. 

| Parameter | Purpose |
|----------|----------|
| `--detect_adapter_for_pe` | Adapter detection in paired-end reads |
| `--trim_poly_g` | Remove polyG tails |
| `--cut_right` | Trim low-quality bases at read ends |
| `--correction` | Correct mismatches in overlapping pairs |


### Step 2: De Novo Assembly

| Item | Description |
|---|---|
| Script | `spades.sh` |
| Software | SPAdes |
| Input | `data/trimmed/ERRxxxx_trim_1.fastq.gz`, `ERRxxxx_trim_2.fastq.gz` |
| Main output | `data/assemblies/<run_accession>/contigs.fasta` |
| Setting | `--isolate` |
| Execution | SLURM batch job |

Paired-end trimmed reads are assembled de novo with [`SPAdes`](https://github.com/ablab/spades)in `--isolate` mode using script [`spades.sh`](scripts/spades.sh). Each accession gets its own assemby directory with `contigs.fasta`. 


### Step 2b: Quality assesment of Assemblies

| Item | Description |
|---|---|
| Script | `qc_spades.sh` |
| Software | SeqKit |
| Input | `data/assemblies/*/contigs.fasta` |
| Output | `assembly_stats.tsv`, `assembly_stats_clean.tsv` |
| Command | `seqkit stats -a -T` |
| Execution | SLURM batch job |

[`SeqKit`](https://bioinf.shenwei.me/seqkit/) summarizes assembly stats:
- number of contigs
- Total assembly length
- N50
- Average contig length
- GC content

The generated file has `assembly_stats_clean.tsv` is used since it contains isolate identifiers instead of file paths. 


### Step 3: MLST Typing

| Item | Description |
|---|---|
| Script | `mlst.sh` |
| Software | BLASTN 2.11.0, Bash, awk |
| Input | `data/assemblies/*/contigs.fasta` |
| Reference data | Pasteur allele FASTA files and profile table |
| Output | `mlst_results.tsv` |
| Execution | SLURM batch job |

[`BLASTN v2.11.0`](https://www.ncbi.nlm.nih.gov/books/NBK279690/) implements allele-profile matching using the Pasteur Institute _L. monocytogenes_ seven locus MLST scheme. Assembled contigs are searched for housekeeping genes `abcZ`, `bglA`, `cat`, `dapE`, `dat`, `ldh` and `lhkA`.

BLASTN identified an allele hit when it has: 
- 100% nucleotide identity
- Full-length coverage
- No mismatches 
- No gaps

All 7 allele identifers was then compared with the profile table 
`BIGSdb_997543_9092596014_53335.txt` to assign ST, CC and lineage. 


### Step 4: Core-genome SNP analysis

| Item | Description |
|---|---|
| Script | `snp.sh` |
| Software | Snippy and snippy-core |
| Input | `data/assemblies/*/contigs.fasta` |
| Reference | NCBI assembly `GCF_000196035.1` |
| Output | Per-isolate Snippy directories and `core.*` files |
| Environment | Dedicated Snippy Conda environment |
| Execution | SLURM batch job |

[`Snippy`](https://github.com/tseemann/snippy) is used as an assembly-based variant caller with `--ctgs`. Each assembly is aligned and compared with the reference genome `GCF_000196035.1_ASM19603v1_genomic.fna`. 

[`snippy-core`](https://github.com/tseemann/snippy) then combines the outputs into a core-genome alignment and produces core files. 

| File | Description | Purpose |
|------|-------------|---------|
| `core.aln` | Alignment containing only polymorphic positions from the core genome | Input for phylogenetic tree generation |
| `core.full.aln` | Alignment containing both invariant and polymorphic core-genome positions | Full core-genome sequence comparison |
| `core.ref.fa` | Reference sequence corresponding to the core-genome alignment | Reference sequence for the aligned core regions |
| `core.tab` | Tabular representation of core-genome variants | Inspection and comparison of SNP positions |
| `core.txt` | Summary statistics describing the core-genome alignment | Overview of alignment characteristics |

The core commands used for `snp.sh` is: 
```bash
#snippy
snippy --cpus "$SLURM_CPUS_PER_TASK" \
  --outdir "$OUT_DIR/$run_acc" \
  --ref "$REFERENCE" \
  --ctgs "$current_contig"

#snippy-core
snippy-core --ref "$REFERENCE" --prefix core "$OUT_DIR"/*
```

The phylogenetic tree inference was performed using `core.aln` because if its smaller size. It contains variant sites used in clustering. Invariant sites are removed from `core.aln`, which affect branch length and substitution model estimats, causing genomic distances to be less accurate. 


## Step 5: Phylogenetic tree generation 

| Item | Description |
|---|---|
| Script | `tree.sh` |
| Software | `FastTree v2.2` |
| Input | `core.aln` |
| Output | `snp_tree.newick` |
| Model | General Time Reversible (GTR) |
| Execution | SLURM batch job |

Phylogenetic tree generation is done using [`FastTree v2.2`](https://morgannprice.github.io/fasttree/) in the script `tree.sh` using the input "core.aln" to output a newick tree.
`FastTree` was run using the parameters `-nt` and `-gtr` and an approximate maximum-likelihood to produce the phylogenetic tree using the command:

```bash
FastTree -nt -gtr core.aln > fast_snp_tree.newick
```

| Parameter | Purpose |
|----------|----------|
| `-nt` | Nucleotide alignment |
| `-gtr` | General Time Reversible substitution model |

The tree was then visualized in [`iTOL`](https://itol.embl.de/), where it was midpoint-rooted and later annotated with metadata.

## Metadata Preparation 
The metadata had to be prepared for visualization multiple times to: 
- Visualizing of initial data 
- Verifying the MLST results compared to metadata
- Summarize the MLST results
- Metadata Integration and iTOL visualization

The purpose of all these extra steps are not all needed if you want to run the pipeline and end end up with an un-annotated tree. The only one needed for getting the final tree is __Metadata Integration and iTOL visualization__, with the others being checks of the data and results. 

### Visualization of initial data

| Item | Description |
|---|---|
| Script | `metadata_plots.py` |
| Software | Python, pandas, seaborn, Matplotlib, Excel-reading dependency |
| Input | `data/Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx`, sheet `Table S1` |
| Output | `figures/metadata_overview.png` (relative to working directory) |

The initial metadata gets filtered for Country (Denmark) and plots isolation year distributions and source counts. Unknown-source isolates are excluded in the timeline plot. 

### Validation of MLST

| Item | Description |
|---|---|
| Script | `validation_qc_mlst.py` |
| Software | Python and script dependencies |
| Input | MLST assignments and source metadata |
| Purpose | Check sample matching, missing isolates, and agreement in ST, CC, and lineage |

Results from the MLST classifications are compared to the MLST classifications in the metadata using `validation_qc_mlst.py` with the MLST results and metadata as input. 

This is done to: 
- Verify isolate consistency between metadata and observed MLST results.
- Compare assigned STs. 
- Compare assigned CCs.
- Compare assigned lineages.
- Detect missing isolates. 

### Summarize the MLST results

| Item | Description |
|---|---|
| Script | `summarize_mlst.py` |
| Software | Python and script dependencies |
| Input | MLST results and integrated metadata |
| Purpose | Produce summary tables for the accompanying report |

Generate tables for interpetation and reporting the data in: 
- MLST_summary.tsv
- ST_by_source.tsv
- CC_by_source.tsv
- Lineage_by_source.tsv
- ST_by_year.tsv
- MLST_detailed_table.tsv

The detailed results table can be found in the `res/` directory
Note: Output filenames are hardcoded near the bottom of the script. 

### Metadata Integration and iTOL visualization 

| Item | Description |
|---|---|
| Script | `prepare_iTOL_metadata.py` |
| Input | Original supplementary metadata and MLST results |
| Output | Integrated metadata table for iTOL, including `itol_metadata.tsv` |
| Additional tool | R and `table2itol` |
| Final output | Annotation files uploaded alongside the Newick tree |

The metadata used in the final tree has been taken from the MLST classification in Step 3 and the supplementary material `Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx`. It uses the identifiers from the suppliementary material and the MLST classifications from MLST results to: 
- Filters Danish isolates.
- Extract relevant metadata. 
- Merge metadata with MLST results.

The file `table2itol.R` is run on an interactive HPC node by launching R. 

```bash
#open R on interactive node
R
```

And executing these commands inside R:  

```r
#get interactive script
source("table2itol.R")

#define file to use
infiles <- c("itol_metadata.tsv")

#create annotation files
create_itol_files(
infiles,
identifier = "ID",
label = "Label",
directory = "itol_files"
)
```
To create annotation files for the metadata in iTOL. The metadata used includes isolation source, isolation year, lineage, CC and ST.







