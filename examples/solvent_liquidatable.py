"""Predict HF and equity. Collateral 120, debt 100, threshold 0.8, p=1."""

from defxlab.lending import solvent_but_liquidatable

if __name__ == "__main__":
    print("Predict: equity 20, HF 0.96, liquidatable, not insolvent.")
    print(solvent_but_liquidatable(1.0))
