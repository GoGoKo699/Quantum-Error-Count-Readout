# Sources and comparison

[Overview](../README.md) · [Scientific argument](../science/README.md) · [BibTeX](references.bib)

**[Stabilizer Codes and Quantum Error Correction](https://arxiv.org/abs/quant-ph/9705052v1)**  
Daniel Gottesman (1997). Sections 2.3 and 3.2–3.3 explain recovery from stabilizer syndromes and give a binary interpretation of Pauli faults.

**[Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025v1)**  
M. Gregoratti, R. F. Werner (2002). The classical feedback setting links environmental measurements with recovery. Here the classical channel is specifically restricted to noisy linear aggregates and the sender can reduce the logical dimension.

**[Quantum Coding with Finite Resources](https://arxiv.org/abs/1504.04617)**  
Marco Tomamichel, Mario Berta, Joseph M. Renes (2015). Result 1 analyzes finite coding for a qubit dephasing channel. Here the fair channel by itself is entanglement breaking. One noisy vector correlated with a full block changes the achievable dimension.

## Related models

[Quantum-Repeater-Purification](https://github.com/GoGoKo699/Quantum-Repeater-Purification/blob/137fdeae0e27c7a34a019403c7a8464948f11225/science/converse.md) — Its cut comparison uses the separable average of phase states. We apply that budget separately at every real-valued readout and then bound the common mass in cells of nearby centers.

[Noisy-Environment-Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback/blob/9f34b9e82d42f27c8f71e9d3c198c0e561246477/README.md) — Optimizes reporting of error labels over a noisy classical link with a full-space recovery target. Our report is forced to be a bounded linear function plus Gaussian noise and the logical dimension is variable.

[Quantum-Flag-Memory-Capacity](https://github.com/GoGoKo699/Quantum-Flag-Memory-Capacity/blob/0b88319a623bb2f9d6a63e81c23c926480d1dae6/README.md) — Charges memory for a stream of pure quantum flags before a syndrome arrives. Here all side information is a single classical vector.

[Dephasing-Code-Sensing](https://github.com/GoGoKo699/Dephasing-Code-Sensing/blob/0ca2e8431eaa52654f0bd3fbde897b22b2de7b63/README.md) — Asks what information about the noise rate a decoder can extract. The task here is to correct a random error using an external measurement of that block.

These comparisons concern the cited models and results. The selection is not a comprehensive priority survey.
