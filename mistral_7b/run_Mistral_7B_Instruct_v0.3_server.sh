#!/bin/bash
#SBATCH --job-name=vllm_mistral_7b
#SBATCH --partition=vulcan-ampere
#SBATCH --account=vulcan-metzler
#SBATCH --qos=vulcan-high
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:rtxa5000:1
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --output=mistral_7b/server_%j.out
#SBATCH --error=mistral_7b/server_%j.err

module load cuda/12.1.1

source /fs/nexus-scratch/bhetwal/vllm-env/bin/activate

# Run Mistral 7B Instruct v0.3 with vLLM
python -m vllm.entrypoints.openai.api_server \
    --model /fs/nexus-scratch/bhetwal/models/mistralai/Mistral-7B-Instruct-v0.3 \
    --host 0.0.0.0 \
    --port 8000 \
    --gpu-memory-utilization 0.85
