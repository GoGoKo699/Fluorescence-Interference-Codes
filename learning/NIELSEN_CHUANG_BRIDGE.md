# From amplitude damping to a recoverable fluorescence click

Three atoms hold two excitations between them. One way to store a qubit is to use superpositions of the three possible positions of the unexcited atom. After a photon leaves, only one excitation remains. A camera that identifies the emitting atom excludes one of the original hole positions. A different optical measurement lets the remaining atoms retain an entire qubit. How can a change at the photon detector make the atomic jump reversible?

Michael A. Nielsen and Isaac L. Chuang's *Quantum Computation and Quantum Information*, 10th anniversary edition, supplies two tools for answering this question. An operator represents the change of state associated with a detector outcome. A quantum error-correction condition determines whether an unknown state survives that change. The publisher identifies the edition by ISBN 9781107002173. [Cambridge contents and section pagination](https://assets.cambridge.org/97811070/02173/frontmatter/9781107002173_frontmatter.pdf)

| Reading | Idea to bring to the experiment |
|---|---|
| §§8.2.2–8.2.3, pp. 357–365 | Resolving an environment outcome selects a Kraus operator. Summing over outcomes gives the channel seen by someone who discards the detector record. |
| §8.3.5, pp. 380–382 | The lowering part of amplitude damping moves an excitation from an atom to its environment. |
| §10.3, beginning on p. 435 | Compress products of error operators to a proposed code. Scalar compressions mean that the errors preserve the relative geometry of the logical states in the way needed for recovery. |
| §9.3, beginning on p. 416 | To test a recovery, keep a reference entangled with the input. This checks the coherence of a stored superposition as well as its populations. |

## Translate the notation

Write $e_i$ for the state with a hole at atom $i$. A normalized vector of coefficients specifies the logical state, and $P$ projects onto the set of allowed logical states. The atomic lowering operator at site $i$ is $J_i$. The detector's complex amplitudes $u_i$ multiply these operators before the photon is counted. The textbook's operation element for this port, conditional on one emission anywhere, is $L_u/\sqrt{N-1}$, where $L_u=\sum_i u_i J_i$. Its squared norm gives the probability of that port. [Physical model](../science/model.md)

In the textbook condition, products of two different errors occur when the recovery must handle both without learning which happened. Here the output includes an orthogonal classical flag for each observed port. Products between differently flagged errors vanish. With a single atomic jump operator per port, exact recovery therefore asks whether $P L_u^\dagger L_u P$ is a multiple of $P$ for every observed port. A positive multiple means that the jump preserves all inner products on the code after rescaling. Its inverse on the image gives the conditional recovery. An unresolved source tag can leave several Kraus operators in one port, bringing the within-port cross conditions back into play. [Recovery and optical resolution](../science/model.md) · [Imperfect distinguishability](../science/exact-codes.md#an-inaccessible-which-emitter-tag)

## Work through three atoms

Use the two-dimensional plane perpendicular to $w=(1,1,1)/\sqrt{3}$. For instance, $(1,-1,0)/\sqrt{2}$ and $(1,1,-2)/\sqrt{6}$ form an orthonormal logical basis. A detector placed at site 1 clicks with conditional probabilities $1/4$ and $5/12$ on these two inputs. To see the first number, the hole is at site 1 with probability one half. When atom 1 is excited, it supplies one of two equally likely decays. The unequal click probabilities reveal information about the encoded state, which prevents exact recovery of this plane by site detection.

Instead apply a phase to the uniform optical mode and transmit the two orthogonal modes unchanged. Choose the phase angle with cosine $1/4$. At each output port one path now has intensity $2/3$ and each of the other two has intensity $1/6$. The intensity difference is exactly one half. On the logical plane, the interference from the shared two-hole output cancels the bias from the stronger path. The first port, for example, has compressed squared jump $2P/3$. Dividing by the two available decays gives probability $1/3$ on **every** logical state. The same calculation holds at the other two ports. Each conditional jump has a known inverse on the encoded plane. The atomic recovery uses the port flag and supplies the lost excitation. [Construction and cancellation](../science/exact-codes.md)

## Where the project extends the textbook

The textbook condition tells us how to check a proposed code and measurement. To find out which measurements exist, the project derives the one-hole jump effect and solves its compression equations. The hyperplane proof follows the exceptional intensity in a single port and then sums over all ports. That argument proves the sharp boundary at eight emitters, including optical measurements with extra outcomes. [Eight-emitter threshold](../science/exact-codes.md)

Larger codes use projections with a common diagonal and equal magnitudes off the diagonal. Their geometry comes from equiangular tight frames. The optical construction chooses a phase for that projection so that every port has the same one-half intensity difference seen in the three-atom example. The frame construction, its source, and the limits on the resulting code dimension are developed in the scientific account. [Larger arrays](../science/large-arrays.md) · [Related work](../references/RELATED_WORK.md)

Keeping the *whole* one-hole input asks another question. No photon measurement permits exact recovery of every state in that space. For approximate recovery the figure of merit matters, and the scientific account derives an optimum from the singular values of each branch. A Fourier network that performs poorly on the exact-dimension task attains the full-input fidelity optimum. [Approximate recovery](../science/accuracy.md) · [30-milestone map](MILESTONES.md)

The [Watrous channel bridge](WATROUS_BRIDGE.md) uses the same stopped-emission model to derive the exact feedback requirement for two eight-emitter arrays.
