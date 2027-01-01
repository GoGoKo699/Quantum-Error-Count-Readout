# A fidelity budget at each readout

[Experiment](README.md) · [Construction](coding.md)

Fix an encoder, a matrix A and decoders indexed by y. Let fₓ(y) be the entanglement fidelity for a deterministic error word x with the decoder at y. Each value is between zero and one. The actual score F averages these values with the conditional Gaussian density pₓ(y) of mean Ax.

## Complete dephasing

For **fixed** y, average uniformly over x without using the likelihood of y. Off-diagonal entries of the physical density matrix cancel because their signs are balanced across the phase words. This channel measures in the computational basis and retains only a classical result. Whatever operations precede or follow it, the decoded output is separable from the untouched reference. A product vector has squared overlap at most 1/d with the normalized maximally entangled vector by Cauchy–Schwarz. Convexity extends this to every separable state. Thus

> 2⁻ⁿ ∑ₓ fₓ(y) ≤ 1/d for every y.

Equivalently, the pointwise fidelity allocation acts as a fractional list of at most 2ⁿ/d words. Maximizing the likelihood-weighted sum at that y fills the most likely words first. This upper bound needs no error-identification requirement on the decoder.

## An overlap obstruction even at fixed load

Put μ = A1/2, where 1 denotes the all-ones vector. By independence and bounded entries,

> E ‖Ax−μ‖² = (1/4) ∑ᵢⱼ Aᵢⱼ² ≤ mn/4.

Thus at least 3/4 of all words have their centers in the radius √(mn) ball around μ. Enclose that ball in a cube. Partition each side into h = ⌊(d/2)^(1/m)⌋ equal intervals. There are at most d/2 cells and each has diameter at most cₘ √n/d^(1/m), since h is at least half the number before rounding. Assign each word in the ball to its center's cell with a fixed boundary rule.

Suppose λ is at least some fixed ε > 0 along a subsequence. Each cell diameter is then at most Dσ with D depending only on m and ε. For any nonempty cell S of words, let gₛ(y) be the smallest of their conditional densities. Its integral is bounded below by a positive constant η independent of n and A. Indeed, within distance σ of any one center of S every center is within (D+1)σ. The density there is at least

> σ⁻ᵐ (2π)^(−m/2) exp(−(D+1)²/2).

Multiplying by the volume of this radius-σ ball gives a valid η.

The failures of that cell contribute at least the integral of gₛ times the sum of 1−fₓ over the cell, divided by 2ⁿ. By the pointwise budget this is at least η max(0, |S|/2ⁿ−1/d). Summing over cells yields

> 1−F ≥ η (3/4 − 1/2) = η/4.

Every sequence not tending to zero has such a positive-load subsequence. This proves necessity, including the boundary where a coarse volume argument alone need not give a strict deficit.

## Far beyond the boundary

The readout Y has mean μ and E ‖Y−μ‖² ≤ m(n/4+σ²). For R ≥ 1 the box of coordinate radius R√(n+σ²) misses probability at most m/R². Inside it every density is at most (2π)^(−m/2) σ⁻ᵐ. Integrate the pointwise budget over the box to obtain

> F ≤ m/R² + cₘ Rᵐ (1/d + 1/λ).

For d and λ both diverging, take limits first at fixed R and then let R grow. The score vanishes.

For bounded d along a subsequence with λ diverging, σ/√n diverges there. Replace pₓ by the common normal density centered at μ with the same covariance. The average change in any score in [0,1] is at most E ‖Ax−μ‖/(2σ) by Pinsker's inequality for Gaussian shifts. This tends to zero and the common-density score is at most 1/d. Any subsequence has a further subsequence with d bounded or tending to infinity. The two bounds thus imply F ≤ 1/d + o(1) whenever λ diverges. Encoding d distinct computational basis states and decoding their span attains 1/d without using any record.
