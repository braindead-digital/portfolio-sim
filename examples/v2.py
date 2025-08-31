#!/usr/bin/env python3
"""
Example demonstrating the V2 strategy model usage.
This file shows how to properly import and use the V2 strategy.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add the parent directory to the path so we can import from strategies
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from strategies.v2 import model as v2_model


def main():
    """Demonstrate V2 strategy usage"""

    # V2 position parameters
    V2_POS_STABLE = 3000  # 3000 USDC
    V2_POS_VOLATILE = 1  # 1 ETH
    V2_PRICE_0 = 3000  # ETH/USDC = $3000.00

    # Price range to test
    MIN_PRICE = 0
    MAX_PRICE = 6000
    LIN_POINTS = 1000

    # Generate price array
    price = np.linspace(MIN_PRICE, MAX_PRICE, LIN_POINTS)

    # Calculate position values
    position_value_v2 = v2_model(
        V2_POS_STABLE,
        V2_POS_VOLATILE,
        price,
    )

    # Create plot
    plt.figure(figsize=(10, 6))
    plt.plot(price, position_value_v2, label="V2 Position Value", linewidth=2)

    plt.axvline(
        x=V2_PRICE_0, linestyle="--", color="blue", alpha=0.7, label="Initial Price"
    )

    plt.xlabel("Price of Volatile Asset")
    plt.ylabel("Position Value")
    plt.title("Uniswap V2 Position Value vs Price")
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Print some statistics
    print("V2 Position Statistics:")
    print(f"Initial Price: {V2_PRICE_0}")
    print(f"Stable Amount: {V2_POS_STABLE}")
    print(f"Volatile Amount: {V2_POS_VOLATILE}")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
