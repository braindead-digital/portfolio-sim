import numpy as np


def model(
    amount: float,
    price: np.ndarray,
) -> np.ndarray:
    return price * amount
