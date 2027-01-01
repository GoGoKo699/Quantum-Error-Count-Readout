# How much quantum data can a noisy error count save?

**A fixed number of noisy counters can rescue a growing quantum memory from complete dephasing.** Every physical qubit suffers an independent fair phase flip. The receiver gets the damaged data and m real linear readings of the error word, each with independent Gaussian noise of standard deviation σ.

For fixed m, σ ≥ 1 and coefficients bounded in magnitude by one, a suitable choice of monitors and code transmits a logical dimension d ≥ 2 reliably exactly when

> d (σ/√n)ᵐ → 0.

Here n is the number of physical qubits. Reliability means entanglement fidelity tending to one. The result includes the boundary where a positive constant remains in the displayed expression.

| Detector design at σ = 1 | Reliability region |
| --- | --- |
| One optimized reading | d = o(√n) |
| Two optimized readings | d = o(n) |

Simple counts over disjoint banks suffice. Quantum syndrome checks distinguish the remaining candidate errors. The converse allows every bounded real monitor matrix, arbitrary encoders and all deterministic recovery channels.

[Model and theorem](science/README.md) · [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md) · [Related work](references/README.md) · [Checks](verification/README.md)

## Follow the argument

- [Why overlapping readout distributions prevent perfect recovery at the boundary](science/converse.md)
- [How counts and X checks identify an error without reading the logical state](science/coding.md)
- [An explicit one-qubit decoder and the noiseless parity boundary](science/resolution.md)

## Scope

The detector returns a single vector for the whole block. No additional error labels, postselection or preshared entanglement are supplied. The monitor can be chosen before the experiment. A detector with vanishing noise is a separate model.

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) gives the expected values and the limits of the finite tests.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
