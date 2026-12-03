#!/bin/bash
#SBATCH --job-name=install_snippy
#SBATCH --output=install_snippy_%j.log
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G

set -uo pipefail

ENV_DIR="/hpc/users/s204637/tools/conda_envs/snippy_env"


module load Anaconda3/2025.06-1
source "$(conda info --base)/etc/profile.d/conda.sh"

conda create -y \
    -p "$ENV_DIR" \
    --override-channels \
    -c conda-forge \
    -c bioconda \
    snippy

