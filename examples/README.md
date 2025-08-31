# Portfolio Simulation Examples

This directory contains example scripts demonstrating how to use the portfolio simulation strategies.

## Available Examples

### v3_example.py
Demonstrates the V3 strategy model usage with proper imports and visualization.

**Usage:**
```bash
python examples/v3_example.py
```

This example:
- Shows how to properly import the V3 strategy
- Demonstrates parameter setup for V3 positions
- Creates a visualization of position value vs price
- Prints position statistics

### run_main.py
Shows how to run the main portfolio simulation.

**Usage:**
```bash
python examples/run_main.py
```

This example:
- Demonstrates how to properly import and run the main simulation
- Shows the complete portfolio comparison between V2, V3, and asset strategies

## Import Issues and Solutions

If you encounter import errors like:
```
ImportError: attempted relative import with no known parent package
```

**Solution:** Use absolute imports instead of relative imports. The examples in this directory show the correct way to import from the strategies package.

**Correct way:**
```python
from strategies.v3 import model as v3_model
```

**Incorrect way:**
```python
from ..strategies.v3 import model as v3_model  # This will fail
```

## Running Examples

Make sure you're in the project root directory and have activated your virtual environment:

```bash
cd /path/to/portfolio_sim
source venv/bin/activate
python examples/v3.py
```
