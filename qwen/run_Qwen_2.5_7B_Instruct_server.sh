#!/bin/bash
#SBATCH --job-name=vllm_qwen
#SBATCH --partition=vulcan-ampere
#SBATCH --account=vulcan-metzler
#SBATCH --qos=vulcan-medium
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:rtxa6000:1
#SBATCH --mem=32G
#SBATCH --time=03:00:00
#SBATCH --output=qwen/server_%j.out
#SBATCH --error=qwen/server_%j.err

module load cuda/12.1.1

source /fs/nexus-scratch/bhetwal/vllm-env/bin/activate

# Use your local Qwen 7B model on A5000 GPU
python -m vllm.entrypoints.openai.api_server \
    --model /fs/nexus-scratch/bhetwal/models/Qwen/Qwen2.5-7B-Instruct \
    --host 0.0.0.0 \
    --port 8000 \
    --gpu-memory-utilization 0.85


python test_Qwen_2.5_7B_Instruct.py