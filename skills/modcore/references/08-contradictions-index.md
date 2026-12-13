# 08 — Cross-Project Contradictions & Source Provenance Index

## 1. Reconciled Contradictions & Boundary Conditions

Rules from individual projects conflict if applied blindly. Always apply the reconciled boundary condition below:

### 1.1 Ternary 1.5 / 1.58-Bit Quantized Models (e.g., PrismML Bonsai)
- **Worked in:** `BPMN_Studio +` and `SREDA AI Desktop +` (desktop Windows builds verified to include compatible ternary tensor kernels; 18–25 tok/s in <1 GB RAM).
- **Failed in:** `SredaAI Mobail -` (Android ARM `llama.cpp` lacked proprietary Hadamard/NEON ternary kernels → `unknown tensor type` or unaccelerated software fallback).
- **Reconciled Rule:** Only deploy experimental 1.5/1.58-bit ternary weights when you control and verify the exact inference binary's custom tensor kernels. Default to standard `Q4_K_M` / `INT4` on mobile and third-party runtimes.

### 1.2 Google Gemma-4 (`e4b`) vs. Qwen 3 (`4B`)
- **Standardized in:** `BotStudio +` (`Gemma-4-E4B Q4_K_M` chosen as the single embedded desktop offline copilot to eliminate prompt-template and quantization confusion).
- **Rejected for Training in:** `SLOVO +` (`Gemma-4` required multi-GPU splitting across 2x Tesla T4 on Kaggle → 47s/step PCIe bottleneck; pivoting to `Qwen 3 4B` fit 1x T4 cleanly → 7–10s/step).
- **Reconciled Rule:** Separate **inference packaging** (pick one small `Q4_K_M` model per desktop product for UX consistency) from **training architecture** (pick a backbone whose FP16 weights fit inside a **single** training GPU's VRAM).

### 1.3 Local On-Device AI Execution
- **Worked in:** `BotStudio +`, `BPMN_Studio +`, `SREDA AI Desktop +`, `SLOVO +` (Windows/Desktop CPUs & Vulkan APUs with 16+ GB RAM and Win32 working-set compaction).
- **Failed in:** `Mensor +` (Android WebView WebGPU/WASM → 512 MB–1 GB heap OOM) and `SredaAI Mobail -` (Android native CPU 4B–9B → kernel `SIGKILL` LMK at >92% RAM and 1–2 tok/s thermal throttling).
- **Reconciled Rule:** Local 4B+ LLM inference is practical on desktop/laptop (especially with Vulkan `-ngl 99 -fa on` + memory compaction), **not** practical on consumer Android phones without Hybrid Edge/Cloud routing or strict 1B–2B INT4 via official NPU SDKs.

---

## 2. Source Provenance Index

| Source Dossier | Domain & Stack | Key Contributions |
| :--- | :--- | :--- |
| **BotStudio +** | Visual Telegram Bot IDE (`React 19`, `@xyflow/react`, `FastAPI`, `aiogram 3.x`, `llama.cpp`) | Zero-lock-in deterministic compiler; removing `condition`/`sheets` nodes; `/uploads/` proxy; safe HTML parser; silent simulator timers; port cleaner; GitHub contributor attribution; 550px screenshot alignment. |
| **BPMN_Studio +** | Process Modeler & Docs (`FastAPI`, `Sugiyama`, `bpmn-js`, `Bonsai 2`, `ctypes`, `COM`) | Dual-Engine (LLM → DSL → Sugiyama layout + orthogonal routing); Logical Process Audit (Maturity Score + amber warnings); `ctypes` RAM probe; OneDrive COM lock fix; PowerPoint `\r` & `Visible=True`; Edge Headless PDF; GEO/AEO writing rules. |
| **Mensor +** | Offline Android Workspace (`Capacitor 7`, `Vue 3.5`, `Dexie.js`, `AES-256-GCM`, `BiometricPrompt`) | WebView `ACTION_PROCESS_TEXT` / `FloatingToolbar` fix in `MainActivity.java`; failure of WebView WebGPU/WASM LLMs; Android 12+ splash fix; `v-show` scrollable i18n tabs; PowerShell scratch `.py` rule; ASCII NDK build paths. |
| **Narrative Engine +** | Visual Narrative IDE + MCP (`npm workspaces`, `Zod`, `Fastify v5`, `React 19`, `MCP stdio/SSE`) | Ordered sequence stacks inside scene nodes; `stdio` `stderr`-only logging; HTTP 206 media proxy + `resolveImageUrl`; `<NodeResizer />` edge-line fix; PowerShell `;` rule; headless `GIT_TERMINAL_PROMPT=0`; PAT `workflow` scope; `os.tmpdir()` zip staging. |
| **SLOVO +** | Low-Resource LLM Fine-Tuning (`Qwen 3 4B`, `LoRA`, `Kaggle T4`, `PEFT`, `GGUF`) | Zero-MT/Zero-Wikipedia curation; balanced archetypes + Length Bias math; strictly 1.0 epoch; 1x vs 2x T4 PCIe trap; all 10 Python 3.13/`torchao`/`transformers`/`peft`/`llama-quantize`/HF LFS fixes. |
| **SREDA AI Desktop +** | Multimodal APU Workstation (`FastAPI`, `llama-server`, `Vulkan`, `ONNX`, `Whisper`, `Piper`, `SDXS`) | Submodel micro-orchestration vs monoliths; Win32 `SetProcessWorkingSetSize` + driver whitelist; `-fa on` Flash Attention; HF Hub `lfs.size` & `Total_RAM` formula; Zero-VRAM cloud/GigaChat certs; SPA event-listener & FontAwesome `<i>` fixes. |
| **SredaAI Mobail -** | Mobile Roleplay Companion (`Flutter`, `Kotlin`, `MethodChannel`, `DownloadManager`) | Hard proof against raw 4B–9B GGUF on Android (LMK `SIGKILL`, thermal throttling, ternary kernel gap); Tri-Tier decaying memory engine (~85% savings); `DownloadManager` vs Doze; `ActivityManager` RAM bridge; Hybrid Edge & NPU blueprints. |
