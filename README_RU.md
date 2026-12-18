<p align="center">
  <img src="docs/banner.jpg" alt="ModCore Skills Banner" width="100%" />
</p>

<h1 align="center">ModCore Skills</h1>

<p align="center">
  <strong>Универсальный, расширяемый Agent Skill (<code>SKILL.md</code>) с базой проверенных инженерных паттернов, антипаттернов, сигнатур ошибок и готовых скриптов для ИИ-агентов.</strong>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.25378909"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25378909.svg" alt="Zenodo DOI"></a>
  <a href="https://orcid.org/0009-0008-8098-2652"><img src="https://img.shields.io/badge/ORCID-0009--0008--8098--2652-A6CE39?logo=orcid&logoColor=white" alt="ORCID"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
</p>

<p align="center">
  <a href="https://agentskills.io">Стандарт Agent Skills</a> •
  <a href="#установка">Установка</a> •
  <a href="#архитектура">Архитектура</a> •
  <a href="#расширение-базы-знаний">Расширение базы знаний</a> •
  <a href="#-технический-отчёт-и-цитирование">Технический отчёт</a> •
  <a href="README.md">English Version</a>
</p>

---

## Зачем нужен ModCore?

Автономные ИИ-агенты регулярно наступают на одни и те же грабли: пытаются заставить LLM напрямую рисовать 2D-координаты XML, запускают тяжелые 4B+ модели на мобильных устройствах вопреки Android LMK, блокируют файлы через OneDrive при COM/ZIP-сборке, используют `&&` в PowerShell 5.1 или зависают на `git push` из-за окна Credential Manager.

**ModCore** объединяет опыт 7 реальных инженерных проектов (локальные LLM, LoRA fine-tuning, визуальные компиляторы, Windows/COM, Android, React/Vue, MCP) в **кросс-харнесный скилл** с архитектурой постепенного раскрытия (*Progressive Disclosure*):
- **Экономия контекста:** главный `SKILL.md` (~150 строк) работает как компактный маршрутизатор с чек-листом, матрицей решений и индексом ошибок. Глубокие справочники лежат в `references/` и читаются только под конкретную задачу.
- **Исполняемые утилиты:** рутинные проверки (очистка портов, `ctypes`-замер RAM, проверка размера моделей в Hugging Face LFS, рендер HTML→PDF через Edge Headless, патч метаданных PEFT/Qwen) вынесены в `scripts/` и не тратят токены до запуска.
- **Самодополняемость:** скилл спроектирован так, чтобы в него можно было легко добавлять новые проекты без раздувания `SKILL.md`.

---

## Совместимость

Собран по открытому стандарту **Agent Skills (`agentskills.io`)** без проприетарных полей:
- **Claude Code** (`~/.claude/skills/modcore/`)
- **OpenAI Codex / Codex CLI** (`~/.codex/skills/modcore/`)
- **Google Antigravity** (`~/.gemini/config/skills/modcore/` или `.agents/skills/modcore/` в проекте)
- **Cursor / GitHub Copilot / любые `SKILL.md`-совместимые агенты**

---

## Установка

### Вариант 1: Автоматический установщик

**Windows (PowerShell):**
```powershell
git clone https://github.com/MarkusMarrei/modcore-skills.git ; cd modcore-skills
.\install.ps1 -Target all
```
*(Доступные значения `-Target`: `claude`, `codex`, `antigravity`, `workspace`, `all`)*

**macOS / Linux:**
```bash
git clone https://github.com/MarkusMarrei/modcore-skills.git && cd modcore-skills
chmod +x install.sh && ./install.sh all
```

### Вариант 2: Ручное копирование

Скопируйте папку `skills/modcore/` в директорию скиллов вашего агента:

| Среда / Харнес | Целевой путь |
| :--- | :--- |
| **Локально в проект (через Git)** | `<ваш-проект>/.agents/skills/modcore/` |
| **Claude Code (глобально)** | `~/.claude/skills/modcore/` |
| **OpenAI Codex (глобально)** | `~/.codex/skills/modcore/` |
| **Antigravity (глобально)** | `~/.gemini/config/skills/modcore/` |

---

## Архитектура

```text
skills/modcore/
├── SKILL.md                                  # Маршрутизатор, 4 режима работы, чек-лист, матрица решений
├── references/                               # Доменные картриджи знаний (читаются по триггеру)
│   ├── 01-local-ai-hardware.md               # llama.cpp, Vulkan/CUDA, APU/UMA, микро-оркестрация, мобильные лимиты
│   ├── 02-fine-tuning-gguf.md                # Zero-MT датасеты, 1 эпоха, 1x T4, 10 фиксов Kaggle/PEFT/GGUF
│   ├── 03-architecture-mcp.md                # Dual-Engine LLM->DSL, анти-спагетти, аудит графов, MCP stdio/SSE
│   ├── 04-windows-os-automation.md           # Блокировки OneDrive, ASCII пути NDK, PowerShell 5.1, COM, Edge PDF
│   ├── 05-android-mobile.md                  # Фикс WebView ActionMode, Splash, DownloadManager, LMK/термал, TEE
│   ├── 06-frontend-ui-i18n.md                # HTTP 206 media proxy, React Flow, DOM/FontAwesome баги, i18n табы
│   ├── 07-git-security-docs.md               # Headless Git push, PAT workflow scope, секреты, GEO/AEO стандарты
│   └── 08-contradictions-index.md            # Граничные условия при противоречиях + реестр источников
├── scripts/                                  # Готовые детерминированные скрипты
│   ├── free_ports.ps1                        # Очистка зависших TCP-портов на Windows
│   ├── windows_ram_check.py                  # Замер RAM через ctypes GlobalMemoryStatusEx / /proc/meminfo
│   ├── hf_model_fit.py                       # Проверка совместимости GGUF (с учетом lfs.size) под Total_RAM
│   ├── html_to_pdf_edge.py                   # Конвертация HTML в PDF через встроенный Edge Headless
│   └── patch_hf_gguf_metadata.py             # Патч метаданных PEFT и токенизатора Qwen для HF/GGUF
└── assets/
    ├── gitignore-ai-project.template         # Шаблон .gitignore для AI/Python/Node/Mobile проектов
    └── new-project-postmortem-template.md    # Шаблон добавления опыта из будущих проектов
```

---

## Расширение базы знаний

В `SKILL.md` встроен **Mode 4: Knowledge Ingestion** для подключения новых проектов:
1. Подготовьте постмортем нового проекта по шаблону `skills/modcore/assets/new-project-postmortem-template.md`.
2. Попросите агента: *«Добавь опыт этого проекта в ModCore»*.
3. Агент распределит переносимые решения по существующим файлам `references/` (или создаст `09-<domain>.md` + 1 строку триггера в `SKILL.md`), зафиксирует возможные противоречия в `08-contradictions-index.md` и обновит `CHANGELOG.md`.

---

## 📚 Технический отчёт и цитирование

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25378909.svg)](https://doi.org/10.5281/zenodo.25378909)

- **Название:** *ModCore Skills: Межпроектная эмпирическая база инженерных решений, граничные условия и модульная архитектура Agent Skill с постепенным раскрытием*
- **Автор:** Маркус Маррей (Markus Marrei) · ORCID: [0009-0008-8098-2652](https://orcid.org/0009-0008-8098-2652)
- **Дата публикации:** 18 декабря 2026 (`v1.0.0`) · **Формат:** Двуязычный PDF (EN + RU, 13 страниц, `CC BY 4.0`)
- **Публикация на Zenodo:** [https://zenodo.org/records/25378909](https://zenodo.org/records/25378909)
- **Version DOI (`v1.0.0`):** [`10.5281/zenodo.25378909`](https://doi.org/10.5281/zenodo.25378909)
- **Concept DOI (все версии):** [`10.5281/zenodo.25378908`](https://doi.org/10.5281/zenodo.25378908)

**Основные разделы отчёта:**
- Трёхуровневая архитектура постепенного раскрытия `SKILL.md` (`116` строк маршрутизатора + `8` доменных картриджей + `5` утилит без расхода токенов).
- Согласование межпроектных противоречий (десктопный APU/Vulkan против Android 8 ГБ LMK `SIGKILL` и троттлинга; ядра тернарного квантования 1.5/1.58-bit; 1×T4 против 2×T4 PCIe при обучении LoRA).
- Свод проверенных паттернов и антипаттернов по локальным LLM, дообучению/GGUF, двухконтурным компиляторам, MCP (`stdio`/`SSE`), Windows COM/OneDrive, Android WebView и headless Git.

```bibtex
@techreport{marrei2026modcore,
  author       = {Marrei, Markus},
  title        = {{ModCore Skills: Cross-Project Empirical Engineering Playbook, Boundary Conditions, and Progressive-Disclosure Agent Skill Architecture}},
  year         = {2026},
  month        = dec,
  institution  = {Zenodo},
  version      = {1.0.0},
  doi          = {10.5281/zenodo.25378909},
  url          = {https://doi.org/10.5281/zenodo.25378909},
  note         = {ORCID: 0009-0008-8098-2652; Source: https://github.com/MarkusMarrei/modcore-skills}
}
```

---

## Лицензия

[Apache License 2.0](LICENSE) — Автор: Markus Marrei (`markus.marrei@gmail.com`).
