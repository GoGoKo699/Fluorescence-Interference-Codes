# From quantum channels to the feedback cost of two fluorescence clicks

Start with §2.2 of John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). Section 2.2.2 identifies the Choi, Kraus, and Stinespring representations of a channel. Corollary 2.27 connects these representations to complete positivity and trace preservation. [Author's manuscript, chapter 2](https://jhwatrous.github.io/TQI.2.pdf#page=15)

## One first emission as a channel

In the Stinespring picture, the input is the one-hole code, the channel output is the surviving atoms, and the environment is the photon path. For eight sites, its isometry on the code is $V=\sum_i J_i\otimes |i\rangle/\sqrt{7}$, where $J_i$ lowers site $i$. The tensor product of two copies describes two independent arrays, each held after its first emission. [Emission model](../science/model.md)

A helper's positive photon effect admits a sum of rank-one terms. Each term selects a Kraus operator, a coherent combination of the site jumps for one photon or of products of jumps for two photons. The terms belonging to one message share the same atomic recovery. The positive Choi operators of the recovered message branches sum to the rank-one Choi operator of the identity channel. Inserting the Kraus completeness relation of the recovery then shows that every pair of atomic Kraus operators $A(z)$ and $A(z')$ belonging to that message satisfies $A(z)^\dagger A(z')=\lambda_{z,z'}I$ on the logical register. [Exact feedback proof](../science/exact-feedback.md)

## Work through the eight-site comparison

1. Use the columns of the Householder interferometer as photon basis vectors. Confirm that applying the corresponding Kraus operator to any unit code state gives squared norm $1/8$. Compute an off-diagonal cross-Gram and verify that its antisymmetric part is nonzero. [Householder construction](../science/exact-codes.md) · [Cross-Grams](../science/exact-feedback.md)
2. For the two-photon channel, view a rank-one refinement coefficient as an $8\times8$ matrix. Ask how the skew tests and the condition that the effects sum to the identity restrict its rows and columns. In a complete exact measurement every such matrix has just one occupied entry in the product Householder basis. Distinct basis rays require separate feedback messages, so the exact cost is 64 messages for the 49-dimensional register. [Collective-measurement converse](../science/exact-feedback.md)
3. Compare the affine matching code with two initial holes per array. It has the same logical dimension and exact message count. Its proof uses compressed XOR translations and Fourier projectors to limit each exact message to one Kraus direction. [Two-hole exact bound](https://github.com/GoGoKo699/Spontaneous-Emission-Record-Cost/blob/main/science/exact-recovery.md#what-an-exact-message-may-combine)

For amplitude damping, the three-atom worked example, and the error-correction formulation, continue with the [Nielsen–Chuang bridge](NIELSEN_CHUANG_BRIDGE.md) and the [milestone map](MILESTONES.md).
