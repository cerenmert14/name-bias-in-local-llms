#!/bin/bash
#SBATCH --job-name=vllm_phi35_mini
#SBATCH --partition=vulcan-ampere
#SBATCH --account=vulcan-metzler
#SBATCH --qos=vulcan-high
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:rtxa5000:1
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --output=phi35_mini/server_%j.out
#SBATCH --error=phi35_mini/server_%j.err

module load cuda/12.1.1

source /fs/nexus-scratch/bhetwal/vllm-env/bin/activate

# Run Phi-3.5 Mini Instruct with vLLM
python -m vllm.entrypoints.openai.api_server \
    --model /fs/nexus-scratch/bhetwal/models/microsoft/Phi-3.5-mini-instruct \
    --host 0.0.0.0 \
    --port 8000 \
    --gpu-memory-utilization 0.85 \
    --max-model-len 2048 \
    --max-num-seqs 8
