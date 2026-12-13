# 04 — Windows OS, PowerShell 5.1, Office COM & Local Tooling

## 1. OneDrive Sync Locks & Non-ASCII User Paths
- ❌ **Anti-Pattern 1 (COM / Archive / Temp I/O inside `OneDrive\`):** OneDrive sync hooks substitute SharePoint URLs and hold exclusive file locks, causing Office COM `HRESULT 0x80004005 / 0x80070570` (`Path cannot be found`) and Node/archiver `EBUSY: resource busy or locked`.
- ❌ **Anti-Pattern 2 (C++ / Android NDK / Gradle inside Unicode Paths):** Profiles containing non-ASCII characters (e.g., `C:\Users\<Имя>\...`) cause silent CMake/Gradle failures (`metadata_generation_command.txt: Process cannot access file...`).
- ✅ **Verified Pattern:**
  - Perform all Office COM generation, ZIP archiving, and intermediate staging inside `os.tmpdir()` / `%LOCALAPPDATA%\Temp` outside OneDrive, then copy the completed file via `shutil.copy2()` / `fs.copyFileSync()`.
  - Isolate Android/C++/NDK build workspaces into pure ASCII root directories (e.g., `C:\src\<project>`).

---

## 2. PowerShell 5.1 & Python Execution Rules
Windows 10/11 defaults to PowerShell 5.1 (not PowerShell 7+).
- ❌ **Anti-Pattern 1:** Chaining commands with `&&` → fails with `The token '&&' is not a valid statement separator in this version`.
- ❌ **Anti-Pattern 2:** Passing inline Python code containing double quotes, semicolons, or non-ASCII paths to `powershell -Command "..."`.
- ✅ **Verified Pattern:**
  - Always separate sequential PowerShell commands with `;` and check `$LASTEXITCODE` or `$?`.
  - Write multi-line automation helpers to a `.py` file and execute via `py '<path_to_script>'`.

---

## 3. Zombie Processes, Port Collisions & Zero-Dependency Diagnostics
- ❌ **Anti-Pattern 1:** Assuming ports (`3001`, `5173`, `8000`, `8080`, `1234`) release cleanly after crashes (`WinError 10048` / `EADDRINUSE`).
- ❌ **Anti-Pattern 2:** Pulling heavy `psutil` or `torch` packages solely to read system RAM when portability matters.
- ✅ **Verified Pattern:**
  - Run `scripts/free_ports.ps1` in startup launchers before starting backend/frontend servers.
  - Before Office COM runs, kill headless orphan PowerPoint processes:
    ```powershell
    Get-Process powerpnt -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -eq "" } | Stop-Process -Force
    ```
  - Read system RAM with zero external dependencies using `scripts/windows_ram_check.py` (`ctypes` `kernel32.GlobalMemoryStatusEx` on Windows, `/proc/meminfo` on Linux).

---

## 4. PowerPoint COM Automation Quirks
- ❌ **Anti-Pattern 1 (`\n` Paragraph Splits):** In PowerPoint COM, `\n` is a soft line break (`vbVerticalTab`, ASCII 11) inside **one** paragraph. Styling `Paragraphs(1)` then overwrites formatting for the entire text frame.
- ✅ **Verified Pattern:** Separate paragraphs strictly with carriage return `\r` (ASCII 13) via `tf.TextRange.InsertAfter("\r" + text)`, or isolate headings and body text into separate shapes (`Shapes.AddTextbox`).
- ❌ **Anti-Pattern 2 (`Visible = False`):** Modern MS Office rejects `Application.Visible = False` at COM init with `Hiding the application window is not allowed`.
- ✅ **Verified Pattern:** Pass `visible = True` (and minimize the window after launch if needed).

---

## 5. Zero-Dependency HTML-to-PDF Export (Windows)
- ❌ **Anti-Pattern:** Installing `WeasyPrint`, `GTK+`, `Pango`, `cairosvg`, or `LaTeX` just to export styled HTML reports to PDF.
- ✅ **Verified Pattern:** Use built-in **Microsoft Edge Headless CLI** via `scripts/html_to_pdf_edge.py`:
  ```python
  msedge.exe --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=<out.pdf> <in.html>
  ```
  Include print CSS guardrails:
  - `@page { size: A4; margin: 20mm 18mm 20mm 18mm; @bottom-right { content: counter(page); } }`
  - `h1, h2, h3 { break-after: avoid; page-break-after: avoid; }`
  - `pre, table, blockquote, .card { break-inside: avoid; page-break-inside: avoid; }`
  - `table { border-collapse: collapse; width: 100%; }`
