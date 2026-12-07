# The eight-emitter threshold for losing only one dimension

Let $K(N)$ be the largest exactly recoverable logical dimension in the one-hole sector under the [monitored-emission model](model.md). Then $K(N)=N-1$ for $2\le N\le8$, and $K(9)=7$. For every $N\ge9$, even an arbitrary measurement on the emitted photon cannot preserve an $(N-1)$-dimensional code. The bounds apply to general conditional quantum operations on the remaining atoms.

## An interferometer that protects seven levels on eight emitters

For $2\le N\le8$, let $w=(1,\ldots,1)^T/\sqrt N$. Store the state in $C=w^\perp$, the subspace of hole amplitudes whose sum vanishes. Write $Q=ww^\dagger$ and $P=I-Q$. The optical mixer changes the phase of the uniform path mode by $z=e^{i\phi}$ and acts as the identity on its orthogonal complement. Choose

$$
U=I+(z-1)Q,\qquad \cos\phi=1-\frac N4.
$$

The detector vectors $u_j=Ue_j$ are orthonormal. For $N=8$ the required phase is $\pi$, so the matrix has $3/4$ on its diagonal and $-1/4$ everywhere else. One optical implementation combines the uniform mode into a single path, gives that path the phase shift, and reverses the combining transformation before counting the photon. To combine the uniform mode, successively rotate two paths until one component vanishes at each step. This takes at most $N-1$ two-mode beam splitters, so the optical transformation uses at most $2(N-1)$ beam splitters and a phase shift. This count covers the photon measurement. The atomic decoder also needs coherent control and an excitation source.

To see why the code works, let $a$ be the intensity at the distinguished site $j$ of port $u_j$ and $b$ its intensity at each other site. The choice of phase gives $|z-1|^2=N/2$, $b=1/(2N)$, and $a-b=1/2$. Also $Pu_j=Pe_j$. Substituting in the port effect gives

$$
PE_{u_j}P=(1-2b)P+[1-2(a-b)]Pe_je_j^\dagger P
=\left(1-\frac1N\right)P .
$$

Thus every one of the $N$ ports has probability $1/N$ conditional on a photon, and every branch admits deterministic reversal on $C$. In particular, the eight-dimensional one-hole space holds a **seven-dimensional** protected code.

For this eight-emitter code, the [exact feedback theorem](exact-feedback.md) proves that eight messages are necessary for one array and 64 for two, even for arbitrary photon measurements and joint atomic recovery.

## Why the whole input space cannot be recovered

A single exact code cannot contain two different site kets $e_i,e_j$. For any detector vector $u$, equality of their diagonal entries of $E_u$ forces $|u_i|=|u_j|$. The off-diagonal entry $u_i\overline{u_j}$ must vanish because the compression is scalar. Both entries would therefore vanish for every detector vector, contradicting $\sum_u uu^\dagger=I$. This already proves optimality of the construction through $N=8$.

## Why a hyperplane is impossible above eight

Suppose $N\ge9$ and a general photon measurement perfectly protects a hyperplane $C=w^\perp$. Here the normal $w$ is initially arbitrary and normalized. The preceding observation permits at most one zero entry in $w$, since each zero would put the corresponding site ket in $C$. Thus $w$ has at least $N-1$ nonzero coordinates. Write $P=I-ww^\dagger$.

**1. Each detected mode can have at most one exceptional intensity.** Refine the measurement to rank-one outcomes, writing $\sum_u uu^\dagger=I$ with the weights included in the vectors. For each nonzero outcome, exact correction gives a scalar $\lambda_u$ such that $PE_uP=\lambda_uP$. Put $b=(\lVert u\rVert^2-\lambda_u)/2$. Rearranging gives

$$
2P(D_u-bI)P=(Pu)(Pu)^\dagger .
$$

The compression of $D_u-bI$ has rank at most one. Restricting the domain to a hyperplane reduces rank by at most one, and projecting the output onto the same hyperplane reduces it by at most one more. Hence the diagonal matrix $D_u-bI$ has at most three nonzero entries. Let $S$ be their indices. The projected vectors $Pe_i$, $i\in S$, are independent, because a dependence would produce a nonzero multiple of $w$ supported on at most three sites. If $V$ contains these vectors as columns, the compressed diagonal is $V(D_u-bI)_{SS}V^\dagger$. Its rank equals $|S|$ since $V$ has full column rank and the middle matrix is invertible on $S$. Hence $|S|\le1$.

**2. The code normal has equal modulus at every site.** If $Pu=0$, then $u$ is proportional to $w$ and all its site intensities equal $b$. If $Pu\ne0$, exactly one index $i$ is exceptional. The rank-one equation gives

$$
u=\alpha e_i+\beta w,\qquad
|\alpha|^2=2(|u_i|^2-b),\qquad |u_j|^2=b\quad(j\ne i).
$$

Here $b$ is positive. Otherwise $u$ would be a nonzero multiple of $e_i$, inconsistent with the factor of two in the exceptional-coordinate equation. Consequently $\beta\ne0$ and the moduli of $w_j$ are identical and positive for all $j\ne i$. Completeness makes the projected detector vectors span $C$. Its dimension exceeds one, so there are at least two different exceptional indices. Their two sets of equalities force every entry of $w$ to have modulus $1/\sqrt N$.

**3. A norm budget gives $N\le8$.** Rephase the site basis to make $w$ uniform. Expanding the equation at the exceptional index now gives the following identities and bound.

$$
\mathrm{Re}(\overline\alpha\beta)=-\frac{\sqrt N}{4}|\alpha|^2,\qquad
\lVert u\rVert^2=\frac{|\alpha|^2}{2}+|\beta|^2,\qquad
|\beta|^2\ge\frac{N}{16}|\alpha|^2 .
$$

The norm identity and inequality also hold for $Pu=0$ on taking $\alpha=0$. Each exceptional row has $\lVert Pu\rVert^2=|\alpha|^2(1-1/N)$. Taking traces of the frame identity on $C$ gives $\sum_u|\alpha|^2=N$. Its full trace gives $\sum_u\lVert u\rVert^2=N$, so $\sum_u|\beta|^2=N/2$. The last inequality requires this sum to be at least $N^2/16$. It follows that $N\le8$, a contradiction. For a continuous measurement the same argument uses integrals against its outcome measure.

**The ninth emitter.** Use the eight-emitter code and keep a ninth emitter always excited, with its own detector. An emission from site nine leaves the original code intact and requires re-exciting only that site. The original eight-port receiver handles every other emission. This attains $K=7$ at $N=9$. A code of dimension eight is excluded by the hyperplane theorem, and dimension nine by the two-site-ket argument. Padding by separately monitored excited emitters also shows $K(N+1)\ge K(N)$.

## An inaccessible which-emitter tag

To test the role of indistinguishability, attach an unobserved tag to each path before mixing. Suppose the tags have Gram matrix $(1-\mu)I+\mu{\bf1}{\bf1}^\dagger$ for $0\le\mu\le1$. With common normalization $1/(N-1)$ suppressed, the atomic map for port $u$ is

$$
\rho\longmapsto\mu L_u\rho L_u^\dagger+
(1-\mu)\sum_i|u_i|^2 J_i\rho J_i^\dagger.
$$

For any $\mu<1$, every site-lowering operator appears with positive weight as a Kraus component at some port. Exact recovery of a branch requires scalar compression of every component's squared norm. In particular every $P J_i^\dagger J_i P$ must be scalar, so the site-resolved no-go applies and the exact dimension is one. This result concerns the specified model of inaccessible tags.

Approximate performance is continuous in the overlap. Applying an ideal code and its ideal decoder to this tagged instrument gives the logical identity with weight $\mu$ and some quantum channel with weight $1-\mu$. Its entanglement fidelity is at least $\mu$. Exact dimension and fidelity at imperfect overlap therefore answer different experimental questions.
