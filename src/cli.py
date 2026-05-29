from __future__ import annotations

import argparse

from .evaluator import evaluate_cases, load_cases, report_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate prompt outputs against simple product rubrics.")
    parser.add_argument("jsonl_path")
    args = parser.parse_args()
    print(report_markdown(evaluate_cases(load_cases(args.jsonl_path))))


if __name__ == "__main__":
    main()

