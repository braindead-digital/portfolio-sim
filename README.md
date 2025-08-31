# Portfolio Sim

Portfolio sim is a simple collection of scripts that you can use to simulate different components of your portfolio, for example, a liquidity position, lending & borrowing, as prices change.

## Setup
```sh
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
Look at the examples in `/examples` to find out how to make your own sims, or edit the values in those files to suit your needs.

## Included position simulators
| Simulator | File | Description |
|-----------|------|-------------|
| Asset     | [/strategies/asset.py](/strategies/asset.py) | Holding a naked asset |
| Borrow    | [/strategies/borrow.py](/strategies/borrow.py) | Shorting/borrowing an asset (negative exposure) |
| Call      | [/strategies/call.py](/strategies/call.py) | Long call option payoff |
| Put       | [/strategies/put.py](/strategies/put.py) | Long put option payoff |
| V2        | [/strategies/v2.py](/strategies/v2.py) | Uniswap V2 LP position value |
| V3        | [/strategies/v3.py](/strategies/v3.py) | Uniswap V3 LP position value (with price range) |