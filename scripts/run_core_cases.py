"""scripts/run_core_cases.py"""
from pathlib import Path
from defxlab.cases import write_reports

if __name__ == "__main__":
    write_reports(Path(__file__).resolve().parents[1] / "reports")
    print("wrote reports/")
