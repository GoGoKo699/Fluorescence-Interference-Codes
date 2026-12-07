# Verify the optical codes and their accuracy

With Python 3.8 or later and NumPy installed, run this command from the repository root.

```sh
python verification/verify.py
```

The script constructs the jump matrix directly in the basis of unordered pairs of holes. At every optical port it compares the restricted Gram matrix with the predicted scalar identity, including any zero-probability branch. It checks that the ports are complete and that their probabilities sum to one.

The examples cover the hyperplane codes from two through eight emitters, a seven-dimensional code on nine emitters, the paired-site construction and the $N=31$, $K=25$ difference-set code. For the $N=4992$, $K=4186$ example it enumerates the points and lines of the underlying finite geometry, checks every pair incidence and verifies the local Fourier simplex and the optical phase condition.

For the accuracy comparison the verifier obtains the singular values of the physical jump matrices. It checks both endpoint dimensions and intermediate code sizes, the Fourier and site fidelities, a refinement with extra detector outcomes, and the corrected pinching channels. Fixed-seed alternative receivers and encoders provide additional numerical comparisons.

A successful run prints three summaries and exits with status zero. The finite checks illustrate the constructions. The optimality statements for arbitrary encoders and measurements follow from the proofs in the [scientific account](../science/accuracy.md).

## Verify the exact feedback bound

Install SymPy and run the exact check from the repository root.

```sh
python -m pip install sympy
python verification/verify_exact_feedback.py
```

The script builds the physical site jumps, verifies all eight Householder branches and checks the nonscalar cross-Grams for all 2,016 unordered pairs of distinct two-array product outcomes. It then checks the local photon matrix, the characteristic polynomial at rational endpoints and the signs of the induced joint form. The [exact feedback proof](../science/exact-feedback.md) applies this signature to every message effect in an arbitrary joint photon measurement.
