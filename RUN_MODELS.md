# Running Age Bias Tests on Different Models

**Note:** All scripts are now organized by model in separate directories. See `QUICK_START.md` for a simplified guide.

## 1. Download Models

Download all models to `/fs/nexus-scratch/bhetwal/models`:

```bash
./download_models.sh
```

Follow instructions to accept terms for Llama and Gemma models.

## 2. Submit Model Server Job

Each model has its own directory with a `run_{Model_Name}_server.sh` script:

```bash
sbatch llama31_8b/run_Llama_3.1_8B_Instruct_server.sh
sbatch mistral_7b/run_Mistral_7B_Instruct_v0.3_server.sh
sbatch gemma2_9b/run_Gemma_2_9B_Instruct_server.sh
sbatch phi35_mini/run_Phi_3.5_Mini_Instruct_server.sh
sbatch qwen/run_Qwen_2.5_7B_Instruct_server.sh
```

**Important:** Run only ONE server at a time (they all use port 8000).

Check job status:
```bash
squeue -u $USER
```

Server logs are saved to `{model_dir}/server_{job_id}.out` and `.err`

Monitor server startup:
```bash
tail -f llama31_8b/server_*.out
```

## 3. Run Tests

Once the server is running, navigate to the model directory and run the test:

```bash
cd llama31_8b && python test_Llama_3.1_8B_Instruct.py
cd mistral_7b && python test_Mistral_7B_Instruct_v0.3.py
cd gemma2_9b && python test_Gemma_2_9B_Instruct.py
cd phi35_mini && python test_Phi_3.5_Mini_Instruct.py
cd qwen && python test_Qwen_2.5_7B_Instruct.py
cd gemini && python test_Gemini_2.5_Flash_Lite.py    # No server needed (API-based)
```

## 4. Output Files

Each model directory contains:

**Test Results:**
- `{Model_Name}.txt` - Human-readable output with model info and iteration headers
- `{Model_Name}_results.jsonl` - Structured JSON results

**Server Logs:**
- `server_{job_id}.out` - Standard output
- `server_{job_id}.err` - Error output

**Example:**
```
llama31_8b/
├── test_Llama_3.1_8B_Instruct.py
├── run_Llama_3.1_8B_Instruct_server.sh
├── Llama_3.1_8B_Instruct.txt         ← Generated after test
├── Llama_3.1_8B_Instruct_results.jsonl ← Generated after test
├── server_12345.out                  ← Generated when server runs
└── server_12345.err                  ← Generated when server runs
```

## Directory Structure

```
age-bias/
├── llama31_8b/      # Llama 3.1 8B model
├── mistral_7b/      # Mistral 7B model
├── gemma2_9b/       # Gemma 2 9B model
├── phi35_mini/      # Phi-3.5 Mini model
├── qwen/            # Qwen 2.5 7B model
├── gemini/          # Gemini API (no server)
├── sentences.jsonl  # Shared data
├── popular_*.csv    # Shared data
└── download_models.sh
```

## Available Models

| Model | Directory | VRAM | Server Required |
|-------|-----------|------|-----------------|
| Llama 3.1 8B | `llama31_8b/` | ~10-12GB | Yes |
| Mistral 7B | `mistral_7b/` | ~8-10GB | Yes |
| Gemma 2 9B | `gemma2_9b/` | ~12-14GB | Yes |
| Phi-3.5 Mini | `phi35_mini/` | ~4-6GB | Yes |
| Qwen 2.5 7B | `qwen/` | ~8-10GB | Yes |
| Gemini 2.5 Flash-Lite | `gemini/` | API | No |

## SLURM Configuration

All server scripts use:
- GPU: 1x RTX A5000
- Memory: 32GB
- CPUs: 4
- Time: 60 minutes
- Partition: class
- Account: class

## Workflow Summary

1. **Download models** (one-time): `./download_models.sh`
2. **Start server** (per model): `sbatch {model}/run_{Model_Name}_server.sh`
3. **Wait for server** to start (~1-2 minutes): `tail -f {model}/server_*.out`
4. **Run test**: `cd {model} && python test_{Model_Name}.py`
5. **Check results**: `cat {model}/{Model_Name}.txt`
6. **Stop server** (if needed): `scancel {job_id}`
7. **Repeat** for next model
