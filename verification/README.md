# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

An explicit three-tap adaptive tree sums even and odd masses by Poisson enumeration. A second calculation propagates the number of occupied bins for every fixed number up to each cap, with loss and noisy empty bins. The weak-tap test checks the sign reversal. These computations do not assume a Poisson law for the fixed inputs.

## Example output

```text
adaptive 0.4120791, optimum under Poisson prior 0.4370435
N=24, least bias 0.0926945
N=96, least bias 0.0912096
N=384, least bias 0.0908408
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/signed-counts.md) establishes the quantified result.
