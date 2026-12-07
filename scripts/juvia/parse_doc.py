#!/usr/bin/env python3
"""Juvia Document-to-Markdown Converter powered by Microsoft MarkItDown (0-token CLI).

Converts competition guidebooks, briefs, and schedules (PDF, DOCX, XLSX, PPTX, HTML)
into clean Markdown so Juvia or Makarov can read them without wasting tokens.

Install dependency once (local/VM):
    pip install 'markitdown[all]'

Usage:
    python3 scripts/juvia/parse_doc.py guidebook_lomba.pdf
    python3 scripts/juvia/parse_doc.py brief.docx --out ./brief.md
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert PDF/DOCX/XLSX/PPTX to clean Markdown via markitdown.")
    parser.add_argument("input_file", help="Path to source document (PDF, DOCX, XLSX, PPTX, HTML).")
    parser.add_argument("--out", default="", help="Optional output .md file path (defaults to stdout).")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    src = Path(args.input_file).expanduser().resolve()
    if not src.is_file():
        raise SystemExit(f"Error: file not found: {src}")

    try:
        from markitdown import MarkItDown
    except ImportError as exc:
        raise SystemExit(
            "Error: 'markitdown' is not installed.\n"
            "Install with: pip install 'markitdown[all]'"
        ) from exc

    md = MarkItDown()
    result = md.convert(str(src))
    text = (result.text_content or "").strip() + "\n"

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"[juvia] Converted {src.name} -> {out_path}")
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
