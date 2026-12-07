# Exact feedback after one emission from each array

The one-hole uniform hyperplane and the two-hole affine matching code both need 64 classical messages to recover a 49-dimensional register after one emission from each of two arrays. For the one-hole code, every rank-one refinement of an exactly correctable complete photon POVM consists of rays from the product Householder basis. Each classical message can contain only one such ray.

An [independent photon-space witness](feedback-witness.md) gives a rank-one bound for each exactly correctable effect, including individual effects considered before imposing completeness.

## Channel and resource accounting

In the one-hole sector let $`e_k`$ denote the array state with a hole at site $`k`$. Its emission at a different site $`i`$ produces the two-hole ket $`f_{ik}=f_{ki}`$, while $`J_i e_i=0`$. Use the following notation.

```math
w=\mathbf1/\sqrt8,\qquad P=I-ww^\dagger,\qquad C=w^\perp,\qquad H=I-2ww^\dagger.
```

Each first-emission isometry is $`V=7^{-1/2}\sum_i J_i|_C\otimes |i\rangle`$. Equal rates make the no-click evolution scalar, with total rate $`7\gamma`$ in this sector and $`6\gamma`$ in the two-hole sector. Stop and hold each array after its first emission. Both emissions count and every trial is recovered. The helper can measure the two photon paths jointly and send one classical message. It supplies neither quantum communication nor preshared entanglement. The receiving laboratory can recover jointly on both atomic outputs with arbitrary local ancillas. A first-click time shared for the purpose of holding the survivors is input-independent. Conditioning on any such available independent record leaves the same path-channel model. Any additional detector information used for recovery is included in the message.

If an effect for message $`m`$ is factored as $`E_m=\sum_a z_{ma}z_{ma}^\dagger`$, its atomic branch has one Kraus operator per vector $`z_{ma}`$, with the conjugated photon components as jump coefficients. In an exact protocol the positive Choi matrices of the recovered message branches sum to the rank-one Choi matrix of the identity. Each branch is therefore proportional to the identity channel. The same argument applies to each rank-one component of the effect with the recovery for that message. Each component must thus have a scalar diagonal Gram. For two components sharing a message, their cross-Gram must also be scalar by the Knill–Laflamme condition. Let $`R_b`$ be the recovery Kraus operators and $`A_a`$ the conditional atomic operators. Each $`R_b A_a`$ is a scalar multiple of the logical identity by Choi positivity. Summing $`(R_b A_a)^\dagger(R_b A_{a'})`$ over $`b`$ and using trace preservation gives $`A_a^\dagger A_{a'}\propto I`$. This argument permits coherent effects of all ranks and private randomization.

## One-copy detector and all product cross-Grams

Put $`h_i=He_i=e_i-\mathbf1/4`$, $`p_i=Pe_i`$, and $`L_i=\sum_k (h_i)_k J_k|_C`$. Use unnormalized jumps in this section. Directly from the physical laws $`J_i e_k=f_{ik}`$ for $`i\ne k`$,

```math
L_i^\dagger L_i=\frac78 I_C,\qquad
L_i^\dagger L_j=-\frac18 I_C+\frac12(p_ip_i^\dagger+p_jp_j^\dagger)+p_jp_i^\dagger\quad(i\ne j).
```

Dividing the diagonal Gram by 7 gives probability $`1/8`$ for each port. The normalized conditional jump is an isometry and can be reversed on its range. For $`i\ne j`$ the antisymmetric part is nonzero because $`p_i,p_j`$ are independent. The operator also acts as $`-I_C/8`$ on the orthogonal complement of their span. For two arrays, each product cross-Gram is a tensor product of two nonzero one-array cross-Grams. A nonzero tensor of matrices can be proportional to the identity only if both factors are proportional to identity. All $`\binom{64}{2}=2016`$ distinct unordered pairs are therefore nonscalar. Applying the conditional inverses of the two local isometries attains reference-complete recovery with 64 messages.

## Photon operator spaces in Householder coordinates

Identify an operator on $`C`$ with $`X=PXP`$ on the eight hole sites. The unnormalized complementary output in the Householder basis is

```math
B(X)=H\bigl[(\mathrm{tr}X)I+X^T-2\mathrm{diag}X\bigr]H.
```

Here $`\mathrm{diag}X`$ is the diagonal matrix with the same diagonal as $`X`$. The bracket follows by tracing over the two-hole outputs. The normalized photon channel divides it by 7. Let $`\mathcal L=B(\{X=PXP:\mathrm{tr}X=0\})`$, $`\mathcal S=B(\{X=PXP\})`$, and $`K=\mathbf1\mathbf1^T`$. Expansion using $`H=I-K/4`$ gives

```math
\mathcal L=\{M:\mathrm{diag}M=0,\;M\mathbf1=M^T\mathbf1,\;\mathbf1^T M\mathbf1=0\},
\qquad B_0=B(P)=\frac{25}{4}I-\frac18K>0.
```

For the reverse inclusion, for any $`M`$ satisfying the three conditions set $`d=M\mathbf1/2`$, take $`X_{ii}=d_i`$, and set $`(X^T)_{ij}=M_{ij}-(d_i+d_j)/2`$ for $`i\ne j`$. The row and column sums of $`X`$ vanish, its trace is zero, and substitution yields $`B(X)=M`$.

For Hermitian $`R`$ orthogonal to $`\mathcal L`$, symmetric off-diagonal pair differences force all off-diagonal real parts of $`R`$ to agree. The imaginary parts sum to zero on every triangle because $`\mathcal L`$ contains every real skew triangle matrix. Hence

```math
R=D+rK+i(a\mathbf1^T-\mathbf1a^T),
\qquad D\text{ real diagonal},\quad a\in\mathbb R^8,\quad r\in\mathbb R.
```

In particular $`PRP=PDP`$. If $`R\succeq0`$ and $`\mathrm{rank}R\le4`$, the diagonal $`D`$ has rank at most 6. Restriction and projection by $`P`$ each lose at most one rank. Thus some $`D_{ii}=0`$, giving $`r=R_{ii}\ge0`$. If $`r=0`$, positivity makes row $`i`$ vanish. A zero row in this form forces all off-diagonal entries to vanish.

## Why a coherent two-photon POVM cannot reduce the record

Let $`z\ne0`$ be any rank-one vector in a refinement of a complete exact POVM. Reshape it as an $`8\times8`$ coefficient matrix $`Z`$, using $`z=\sum_{i,j}Z_{ij}|i,j\rangle`$ in the Householder basis. A scalar diagonal Gram implies

```math
z^\dagger(A\otimes B)z=0\qquad(A\in\mathcal L,\;B\in\mathcal S)
```

and the counterpart with the roles exchanged. In particular this tests every pair of real skew matrices supported on $`C`$, because they lie in $`\mathcal L`$.

**Rank bound.** In a real orthonormal basis of $`C`$, write the block $`PZP=X+iY`$ with $`X,Y`$ real. Testing elementary skew pairs gives $`\wedge^2 X=-\wedge^2Y`$, since their expectation values are twice the corresponding sums of real $`2\times2`$ minors. If either real rank is at least three, the equality gives equal ranks and common row and column spaces. Indeed $`\mathrm{rank}\wedge^2 X=\binom{\mathrm{rank}X}{2}`$, and a subspace of dimension at least two is recovered from its exterior square by spanning all contractions of its bivectors. On the common row and column spaces, $`T=YX^{-1}`$ is then a real invertible map with $`\wedge^2T=-I`$. It preserves every two-plane and, by intersecting two-planes, every line. A linear map preserving every real line is scalar. Its square cannot be $`-1`$. Thus real ranks are at most two. In rank two the nonzero exterior squares again force the same row and column spaces. In ranks at most one subadditivity suffices. In either case the complex rank of $`PZP`$ is at most two. Adding the uniform row and column gives $`\mathrm{rank}Z\le4`$.

**Completeness restricts the support.** The matrix $`R=ZB_0^T Z^\dagger`$ is positive, has rank at most four, and is orthogonal to $`\mathcal L`$ by the scalar-Gram tests. Its parameter $`r`$ in the preceding formula is nonnegative. Now sum $`R`$ over every ray of the refined POVM. Since $`\sum_z zz^\dagger=I_{64}`$, the sum is $`(\mathrm{tr}B_0)I_8`$. Its off-diagonal real part is zero, so every $`r`$ vanishes. Therefore every $`R`$ is diagonal. Since $`B_0>0`$, a vanishing diagonal of $`R`$ is equivalent to a vanishing row of $`Z`$. Each $`Z`$ has at most four occupied rows. Reversing the two photon factors gives at most four occupied columns.

**Only product Householder rays remain.** For every Hermitian $`B\in\mathcal S`$, $`ZB^T Z^\dagger`$ is Hermitian, lies in $`\mathcal L^\perp`$, and has a zero row. Its off-diagonal entries vanish by the structural formula above. This also holds for non-Hermitian $`B\in\mathcal S`$ by linearity. Let $`T`$ be the set of occupied columns of $`Z`$. The restriction of $`\mathcal S`$ to $`T`$ contains all off-diagonal matrix units and a scalar identity. To isolate a symmetric pair in $`T`$, subtract a symmetric pair on two outside labels. To isolate a skew pair in $`T`$, complete it to a skew triangle through one outside label. The scalar identity follows by restricting $`B_0`$ and subtracting the off-diagonal entries. If two distinct rows are occupied, diagonality for the matrix units forces their entry products to vanish across every pair of distinct columns. Both nonzero rows would then be supported in the same single column, where diagonality for the identity forces their product to vanish too. This is impossible. Thus $`Z`$ occupies one row and, by exchanging factors, one column. It is a product Householder ray.

Completeness requires nonzero total weight on all 64 rays. The product cross-Grams prohibit combining two different rays in one classical message. This yields the lower bound even for arbitrary coherent effects with unrestricted joint atomic recovery. Each message has probability at most $`1/64`$, because its effect is supported on a single normalized ray and has weight at most one. Thus six bits are also necessary on average with binary prefix feedback.

For one array the same proof uses $`R=zz^\dagger`$, with rank one. Diagonal rank is at most three and the completeness argument again forces every refined ray onto a Householder basis vector. The one-array cross-Grams then require eight messages. Each has probability at most $`1/8`$.

## Matched two-hole comparison

The [one-hole construction](exact-codes.md) supplies the uniform hyperplane and coherent Householder measurement. Its exact message converse above uses the real skew sector, positivity and completeness.

The [two-hole exact theorem](https://github.com/GoGoKo699/Spontaneous-Emission-Record-Cost/blob/fffedff02cd3702bab55490ffec4beafdc6a5295/science/exact-recovery.md) supplies the matched comparator. Its branch cross-Grams are compressed binary translations, with coefficient $`q=1/3`$ on nonzero shifts at eight sites. Their tensor products are independent, so every nontrivial translation compresses to zero on an exact message's coefficient support. Each rank-one Fourier character projector then compresses to $`I/64`$ on that support, forcing its dimension at most one. The site-sequence POVM attains 64 messages, and the argument also gives $`8^k`$ messages for $`k`$ two-hole arrays. The one-hole result here addresses one and two arrays.

The shared educational reference is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018, §2.2, especially Theorem 2.22 and Corollary 2.27. Both proofs organize the classical messages as completely positive subchannels of a Stinespring dilation and use positive Choi decompositions. The environment-assisted criterion is due to [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025). The [learning bridge](../learning/WATROUS_BRIDGE.md) connects the textbook formalism to the two converses.

## Exact finite checks

From the repository root, run `python3 verification/verify_exact_feedback.py` with NumPy installed. The verifier checks the eight diagonal Grams, all 2,016 distinct product cross-Grams, the photon image formula and all 162 occupied-column restrictions of sizes one through four, and the two-hole affine translation identities. The arbitrary-POVM conclusion follows from the analytic proof above.
