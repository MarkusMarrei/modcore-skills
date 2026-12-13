<p align="center">
  <img src="docs/banner.jpg" alt="ModCore Skills Banner" width="100%" />
</p>

<h1 align="center">ModCore Skills</h1>

<p align="center">
  <strong>Universal, extensible Agent Skill (<code>SKILL.md</code>) packing battle-tested engineering patterns, anti-patterns, error signatures, and deterministic guardrails for AI coding agents.</strong>
</p>

<p align="center">
  <a href="https://agentskills.io">Agent Skills Standard</a> •
  <a href="#installation">Installation</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#extending-modcore">Extending ModCore</a> •
  <a href="README_RU.md">Русская версия</a>
</p>

---

## Why ModCore?

AI coding agents repeatedly hit the same silent walls: prompting LLMs to output raw 2D XML coordinates, running 4B+ local models inside Android memory limits, locking files inside OneDrive during Windows COM/ZIP builds, chaining `&&` in PowerShell 5.1, or hanging on headless `git push` credential prompts.

**ModCore** solves this by distilling empirical postmortems from 7 real-world AI, desktop, web, and mobile systems into a **cross-harness Agent Skill** built on progressive disclosure:
- **Zero context bloat:** `SKILL.md` acts as a compact router (~150 lines) with a Pre-Flight Checklist, Fast Decision Matrix, and Error-Signature lookup. Deep technical rules stay in modular `references/` cartridges loaded strictly on demand.
- **Executable guardrails:** Deterministic tasks (port cleanup, zero-dep OS RAM checks, Hugging Face LFS sizing, Edge Headless PDF export, PEFT/GGUF metadata patching) live in `scripts/` and consume **zero tokens** until executed.
- **Self-updating & extensible:** Built to absorb future projects cleanly without turning `SKILL.md` into an unmaintainable monolith.

---

## Compatible Harnesses

Follows the open **Agent Skills (`agentskills.io`)** specification using strictly portable YAML frontmatter (`name`, `description`, `license`, `metadata`):
- **Claude Code** (`~/.claude/skills/modcore/`)
- **OpenAI Codex / Codex CLI** (`~/.codex/skills/modcore/`)
- **Google Antigravity** (`~/.gemini/config/skills/modcore/` or workspace `.agents/skills/modcore/`)
- **Cursor / GitHub Copilot / Any `SKILL.md`-compatible agent** (`.agents/skills/modcore/`)

---

## Installation

### Option 1: Automated Installer (Recommended)

Clone the repository and run the cross-harness installer:

**Windows (PowerShell):**
```powershell
git clone https://github.com/MarkusMarrei/modcore-skills.git ; cd modcore-skills
.\install.ps1 -Target all
```
*(Supported `-Target` values: `claude`, `codex`, `antigravity`, `workspace`, `all`)*

**macOS / Linux:**
```bash
git clone https://github.com/MarkusMarrei/modcore-skills.git && cd modcore-skills
chmod +x install.sh && ./install.sh all
```

### Option 2: Manual Copy

Copy `skills/modcore/` directly into your target skill directory:

| Harness | Destination Path |
| :--- | :--- |
| **Project-local (shared via Git)** | `<your-project>/.agents/skills/modcore/` |
| **Claude Code (global)** | `~/.claude/skills/modcore/` |
| **OpenAI Codex (global)** | `~/.codex/skills/modcore/` |
| **Antigravity (global)** | `~/.gemini/config/skills/modcore/` |

---

## Architecture

```text
skills/modcore/
├── SKILL.md                                  # Core router, 4 operational modes, checklists & matrices
├── references/                               # Domain cartridges loaded only when triggered
│   ├── 01-local-ai-hardware.md               # llama.cpp, Vulkan/CUDA, APU/UMA, micro-orchestration, mobile reality
│   ├── 02-fine-tuning-gguf.md                # Zero-MT datasets, 1-epoch rule, 1x T4, 10 Kaggle/PEFT/GGUF fixes
│   ├── 03-architecture-mcp.md                # Dual-Engine LLM->DSL compilers, anti-spaghetti, audit, MCP stdio/SSE
│   ├── 04-windows-os-automation.md           # OneDrive locks, ASCII NDK paths, PowerShell 5.1, COM, Edge PDF
│   ├── 05-android-mobile.md                  # WebView ActionMode fix, splash, DownloadManager, LMK/thermals, TEE
│   ├── 06-frontend-ui-i18n.md                # HTTP 206 media proxy, React Flow resizing, DOM/FA fixes, i18n tabs
│   ├── 07-git-security-docs.md               # Headless Git push, PAT scopes, attribution, secrets, GEO/AEO docs
│   └── 08-contradictions-index.md            # Reconciled cross-project boundary conditions & source map
├── scripts/                                  # Zero-token deterministic utilities
│   ├── free_ports.ps1                        # Stop orphan Windows processes holding server TCP ports
│   ├── windows_ram_check.py                  # Zero-dep ctypes GlobalMemoryStatusEx / /proc/meminfo probe
│   ├── hf_model_fit.py                       # Hugging Face LFS-aware model size vs Total_RAM evaluator
│   ├── html_to_pdf_edge.py                   # Zero-dep HTML-to-PDF via Microsoft Edge Headless CLI
│   └── patch_hf_gguf_metadata.py             # Patch PEFT metadata & Qwen tokenizer JSON for HF/GGUF
└── assets/
    ├── gitignore-ai-project.template         # Hardened .gitignore for AI/Python/Node/Mobile repos
    └── new-project-postmortem-template.md    # Standardized ingestion template for future projects
```

---

## Extending ModCore

ModCore is designed to grow as you ship new projects (**Mode 4: Knowledge Ingestion** inside `SKILL.md`):

1. Document your completed or failed project using `skills/modcore/assets/new-project-postmortem-template.md`.
2. Ask your AI agent: *"Ingest this project postmortem into ModCore."*
3. The agent routes transferable lessons into existing `references/01..07` files or creates `references/09-<new-domain>.md` (adding one trigger row in `SKILL.md`), reconciles any conflicts in `08-contradictions-index.md`, and bumps `CHANGELOG.md`.

---

## License

Licensed under the [Apache License 2.0](LICENSE) — Copyright © Markus Marrei (`markus.marrei@gmail.com`).
