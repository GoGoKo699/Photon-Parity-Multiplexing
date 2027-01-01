# One-shot parity with adaptive threshold detectors

**Can detector feedback make one-shot photon parity cheaper?**

A threshold detector reports whether any photon arrived. One collision can reverse the parity, while a second may restore it. Even a receiver that adjusts every tap after seeing the earlier clicks cannot improve the large-count minimax limit of optimized balanced splitting.

**For one Fock state with at most N photons, balanced passive splitting with an optimized number of threshold detectors attains the asymptotic minimax parity bias against adaptive networks in the quadratic detector regime with loss and dark counts.**

One occupied input mode, vacuum auxiliaries and destructive on/off gates are allowed. At fixed scaled loss and dark count levels, maintaining nonzero worst-case bias requires order N² gates. When dark counts matter, the optimal receiver can leave a positive fraction of the available gates unused.

## Read and reproduce

- [Model and result](science/README.md) · [A signed Poisson tree and a fixed-count bound](science/signed-counts.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
