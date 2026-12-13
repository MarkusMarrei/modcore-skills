# Changelog

All notable additions and cross-project rule updates to **ModCore Skills** are documented in this file.

## [1.0.0] - 2026-12-13
### Added
- Initial release of the portable **ModCore** Agent Skill (`skills/modcore/SKILL.md`) compliant with the open `agentskills.io` specification.
- Synthesized and cross-verified engineering findings from 7 source postmortems (`BotStudio +`, `BPMN_Studio +`, `Mensor +`, `Narrative Engine +`, `SLOVO +`, `SREDA AI Desktop +`, `SredaAI Mobail -`) into 8 modular domain cartridges under `skills/modcore/references/`.
- Added 4 operational modes in `SKILL.md`: Architecture Gatekeeper, Error Signature Matcher, Executable Guardrails, and Knowledge Ingestion (Mode 4) for appending future projects cleanly.
- Bundled 5 zero-dependency utility scripts under `skills/modcore/scripts/` (`free_ports.ps1`, `windows_ram_check.py`, `hf_model_fit.py`, `html_to_pdf_edge.py`, `patch_hf_gguf_metadata.py`).
- Bundled reusable templates under `skills/modcore/assets/` (`gitignore-ai-project.template`, `new-project-postmortem-template.md`).
- Added cross-harness installers (`install.ps1`, `install.sh`) supporting Claude Code, OpenAI Codex, Antigravity, and project-local `.agents/skills/`.
