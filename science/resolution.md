# What an exact count changes

[Model](README.md) · [Checks](../verification/README.md)

## One noisy count and one logical qubit

Take a single bank and use the n−1 checks X₁Xᵢ for i from 2 to n. A syndrome leaves a word x and its bitwise complement. Write w for the number of ones in x. Their noiseless counts are w and n−w. The prior is uniform on the pair. Choose the closer predicted count, breaking ties fairly.

The probability of a correct choice conditional on x is Φ(|n−2w|/(2σ)), where Φ is the standard normal cumulative distribution. This follows by placing the threshold halfway between the means. A wrong correction applies the nonidentity logical operation Z on all carriers, interchanging the two constant X-basis codewords. Its trace on the code space is zero. Thus the entanglement fidelity of this decoder equals the average correct-choice probability exactly.

For σ ≥ 1 the average failure is at most a constant times σ/√n. Indeed each w has probability at most c/√n, and summing the two Gaussian tails at integer distances from n/2 costs O(σ) by integral comparison. This gives a simple deterministic example at fixed d = 2.

## Remove the Gaussian floor

For odd n the two candidate counts have opposite parity. With an exact count one parity bit suffices for perfect recovery. At even n the complement code has indistinguishable middle-weight words. A different code can simply put the logical qubit on one carrier and set the others to positive X eigenstates. Measuring these other carriers gives their phase flips. Subtracting their sum from the exact count identifies the remaining flip.

With an unconstrained real matrix and **no** detector noise, even a single monitor can report all n flips. Choose entries 2⁻¹, 2⁻², …, 2⁻ⁿ. The possible sums are distinct, but their minimum spacing is exponentially small. This example charges no analog precision. It explains why a model that resolves arbitrary real sums behaves differently from the finite-resolution experiment. No sharp transition for 0 < σ < 1 is asserted here.
