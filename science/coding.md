# Count first, then distinguish the nearby fault words

[Experiment](README.md) · [Converse](converse.md) · [One-qubit example](resolution.md)

## A uniformly small list

Split the n positions into m disjoint banks whose sizes differ by at most one, assuming n ≥ 2m. Row j of A is the indicator of bank j. The noiseless coordinates are independent fair binomial counts under the uniform law on error words.

For a window factor r ≥ 1 and readout y, consider the list of words whose counts lie within rσ of y in every coordinate. The probability of missing the true word is at most 2m exp(−r²/2). At any y there are at most 2rσ+1 ≤ 3rσ candidate integers per bank. For a bank of size b the largest binomial mass is its central coefficient divided by 2ᵇ, at most c/√b by the central binomial estimate. Independence across banks gives a **uniform** cardinality bound

> |L(y)| ≤ 2ⁿ (cₘ rσ/√n)ᵐ.

This counts binary words, including multiplicities of equal count vectors.

## A syndrome without measuring data

Round d up to D = 2ᵏ with k = ⌈log₂ d⌉. Choose a uniformly random full-row-rank binary matrix H with n−k rows and n columns. Use its rows as commuting X-type checks. The joint +1 space has dimension D, so embed the d-dimensional input isometrically there. The phase error x produces the syndrome Hx modulo two regardless of the logical state. Measuring these checks does not disturb the logical state within its translated subspace.

For a fixed nonzero difference v, the probability of Hv = 0 is (2ᵏ−1)/(2ⁿ−1). This follows from uniformity of the kernel under invertible coordinate transformations and the number of its nonzero elements. The probability is at most D/2ⁿ.

## Correction and cost

If exactly one candidate has the observed syndrome, repeat its phase word and invert the encoding. Otherwise use any fixed trace-preserving fallback. Extend the inverse isometry to a trace-preserving channel outside the specified image. Conditional on the true word and readout, the expected probability over H of a competing candidate with the same syndrome is at most |L(y)| D/2ⁿ by a union bound. Thus mean infidelity over code choices is at most

> 2m exp(−r²/2) + 2(cₘ r)ᵐ λ.

For λ → 0 choose r = λ^(−1/(2m)) once λ ≤ 1. Both terms vanish. At least one fixed H per block size achieves the mean bound. Common randomness shared during transmission is unnecessary.

The construction measures n−k checks, each of weight at most n. Binary elimination gives an encoding in an X basis and a circuit for syndrome extraction with order n² elementary controlled operations and a reusable ancilla for ideal checks. Mapping the logical d-space into k qubits is an assumed choice of logical basis. A direct classical decoder can solve Hx = s and enumerate the D solutions of this affine system, testing their bank counts. This takes O(n³+nD) binary operations for elimination and enumeration using single-vector updates, plus O(mD) real comparisons at the specified readout precision. In the reliable region D grows at most polynomially for fixed m. The existence argument supplies a random code ensemble, without an efficient certificate identifying the best deterministic matrix.
