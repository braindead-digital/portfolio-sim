import numpy as np
from strategies.tools.v3_math import get_liquidity, position_value_from_liquidity


def model(
    stable_0: float,
    volatile_0: float,
    price: np.ndarray,
    price_0: float,
    price_lower_bound: float,
    price_upper_bound: float,
) -> np.ndarray:
    sp0 = np.sqrt(price_0)
    sa = np.sqrt(price_lower_bound)
    sb = np.sqrt(price_upper_bound)
    L = get_liquidity(volatile_0, stable_0, sp0, sa, sb)

    value = np.array(
        [
            position_value_from_liquidity(L, p, price_lower_bound, price_upper_bound)
            for p in price
        ]
    )
    return value
