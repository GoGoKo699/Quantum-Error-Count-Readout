# Reproducing the finite checks

[Overview](../README.md) · [Analytical result](../science/README.md) · [Python source](check.py)

Run from the repository root in a Python 3.12 environment with the [tested package versions](requirements.txt). The checks need no external data.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script enumerates all binary fault words for three through nine carriers. It groups words by their measured X-pair syndrome and verifies complement ambiguity and its parity under exact counts. For Gaussian noise of standard deviation one it compares the complementary-pair decoder with the integral of the best half of the labels at each output value.

## Expected output

```text
Repetition syndromes, parity and Gaussian list bounds passed.
```

The numerical integral uses 1,301 equally spaced readouts over [−9,n+9] and a 10⁻⁵ tolerance in the upper-bound comparison. These small cases check the decoder and the pointwise list inequality. The general reliability criterion and the full converse require the proofs.
