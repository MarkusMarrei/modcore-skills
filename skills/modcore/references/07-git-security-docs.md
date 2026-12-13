# 07 — Git, GitHub Automation, Security & Technical Publishing

## 1. Headless Git Automation on Windows
- ❌ **Anti-Pattern 1 (Bare `git push` Hanging):** Default Windows `credential.helper = manager` spawns an invisible GUI auth modal or waits on `stdin`, freezing automated scripts indefinitely at 0% CPU.
- ✅ **Verified Pattern:**
  ```powershell
  $env:GIT_TERMINAL_PROMPT = "0"
  git -c credential.helper= push https://<TOKEN>@github.com/<USER>/<REPO>.git main:main
  git remote set-url origin https://github.com/<USER>/<REPO>.git
  ```
- ❌ **Anti-Pattern 2 (Classic PAT `workflow` Scope Failure):** Pushing `.github/workflows/*.yml` with a PAT lacking the `workflow` checkbox fails with `refusing to allow a Personal Access Token to create or update workflow ... without workflow scope`.
- ✅ **Verified Pattern:** Enable the `workflow` scope on the PAT, or stage workflow templates in `docs/` when running unattended initialization.

---

## 2. Contributors Attribution & Secrets Hygiene
- ❌ **Anti-Pattern 1 (Placeholder Emails):** Committing under `@example.com` or `localhost` produces gray avatars and `"No contributors"` on GitHub.
- ✅ **Verified Pattern:** Configure verified author name and GitHub email before committing (or rewrite private local history with `git rebase -i --root --exec "git commit --amend --no-edit --reset-author"` before first push).
- ❌ **Anti-Pattern 2 (Weights & Secrets in Git):** Committing `.gguf` weights, `.venv`, `providers.json`, API keys, or leaving PATs in `.git/config`.
- ✅ **Verified Pattern:**
  - Apply `assets/gitignore-ai-project.template` (keeping `!docs/screenshots/**` tracked).
  - Fetch large model weights at runtime via HTTP Range resume downloaders (e.g., from Hugging Face) rather than storing them in Git.
  - Strip tokens from `remote origin` immediately after pushing.
  - Protect frozen historical backup folders and master banner assets from accidental edits/overwrites.

---

## 3. Visual Showcases & Engineering Documentation Standards
- ❌ **Anti-Pattern (Uneven Screenshot Heights):** Placing a 16:9 canvas screenshot beside a tall narrow sidebar screenshot leaves huge awkward blank gaps in GitHub `README.md`.
- ✅ **Verified Pattern:** Crop and export side-by-side showcase images to **identical vertical pixel heights** (e.g., `550px`) and render with proportional widths (`60%` / `35%`).
- ✅ **Bilingual Repo Docs:** Keep root `README.md` in crisp technical English; provide localized translations separately (`README_RU.md`).
- ✅ **GEO/AEO + Technical Longform Standard:**
  - Start every `H2` section with a 40–50 word **Atomic Answer Block** (self-contained direct answer for RAG/search citation).
  - Present comparisons as structured matrices, include real failure postmortems ("Skin in the Game"), and explicitly list **2–3 boundary conditions** where the approach must **not** be used.
  - Ban AI-cliché filler (`delve`, `paradigm`, `key`, `fundamental`, `multifaceted`, `it is important to note`, `in conclusion`, etc.); open directly with facts, metrics, or engineering conflict.
