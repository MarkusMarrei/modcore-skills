#!/usr/bin/env python3
"""Evaluate GGUF model RAM compatibility against Total Physical RAM (with Hugging Face LFS fallback)."""

import argparse
import json
import sys
import urllib.request

from windows_ram_check import get_ram_info


def extract_hf_file_size(item: dict) -> int:
    """Safely extract file byte size checking both top-level 'size' and nested 'lfs.size'."""
    size = item.get("size")
    if size is None or size == 0:
        lfs = item.get("lfs")
        if isinstance(lfs, dict):
            size = lfs.get("size", 0)
    return int(size) if size else 0


def evaluate_fit(model_gb: float, total_ram_gb: float) -> dict:
    required_gb = round(model_gb * 1.25, 2)
    if required_gb <= total_ram_gb * 0.70:
        tier = "recommended"
    elif required_gb <= total_ram_gb * 0.90:
        tier = "warning"
    else:
        tier = "not_recommended"
    return {
        "model_gb": round(model_gb, 2),
        "estimated_runtime_gb": required_gb,
        "total_ram_gb": round(total_ram_gb, 2),
        "compatibility": tier,
    }


def fetch_hf_gguf_sizes(repo_id: str) -> list[dict]:
    url = f"https://huggingface.co/api/models/{repo_id}/tree/main"
    req = urllib.request.Request(url, headers={"User-Agent": "ModCore-FitCheck/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        items = json.loads(resp.read().decode("utf-8"))
    results = []
    for item in items:
        path = item.get("path", "")
        if path.endswith(".gguf"):
            size_bytes = extract_hf_file_size(item)
            results.append({"file": path, "size_gb": round(size_bytes / (1024 ** 3), 3)})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Check GGUF model fit against Total Physical RAM.")
    parser.add_argument("--size-gb", type=float, help="Known model size in GB.")
    parser.add_argument("--hf-repo", type=str, help="Hugging Face repo ID (e.g., MarkusMarrei/slovo-4b-q4).")
    parser.add_argument("--total-ram-gb", type=float, help="Override detected Total RAM in GB.")
    args = parser.parse_args()

    total_ram = args.total_ram_gb
    if total_ram is None:
        ram = get_ram_info()
        if "total_gb" not in ram:
            print(json.dumps(ram), file=sys.stderr)
            return 1
        total_ram = ram["total_gb"]

    if args.size_gb is not None:
        print(json.dumps(evaluate_fit(args.size_gb, total_ram), indent=2))
        return 0

    if args.hf_repo:
        files = fetch_hf_gguf_sizes(args.hf_repo)
        evaluated = [
            {"file": f["file"], **evaluate_fit(f["size_gb"], total_ram)} for f in files
        ]
        print(json.dumps(evaluated, indent=2))
        return 0

    parser.error("Provide either --size-gb or --hf-repo.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
