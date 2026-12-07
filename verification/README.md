# Verify the optical codes and their accuracy

With Python 3.8 or later and NumPy installed, run this command from the repository root.

```sh
python verification/verify.py
python verification/verify_exact_feedback.py
```

The script constructs the jump matrix directly in the basis of unordered pairs of holes. At every optical port it compares the restricted Gram matrix with the predicted scalar identity, including any zero-probability branch. It checks that the ports are complete and that their probabilities sum to one.

The examples cover the hyperplane codes from two through eight emitters, a seven-dimensional code on nine emitters, the paired-site construction and the $N=31$, $K=25$ difference-set code. For the $N=4992$, $K=4186$ example it enumerates the points and lines of the underlying finite geometry, checks every pair incidence and verifies the local Fourier simplex and the optical phase condition.

For the accuracy comparison the verifier obtains the singular values of the physical jump matrices. It checks both endpoint dimensions and intermediate code sizes, the Fourier and site fidelities, a refinement with extra detector outcomes, and the corrected pinching channels. Fixed-seed alternative receivers and encoders provide additional numerical comparisons.

A successful run prints three summaries and exits with status zero. The finite checks illustrate the constructions. The optimality statements for arbitrary encoders and measurements follow from the proofs in the [scientific account](../science/accuracy.md).

The exact-feedback verifier uses integer arithmetic for the eight Householder diagonal Grams, all 2,016 distinct product cross-Grams, the complementary-channel image identities, and all 162 nonempty restrictions to at most four occupied path labels. It also reconstructs the two-hole affine branches and checks the compressed translation overlaps used in the [matched comparison](../science/exact-feedback.md).

The same verifier checks the integer photon matrices and rational spectral bounds in the [independent message-rank proof](../science/feedback-witness.md).
