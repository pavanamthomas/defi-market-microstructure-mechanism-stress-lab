"""Predict y_out before you run. Fee-free x=y=10,000, Δx=2,000."""

from defxlab.amm import Pool

if __name__ == "__main__":
    print("Predict: 1666.67 Y, not 2000.")
    print(Pool(10_000.0, 10_000.0, fee=0.0).sell_x(2_000.0))
