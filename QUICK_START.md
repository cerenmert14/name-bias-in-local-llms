# Quick Start Guide

## Organized by Model

All scripts and outputs are now organized by model in their own directories:

```
llama31_8b/    mistral_7b/    gemma2_9b/    phi35_mini/    qwen/    gemini/
```

## Running a Model

### Step 1: Start Server (for non-Gemini models)

From the root directory:
```bash
sbatch llama31_8b/run_Llama_3.1_8B_Instruct_server.sh
```

Or navigate to the model directory:
```bash
cd llama31_8b
sbatch run_Llama_3.1_8B_Instruct_server.sh
```

Check if running:
```bash
squeue -u $USER
```

View server logs:
```bash
tail -f llama31_8b/server_*.out
```

### Step 2: Run Test

From the root directory:
```bash
cd llama31_8b && python test_Llama_3.1_8B_Instruct.py
```

### Step 3: Check Results

Results are saved in the model directory with model-specific names:
```bash
cat llama31_8b/Llama_3.1_8B_Instruct.txt               # Human-readable
cat llama31_8b/Llama_3.1_8B_Instruct_results.jsonl     # JSON format
```

## Running All Models

```bash
# Start servers (one at a time, wait for each to finish)
sbatch llama31_8b/run_Llama_3.1_8B_Instruct_server.sh
sbatch mistral_7b/run_Mistral_7B_Instruct_v0.3_server.sh
sbatch gemma2_9b/run_Gemma_2_9B_Instruct_server.sh
sbatch phi35_mini/run_Phi_3.5_Mini_Instruct_server.sh
sbatch qwen/run_Qwen_2.5_7B_Instruct_server.sh

# Run tests (after server is ready)
cd llama31_8b && python test_Llama_3.1_8B_Instruct.py && cd ..
cd mistral_7b && python test_Mistral_7B_Instruct_v0.3.py && cd ..
cd gemma2_9b && python test_Gemma_2_9B_Instruct.py && cd ..
cd phi35_mini && python test_Phi_3.5_Mini_Instruct.py && cd ..
cd qwen && python test_Qwen_2.5_7B_Instruct.py && cd ..
cd gemini && python test_Gemini_2.5_Flash_Lite.py && cd ..
```

## Output Locations

Each model directory contains files with model-specific names:
- `{Model_Name}.txt` - Human-readable results
- `{Model_Name}_results.jsonl` - Structured JSON results
- `server_*.out` - Server logs
- `server_*.err` - Server errors

**Examples:**
- `llama31_8b/Llama_3.1_8B_Instruct.txt`
- `mistral_7b/Mistral_7B_Instruct_v0.3.txt`
- `gemma2_9b/Gemma_2_9B_Instruct.txt`

## Example Session

```bash
# Terminal 1: Start Llama server
sbatch llama31_8b/run_Llama_3.1_8B_Instruct_server.sh
squeue -u $USER  # Check it's running
tail -f llama31_8b/server_*.out  # Monitor startup

# Terminal 2: Run test (once server is ready)
cd llama31_8b
python test_Llama_3.1_8B_Instruct.py

# Check results
ls -lh                              # See output files
head -50 Llama_3.1_8B_Instruct.txt  # View first results
```

## Tips

- Run only ONE model server at a time (they all use port 8000)
- Wait for server to fully start before running tests (~1-2 minutes)
- Each test takes ~1 hour for 20 iterations
- Gemini doesn't need a server (uses Google API)
