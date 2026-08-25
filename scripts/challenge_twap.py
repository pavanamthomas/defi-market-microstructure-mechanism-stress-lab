"""scripts/challenge_twap.py"""
import json
from defxlab.cascade import compare_oracles

if __name__ == "__main__":
    print("BEFORE RUNNING")
    print("Increase TWAP window. Predict brief-dip vs persistent-crash n_liquidated.")
    print(json.dumps(compare_oracles(), indent=2, default=str)[:2500])
