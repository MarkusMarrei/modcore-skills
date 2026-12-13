---
name: modcore
description: >-
  Universal engineering playbook of battle-tested patterns, anti-patterns, error
  signatures, and hardware/OS boundary conditions synthesized from real-world AI,
  desktop, web, and mobile builds. Use when designing system architecture,
  integrating local LLMs or LoRA fine-tuning, debugging Windows/OneDrive/COM or
  Android WebView/NDK issues, building visual compilers or MCP servers,
  automating headless Git, or ingesting new project postmortems into ModCore.
license: Apache-2.0
metadata:
  author: Markus Marrei
  version: "1.0.0"
  repository: https://github.com/MarkusMarrei/modcore-skills
---

# ModCore — Universal Engineering Playbook & Anti-Pattern Guard

ModCore prevents AI agents from repeating expensive architectural dead ends, OS traps, and runtime crashes. It turns empirical postmortems into actionable pre-flight checks, error-signature lookups, and ready-to-run utility scripts.

---

## Universal Engineering Meta-Principles

Apply these invariants across **any** stack—even domains not yet covered in `references/`:

1. **Separate Probabilistic Semantics from Deterministic Execution:** Use LLMs for intent extraction, structured DSL emission, and prose; use deterministic algorithms for 2D coordinates, XML/code compilation, graph layout, and validation.
2. **Budget Memory from True OS Contiguous Headroom:** Never size models against marketing RAM specs or instantaneous free RAM caches; measure OS-reserved baselines (Android LMK, Windows Standby List, WebView heaps) first.
3. **Isolate Lock-Sensitive I/O from Cloud Sync & Non-ASCII Paths:** Keep Office COM files, archive assembly, and C++/NDK/Gradle build trees in pure-ASCII local temp or root paths (`os.tmpdir()`, `C:\src\...`), never inside `OneDrive\` or Unicode user directories.
4. **Prefer Zero-Dependency Native OS Primitives:** Before pulling heavy frameworks (`torch`, `WeasyPrint`, `psutil`, `GTK+`), check built-in OS capabilities (`ctypes`, Edge Headless CLI, native `DownloadManager`, `onnxruntime` CPU).
5. **Enforce Strict Protocol & Process Hygiene:** Keep `stdio` clean for JSON-RPC (`stderr`-only logging), reclaim orphan ports before binding servers, and strip credentials immediately after automated Git pushes.

---

## Operational Modes

### Mode 1: Architecture Gatekeeper (Before Writing Code)
Before implementing a new feature or proposing a stack:
1. Run the **Pre-Flight Check** below.
2. Check the **Fast Decision Matrix**. If a proposed design matches a documented `❌ Anti-Pattern`, **stop and warn the user** with the verified alternative and exact boundary condition before writing doomed code.

#### Pre-Flight Checklist
- [ ] **LLM vs. Code Split:** Is the LLM generating compact semantic DSL/JSON rather than raw 2D geometry or fragile string-concatenated boilerplate?
- [ ] **Hardware & Kernel Fit:** Does the target device actually possess the contiguous RAM/VRAM and tensor kernels (e.g., Vulkan `-ngl 99 -fa on` on desktop vs. `INT4`/NPU or Hybrid Edge on mobile) for the chosen model?
- [ ] **Path & Sync Safety:** Are temp archives, Office COM docs, and NDK/C++ builds isolated outside `OneDrive` and non-ASCII paths?
- [ ] **Shell Compatibility:** On Windows PowerShell 5.1, are commands chained with `;` (never `&&`) and multi-line Python scripts written to `.py` files invoked via `py`?
- [ ] **Process & Token Hygiene:** Do launchers clear orphan ports first, and are tokens/weights excluded from Git?

### Mode 2: Error Signature Matcher (During Debugging)
Match exact exception strings, symptoms, or platform glitches in the **Error Signatures Quick-Lookup** below, then read **only** the linked reference file in `./references/` to apply the verified root-cause fix.

### Mode 3: Executable Guardrails (`./scripts/`)
Do **not** rewrite fragile boilerplate from scratch when a deterministic script already exists. Execute bundled scripts directly (they consume zero context tokens until run):
- Clean stuck Windows TCP ports before server startup: [free_ports.ps1](./scripts/free_ports.ps1)
- Probe physical/available RAM without `psutil`: [windows_ram_check.py](./scripts/windows_ram_check.py)
- Check Hugging Face GGUF size (including `lfs.size`) vs. `Total_RAM`: [hf_model_fit.py](./scripts/hf_model_fit.py)
- Render print-CSS HTML to PDF via built-in Edge Headless: [html_to_pdf_edge.py](./scripts/html_to_pdf_edge.py)
- Patch PEFT `adapter_config.json` / `README.md` & Qwen tokenizer JSON before HF upload or GGUF export: [patch_hf_gguf_metadata.py](./scripts/patch_hf_gguf_metadata.py)
- Reusable templates: [gitignore-ai-project.template](./assets/gitignore-ai-project.template), [new-project-postmortem-template.md](./assets/new-project-postmortem-template.md)

### Mode 4: Knowledge Ingestion (Extending ModCore with New Projects)
When asked to add a new project, postmortem, or engineering lesson into ModCore:
1. Extract only **transferable** wins, failures, error signatures, and boundary conditions using [new-project-postmortem-template.md](./assets/new-project-postmortem-template.md) (strip machine-specific user paths and project lore).
2. Route entries into the matching `./references/0X-*.md` cartridge—or create `./references/09-<domain>.md` (and add one row to the Conditional Reference Routing table below) if it introduces a genuinely new domain (e.g., databases, backend scaling, CI/CD).
3. **Never silently overwrite an existing rule** if a new project behaves differently. Document the conflict and exact boundary condition in [08-contradictions-index.md](./references/08-contradictions-index.md), and add the project to the Source Provenance table.
4. Keep `SKILL.md` under ~300 lines; bump `metadata.version` and update `CHANGELOG.md`.

---

## Conditional Reference Routing (Load Only What You Need)

| Domain / Task Trigger | Read This Reference |
| :--- | :--- |
| Local `llama.cpp`, Vulkan/CUDA/Metal, Windows APU/UMA memory, Hugging Face sizing, multimodal submodels, mobile LLM limits | [01-local-ai-hardware.md](./references/01-local-ai-hardware.md) |
| Dataset curation, length bias, LoRA fine-tuning, Kaggle 1x vs 2x T4, `torchao`/`PEFT`/GGUF `llama-quantize` pipeline | [02-fine-tuning-gguf.md](./references/02-fine-tuning-gguf.md) |
| Dual-Engine LLM→DSL compilers, visual graph anti-spaghetti, static process audit, decaying memory, monorepo Zod + MCP (`stdio`/`SSE`) | [03-architecture-mcp.md](./references/03-architecture-mcp.md) |
| Windows PowerShell 5.1, OneDrive locks, non-ASCII build paths, zombie processes/ports, `ctypes` RAM, PowerPoint COM, Edge PDF | [04-windows-os-automation.md](./references/04-windows-os-automation.md) |
| Android WebView `ActionMode`/`PROCESS_TEXT`, splash screens, `DownloadManager` vs Doze, LMK/thermal lifecycle, TEE biometrics | [05-android-mobile.md](./references/05-android-mobile.md) |
| Browser `file://` media proxy (HTTP 206), React Flow resizing, safe HTML parsing, SPA DOM/FontAwesome bugs, i18n tabs, OLED UI | [06-frontend-ui-i18n.md](./references/06-frontend-ui-i18n.md) |
| Headless Windows Git pushes, PAT `workflow` scope, GitHub contributors, token hygiene, README screenshot alignment, GEO/AEO docs | [07-git-security-docs.md](./references/07-git-security-docs.md) |
| Conflicting findings across projects (e.g., Ternary 1.5-bit, Gemma-4 vs Qwen 3, Desktop vs Mobile AI) + source map | [08-contradictions-index.md](./references/08-contradictions-index.md) |

---

## Fast Decision Matrix

| Problem / Task | ❌ Anti-Pattern (Fails) | ✅ Verified Pattern (Works) | Boundary / Why |
| :--- | :--- | :--- | :--- |
| **LLM generating diagrams / code** | Direct 2D XML (`<bpmndi:BPMNDiagram>`) or string-concat boilerplate | **Dual-Engine:** LLM outputs semantic DSL/JSON; deterministic engine computes layout & code | LLMs are topologically blind in 2D; DSL cuts latency ~7x (30s → 2.7s). |
| **Incomplete user workflows** | Letting LLM hallucinate missing error/rejection steps | **Static Graph Audit + Maturity Score (0–100%)** + amber warning nodes + quick-replies | ~80% of specs omit negative paths; guessing causes prod hallucinations. |
| **Multimodal on 16 GB APU PCs** | Monolithic VLMs (LLaVA/Qwen-VL) or importing `torch`/`diffusers` | **Micro-Orchestration:** CPU ONNX vision + `whisper-cli` + `piper` + Vulkan `sd-cli` + `llama-server` | Monolith encoders eat 2–3 GB VRAM and drop text to 1–2 tok/s. |
| **Desktop APU VRAM exhaustion** | Killing user browsers or OS services | Win32 `SetProcessWorkingSetSize(-1, -1)` + `HIGH_PRIORITY_CLASS` + GPU/OS driver whitelist | Reclaims 800 MB–2.5 GB Standby List safely without driver crashes. |
| **On-device 4B–9B LLM on Android** | Raw `llama.cpp` GGUF or WebView WebGPU/WASM | **Hybrid Edge** (home PC / cloud API) **or** official NPU SDK (`MediaPipe`/`ONNX Mobile`) at **1B–2B INT4** | 8 GB phones have 2.5–3.2 GB free RAM → LMK `SIGKILL`, >44°C throttling. |
| **Ternary 1.5/1.58-bit (Bonsai)** | Running ternary weights on generic/mobile `llama.cpp` builds | Use **only** on desktop runtimes verified with custom ternary kernels; `Q4_K_M`/`INT4` elsewhere | Generic/ARM builds fail with `unknown tensor type` or unaccelerated fallback. |
| **4B LoRA on 2x T4 (Kaggle)** | `device_map="auto"` splitting model across 2 GPUs | Force 1 GPU (`CUDA_VISIBLE_DEVICES="0"`, `device_map={"": 0}`) + gradient checkpointing | PCIe sync slows 4B to 47s/step; 1x T4 runs at 7–10s/step (5x faster). |
| **Low-resource LLM fine-tuning** | Wikipedia/MT data, ≥2 epochs, or short-only samples | Authentic corpora + **strictly 1.0 epoch** + long/short archetypes + reasoning anchors | MT breaks cases; ≥2 epochs loop; short skew triggers early `<|im_end|>`. |
| **Local media in `localhost` UI** | Raw `C:\...` or `file:///` in `<img>`/`<video>` | Backend HTTP stream proxy (HTTP 206 Range) + `URL.createObjectURL()` for uploads | Chromium/WebKit blocks `file://` from HTTP origins. |
| **OneDrive & Unicode build paths** | Office COM, ZIP staging, or Android NDK inside `OneDrive\` / Unicode paths | Stage/build in `os.tmpdir()` or ASCII root (`C:\src\...`), then copy artifact | OneDrive locks files (`0x80004005`, `EBUSY`); non-ASCII breaks CMake/NDK. |
| **PowerShell 5.1 & headless Git** | `&&` chaining, inline quoted Python, or bare `git push` | `;` chaining, `.py` scratch scripts via `py`, `GIT_TERMINAL_PROMPT=0` + `-c credential.helper=` | PS 5.1 rejects `&&`; Windows Credential Manager hangs headless shells. |

---

## Error Signatures Quick-Lookup

| Exact Symptom / Error String | Root Domain | Reference |
| :--- | :--- | :--- |
| `VK_ERROR_OUT_OF_DEVICE_MEMORY` / `undefined GB` in HF Hub | Windows UMA / HF LFS sizing | [01-local-ai-hardware.md](./references/01-local-ai-hardware.md) |
| `SIGKILL (signal 9)` with zero Flutter logs / `unknown tensor type` | Android LMK / Ternary kernels | [01-local-ai-hardware.md](./references/01-local-ai-hardware.md) |
| `torchao` ImportError / `warmup_ratio` TypeError / `bitsandbytes` / `'list' object has no attribute 'keys'` | Python 3.13 / Transformers / Qwen GGUF | [02-fine-tuning-gguf.md](./references/02-fine-tuning-gguf.md) |
| `convert_hf_to_gguf.py: invalid choice: 'q4_k_m'` / `s3-accelerate` DNS fail / HF `400 base_model_id` | GGUF `llama-quantize` / HF Hub | [02-fine-tuning-gguf.md](./references/02-fine-tuning-gguf.md) |
| `unparsable content` in bpmn.io / `stdio` MCP JSON-RPC corruption | Direct LLM XML / `console.log` in MCP | [03-architecture-mcp.md](./references/03-architecture-mcp.md) |
| `HRESULT 0x80004005` / `EBUSY` / `Hiding window not allowed` / `\n` styling entire PPT frame | OneDrive lock / PowerPoint COM | [04-windows-os-automation.md](./references/04-windows-os-automation.md) |
| `The token '&&' is not a valid statement separator` / `WinError 10048` / `EADDRINUSE` | PowerShell 5.1 / Orphan ports | [04-windows-os-automation.md](./references/04-windows-os-automation.md) |
| Giant tablet text-selection overlay (`PROCESS_TEXT`) / `metadata_generation_command.txt` Gradle lock | Android WebView / Non-ASCII NDK path | [05-android-mobile.md](./references/05-android-mobile.md) |
| `Not allowed to load local resource` / frozen SPA buttons / FontAwesome icon overlap | Browser sandbox / DOM listeners / `::before` | [06-frontend-ui-i18n.md](./references/06-frontend-ui-i18n.md) |
| Headless `git push` hang / `without workflow scope` / `"No contributors"` on GitHub | Credential Manager / PAT / Author email | [07-git-security-docs.md](./references/07-git-security-docs.md) |
