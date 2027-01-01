# A map of 30 milestones

[Learning guide](README.md) · [Science](../science/README.md) · [Sources](../references/README.md)

The first 10 milestones build the concepts needed to state the experiment. The next 20 connect the construction and its limits. Within each phase the order follows the argument. The prerequisite column points to the previous step of that reading path.

## Background

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M01 | What is a phase word? | Describe a product of local Z operators using a binary vector. | Start | [Experiment and theorem](../science/README.md) |
| M02 | Why does fair random phase noise erase coherence? | Average the off-diagonal terms of a computational-basis matrix. | M01 | [Converse](../science/converse.md) |
| M03 | What does the monitor see? | Distinguish a real weighted sum with additive noise from individual fault labels. | M02 | [Experiment and theorem](../science/README.md) |
| M04 | Which design choices are charged? | Keep the number of readings fixed and bound every coupling separately. | M03 | [Experiment and theorem](../science/README.md) |
| M05 | How is logical information tested? | Transmit half a maximally entangled state and define its overlap after decoding. | M04 | [Experiment and theorem](../science/README.md) |
| M06 | What can separable output retain? | Bound the overlap of a product state by the inverse logical dimension. | M05 | [Converse](../science/converse.md) |
| M07 | How is an X check read? | Translate its response to Z faults into a binary parity equation. | M06 | [Coding](../science/coding.md) |
| M08 | Why can the syndrome be measured safely? | Recognize the whole translated code space as a common eigenspace. | M07 | [Coding](../science/coding.md) |
| M09 | What is the effect of readout overlap? | Distinguish the two possible words left by a three-qubit repetition syndrome. | M08 | [Resolution](../science/resolution.md) |
| M10 | Which limit defines reliable transmission? | State the input dimension, available records and probability criterion together. | M09 | [Experiment and theorem](../science/README.md) |

## The argument

| ID | Central question | Connection and understanding target | Builds on | Source |
| --- | --- | --- | --- | --- |
| M11 | Why freeze the readout in the converse? | Compare all phase words under one common trace-preserving decoder. | M10 | [Converse](../science/converse.md) |
| M12 | What is a fractional list? | View conditional fidelity as a bounded allocation over possible words. | M11 | [Converse](../science/converse.md) |
| M13 | Which weights maximize this allocation? | Fill the largest Gaussian likelihoods up to the permitted total. | M12 | [Converse](../science/converse.md) |
| M14 | How widely do the detector centers spread? | Compute the second moment from the bounded matrix columns. | M13 | [Converse](../science/converse.md) |
| M15 | Why is a typical ball sufficient? | Keep a fixed fraction of all words without constraining exceptional errors. | M14 | [Converse](../science/converse.md) |
| M16 | How many cells fit the available budget? | Partition the containing cube into at most half the logical dimension. | M15 | [Converse](../science/converse.md) |
| M17 | Why must nearby Gaussians overlap? | Integrate a uniform density lower bound within one noise radius of a center. | M16 | [Converse](../science/converse.md) |
| M18 | How does common mass force failure? | Subtract the pointwise list allowance in every occupied cell. | M17 | [Converse](../science/converse.md) |
| M19 | Why is a volume argument also useful? | Estimate attained fidelity when the load and logical dimension diverge. | M18 | [Converse](../science/converse.md) |
| M20 | What remains at very large Gaussian noise? | Compare every readout law to one Gaussian and preserve the classical baseline. | M19 | [Converse](../science/converse.md) |
| M21 | Which detector is enough? | Split the qubits into comparable disjoint banks and measure their counts. | M20 | [Coding](../science/coding.md) |
| M22 | Why is a count window small? | Multiply the largest binomial probabilities by the numbers of nearby integers. | M21 | [Coding](../science/coding.md) |
| M23 | How is an arbitrary dimension encoded? | Embed it in the next power of two and measure a full-rank set of X checks. | M22 | [Coding](../science/coding.md) |
| M24 | How frequently do two words collide? | Compute the probability that a nonzero difference lies in a uniform kernel. | M23 | [Coding](../science/coding.md) |
| M25 | When does the decoder recover the full state? | Combine inclusion of the true word with absence of a competing syndrome match. | M24 | [Coding](../science/coding.md) |
| M26 | Why does one fixed matrix suffice? | Choose the growing noise window and use averaging over binary check matrices. | M25 | [Coding](../science/coding.md) |
| M27 | What is the classical decoding cost? | Enumerate the affine syndrome solutions and test bank counts. | M26 | [Coding](../science/coding.md) |
| M28 | How does a single protected qubit behave? | Evaluate Gaussian decisions for complementary labels and a tie. | M27 | [Resolution](../science/resolution.md) |
| M29 | What does an exact count reveal? | Compare parity at odd block length with an arbitrarily precise weighted sum. | M28 | [Resolution](../science/resolution.md) |
| M30 | Why is the threshold sharp? | Join the overlap obstruction and counting construction under the same resolution assumptions. | M29 | [Experiment and theorem](../science/README.md) |
