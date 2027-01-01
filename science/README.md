# A fully dephased block with a noisy readout

[Converse](converse.md) · [Coding method](coding.md) · [Resolution boundary](resolution.md) · [Overview](../README.md)

## Experiment

A sender encodes an unknown d-dimensional quantum system in n qubits, with 2 ≤ d ≤ 2ⁿ. Independently on each carrier a fair coin chooses I or Z. Thus the phase word x is uniform on the binary cube. Alongside the corrupted carriers the receiver gets a single real vector

> Y = Ax + σG.

Here x has entries 0 or 1, multiplication is over the reals, and G is a standard normal vector with m independent components. It is independent of x and the quantum input. The number m ≥ 1 of monitor outputs is fixed as n grows. Every matrix entry has absolute value at most one. The real matrix A may be designed afresh for each n and is fixed before any errors occur. The known standard deviation σ ≥ 1 may grow with n.

Allow arbitrary quantum encoding and a trace-preserving quantum decoder selected according to the readout. Neither the sender nor receiver has additional error labels or shared entanglement. Local auxiliary systems are free. Score the input-output channel by its entanglement fidelity, the overlap with a normalized maximally entangled state after transmitting half of it. A successful experiment must include all outcomes. There is no postselection.

## Reliability theorem

Optimize over the matrix and both quantum operations. Write

> λ = d (σ/√n)ᵐ.

The optimum fidelity tends to one **if and only if λ tends to zero**. There is no requirement that d be a power of two. When λ diverges, the optimum exceeds 1/d by a quantity tending to zero. Thus the fidelity goes to zero in that regime if d also diverges. For fixed d, preserving a classical basis always leaves fidelity at least 1/d.

| Case | Consequence |
| --- | --- |
| One count with σ = 1 | Reliable dimensions are exactly d = o(√n). |
| Two counts with σ = 1 | Every d = o(n) is reliable, but a positive fraction of n is too large. |
| A fixed number of counts and d = 2 | Reliable storage is possible exactly when σ = o(√n). |

The theorem is about **choice** of an instrument. The zero matrix meets the gain constraint but conveys no information. The converse covers every allowed A. Disjoint bank counts attain the reliability region.

## What creates the threshold?

The data alone are completely dephased. For any one numerical readout a decoder has limited ability to rescue all phase words at once. The [converse](converse.md) shows that nearby error records have too much common probability to permit reliable transmission at the boundary. The [construction](coding.md) uses the counts to reduce the set of plausible words and a quantum syndrome to separate the survivors. The [boundary examples](resolution.md) show what fails if a detector can resolve arbitrarily small differences.
