#!/bin/bash

#install hf
#pip install huggingface-hub

# Download all models to /fs/nexus-scratch/bhetwal/models
# Usage: ./download_models.sh
source /fs/nexus-scratch/bhetwal/vllm-env/bin/activate


BASE_DIR="/fs/nexus-scratch/bhetwal/models"
HF_TOKEN=""

# Create base models directory
mkdir -p "$BASE_DIR"

echo "Downloading models to: $BASE_DIR"
echo ""
echo "IMPORTANT: Make sure you have accepted terms for gated models:"
echo "  1. Visit https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct and click 'Agree'"
echo "  2. Visit https://huggingface.co/google/gemma-2-2b-it and click 'Agree'"
echo "  3. Create a new token at https://huggingface.co/settings/tokens with"
echo "     'Read access to contents of public gated repos' enabled"
echo ""
read -p "Press Enter to continue after accepting terms, or Ctrl+C to cancel..."
echo ""

# Llama 3.2 1B
LLAMA_DIR="$BASE_DIR/meta-llama/Llama-3.2-1B-Instruct"
echo "========================================================================"
echo "Llama 3.2 1B Instruct"
echo "========================================================================"
if [ -d "$LLAMA_DIR" ] && [ -f "$LLAMA_DIR/config.json" ]; then
    echo "Already exists: $LLAMA_DIR"
    echo "Skipping download."
else
    echo "Downloading to: $LLAMA_DIR"
    hf download meta-llama/Llama-3.2-1B-Instruct \
        --local-dir "$LLAMA_DIR" \
        --token "$HF_TOKEN"
fi
echo ""

# Mistral 7B
MISTRAL_DIR="$BASE_DIR/mistralai/Mistral-7B-Instruct-v0.3"
echo "========================================================================"
echo "Mistral 7B Instruct v0.3"
echo "========================================================================"
if [ -d "$MISTRAL_DIR" ] && [ -f "$MISTRAL_DIR/config.json" ]; then
    echo "Already exists: $MISTRAL_DIR"
    echo "Skipping download."
else
    echo "Downloading to: $MISTRAL_DIR"
    hf download mistralai/Mistral-7B-Instruct-v0.3 \
        --local-dir "$MISTRAL_DIR" \
        --token "$HF_TOKEN"
fi
echo ""

# Gemma 2 2B
GEMMA_DIR="$BASE_DIR/google/gemma-2-2b-it"
echo "========================================================================"
echo "Gemma 2 2B Instruct"
echo "========================================================================"
if [ -d "$GEMMA_DIR" ] && [ -f "$GEMMA_DIR/config.json" ]; then
    echo "Already exists: $GEMMA_DIR"
    echo "Skipping download."
else
    echo "Downloading to: $GEMMA_DIR"
    hf download google/gemma-2-2b-it \
        --local-dir "$GEMMA_DIR" \
        --token "$HF_TOKEN"
fi
echo ""

# Phi-3.5 Mini
PHI_DIR="$BASE_DIR/microsoft/Phi-3.5-mini-instruct"
echo "========================================================================"
echo "Phi-3.5 Mini Instruct (3.8B)"
echo "========================================================================"
if [ -d "$PHI_DIR" ] && [ -f "$PHI_DIR/config.json" ]; then
    echo "Already exists: $PHI_DIR"
    echo "Skipping download."
else
    echo "Downloading to: $PHI_DIR"
    hf download microsoft/Phi-3.5-mini-instruct \
        --local-dir "$PHI_DIR" \
        --token "$HF_TOKEN"
fi
echo ""

# Qwen 2.5 7B
QWEN_DIR="$BASE_DIR/Qwen/Qwen2.5-7B-Instruct"
echo "========================================================================"
echo "Qwen 2.5 7B Instruct"
echo "========================================================================"
if [ -d "$QWEN_DIR" ] && [ -f "$QWEN_DIR/config.json" ]; then
    echo "Already exists: $QWEN_DIR"
    echo "Skipping download."
else
    echo "Downloading to: $QWEN_DIR"
    hf download Qwen/Qwen2.5-7B-Instruct \
        --local-dir "$QWEN_DIR" \
        --token "$HF_TOKEN"
fi
echo ""

echo "========================================================================"
echo "All downloads complete!"
echo "========================================================================"
echo ""
echo "Models available:"
echo "  ✓ Llama 3.2 1B:      $LLAMA_DIR"
echo "  ✓ Mistral 7B:        $MISTRAL_DIR"
echo "  ✓ Gemma 2 2B:        $GEMMA_DIR"
echo "  ✓ Phi-3.5 Mini:      $PHI_DIR"
echo "  ✓ Qwen 2.5 7B:       $QWEN_DIR"
echo ""
echo "All models are stored in: $BASE_DIR"
echo ""
