import numpy as np


def model(
    volatile_0: float,
    stable_0: float,
    price: np.ndarray,
) -> np.ndarray:
    """
    Model Uniswap V2 position value across different asset prices.

    Args:
        volatile_0: Initial amount of volatile asset deposited
        stable_0: Initial amount of stable asset deposited
        price: Price of volatile asset

    Returns:
        Position value for each price
    """
    # Calculate position value using Uniswap V2 formula
    # Position value = 2 * sqrt(reserves_x * price_x * reserves_y * price_y)
    # Since we maintain constant share of pool: reserves_x * reserves_y = x_0 * y_0 (proportionally)
    position_value = 2 * np.sqrt(volatile_0 * price * stable_0)

    return position_value


if __name__ == "__main__":
    price_range = np.linspace(0, 10, 100)
    data = model(1, 1, price_range)
    print(data)
