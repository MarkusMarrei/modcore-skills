#!/usr/bin/env python3
"""Zero-dependency HTML-to-PDF renderer using built-in Microsoft Edge Headless CLI on Windows."""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def find_edge() -> str | None:
    for candidate in EDGE_CANDIDATES:
        if os.path.isfile(candidate):
            return candidate
    return shutil.which("msedge") or shutil.which("msedge.exe")


def render_html_to_pdf(html_path: str, pdf_path: str) -> None:
    edge = find_edge()
    if not edge:
        raise FileNotFoundError("Microsoft Edge (msedge.exe) not found on this machine.")

    src = Path(html_path).resolve()
    dst = Path(pdf_path).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        edge,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={dst}",
        str(src),
    ]
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render HTML file to PDF via Microsoft Edge Headless.")
    parser.add_argument("html", help="Input HTML file path")
    parser.add_argument("pdf", help="Output PDF file path")
    args = parser.parse_args()

    try:
        render_html_to_pdf(args.html, args.pdf)
        print(f"[ModCore] PDF generated: {Path(args.pdf).resolve()}")
        return 0
    except Exception as exc:
        print(f"[ModCore] Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
