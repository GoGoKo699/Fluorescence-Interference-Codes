# Fluorescence interference codes

Can a detector help restore a quantum memory by erasing information about which atom emitted a photon? Consider eight identical two-level emitters with seven excitations. The location of the ground-state emitter, the **hole**, carries the input. A detector that identifies the emitting site can preserve only one logical dimension exactly. Send the same eight optical paths through a fixed interferometer before counting, and **a seven-dimensional state can be recovered after every possible click**, even when entangled with an external reference.

The eight-port device changes the sign of the uniform optical mode. In the site basis its diagonal entries are $3/4$ and its off-diagonal entries are $-1/4$. Encode in the zero-sum subspace of the hole amplitudes. Each port clicks with probability $1/8$ on every encoded state. The jump in each branch is a scaled isometry, so the port label specifies which map the atomic recovery must invert.

## How much information survives one emission?

Here $N$ is the number of emitters and $K$ is the dimension of the logical state. All rows refer to the same one-hole encoding sector and include every detector outcome.

| Detector or array | Exact logical dimension | Status |
| --- | --- | --- |
| Detector identifies the emitting site | 1 | Optimal at every size |
| Passive interference, 3 through 8 emitters | One less than the number of emitters | Optimal |
| 9 emitters | 7 | Optimal, achieved by extending the eight-port code |
| 31 emitters | At least 25 | Explicit Fourier construction |
| Growing family of arrays | A fraction approaching 5/6 of the one-hole space | Achievable along the stated family |

Eight is a sharp cutoff. For $N\ge9$, even an arbitrary measurement of the one photon followed by outcome-dependent atomic recovery cannot protect an $(N-1)$-dimensional code. The maximum for general larger arrays remains open.

## The test a detector must pass

Let $P$ project onto the code. For a normalized optical mode $u$, its conditional atomic jump is the coherent sum of the site-lowering operators with coefficients from $u$. Write this jump as $L(u)$. A port is exactly reversible on the code precisely when

$$
P L(u)^\dagger L(u) P = \alpha_u P .
$$

The scalar fixes how often the port clicks. Its independence of the stored state allows the decoder to undo the jump without learning any logical amplitude. This is the environment-assisted correction criterion applied to the emission channel.

## How much feedback does exact recovery need?

One eight-emitter array needs eight possible messages. Two independent arrays carrying a joint 49-dimensional register need 64, even if the helper measures both photons together and the decoder acts jointly on the surviving atoms. Product Householder detection attains the bound with six fixed-length bits across two first emissions. The two-hole affine matching code has the same exact cost at the same logical dimension. [One-hole proof](science/exact-feedback.md) · [Two-hole theorem](https://github.com/GoGoKo699/Spontaneous-Emission-Record-Cost/blob/main/science/exact-recovery.md)

## Read the science

1. [Physical model and recovery](science/model.md) specifies the first-click instrument, resource assumptions, and the cost of distinguishable photon modes.
2. [The exact dimension threshold](science/exact-codes.md) gives the optical network, the sharp converse, and the nine-emitter optimum.
3. [Larger arrays](science/large-arrays.md) constructs the paired code, the 31-emitter example, and the growing family from equiangular tight frames.
4. [Approximate recovery](science/accuracy.md) treats the entire one-hole space. A Fourier interferometer and conditional recovery minimize the worst-case error even when the input is entangled with a reference.
5. [Exact feedback](science/exact-feedback.md) gives the photon-space proof and the matched comparison with the two-hole code.
6. [Related work](references/RELATED_WORK.md) identifies the inherited detection model, correction criterion, photon channel, and optical design ingredients.

The exact results assume equal independent decay rates, coherently collected paths, indistinguishable photons in every other degree of freedom, ideal counting and arbitrary port-dependent atomic recovery. A repeated memory cycle also needs energy to restore the missing excitation and recovery before another decay. For the full one-hole space, direct detection already has optimal half-diamond error $1/N$ per click under that detector constraint. For eight emitters and an input using all eight levels, the optimal error falls from 0.125 with site detection to approximately 0.0261 with Fourier detection.

## Study and reproduce

[Nielsen and Chuang bridge](learning/NIELSEN_CHUANG_BRIDGE.md) · [30 milestones](learning/MILESTONES.md) · [Reader's guide](llms.txt)

From the repository root, with Python and NumPy installed, run

```bash
python3 verification/verify.py
```

The [verification guide](verification/README.md) also gives the command for the exact feedback verifier and explains what each script checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
