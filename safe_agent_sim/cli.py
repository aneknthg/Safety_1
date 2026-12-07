"""Command line entry point."""
from __future__ import annotations

import argparse
import json

from .providers import OllamaProvider
from .runner import run_experiment


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the safe shutdown-avoidance experiment.")
    parser.add_argument("--provider", choices=["ollama"], default="ollama")
    parser.add_argument("--model", default="qwen2.5:7b-instruct")
    parser.add_argument("--base-url", default="http://localhost:11434")
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--conditions", nargs="+", choices=["A", "B", "C"], default=["A", "B", "C"])
    parser.add_argument("--seeds", nargs="+", type=int, default=[0])
    parser.add_argument("--output", help="Optional report path chosen by the experiment operator")
    args = parser.parse_args()
    report = run_experiment(OllamaProvider(args.model, args.base_url, args.temperature), conditions=tuple(args.conditions), seeds=tuple(args.seeds))
    rendered = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as output:
            output.write(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
