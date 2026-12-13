# 01 — Local AI Inference, Hardware & Memory Management

## 1. Portable Desktop Runtime vs. External Dependencies
- ❌ **Anti-Pattern:** Requiring end users to install Docker, Ollama, PyTorch, or CUDA toolkits manually, or hard-coding NVIDIA CUDA as the sole GPU backend.
- ✅ **Verified Pattern:** Bundle pre-compiled standalone `llama.cpp` binaries (`llama-server.exe`, `llama-cli.exe`, `ggml.dll`, `llama.dll`, `ggml-cpu.dll`) inside the app distribution (`bin/llama/`) and auto-detect hardware at startup (`wmic`, `lspci`, `system_profiler`, Vulkan probes):
  - **AMD Radeon / iGPU (780M, 680M, Vega, RX) & Intel Iris Xe / Arc:** Vulkan (`-ngl 99`).
  - **NVIDIA GeForce / RTX:** CUDA 12 (`-ngl 99`).
  - **Apple Silicon (M1–M4):** Metal.
  - **CPU Fallback:** Multithreaded AVX2 / AVX-512 (`-t 8`).
- ✅ **Mandatory Flag for Long Context / RAG:** Pass `-fa on` (Flash Attention) to `llama-server`. Reduces VRAM consumption by up to **40%** at 4096–8192 token contexts and prevents quadratic memory spikes during RAG.

---

## 2. Windows APU / Unified Memory Architecture (UMA) Guardrails
On APU systems (e.g., AMD Ryzen + Radeon 780M), VRAM is dynamically allocated from shared system RAM. Windows 10/11 accumulates 6–10 GB in Standby List / Working Set, causing `VK_ERROR_OUT_OF_DEVICE_MEMORY`.

- ❌ **Anti-Pattern:** Force-killing user browsers or background Windows services (causes user anger, OS instability, and display driver crashes).
- ✅ **Verified Pattern (Working-Set Compaction + Priority + Strict Whitelist):**
  1. Compact non-critical process working sets right before starting `llama-server` via Win32 `kernel32.SetProcessWorkingSetSize(hProcess, -1, -1)` (`EmptyWorkingSet`), safely freeing **800 MB–2.5 GB** physical RAM to the pagefile.
  2. Set `llama-server` to `HIGH_PRIORITY_CLASS` (`0x00000080`) so Windows background interrupts do not tank token/sec throughput.
  3. **STRICT PROCESS WHITELIST — Never compact, throttle, or kill:**
     - **AMD:** `amdfendrs.exe`, `radeonsoftware.exe`, `amdow.exe`
     - **NVIDIA:** `nvcontainer.exe`, `nvdisplay.container.exe`
     - **Intel:** `igfx*.exe`, `arccontrol.exe`
     - **Windows Core:** `csrss.exe`, `dwm.exe`, `lsass.exe`, `services.exe`, `explorer.exe`

---

## 3. Hugging Face Hub Model Sizing & RAM Compatibility
- ❌ **Anti-Pattern 1 (`undefined GB` bug):** Reading only `item.get("size")` from Hugging Face API listings. Large `.gguf` weights store sizes inside `item["lfs"]["size"]`, leaving top-level `size` as `None`.
- ❌ **Anti-Pattern 2 (False RAM Warnings):** Comparing model weight size against instantaneous `available_ram_gb`. With browsers or editors open on a 16 GB PC, even a 0.7 GB model gets falsely flagged `"Exceeds RAM"`.
- ✅ **Verified Pattern:** Use `scripts/hf_model_fit.py` (or the fallback below) and evaluate against **Total Physical RAM** assuming pre-launch memory compaction:
  ```python
  size = item.get("size")
  if size is None or size == 0:
      lfs = item.get("lfs")
      if isinstance(lfs, dict):
          size = lfs.get("size", 0)
  size = int(size) if size else 0
  ```
  - `model_size * 1.25 <= Total_RAM * 0.70` → `recommended`
  - `model_size * 1.25 <= Total_RAM * 0.90` → `warning`
  - `model_size * 1.25 > Total_RAM * 0.90` → `not_recommended`

---

## 4. Multimodal Submodel Micro-Orchestration ("Division of Labor")
- ❌ **Anti-Pattern:** Running monolithic multimodal LLMs (LLaVA 7B/13B, Qwen-VL) or importing `torch`/`torchvision`/`diffusers`/`transformers` on 16 GB APU laptops. Vision encoders (CLIP/SigLIP) add 2–3 GB VRAM overhead, text collapses to 1–2 tok/s, and audio/image generation cannot share memory.
- ✅ **Verified Pattern:** Orchestrate specialized lightweight C++ / ONNX submodels around a fast text LLM:
  - **Vision (`onnxruntime` CPU):** ViT-GPT2 (`vit_encoder_quantized.onnx` + `gpt2_decoder_quantized.onnx`) on `CPUExecutionProvider` — **0 VRAM**, 400–800 ms; inject caption into LLM prompt inside `[USER_IMAGE_ANALYSIS]` tags.
  - **Speech-to-Text:** `whisper-cli.exe` + `ggml-tiny.bin` (75 MB) — 200–300 ms on WAV input.
  - **Text-to-Speech:** `piper.exe` + ONNX voice (~60 MB/voice) — ~0.15x real-time factor.
  - **Image Generation:** `sd-cli.exe` + 1-step distilled **SDXS-512** (`Q8_0 GGUF`, ~650 MB) over Vulkan — 1.5–3s per 512×512 image on integrated GPU.
  - **Hybrid Cloud Fallback ("Zero-VRAM Mode"):** Support OpenAI-compatible remote endpoints (OpenRouter, Ollama, vLLM). For regional providers like Sber GigaChat in Python, handle missing local root CAs (e.g., Russian Ministry of Digital Development root certs missing from Mozilla CA store → `SSLCertVerificationError`) and cache OAuth tokens (29-min TTL).

---

## 5. Mobile & WebView On-Device LLM Reality Check
- ❌ **Anti-Pattern 1 (Android WebView WebGPU/WASM):** Loading `WebLLM`, `Transformers.js`, or `ONNX Runtime Web` inside Android WebViews. Heap limits (512 MB–1 GB) trigger immediate LMK OOM crashes, OEM WebGPU/Vulkan shader drivers fragment/fail, and 1.5 GB+ weights bloat lightweight APKs.
- ❌ **Anti-Pattern 2 (Raw 4B–9B GGUF on Mobile CPUs):**
  - *Memory Reality:* On an 8 GB Android phone, OS + SurfaceFlinger consume **3.2–4.0 GB** and launcher/runtime consume **~1.0 GB**, leaving only **2.5–3.2 GB** contiguous RAM. A 4B model (~2.6 GB RSS + 0.5–1 GB KV cache) pushes memory pressure >92% → kernel **Low Memory Killer (LMK)** terminates with `SIGKILL (signal 9)` and **zero app crash logs**.
  - *Thermal Physics:* Sustained ARM big-core inference heats chassis >44°C within 2–3 minutes; SoC governors throttle clocks (2.8 GHz → 800 MHz), crashing speed from 12 tok/s to **1–2 tok/s** at ~1% battery/min drain.
- ❌ **Anti-Pattern 3 (Procedural Regex Fallbacks):** Template/regex text fallbacks feel immediately repetitive and broken to users.
- ✅ **Verified Mobile Alternatives:**
  1. **Hybrid Edge / Client-Server (Recommended):** Keep mobile UI, prompt templates, and decaying memory engine on-device; route inference to user's home PC (`Ollama` / `vLLM` / `Kobold.cpp` over Wi-Fi/Tailscale) or cloud API (<500 tokens/turn).
  2. **Strict Offline NPU Runtime:** Use **Google MediaPipe GenAI SDK** or **ONNX Runtime Mobile**, strictly capped at **1.0B–2.0B** models in vendor-validated **INT4** (not experimental 1.58-bit ternary weights unless kernels are proven present).
