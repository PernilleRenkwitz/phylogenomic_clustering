# Phylogenomic Clustering of Danish _Listeria monocytogenes_ 

## Overview
This project performs a core-genome SNP phylogenetic analysis of Danish _Listeria monocytogenes_ isolates using publicly available whole-genome sequencing data from the European Nucleotide Archive (ENA)

The workflow starts from raw illumina NextSeq paired-end sequencing reads and does:

0. Downloads read data from ENA.
1. Performs read quality control and preprocessing. 
2. Generates de novo genome assemblies. 
3. Assigns MLST classifications (ST, CC and lineage).
4. Identifies core-genome SNPs.
5. Infers phylogenetic relationships.
6. Integrates metadata and prepares visualizations for iTOL.
7. Generates summary tables used in the accompanying report. 

The analysis investigates: 
- Whether isolates from similar sources cluster phylogenetically.
- Whether closely related isoaltes occur across similar or multiple sampling years.
- Whether phylogenetic clustering correspond to MLST classifications. 

### Dataset 
The dataset consists of 104 Danish _L. monocytogenes_ isolates selected from ENA project: PRJEB56155 (source: https://www.ebi.ac.uk/ena/browser/view/PRJEB56155)

Sampling years range from 1989 to 2018.

| Source | Number of isolates |
|----------|----------:|
| Food | 65 |
| Production environment | 13 |
| Human | 5 |
| Unknown | 21 |
| Total | 104 |

Metadata originate from: 
Ivanova et al. (2025). Large-scale phenotypic and genomic analysis of Listeria monocytogenes reveals diversity in the sensitivity to quaternary ammonium compounds but not to peracetic acid.


### Overall Workflow
```text
acc.txt
  |
  v
download_fastq.sh
  |
  v
Raw FASTQ
  |
  v
fastp.sh
  |
  v
Trimmed FASTQ
  |
  v
spades.sh
  |
  v
Assemblies
  |
  +--> qc_spades.sh
  |
  +--> mlst.sh
  |
  +--> snp.sh
          |
          v
       core.aln
          |
          v
       tree.sh
          |
          v
   snp_tree.newick
```

### Projct Structure
phylogenomic_clustering/
│
├── data/
│   ├── raw/
│   ├── trimmed/
│   ├── assemblies/
│   ├── snps/
│   ├── acc.txt
│   └── metadata files
│
├── scripts/
│   ├── download_fastq.sh
│   ├── fastp.sh
│   ├── spades.sh
│   ├── qc_spades.sh
│   ├── mlst.sh
│   ├── snp.sh
│   ├── tree.sh
│   ├── metadata_plots.py
│   ├── prepare_iTOL_metadata.py
│   ├── validation_qc_mlst.py
│   └── summarize_mlst.py
│
├── figures/
│
├── res/
│
└── README.md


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

## Reproducing the Analysis
The bioinformatic workflow was performed on the Technical University of Denmarks (DTUs) High Performance Computing (HPC) infrastructure, using SLURM batch scripts. 

Metadata processing, validation and visualization were performed using python and R. 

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

The MLST and SNP analyses run independantly after assembly and can be run seperately. 

### Running SLURM Scripts

Batch scripts can be submitted using: 

```bash
sbatch scripts/download_fastq.sh
```

Subsequent scripts can be submitted in the same way after their required input files have been generated. 

### Important Considerations

- File paths in scripts are configured for the original DTU HPC environment and must be updated before running elsewhere. 
- Required software must be updated before running the workflow elsewere. 
- The Snippy analysis uses a dedicated Conda Environment.
- The MLST analysis requires Pasteur Allele Sequences and corresponding profile database. 
- The reference genome must be downloaded before running Snippy.
- Each step depends on successful completion of its preceding input-generating steps. 
- Paths are hardcoded and need changing.
- Some output files are generated in the wrong directives and need to be moved before use. 

## Pipepline and overall workflow
The overall pipeline has 3 major categories: data acquision, bioinformatic workflow and result generation and validation. Some having been run using job scripts on DTU's hpc cluster and others run using python scripts. 

The overall steps performed and the associated scripts with input and output have been describe from step 0-X. 

### Step 0: Download Sequencing Data
The dataset is download from ENA using script `download_fastq.sh` which takes its input from `acc.txt`. 

The script does the following: 
1. Reads isolate accession numbers from acc.txt.
2. Queries the ENA API.
3. Retrieves associated run accessions.
4. Retrieves FASTQ download links.
5. Downloads paired-end FASTQ files.

Which ends up outputting the paired-end reads as "ERRxxxx_2.fastq.gz" and "ERRxxxx_2.fastq.gz" for each accession number. 

### Step 1: Quality Control and Read Pre-processing
This step is done in a single-pass with [fastp](https://github.com/OpenGene/fastp) that both does Quality Control (QC) and pre-processing. 

The script used for this is [`fastp.sh`](scripts/fastp.sh) that takes the raw reads as input and provides trimmed and cleaned "ERRxxxx_trim_1.fastq.gz" and "ERRxxxx_trim_2.fastq.gz" files. 
The resulting quality reports are outputted as HTML and JSON files for each isolate. 

The parameters used for `fastp` not included as default are listed below. 

| Parameter | Purpose |
|----------|----------|
| `--detect_adapter_for_pe` | Adapter detection in paired-end reads |
| `--trim_poly_g` | Remove polyG tails |
| `--cut_right` | Trim low-quality bases at read ends |
| `--correction` | Correct mismatches in overlapping pairs |


### Step 2: De Novo Assembly
De novo assembly is done with [SPAdes](https://github.com/ablab/spades) using script [`spades.sh`](scripts/spades.sh)`. The input is the cleaned fastq files and the output is the `contigs.fasta` assembly generated for each isolate. 

SPAdes have been run in `--isolate` mode. 

### Step 2b: Quality assesment of Assemblies
This is done using [SeqKit](https://bioinf.shenwei.me/seqkit/) in the script `qc_spades.sh`. It used the contig files from step 2 as input and creates "assembly_stats.tsv
assembly_stats_clean.tsv". 

The output files includes the assembly stats: 
- number of contigs
- Total assembly length
- N50
- Average contig length
- GC content

to evalute the quality of the contigs. 

### Step 3: MLST Typing
The MLST typing / classification is done using BLASTN in the script [`mlst.sh`](scripts/mlst.sh) and uses the contigs and the Pasteur Institute _L. monocytogenes_ MLST scheme with the following loci as input: 
- abcZ
- bglA
- cat
- dapE
- dat
- ldh
- lhkA

BLASTN was used for each locus to identify exact allele matches with: 
- 100% nucleotide identity
- Full-length coverage
- No mismatches 
- No gaps

Allelic profiles are matched against the Pasteur MLST profile database "BIGSdb_997543_9092596014_53335" to assign:
- Sequence type (ST)
- Clonal Complex (CC)
- Lineage 

### Step 4: Core-genome SNP analysis
High-confidence SNPs are generated using [Snippy](https://github.com/tseemann/snippy) combined with `snippy-core`. This is done using the script `snp.sh`, where the standard reference genome for _L. monocytogenes_ assemblies "GCF_000196035.1" has been used alongside the contigs as input.
The output from this are SNPS from each isolate and core files: 

File	Description
core.aln	Polymorphic core SNP positions only
core.full.aln	Complete core genome alignment

- core.aln
- core.full.aln
- core.ref.fa
- core.tab
- core

The core file used later for tree generation is "core.aln" because of file size and (INSERT REASON FOR WHY IT'S OKAY TO USE FOR THIS PROJECT).

The overall workflow for `Snippy`and `snippy-core` performed includes:
1. Align each assembly against the reference genome.
2. Identify High confidence SNPs.
3. Combine results into core files
(maybe describe in more details?)

## Step 5: Phylogenetic tree generation 
Phylogenetic tree generation is done using [FastTree v2.2](https://morgannprice.github.io/fasttree/) in the script `tree.sh` using the input "core.aln" to output a newick tree. 

`FastTree` was run using the parameters `-nt` and `gtr` and an approximate maximum-likelihood to produce the phylogenetic tree. 

| Parameter | Purpose |
|----------|----------|
| `-nt` | Nucleotide alignment |
| `-gtr` | General Time Reversible substitution model |

Note: core.aln was selected rather than core.full.aln because it contains only polymorphic positions and provides substantially reduced computational requirements while retaining the phylogenetically informative variation.

The tree was then visualized in [iTOL](https://itol.embl.de/). 

## Metadata Preparation 
The metadata had to be prepared for visualization multiple times to: 
- Visualizing of initital data 
- Verifying the MLST results compared to metadata
- Summarize the MLST results
- Metadata Integration and iTOL visualization

The purpose of all these extra steps are not all needed if you want to run the pipeline. The only one needed for getting the final tree is __Metadata Integration and iTOL visualization__, with the others being checks of the data and results. 

### Visualization of initial data
The initial metadata processing and visualization is done with the python script `metadata_plot.py` which takes: _Accession number_, _Isolation year_, _Country of collection_ and _Isolation source_ from [`Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx`](data/Lm_disinfectant_tolerance_Supplementary_material_11052024.xlsx).

### Validation of MLST
The results from the MLST typing has been compared to the MLST typing in the metadata using `validation_qc_mlst.py` with the MLST results and metadata as input. 

This is done to: 
- Verify isolate consistency between metadata and observed MLST results.
- Compare assigned STs. 
- Compare assigned CCs.
- Compare assigned lineages.
- Detect missing isolates. 

### Summarize the MLST results
This is done with `summarize_mlst.py` to generate tables for interpetation and reporting the data. It takes the MLST results as input and outputs: 
- MLST_summary.tsv
- ST_by_source.tsv
- CC_by_source.tsv
- Lineage_by_source.tsv
- ST_by_year.tsv
- MLST_detailed_table.tsv

The detailed results table can be found in the `res`/ directory. 

### Metadata Integration and iTOL visualization 
The metadata used in the final tree has been taken from the MLST classification in Step 3 and the metadata from another article (INSERT NAME OF METADATAFILE). 
This has been done using script `prepare_iTOL_metadata.py` which: 
- Filters Danish isolates.
- Extract relevant metadata. 
- Merge metadata with MLST results.

The output file created from this is then run with `table2itol.R` as an interactive job in an interactive node with the following commands: 

(WRAP COMMADS IN R SCRIPT SEGMENT)
#open R on interactive node
R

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
(END RSCRIPT CODE SEGMENT HERE)

To create annotation files for the metadata in iTOL. The metadata includes: 
- Isolation source 
- Isolation year
- Lineage
- CC
- ST





