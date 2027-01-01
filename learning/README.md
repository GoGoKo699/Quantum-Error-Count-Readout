# Learning guide

[Overview](../README.md) · [30 milestones](milestones.md) · [Scientific argument](../science/README.md) · [Worked checks](../verification/README.md)

## Starting point

Daniel Gottesman, [Stabilizer Codes and Quantum Error Correction](https://arxiv.org/pdf/quant-ph/9705052v1) (quant-ph/9705052v1).

Read §§2.3 and 3.2–3.3. A Z error on an odd number of sites of an X product reverses its check sign. A whole set of checks therefore gives Hx over the binary field. In this experiment the extra information is Ax over the reals plus Gaussian noise. Keeping those two operations distinct is the first step toward the decoding argument.

## A first experiment

Take three carriers with checks X₁X₂ and X₁X₃. The words 100 and 011 have the same syndrome. Their counts are one and two. With an exact count either word is identified. If the detector reports 1.4 the first is more likely, but the second could have produced that value. The best decision threshold is 1.5. As the block grows, typical complementary counts separate on a scale of √n. For larger logical dimensions many more than two words share each syndrome. Grouping nearby readouts shows why a highly unusual choice of monitor weights cannot evade the threshold.

## From the example to the result

Use [M01–M10](milestones.md#background) to reconstruct the assumptions. Then follow [M11–M30](milestones.md#the-argument) through the following steps.

- [Why overlapping readout distributions prevent perfect recovery at the boundary](../science/converse.md)
- [How counts and X checks identify an error without reading the logical state](../science/coding.md)
- [An explicit one-qubit decoder and the noiseless parity boundary](../science/resolution.md)

The detector returns a single vector for the whole block. No additional error labels, postselection or preshared entanglement are supplied. The monitor can be chosen before the experiment. A detector with vanishing noise is a separate model.
