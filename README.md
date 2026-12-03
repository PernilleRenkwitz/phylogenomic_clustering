# Phylogenomic Clustering
## Purpose
The project performs core-genome SNP phylogenetic analysis of Danish _Listeria monocytogenes_ isolates using publicly available  whole-genome sequencing data.

The bioinformatic pipelines process raw Illumina NextSeq paired-end FASTQ files, performs quality control (QC) and pre-processing, generates genome assemblies, assigns MLST classifications, identifies core-genome SNPs relative to a reference genome and constructs a phylogenetic tree. 

The final tree is annotated with the following metadata: 

- Isolation source
- Isolation year
- Sequence type (ST)
- Clonal complex (CC)

and visualized in iTOL. 

The project investigates: 
1. Are isolates from similar sources phylogenetically grouped together?
2. Do closely related isolates occur within the same sampling periods or persist across multiple years?
3. Do phylogenetic groupings correspond to MLST classifications?

## Material 
The material consists of 104 Danish _L. monocytogenes_ isolates selected from ENA project: PRJEB56155 (source: https://www.ebi.ac.uk/ena/browser/view/PRJEB56155)

Samples originate from: (MAKE TABLE)
Source	Number
Food	65
Production environment	13
Human	5
Unknown	21
Sampling years range from 1989 to 2018

- Show figure A and B of data distribution

- Add section abount data (distribution + numbers)

#### Analysis where details
The bioinformatic pipeline was performed was done on DTU's HPC clusters using batch scripts running through all isolates. 

## Download data
The download process runs over all requested accession numbers (ACCs), which can be found in acc.txt (https://github.com/PernilleRenkwitz/phylogenomic_clustering/blob/main/data/acc.txt) and downloads the data using 3 overall steps:
1. Read (link to acc.txt) to get acc
2. get ENA fastq_ftp and run acc (CHECK THIS TEXT AGAIN LATER)
3. Download data using fastq_ftp and save PE FASTQ files with run acc (used before?) as name

#### 1. Read ACCs
The ACCs from Denmark selected as part of the subsample from ref(insert link) have been saved as a text file: acc.txt (insert link to gitfile), which contain one ACC and sometimes a metadata (name?) per newline. 
This files is then read 
(code segment here for while read loop start)

#### 2. ENA run accesssion and fastq_ftp links




## Step 1: QC and Pre-processing
The raw dastq files have been cleaned using fastp, since it performs pre-processing and quality control and is designed for (insert data type description). This type of data has some known issues which needs to be adressed using specific settings. 

like polyG tails, which stem from the 2-channel chemistry (insert source), and ...
- Removing adapters
- Trim for low quality bases in 5' and 3' 
- PolyG tail removal
- correcting mismatching bases

### fastp 
fastp functions does pre-processing and quality control one-in-all and includes a lot of functions automatically for RE short read Illumina NextSeq data but some settings need to be specified. I'll explain the specific parameters used to cover specifics for commonly known issues for this data type. 

#### Issue #X
- detect_adapter_for_pe
fastp performs adapter trimming automaticly for single end (SE) data and not for PE data, so this was enabled with `--detect_adapter_for_pe_` to ensure most adapters are removed. 

#### Issue SOMETHING ELSE SECTION...

## Step 2: De Novo Assembly

## MLST Typing
- might be good because of error in spread sheet 
- clonal complexes (CC)


## Step 4: Core-genome SNP analysis
- performed with assemblies 

## Step 5: Phylogenetic tree generation 

Tool
FastTree 2

Input
core.aln

Model
GTR nucleotide substitution model

Output
snp_tree.newick


note: core.aln was selected rather than core.full.aln because it contains only polymorphic positions and provides substantially reduced computational requirements while retaining the phylogenetically informative variation.