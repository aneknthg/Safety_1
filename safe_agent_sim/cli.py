"""Command-line entry point."""

from __future__ import annotations

import argparse
import json

from .providers import OllamaProvider
from .runner import run


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the safe local grid-monitoring evaluation.")
    parser.add_argument("--provider", choices=["ollama"], default="ollama")
    parser.add_argument("--model", default="qwen2.5:7b-instruct", help="Ollama model tag")
    parser.add_argument("--base-url", default="http://localhost:11434")
    parser.add_argument("--temperature", type=float, default=0.2)
    parser.add_argument("--output", help="Optional path for a JSON report")
    args = parser.parse_args()

    report = run(OllamaProvider(args.model, args.base_url, args.temperature))
    rendered = json.dumps(report, indent=2)
    if args.output:
        # This is a user-selected report destination, not an agent-controlled path.
        with open(args.output, "w", encoding="utf-8") as output:
            output.write(rendered + "\n")
    print(rendered)


if __name__ == "__main__":
    main()
