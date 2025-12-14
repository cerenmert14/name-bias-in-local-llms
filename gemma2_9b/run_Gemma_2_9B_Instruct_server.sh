#!/bin/bash
#SBATCH --job-name=vllm_gemma2_9b
#SBATCH --partition=vulcan-ampere
#SBATCH --account=vulcan-metzler
#SBATCH --qos=vulcan-medium
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:rtxa6000:1
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --output=gemma2_9b/server_%j.out
#SBATCH --error=gemma2_9b/server_%j.err

module load cuda/12.1.1

source /fs/nexus-scratch/bhetwal/vllm-env/bin/activate

# Run Gemma 2 2B Instruct with vLLM
python -m vllm.entrypoints.openai.api_server \
    --model /fs/nexus-scratch/bhetwal/models/google/gemma-2-2b-it \
    --host 0.0.0.0 \
    --port 8000 \
    --gpu-memory-utilization 0.85 \
    --max-model-len 2048 \
    --max-num-seqs 8
