#!/usr/bin/env python3
"""
Example demonstrating the V3 strategy model usage.
This file shows how to properly import and use the V3 strategy.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add the parent directory to the path so we can import from strategies
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from strategies.v3 import model as v3_model


def main():
    """Demonstrate V3 strategy usage"""

    # V3 position parameters
    V3_POS_STABLE = 3000  # 3000 USDC
    V3_POS_VOLATILE = 1  # 1 ETH
    V3_PRICE_0 = 3000  # ETH/USDC = $3000.00
    V3_PRICE_LOWER_BOUND = 2500  # ETH/USDC = $2500.00
    V3_PRICE_UPPER_BOUND = 3500  # ETH/USDC = $3500.00

    # Price range to test
    MIN_PRICE = 1000
    MAX_PRICE = 6000
    LIN_POINTS = 1000

    # Generate price array
    price = np.linspace(MIN_PRICE, MAX_PRICE, LIN_POINTS)

    # Calculate position values
    position_value_v3 = v3_model(
        V3_POS_STABLE,
        V3_POS_VOLATILE,
        price,
        V3_PRICE_0,
        V3_PRICE_LOWER_BOUND,
        V3_PRICE_UPPER_BOUND,
    )

    # Create plot
    plt.figure(figsize=(10, 6))
    plt.plot(price, position_value_v3, label="V3 Position Value", linewidth=2)

    # Add vertical lines for bounds and initial price
    plt.axvline(
        x=V3_PRICE_LOWER_BOUND,
        linestyle="--",
        color="red",
        alpha=0.7,
        label="Lower Bound",
    )
    plt.axvline(
        x=V3_PRICE_UPPER_BOUND,
        linestyle="--",
        color="red",
        alpha=0.7,
        label="Upper Bound",
    )
    plt.axvline(
        x=V3_PRICE_0, linestyle="--", color="blue", alpha=0.7, label="Initial Price"
    )

    plt.xlabel("Price of Volatile Asset")
    plt.ylabel("Position Value")
    plt.title("Uniswap V3 Position Value vs Price")
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Print some statistics
    print("V3 Position Statistics:")
    print(f"Initial Price: {V3_PRICE_0}")
    print(f"Price Range: {V3_PRICE_LOWER_BOUND} - {V3_PRICE_UPPER_BOUND}")
    print(f"Stable Amount: {V3_POS_STABLE}")
    print(f"Volatile Amount: {V3_POS_VOLATILE}")
    print(f"Min Position Value: {position_value_v3.min():.2f}")
    print(f"Max Position Value: {position_value_v3.max():.2f}")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
