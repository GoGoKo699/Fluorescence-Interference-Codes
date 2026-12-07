# Thirty milestones in fluorescence-assisted quantum recovery

The first ten milestones follow one excitation from an atom to a photon counter and assemble the test for recovering a quantum state. The next twenty explain how to design the optical measurement, prove the eight-emitter boundary, construct larger codes, and assess the information that survives imperfect recovery. The [Nielsen–Chuang bridge](NIELSEN_CHUANG_BRIDGE.md) works through a three-atom example and maps the textbook notation to the experiment. The [Watrous channel bridge](WATROUS_BRIDGE.md) develops the one- and two-photon message-count comparison using Choi, Kraus, and Stinespring representations.

## Background and preliminaries

### M01 A hole as a memory

**Question.** What can an array with one unexcited atom store? **Target.** Describe a superposition of the possible hole positions. Counting the positions gives an input dimension of $N$ and a storage capacity of $\log_2 N$ qubits. **Connection.** The input convention fixes the denominator for every code-dimension comparison. **Depends on** no earlier milestone. [One-hole model](../science/model.md)

### M02 The output after a loss

**Question.** Which atomic states can follow emission from a specified site? **Target.** Apply the lowering operator to a hole at the emission site and to a hole at a different site. Identify the latter output with an unordered pair of holes. **Connection.** Two emission histories can reach the same pair, making interference possible. **Depends on** M01. [Atomic jump](../science/model.md)

### M03 The emission clock

**Question.** What does waiting for the first click reveal? **Target.** Sum the equal local decay rates over the $N-1$ occupied sites. Explain why the same no-click factor multiplies every component of a superposition. **Connection.** The timestamp carries no logical information under the equal-rate assumption. **Depends on** M01–M02. [Waiting time and normalization](../science/model.md)

### M04 Optical amplitudes

**Question.** What operation does a detector behind a beam splitter select? **Target.** Track the complex coefficients of the input paths into one output mode and form the coherent sum of lowering operators. **Connection.** Discarding an already recorded site label sums probabilities, whereas optical path mixing preserves the amplitudes that can interfere. **Depends on** M02. [Optical mixing](../science/model.md)

### M05 A complete detector record

**Question.** How do all possible ports fit into a normalized experiment? **Target.** Relate orthonormal detector vectors to a lossless interferometer and the more general completeness relation to a rank-one photon measurement. Divide the port effect by $N-1$ to obtain its conditional probability operator. **Connection.** Extra vacuum ports belong in the converse, and all ports enter the success criterion. **Depends on** M03–M04. [Measurement model](../science/model.md)

### M06 What a code promises

**Question.** When has an unknown state survived the click? **Target.** Require recovery of every superposition in the code, even when it shares entanglement with an untouched reference. Identify the code projector, the observed flag, and the excitation supplied in recovery. **Connection.** Reconstructing populations of a chosen basis would leave phase coherence untested. **Depends on** M01, M05. [Recovery task](../science/model.md) · [Textbook bridge](NIELSEN_CHUANG_BRIDGE.md)

### M07 The photon effect

**Question.** Why does the jump effect have a diagonal term and an interference term? **Target.** Compute its diagonal using the missing emission site. For two distinct input holes, locate the single shared final pair and compute its overlap. **Connection.** The two contributions can cancel on a subspace even when neither is constant there separately. **Depends on** M02, M04. [Squared jump](../science/model.md)

### M08 Scaled isometries

**Question.** How can the jump be inverted after the port is known? **Target.** Show that a constant squared norm on every state in a subspace implies preservation of all inner products up to that constant. Normalize the jump and invert it on its range. **Connection.** A valid decoder can assign any trace-preserving continuation on atomic states outside this range. **Depends on** M06–M07. [Conditional recovery](../science/model.md)

### M09 Why a scalar is necessary

**Question.** Could several distorted branches add up to perfect recovery? **Target.** Use a maximally entangled input. The recovered reference and memory must have a pure joint state, forcing each positive branch to have support on its ray. **Connection.** This gives the scalar compression in every nonzero branch and allows a converse to inspect refined detector outcomes. **Depends on** M05–M08. [Exact correction criterion](../science/model.md)

### M10 The experiment from preparation to readout

**Question.** Which resources must two receivers share for a comparison? **Target.** Trace one shot from the encoded atomic state through the no-click wait, the photon measurement, and port-conditioned atomic recovery. Identify where source distinguishability, full collection, and the first-emission assumption enter. **Connection.** Keeping these resources fixed isolates the choice of photon measurement. **Depends on** M01–M09. [Operational model](../science/model.md) · [Three-atom example](NIELSEN_CHUANG_BRIDGE.md)

## The constructions, converse, and physical consequences

### M11 Imaging the source

**Question.** Why does a more precise site label fail to protect a qubit here? **Target.** For site $i$, the jump removes the input component with a hole at $i$. Its rank-one logical effect cannot be scalar on a code of dimension at least two unless that site has zero projection onto the code. **Connection.** Summing over sites rules out a nonzero code satisfying this condition everywhere. **Depends on** M07–M09. [Site measurement](../science/model.md)

### M12 A uniform Fourier receiver

**Question.** Does erasing the source equally at every output suffice? **Target.** For a flat port vector the diagonal contribution is already scalar. The leftover rank-one interference term would have to vanish on any nontrivial exact code at every port. **Connection.** Completeness rules this out and identifies unequal optical intensities as a design opportunity. **Depends on** M05, M07, M11. [Flat photon basis](../science/model.md)

### M13 Excluding the entire input

**Question.** Can an arbitrary path measurement preserve any code containing two individual site states? **Target.** Compare the two diagonal entries and their mutual off-diagonal entry of a port effect. Their requirements force both corresponding port amplitudes to vanish. **Connection.** Completeness excludes this for all ports, giving a measurement-independent upper bound of $N-1$ on the code dimension. **Depends on** M05, M07–M09. [Upper bound](../science/exact-codes.md)

### M14 Removing one uniform direction

**Question.** Which information is omitted in the hyperplane construction? **Target.** Write the code as the subspace perpendicular to the uniform hole state. Check that changing the phase of the uniform optical mode leaves a detector vector's projection onto this code unchanged. **Connection.** This aligns the interference term with the projection of the distinguished site. **Depends on** M07–M08, M13. [Hyperplane construction](../science/exact-codes.md)

### M15 Balancing amplitudes at one port

**Question.** How large must the distinguished path intensity be? **Target.** Separate the common background intensity from its excess on one site. An excess of one half cancels the rank-one interference term after compression. **Connection.** Three atoms give intensities $2/3,1/6,1/6$ and equal port probabilities on every logical state. **Depends on** M07, M14. [Exact codes](../science/exact-codes.md) · [Worked example](NIELSEN_CHUANG_BRIDGE.md)

### M16 Eight emitters at the endpoint

**Question.** How many atoms can the single uniform phase protect up to codimension one? **Target.** Use the phase condition $\cos\phi=1-N/4$. At eight atoms a phase flip suffices, and the forbidden cosine for nine rules out this construction. **Connection.** Combining the achieved dimension with M13 proves optimality through eight and exposes the need for a converse over other measurements. **Depends on** M13–M15. [Achievability](../science/exact-codes.md) · [One- and two-array message counts](../science/exact-feedback.md)

### M17 Restricting the exceptional sites

**Question.** What does compressing a diagonal matrix to a hyperplane do to its rank? **Target.** Show that projecting the domain and range can remove at most two ranks. A rank-one compressed diagonal then allows at most three exceptional entries before using the support of the missing code direction. **Connection.** Independence of the projected site vectors on that short list reduces it to at most one exceptional intensity per active port. **Depends on** M09, M13, M15. [Hyperplane converse](../science/exact-codes.md)

### M18 Finding the missing direction

**Question.** Could a nonuniform omitted state rescue a larger hyperplane? **Target.** Use the one-exception form to show that the omitted vector has equal magnitudes away from that exception. Completeness supplies distinct exceptions at different active ports. **Connection.** Combining the two conditions makes the missing vector flat up to site phases. **Depends on** M05, M14, M17. [Structure of active ports](../science/exact-codes.md)

### M19 Spending the available optical norm

**Question.** Why do additional output ports fail to move the boundary? **Target.** For each active port, bound the uniform-mode amplitude required to cancel the distinguished-site contribution. Sum this cost using the photon measurement's completeness relation. **Connection.** The resulting inequality forces $N\le 8$ for every exactly correctable hyperplane, even with refined outcomes. **Depends on** M05, M17–M18. [Norm-budget converse](../science/exact-codes.md) · [POVM completeness in the two-array proof](../science/exact-feedback.md#why-a-coherent-two-photon-povm-cannot-reduce-the-record)

### M20 Padding a smaller array

**Question.** What logical dimension survives after adding a ninth emitter? **Target.** Keep the added atom excited and give it a separate detector. Its decay leaves the encoded amplitudes in the first eight atoms intact, and clicks from the original block retain their old decoder. **Connection.** Padding and the hyperplane converse give the exact ninth-emitter dimension, seven. **Depends on** M10, M16, M19. [Optimal small arrays](../science/exact-codes.md)

### M21 Pair modes for a larger array

**Question.** Can one protect a growing code without a hyperplane? **Target.** Encode one symmetric hole state per pair. Measure the symmetric pair modes directly and mix the antisymmetric modes in a Fourier basis. **Connection.** The two kinds of ports satisfy the scalar test by different mechanisms, yielding half the input dimension for even $N$. **Depends on** M07–M08, M12, M15. [Pair construction](../science/large-arrays.md)

### M22 Geometry of equal overlaps

**Question.** What replaces the single uniform direction when several dimensions may be set aside? **Target.** Relate an equiangular tight frame's normalized Gram matrix to a projection having a constant diagonal and constant off-diagonal magnitude. Encode in its orthogonal complement. **Connection.** The intensity pattern needed by the optical receiver is already present in the frame geometry. **Depends on** M14–M15, M21. [Frame construction](../science/large-arrays.md)

### M23 Choosing a phase for the frame

**Question.** Which frame ranks allow the required intensity contrast? **Target.** Apply a common phase to the excluded subspace of rank $r$. Use $8r(N-r)\ge N(N-1)$ to decide whether a physical phase achieves the one-half intensity excess. **Connection.** This sufficient condition constructs a code of dimension $N-r$. Its failure limits this phase construction alone. **Depends on** M15–M16, M22. [Phase feasibility](../science/large-arrays.md)

### M24 From points and lines to optical modes

**Question.** How can one certify all the frame overlaps simultaneously? **Target.** Put a Fourier simplex on the lines incident to each point of a finite projective space. Two distinct points lie on exactly one common line, fixing the magnitude of their column overlap. **Connection.** Orthogonality of the Fourier rows supplies tightness, delivering both conditions in M22. **Depends on** M22–M23. [Steiner frame derivation](../science/large-arrays.md)

### M25 Measuring the scale of the construction

**Question.** What does the growing five-sixths fraction say about a memory? **Target.** In the explicit 4,992-emitter example, 806 dimensions are excluded and 4,186 are protected. Follow the projective family to its limiting ratio. **Connection.** The ratio compares dimensions in the one-hole sector. The stored information in qubits is the logarithm of the protected dimension, and the construction is a lower bound on the optimum. **Depends on** M01, M23–M24. [Large-array dimensions](../science/large-arrays.md)

### M26 Residual source information

**Question.** What happens if a hidden photon degree of freedom carries an emitter label? **Target.** For the common-overlap tag model, separate the perfectly interfering component from the incoherent site-resolved component. Any positive site component contributes individual lowering operators to the recovery test. **Connection.** A small hidden tag can destroy exact correction while leaving a high-fidelity approximate protocol. **Depends on** M04, M09–M11, M15. [Distinguishable tags](../science/exact-codes.md#an-inaccessible-which-emitter-tag)

### M27 The best recovery for one observed port

**Question.** How much coherence can the receiver recover when the jump distorts lengths? **Target.** Separate the isometry and positive stretch in the jump's polar decomposition. Undo the isometry on its image and relate the entanglement-fidelity contribution to the square of the sum of the singular values. **Connection.** This replaces the yes-or-no scalar test with an objective that all ports contribute to. **Depends on** M06–M09. [Polar correction](../science/accuracy.md)

### M28 Approximating the whole input

**Question.** Which photon measurement maximizes entanglement fidelity on the full input sector? **Target.** Use the common first two spectral moments of a port effect to bound the sum of square roots of its eigenvalues. A flat port attains the bound, and a Fourier basis realizes it at every output. **Connection.** The same flat receiver excluded in M12 is optimal for the full-input approximate task, including the reference-assisted worst-case error stated in the proof. **Depends on** M12–M13, M27. [Full-input optimum](../science/accuracy.md)

### M29 The approximate site benchmark

**Question.** How well does direct imaging preserve a logical subspace if small errors are allowed? **Target.** Relate the singular values for a site click to that site's diagonal weight in the code projector. Concavity favors equal weights across sites. **Connection.** On the full input the optimal site-resolved entanglement fidelity is $1-1/N$, so the exact-dimension advantage does not by itself quantify approximate memory quality. **Depends on** M11, M27–M28. [Site-resolved fidelity](../science/accuracy.md)

### M30 Choosing the receiver for the task

**Question.** Which optical arrangement would you choose for an eight-emitter exact memory, a much larger exact memory, or a full-input approximate memory? **Target.** Match the task to the uniform-mode phase, a feasible frame, or a flat Fourier receiver. Give the protected dimension or error guarantee, state which claims are optimal, and specify the mode overlap, detection, and feedback assumptions. **Connection.** The choice depends jointly on what was encoded and how recovery is scored. A first-emission result extends to a working memory only with the required timing and excitation restoration. **Depends on** M10, M16, M19–M20, M25–M29. [Physical task](../science/model.md) · [Exact bounds](../science/exact-codes.md) · [Scalable codes](../science/large-arrays.md) · [Fidelity](../science/accuracy.md)
