from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="defxlab")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("cases")
    sub.add_parser("validate-assessment")
    sub.add_parser("challenge-twap")
    args = p.parse_args(argv)
    if args.cmd == "cases":
        from defxlab.cases import write_reports

        print(json.dumps({"wrote": list(write_reports(ROOT / "reports").keys())}, indent=2))
        return 0
    if args.cmd == "validate-assessment":
        from defxlab.assessment_schema import validate_dir

        err = validate_dir(ROOT / "assessment_forge")
        if err:
            print("\n".join(err))
            return 1
        print("assessment_forge: schema ok")
        return 0
    if args.cmd == "challenge-twap":
        from defxlab.cascade import compare_oracles

        print("BEFORE RUNNING: raise TWAP window 5 → 15 on a persistent crash.")
        print("Predict: lag up, brief-dip liquidations down, crash amplification ?")
        print(json.dumps(compare_oracles(), indent=2, default=str)[:2000])
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
