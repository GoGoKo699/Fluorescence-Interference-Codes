# What a fluorescence click does to a one-hole memory

Prepare $N\ge 2$ two-level emitters with exactly $N-1$ excitations. An arbitrary superposition of the $N$ possible positions of the unexcited emitter is an $N$-dimensional quantum memory. A photon emission creates a second hole. How much of the initial state can a receiver recover from the remaining emitters and a classical record of the photon measurement?

[Exact codes and the eight-emitter threshold](exact-codes.md) gives the optimal answer for $2\le N\le9$. [Codes for larger arrays](large-arrays.md) gives explicit constructions. The input sector has only $\log_2 N$ qubits of total storage, so code sizes below are stated as logical **dimensions**.

## From an emitted photon to an atomic operation

Write $e_k$ for the atomic basis state with a hole at site $k$, and $f_{ik}=f_{ki}$ for the state with holes at the distinct sites $i,k$. The $f_{ik}$ with $i\lt k$ are orthonormal. Each atom has its own collected emission path and the same decay rate $\gamma$. Before optical detection, there is no interaction between emitters and no unknown evolution of their relative phases. The jump $J_i=\sigma_i^-$ obeys $J_i e_i=0$ and $J_i e_k=f_{ik}$ for $i\ne k$.

The optical receiver can delay and mix the paths coherently. Photon wave packets in all other degrees of freedom coincide. For a port with amplitude coefficients $u_i$, the atomic jump is $L_u=\sum_i u_iJ_i$. Its action and squared norm on the one-hole sector are

$$
L_ue_k=\sum_{i\ne k}u_i f_{ik},
\qquad E_u=L_u^\dagger L_u=\|u\|^2I-2D_u+uu^\dagger,
\qquad D_u=\operatorname{diag}(|u_1|^2,\ldots,|u_N|^2).
$$

For a fixed input hole $k$, the sum contains all emission sites except $k$. Two different inputs $e_k,e_l$ share exactly one two-hole output, $f_{kl}$. Their jump overlap is $u_k\overline{u_l}$. This interference term is where the choice of photon basis enters.

A lossless $N$-port interferometer yields an orthonormal family of detector vectors. We also allow any rank-one measurement on the photon path. Its weights are absorbed into the vectors, so $\sum_u uu^\dagger=I$. This includes passive interferometers with additional vacuum inputs and extra output ports. The entries of a detector vector are defined as the coefficients multiplying $J_i$. Listing these vectors as columns gives the transpose of the physical mixing matrix.

The sum of the effects is $(N-1)I$. Thus the emission rate is $(N-1)\gamma$, and for an initial density operator $\rho$ the probability of port $u$, conditional on an emission, is $\operatorname{tr}(\rho E_u)/(N-1)$. Waiting without a click multiplies every amplitude in this sector by the same factor $\exp[-(N-1)\gamma t/2]$. Recording the waiting time therefore reveals no logical information.

## What counts as recovery

Choose a logical subspace $C$ of dimension $K$ with projector $P$. All input states, including states entangled with an external reference, must be recovered. The receiver may use the observed port label, coherent control of the emitters and a source of one excitation to return the memory to its original sector. Every output port is accepted. The benchmark with site-resolved detection has the same control and the same collection efficiency.

Exact correction requires and suffices that for each port there be a number $\lambda_u\ge0$ with

$$
PE_uP=\lambda_u P.
$$

If the equation holds, a port with $\lambda_u>0$ implements the isometry $L_uP/\sqrt{\lambda_u}$ on the code. A conditional atomic operation inverts that isometry on its range, with an arbitrary trace-preserving extension outside the range. The port probability is then $\lambda_u/(N-1)$ for every input. Conversely, exact recovery of the identity channel forces each corrected branch to be a scalar multiple of the identity channel on the code because the positive Choi matrices of the branches sum to a rank-one Choi matrix. Taking traces of the branch on each input gives the displayed equation. The same argument allows rank-one refinement when proving a converse for general photon measurements. These are applications of the environment-assisted correction criterion. [Gregoratti and Werner, *Quantum Lost and Found*](https://arxiv.org/abs/quant-ph/0209025)

The results describe the **first** registered emission with complete collection and arbitrary port-conditioned atomic control. To repeat the process, the receiver must return the excitation and finish recovery before another emission. In a fixed hold of duration $t$ with no feedback, each excitation has survival probability $s=\exp(-\gamma t)$. The probability of exactly one emission during that hold is $(N-1)(1-s)s^{N-2}$, independent of the logical input. This gives the same normalized one-emission map. The continuous first-click protocol ends at the first event and accepts every port. The cost of implementing the atomic decoder and its latency depend on the available controls.

## Why optical mixing and classical relabelling differ

A detector imaging site $i$ produces $E_i=I-e_ie_i^\dagger$. For $K>1$ the positive rank-at-most-one operator $Pe_ie_i^\dagger P$ is scalar on $C$ only if it vanishes. This cannot hold for every $i$, since the sum is $P$. Therefore the largest exactly recoverable site-resolved code in this sector has dimension one. Grouping or randomly relabelling those already detected sites cannot improve it. In other excitation sectors source-labelled decay can protect nontrivial memories. [Alber et al., *Stabilizing Distinguishable Qubits against Spontaneous Decay by Detected-Jump Correcting Quantum Codes*](https://doi.org/10.1103/PhysRevLett.86.4402)

An optical Fourier basis erases the source equally at every port, but every flat unit vector has $E_u=(1-2/N)I+uu^\dagger$. The same rank-one argument rules out exact $K>1$ for a complete flat basis. The exact codes choose unequal intensities within each output mode and use interference to cancel the resulting dependence on the input. Single-photon interference as a means of erasing source information has a long history in atomic-state preparation. [Cabrillo et al., *Creation of Entangled States of Distant Atoms by Interference*](https://doi.org/10.1103/PhysRevA.59.1025)

There is a related description in which the photon itself is the output. Tracing out the emitters after the jump gives $[\operatorname{tr}(\rho)I+\rho^T-2\operatorname{diag}(\rho)]/(N-1)$. Its Kraus matrices are $(e_ie_j^\dagger+e_je_i^\dagger)/\sqrt{N-1}$ for $i\lt j$. This is the uniform member of the optimal phase-covariant transposition family of Buscemi, D’Ariano and Macchiavello, Eq. (24). Here the receiver measures that photon and recovers the quantum state on the atoms. [*Optimal Time-Reversal of Multi-phase Equatorial States*](https://doi.org/10.1103/PhysRevA.72.062311)
