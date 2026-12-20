#!/bin/bash
#SBATCH --job-name=parametric_serial
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=256M
#SBATCH --time=00:02:00
#SBATCH --partition=standard
#SBATCH --output=simulation_%j.out
#SBATCH --error=simulation_%j.err
#SBATCH --account=compfor203f26s001_class

set -e

eval "$(mamba shell hook --shell bash)"
mamba activate ~/mamba_envs/parametric_serial

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export BLIS_NUM_THREADS=1

echo "Job ID: $SLURM_JOB_ID"
echo "Node: $SLURMD_NODENAME"
echo "Allocated CPUs: $SLURM_CPUS_PER_TASK"

python --version

echo "Running pytest tests"
python -m pytest tests/ -v

echo "Starting serial simulation"
python simulation.py
