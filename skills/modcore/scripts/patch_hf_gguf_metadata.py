#!/usr/bin/env python3
"""Patch PEFT adapter metadata (for HF Hub upload) and Qwen tokenizer JSON (for GGUF conversion)."""

import argparse
import json
from pathlib import Path


def patch_adapter_metadata(adapter_dir: Path, base_model_id: str) -> None:
    cfg_path = adapter_dir / "adapter_config.json"
    if cfg_path.is_file():
        data = json.loads(cfg_path.read_text(encoding="utf-8"))
        data["base_model_name_or_path"] = base_model_id
        cfg_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[ModCore] Patched base_model_name_or_path -> {base_model_id} in {cfg_path}")

    readme_path = adapter_dir / "README.md"
    readme_content = f"---\nbase_model: {base_model_id}\nlibrary_name: peft\n---\n# LoRA Adapter\n"
    readme_path.write_text(readme_content, encoding="utf-8")
    print(f"[ModCore] Wrote clean YAML frontmatter in {readme_path}")


def patch_tokenizer_special_tokens(model_dir: Path) -> None:
    for cfg_name in ("tokenizer_config.json", "special_tokens_map.json"):
        cfg_path = model_dir / cfg_name
        if not cfg_path.is_file():
            continue
        data = json.loads(cfg_path.read_text(encoding="utf-8"))
        changed = False
        for key in ("extra_special_tokens", "additional_special_tokens"):
            if key in data and isinstance(data[key], list):
                data[key] = {token: token for token in data[key]}
                changed = True
        if changed:
            cfg_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"[ModCore] Converted list special tokens -> dict in {cfg_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Fix HF PEFT adapter metadata and Qwen tokenizer configs.")
    parser.add_argument("--adapter-dir", type=Path, help="Directory with PEFT adapter_config.json")
    parser.add_argument("--base-model", type=str, help="Valid Hugging Face repo ID (e.g., Qwen/Qwen3-4B)")
    parser.add_argument("--tokenizer-dir", type=Path, help="Merged model directory for GGUF conversion")
    args = parser.parse_args()

    if args.adapter_dir:
        if not args.base_model:
            parser.error("--base-model is required when --adapter-dir is provided.")
        patch_adapter_metadata(args.adapter_dir, args.base_model)

    if args.tokenizer_dir:
        patch_tokenizer_special_tokens(args.tokenizer_dir)

    if not args.adapter_dir and not args.tokenizer_dir:
        parser.error("Provide --adapter-dir and/or --tokenizer-dir.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
