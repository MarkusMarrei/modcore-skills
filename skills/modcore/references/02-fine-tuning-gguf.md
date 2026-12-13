# 02 — LLM Fine-Tuning, Dataset Engineering & GGUF Pipeline

## 1. Dataset Curation & Training Dynamics
- ❌ **Anti-Pattern 1 (Wikipedia Scraping & Machine Translation):** Using NLLB/Google Translate or scraped Wikipedia stubs for low-resource languages produces syntactic calques, broken grammatical cases, and ruined vowel harmony.
- ✅ **Verified Pattern:** Curate authentic literary, academic, or domain-native corpora ("Zero Wikipedia" ethos).
- ❌ **Anti-Pattern 2 (Short-Sample Skew → Early-Stop Collapse):** If >80% of training samples are 1–2 sentences, the model learns to emit `<|im_end|>` after 10–15 words regardless of prompt instructions.
- ❌ **Anti-Pattern 3 (Length Bias in Long-Form Prompts):** Asking a model to *"write 3,000–5,000 characters"* fails when training examples average 100–250 tokens—LLMs cannot count characters and stop around ~1,000 characters.
- ✅ **Verified Pattern (Archetype Matrix + Anchors):**
  - Balance datasets across explicit task archetypes (`translation_from`, `translation_to`, `concept_explanation`, `storytelling` 300–800+ chars, `dialogue`, plus `long_epics` at 1,000–1,500 tokens / 4,000–6,000 chars if long-form generation is needed).
  - Include reasoning anchors (~14% primary reasoning language, ~3% global bridge language) to prevent catastrophic forgetting of logic.
- ❌ **Anti-Pattern 4 (≥2 Epochs on Low-Resource Data):** Multi-epoch LoRA training over-penalizes rare tokens, memorizing exact strings and causing infinite repetition loops.
- ✅ **Verified Pattern:** Train for **strictly `num_train_epochs = 1.0`** with `shuffle(seed=42)`.

---

## 2. Cloud Multi-GPU Trap (Kaggle / 2x Tesla T4)
- ❌ **Anti-Pattern:** Splitting a ~4B FP16 model (~7.5 GB) across `2x Tesla T4` with `device_map="auto"`. Virtualized PCIe interconnects bottleneck backward-pass gradient sync, slowing training to **~47 seconds/step** (exceeding 9–12h Kaggle session quotas).
- ✅ **Verified Pattern:** Pick a backbone whose FP16 weights fit inside **one** 16 GB GPU (e.g., `Qwen 3 4B` = 7.5 GB), isolate strictly to GPU 0 (`os.environ["CUDA_VISIBLE_DEVICES"] = "0"`, `device_map={"": 0}`), and achieve **7–10 seconds/step** (~5x speedup).

---

## 3. Ten Verified Fine-Tuning, GGUF Conversion & HF Hub Fixes

| # | Symptom / Failure | Root Cause | Verified Fix |
| :--- | :--- | :--- | :--- |
| **1** | `ImportError: Found an incompatible version of torchao` | Pre-installed raw `torchao` in Python 3.13 breaks `peft` | Run `pip uninstall -y torchao` and monkey-patch `peft.import_utils.is_torchao_available = lambda: False` (and `peft.tuners.lora.torchao.is_torchao_available`) at script top. |
| **2** | `CUDA out of memory` when re-running notebook cell | Jupyter kernel keeps previous model weights in PyTorch allocator | Restart kernel cleanly, or execute `del model, trainer; gc.collect(); torch.cuda.empty_cache()`. |
| **3** | `TypeError: TrainingArguments.__init__() got unexpected keyword argument 'warmup_ratio'` | Deprecated/removed in `transformers 4.49+` | Always pass integer `warmup_steps=50`. |
| **4** | `ImportError: You need to install 'bitsandbytes'` | Missing compiled wheel on Python 3.13 | Unnecessary for LoRA (~33M trainable params ≈ 260 MB state). Use native `optim="adamw_torch"`. |
| **5** | `OutOfMemoryError` in `accelerator.backward(loss)` | 36-layer activation tensors consume >6.5 GB VRAM | Enable `model.gradient_checkpointing_enable()`, `per_device_train_batch_size=2`, `gradient_accumulation_steps=8` (activations drop from 6.5 GB → 0.4 GB). |
| **6** | 45–50s/step crawl across 2x T4 | PCIe DDP overhead on 4B model | Set `os.environ["CUDA_VISIBLE_DEVICES"] = "0"` and `device_map={"": 0}`. |
| **7** | HF `400 Bad Request: base_model_id "/kaggle/input/..." is not valid` | `peft` writes local input path into `adapter_config.json` & `README.md` | Run `scripts/patch_hf_gguf_metadata.py` to rewrite `base_model_name_or_path` and `base_model` to valid HF repo ID. |
| **8** | `convert_hf_to_gguf.py: invalid choice: 'q4_k_m'` | Python script only exports `bf16`, `f16`, `q8_0` | **2-step build:** (1) Export `--outtype bf16`; (2) Build C++ `llama-quantize` (`cmake -B llama.cpp/build -DGGML_NATIVE=OFF llama.cpp && cmake --build llama.cpp/build --target llama-quantize -j4`); (3) Quantize to `Q4_K_M`; (4) Delete temp `raw.gguf`. |
| **9** | `AttributeError: 'list' object has no attribute 'keys'` in GGUF conversion | Qwen `tokenizer_config.json` stores `extra_special_tokens` as `[]` instead of `{}` | Patch `extra_special_tokens` and `additional_special_tokens` from `list` to `{t: t}` dict using `scripts/patch_hf_gguf_metadata.py`. |
| **10** | `httpx2.ConnectError: getaddrinfo failed` on `s3-accelerate.amazonaws.com` | Regional ISP/network blocks or drops AWS S3 Accelerate LFS uploads | Use server-to-server `HfApi.create_commit` with `CommitOperationCopy` inside HF data centers. |

---

## 4. Reference Stable LoRA Config (1x 16 GB Tesla T4)
```python
lora_config = LoraConfig(
    task_type=TaskType.CAUSAL_LM,
    r=16, lora_alpha=32, lora_dropout=0.05,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
)
training_args = TrainingArguments(
    output_dir=OUTPUT_DIR,
    per_device_train_batch_size=2,
    gradient_accumulation_steps=8,  # Effective batch = 16
    learning_rate=2e-4,
    lr_scheduler_type="cosine",
    warmup_steps=50,
    num_train_epochs=1,
    fp16=True,
    optim="adamw_torch",
    report_to="none",
)
```
