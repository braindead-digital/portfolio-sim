import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Add the parent directory to the path so we can import from strategies
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from strategies.put import model as put_model
from strategies.v3 import model as v3_model


def main():
    """
    This strategy is a more elaborate strategy, that adds an APR to the V3 position, and a put option to the position to limit losses.
    """
    # V3 position parameters
    V3_POS_STABLE = 3000  # 3000 USDC
    V3_POS_VOLATILE = 1  # 1 ETH
    V3_PRICE_0 = 3000  # ETH/USDC = $3000.00
    V3_PRICE_LOWER_BOUND = 2500  # ETH/USDC = $2500.00
    V3_PRICE_UPPER_BOUND = 3500  # ETH/USDC = $3500.00

    LP_DPR = 0.001  # 36.5% APR
    LP_HOLD = 14  # 14 days

    # Price range to test
    MIN_PRICE = 1000
    MAX_PRICE = 6000
    LIN_POINTS = 1000

    PUT_PREMIUM = 20  # $20 premium for each contract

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

    index_of_lower_bound = np.where(price <= V3_PRICE_LOWER_BOUND)[0][-1]
    final_amount_of_eth = (
        position_value_v3[index_of_lower_bound] / price[index_of_lower_bound]
    )
    position_put = put_model(
        V3_PRICE_LOWER_BOUND, PUT_PREMIUM, price, final_amount_of_eth
    )

    position_apr = LP_DPR * LP_HOLD

    total = position_value_v3 * (1 + position_apr) + position_put

    total_without_apr = position_value_v3 + position_put
    initial = total_without_apr[
        np.where((price > V3_PRICE_0 * 0.999) & (price < V3_PRICE_0 * 1.001))
    ][0]
    profit = total_without_apr - initial

    print(f"Max Profit: {profit.max():.2f}")
    print(f"Max Loss: {profit.min():.2f}")

    # Plot total value
    fig1, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))
    ax1.plot(price, total, label="Total Value", color="tab:blue")
    ax1.set_xlabel("Price")
    ax1.set_ylabel("Total Value", color="tab:blue")
    ax1.tick_params(axis="y", labelcolor="tab:blue")
    ax1.legend(loc="best")
    ax1.set_title("Total Value vs Price")
    ax2.plot(price, profit, label="Profit", color="tab:orange")
    ax2.set_xlabel("Price")
    ax2.set_ylabel("Profit", color="tab:orange")
    ax2.tick_params(axis="y", labelcolor="tab:orange")
    ax2.legend(loc="best")
    ax2.set_title("Profit vs Price")

    plt.show()


if __name__ == "__main__":
    main()
