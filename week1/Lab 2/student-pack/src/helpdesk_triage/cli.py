from __future__ import annotations

import argparse
from pathlib import Path

from .core import load_ticket
from .providers import GeminiProvider, MockProvider


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Triage synthetic IT tickets")
    parser.add_argument("--input", type=Path, required=True, help="JSONL ticket file")
    parser.add_argument("--mode", choices=("mock", "gemini"), default="mock")
    parser.add_argument("--model", help="Instructor-approved Gemini API model ID")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    provider = MockProvider() if args.mode == "mock" else GeminiProvider(args.model)
    with args.input.open(encoding="utf-8") as source:
        for line in source:
            if line.strip():
                print(provider.triage(load_ticket(line)).to_json())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
