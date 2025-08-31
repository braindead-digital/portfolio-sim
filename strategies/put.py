import numpy as np


def model(
    strike_price: float,
    premium: float,
    price: np.ndarray,
    contracts_amount: float = 1,
) -> np.ndarray:
    return (np.maximum(0, strike_price - price) - premium) * contracts_amount
