# 03 — AI System Architecture, Visual Compilers & Agent Protocols

## 1. Dual-Engine Pattern (LLM Semantics + Deterministic Compiler / Layout)
- ❌ **Anti-Pattern:** Prompting an LLM to output raw 2D coordinates, `<bpmndi:BPMNDiagram>` XML (`<dc:Bounds>`, `<di:waypoint>`), or fragile string-concatenated boilerplate code. Autoregressive models are topologically blind in 2D space: arrows cross boxes, gateways overlap lane borders, bounds go negative/zero, XSD validators throw `unparsable content`, and generation wastes 30–45s.
- ✅ **Verified Pattern:** Split into two strict contours:
  1. **Contour 1 (LLM Semantic Extraction):** Prompt the LLM to emit a compact, typed DSL or graph JSON (e.g., `DiagramBuilder` API calls). Cuts token output ~7x (e.g., 30s → 2.7s).
  2. **Contour 2 (Deterministic Layout & Compiler Engine):**
     - *Diagrams:* Modified Sugiyama layered graph layout (`rank = max(predecessor_ranks) + 1`), lane assignment, text-length-adaptive box sizing, and collision-free orthogonal routing with reserved horizontal clearance channels and ≥3–4 explicit waypoints.
     - *Code Generators:* Validate graph topology first (single entry point, zero orphaned unreachable nodes, valid callbacks), then compile 1:1 into clean, standalone standard code (`bot.py`, `handlers.py`, `keyboards.py`, `states.py`, `Dockerfile`) with **zero vendor lock-in** to the IDE.

---

## 2. Preventing Visual Graph "Spider-Web" Spaghetti
- ❌ **Anti-Pattern 1 (Generic `if/else` Condition Nodes in Chatbots):** Creates cyclic graph loops and confuses non-technical users. Conversational bot routing is driven by user actions (button taps, reply keyboards, validated FSM input).
- ❌ **Anti-Pattern 2 (1-Node-Per-Action in Narrative IDEs):** Separate nodes for every background image, audio cue, and dialogue line turn graphs unreadable.
- ❌ **Anti-Pattern 3 (Premature SaaS/DB Nodes like Google Sheets):** Forces OAuth scopes, service-account JSONs, and ORM drivers into generated standalone projects when FSM storage + admin notifications cover ~95% of lead-capture needs.
- ✅ **Verified Pattern:**
  - Route directly from **button/option output ports** and **FSM validation states**.
  - Encapsulate sequential steps inside **Scene Container Nodes** owning an atomic ordered sequence stack (`background` → `audio` → `dialogue` → `camera_effect` → `choices`).

---

## 3. Deterministic Graph & Process Auditing (No Silent Hallucinations)
- ❌ **Anti-Pattern:** Allowing an LLM to invent missing rejection/failure paths when parsing incomplete user documents (~80% of specs omit negative scenarios).
- ✅ **Verified Pattern:** Implement a deterministic **Static Graph / Logical Process Audit** engine:
  - Computes a **Maturity / Readiness Score (0–100%)**.
  - Renders explicit warning nodes (e.g., amber `stroke=#d97706`, `fill=#fef3c7`) for unresolved loops or missing return paths.
  - Surfaces 1-click quick-reply chips so the human user resolves gaps explicitly.

---

## 4. Hierarchical Decaying Memory Engine (Long Contexts)
- **Problem:** Long roleplay or multi-hour agent sessions overflow 2k–8k context windows and inflate API costs.
- ✅ **Verified Pattern (Tri-Tier Progressive Epoch Decay):**
  - Archive raw turns every $N$ turns (e.g., 15–50) into a structured epoch:
    - **Tier 1 (Recent Epoch):** Detailed facts (inventory, active quests/tasks, state changes, injuries/relations).
    - **Tier 2 (Intermediate Epochs):** Condensed bulleted facts; conversational fluff removed.
    - **Tier 3 (Archival History):** 1–2 chronological landmark sentences.
  - **Immutability Lock (`isUserEdited`):** User-edited epochs are permanently exempt from automatic compaction erosion.
  - *Measured Result:* **~85% context token reduction** preserving continuity across 500+ turns (<500 tokens/turn).

---

## 5. Monorepo Contracts & Dual-Transport MCP Servers
- ✅ **Monorepo Contract Order:** Split into `shared` (Zod v3 schemas + TS interfaces) → `backend` → `frontend`, and always build strictly in dependency order (`build:shared` → `build:backend` → `build:frontend`).
- ✅ **Dual-Transport MCP:** Support `stdio` for headless CLI agents and `SSE` + WebSocket live-sync for browser IDE canvases.
- ❌ **CRITICAL `stdio` MCP Anti-Pattern:** Calling `console.log()` anywhere inside a `stdio` MCP server or tool handler. `stdout` is strictly reserved for JSON-RPC messages—any debug log breaks framing and crashes the host client.
- ✅ **Mandatory Rule:** Route **all** MCP diagnostic/lifecycle logging exclusively to `console.error()` (`stderr`).
