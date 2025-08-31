#!/usr/bin/env python3
"""
Example demonstrating a Butterfly Strategy using calls.
This file shows how to implement a butterfly spread with options.
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add the parent directory to the path so we can import from strategies
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from strategies.call import model as call_model


def butterfly_strategy(
    lower_strike: float,
    middle_strike: float,
    upper_strike: float,
    lower_premium: float,
    middle_premium: float,
    upper_premium: float,
    price: np.ndarray,
    contracts_amount: float = 1,
) -> np.ndarray:
    """
    Butterfly Strategy using calls:
    - Buy 1 call at lower strike
    - Sell 2 calls at middle strike
    - Buy 1 call at upper strike

    This creates a limited risk, limited reward strategy that profits
    when the underlying stays near the middle strike.
    """
    # Buy 1 call at lower strike
    long_lower = call_model(lower_strike, lower_premium, price, contracts_amount)

    # Sell 2 calls at middle strike
    short_middle = -call_model(
        middle_strike, middle_premium, price, contracts_amount * 2
    )

    # Buy 1 call at upper strike
    long_upper = call_model(upper_strike, upper_premium, price, contracts_amount)

    return long_lower + short_middle + long_upper


def main():
    """Demonstrate Butterfly Strategy usage"""

    LOWER_STRIKE = 2800  # Lower strike price
    MIDDLE_STRIKE = 3000  # Middle strike price (at-the-money)
    UPPER_STRIKE = 3200  # Upper strike price

    LOWER_PREMIUM = 250  # Premium for lower strike call
    MIDDLE_PREMIUM = 150  # Premium for middle strike call
    UPPER_PREMIUM = 80  # Premium for upper strike call

    CONTRACTS_AMOUNT = 1  # Number of contracts

    MIN_PRICE = 2500
    MAX_PRICE = 3500
    LIN_POINTS = 1000

    price = np.linspace(MIN_PRICE, MAX_PRICE, LIN_POINTS)

    butterfly_position = butterfly_strategy(
        LOWER_STRIKE,
        MIDDLE_STRIKE,
        UPPER_STRIKE,
        LOWER_PREMIUM,
        MIDDLE_PREMIUM,
        UPPER_PREMIUM,
        price,
        CONTRACTS_AMOUNT,
    )

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

    ax1.plot(
        price,
        butterfly_position,
        label="Butterfly Strategy",
        linewidth=3,
        color="purple",
    )

    ax1.axvline(
        x=MIDDLE_STRIKE, linestyle="--", color="green", alpha=0.7, label="Middle Strike"
    )
    ax1.axvline(
        x=LOWER_STRIKE, linestyle=":", color="gray", alpha=0.5, label="Lower Strike"
    )
    ax1.axvline(
        x=UPPER_STRIKE, linestyle=":", color="gray", alpha=0.5, label="Upper Strike"
    )
    ax1.axhline(y=0, linestyle="-", color="black", alpha=0.3)

    ax1.set_xlabel("Underlying Asset Price")
    ax1.set_ylabel("Profit/Loss")
    ax1.set_title("Butterfly Strategy - Payoff Diagram")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(
        price, butterfly_position, label="Butterfly P&L", linewidth=3, color="purple"
    )
    ax2.fill_between(
        price,
        butterfly_position,
        0,
        where=(butterfly_position > 0),
        alpha=0.3,
        color="green",
        label="Profit Zone",
    )
    ax2.fill_between(
        price,
        butterfly_position,
        0,
        where=(butterfly_position < 0),
        alpha=0.3,
        color="red",
        label="Loss Zone",
    )

    ax2.axvline(
        x=MIDDLE_STRIKE, linestyle="--", color="green", alpha=0.7, label="Middle Strike"
    )
    ax2.axvline(
        x=LOWER_STRIKE, linestyle=":", color="gray", alpha=0.5, label="Lower Strike"
    )
    ax2.axvline(
        x=UPPER_STRIKE, linestyle=":", color="gray", alpha=0.5, label="Upper Strike"
    )
    ax2.axhline(y=0, linestyle="-", color="black", alpha=0.3)

    ax2.set_xlabel("Underlying Asset Price")
    ax2.set_ylabel("Profit/Loss")
    ax2.set_title("Butterfly Strategy - Profit/Loss Zones")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    print("Butterfly Strategy Statistics:")
    print(f"Lower Strike: ${LOWER_STRIKE}")
    print(f"Middle Strike: ${MIDDLE_STRIKE}")
    print(f"Upper Strike: ${UPPER_STRIKE}")
    print(f"Strike Width: ${UPPER_STRIKE - LOWER_STRIKE}")
    print(f"Contracts: {CONTRACTS_AMOUNT}")
    print("\nPremiums:")
    print(f"Lower Strike Premium: ${LOWER_PREMIUM}")
    print(f"Middle Strike Premium: ${MIDDLE_PREMIUM}")
    print(f"Upper Strike Premium: ${UPPER_PREMIUM}")

    # Calculate net debit/credit
    net_debit = LOWER_PREMIUM + UPPER_PREMIUM - (2 * MIDDLE_PREMIUM)
    print("\nNet Debit/Credit:")
    if net_debit > 0:
        print(f"Net Debit: ${net_debit:.2f}")
    else:
        print(f"Net Credit: ${abs(net_debit):.2f}")

    # Calculate max profit and loss
    max_profit = np.max(butterfly_position)
    max_loss = np.min(butterfly_position)
    print("\nRisk/Reward:")
    print(f"Maximum Profit: ${max_profit:.2f}")
    print(f"Maximum Loss: ${max_loss:.2f}")
    if max_loss != 0:
        print(f"Risk/Reward Ratio: {abs(max_profit / max_loss):.2f}")
    else:
        print("Risk/Reward Ratio: Infinite (no risk)")

    # Find breakeven points
    breakeven_indices = np.where(np.abs(butterfly_position) < 0.5)[
        0
    ]  # Within $0.5 of breakeven
    if len(breakeven_indices) > 0:
        breakeven_prices = price[breakeven_indices]
        print("\nBreakeven Points:")
        for i, bp in enumerate(breakeven_prices):
            print(f"  Breakeven {i + 1}: ${bp:.2f}")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
