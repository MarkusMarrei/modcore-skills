# New Project Postmortem Template (For ModCore Ingestion)

> Use this template when adding a new completed or failed project to **ModCore** (`Mode 4: Knowledge Ingestion`).
> Keep entries **project-agnostic and transferable**—replace personal drive paths and brand lore with universal engineering conditions.

---

## 1. Project Profile (1–5 lines)
- **Codename / Domain:** `<Name> (<+ worked / - failed / ~ mixed>)`
- **Target Runtime & Stack:** `<OS / Hardware / Languages / Frameworks>`
- **Core Outcome:** `<One-sentence summary of what succeeded vs. what hit hard limits>`

## 2. Verified Patterns (What Worked & Why)
For each transferable win:
- **Problem:** `<What needed to be solved>`
- **Verified Solution:** `<Exact architecture, API, flag, or code pattern>`
- **Why / Measured Impact:** `<Numbers, latency, RAM savings, reliability gain>`
- **Target Reference File:** `<e.g., references/03-architecture-mcp.md or new 09-<domain>.md>`

## 3. Anti-Patterns & Dead Ends (What Failed & Exact Error Signatures)
For each failure or rejected approach:
- **Attempted Approach:** `<What seemed plausible but failed>`
- **Exact Symptom / Error String:** `` `<Copy exact exception, HRESULT, exit code, or UI glitch>` ``
- **Root Cause:** `<OS, compiler, hardware, or library mechanic behind the failure>`
- **Verified Fix or Escape Hatch:** `<What replaced it>`

## 4. Boundary Conditions & Contradictions Check
- Does any finding here **contradict** an existing rule in `ModCore`? (`Yes / No`)
- If `Yes`, state:
  - **Rule Affected:** `<Section / Topic>`
  - **Worked Under:** `<Hardware / OS / SDK conditions>`
  - **Failed Under:** `<Hardware / OS / SDK conditions>`
  - **Reconciled Rule:** `<Exact conditional rule to add to references/08-contradictions-index.md>`

## 5. Candidate Scripts or Templates
- Should any repetitive deterministic fix (port cleaner, diagnostic, build wrapper, config patcher) become a standalone file in `scripts/` or `assets/`?
