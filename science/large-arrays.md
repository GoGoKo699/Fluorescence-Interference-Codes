# Exact codes for larger arrays

Beyond the [eight-emitter threshold](exact-codes.md), losing a single logical dimension is impossible. Large codes still exist. A construction with two-site modes preserves half the one-hole dimension at every even array size. A second construction protects 25 levels on 31 emitters and gives an unbounded sequence for which the protected fraction tends to $5/6$. These are lower bounds on the optimal dimension.

Each construction uses the [first-emission model and recovery](model.md), one coherently collected path per site, one passive $N$-mode transformation, photon counting, and a port-conditioned atomic operation that restores one excitation. The examples below require exactly $N$ output ports. The general transformations can be synthesized as passive interferometers. Network loss, optical depth and the gate cost of that atomic operation are separate implementation questions.

## A code built from emitter pairs

For $N=2m$ group the sites into pairs and define normalized symmetric and antisymmetric hole states

$$
g_a=\frac{e_{2a-1}+e_{2a}}{\sqrt2},\qquad
h_a=\frac{e_{2a-1}-e_{2a}}{\sqrt2},\qquad a=1,\ldots,m.
$$

Encode in the $m$-dimensional span of the $g_a$. On the photon paths perform a balanced two-mode transformation within each pair. Detect each symmetric output directly. Send only the $m$ antisymmetric outputs through an $m$-port Fourier mixer and detect all those ports, too.

Let $P$ be the code projector. At a directly detected symmetric port, $2PD_{g_a}P=g_ag_a^\dagger$ and $Pg_a=g_a$, giving $PE_{g_a}P=P$. Each Fourier-mixed antisymmetric port has detector vector $u$ orthogonal to the code with intensity $1/N$ at every site. Thus $PE_uP=(1-2/N)P$. The port probabilities per emission are $1/(N-1)$ at each symmetric port and $(1-2/N)/(N-1)$ at each antisymmetric port. Their sum is one, and each positive-probability jump is exactly reversible on the code. An extra always-excited emitter with a separate detector gives the corresponding odd-size lower bound.

## A phase shift on a subspace of optical modes

Choose an orthogonal projection $Q$ of rank $r$ on the $N$ path coordinates. Require all diagonal entries to be $x=r/N$ and the modulus of all off-diagonal entries to be constant. The identity $Q^2=Q$ then gives

$$
|Q_{ij}|^2=\frac{r(N-r)}{N^2(N-1)}\quad (i\ne j).
$$

Such a $Q$ is the normalized Gram matrix of an equiangular tight frame. The atomic code uses $P=I-Q$. In the optical basis apply a common phase $z$ on the range of $Q$ and the identity on its orthogonal complement. Use the detector vectors $u_j=[I+(z-1)Q]e_j$, with $|z|=1$. As $PQ=0$, $Pu_j=Pe_j$.

In column $j$ of this basis, write $a$ for the intensity at site $j$ and $b$ for the common intensity elsewhere. Using $2\mathrm{Re}(z-1)=-|z-1|^2$ gives

$$
b=|z-1|^2\frac{r(N-r)}{N^2(N-1)},\qquad
a-b=1-|z-1|^2\frac{r(N-r)}{N(N-1)} .
$$

The compression is $(1-2b)P+[1-2(a-b)]Pe_je_j^\dagger P$. To cancel its last term, choose

$$
|z-1|^2=\frac{N(N-1)}{2r(N-r)} .
$$

This phase is feasible exactly when $8r(N-r)\ge N(N-1)$ for the specified construction. The resulting intensities obey $b=1/(2N)$ and $a-b=1/2$, so $PE_{u_j}P=(1-1/N)P$ for every $j$. Each port occurs with probability $1/N$ per emission and the protected dimension is $N-r$. The inequality governs this choice of a frame projection and a common phase. An upper bound for general encodings and measurements is available at $r=1$ from the [hyperplane converse](exact-codes.md).

### A 31-emitter calculation

Index the sites by integers modulo 31 and use the six frequencies $S=\lbrace 0,1,3,8,12,18\rbrace$. Let $Q=FF^\dagger$, where the six columns of $F$ are the normalized length-31 Fourier vectors with those frequencies. They are orthonormal, so $Q$ has rank six and diagonal $6/31$.

The 30 ordered differences $s-t$ for distinct $s,t\in S$ give every nonzero residue modulo 31 exactly once. One can check this with the 15 ordinary pairwise distances, which are $1,2,\ldots,12,15,17,18$. Taking both signs gives all 30 residues. For $\omega=\exp(2\pi i/31)$ and $k\ne0$ modulo 31, the Fourier sum therefore satisfies

$$
\left|\sum_{s\in S}\omega^{ks}\right|^2
=6+\sum_{d=1}^{30}\omega^{kd}=5 .
$$

It follows that $|Q_{ij}|^2=5/31^2$ for $i\ne j$. The feasibility inequality reads $8\cdot6\cdot25\ge31\cdot30$. Choose $\cos\phi=-11/20$ so that $|e^{i\phi}-1|^2=31/10$. A Fourier transformation, phase shifts on the selected modes, and the inverse transformation implement the required optical change of basis, using the transpose convention of the [model](model.md). This protects the 25-dimensional orthogonal complement of the six chosen frequencies, with probability $1/31$ for each port. The value 25 is an attained dimension.

### An infinite family retaining five-sixths in the limit

Use the points and lines of the finite projective space $\mathrm{PG}(d,5)$ for $d\ge3$. Each line contains six points, and distinct points lie on one common line. There are $v=(5^{d+1}-1)/4$ points, $R=(v-1)/5$ lines through each point and $r=vR/6$ lines in total. These parameters provide an explicit instance of the Steiner frame construction. [Fickus, Mixon and Tremain, *Steiner Equiangular Tight Frames*](https://arxiv.org/abs/1009.5730)

Form a matrix $A$ with one row for each line. For each point, take the unnormalized $(R+1)$-point Fourier matrix, remove its constant row, divide by $\sqrt R$, and embed the remaining $R$ rows at the lines through that point. All other rows of this block are zero. Concatenating the point blocks gives $N=v(R+1)$ unit-norm columns.

Distinct columns in the same block have inner product $-1/R$ because the constant row was removed. Columns of different blocks overlap on precisely one line, so their inner product has modulus $1/R$. Orthogonality of the embedded Fourier rows and the six points per line give $AA^\dagger=[6(R+1)/R]I=(N/r)I$. Hence $Q=(r/N)A^\dagger A$ is the required projection of rank $r$.

At $d=3$, the parameters are $v=156$, $R=31$, $r=806$, $N=4992$, and $K=4186$. For all $d\ge3$, $31/192\le r/N<1/6$ and $8(r/N)(1-r/N)>1$, which ensures that the optical phase exists. The exact code dimension along the sequence satisfies

$$
\frac{K}{N}=1-\frac{R}{6(R+1)}=\frac56+\frac{1}{6(R+1)}
\longrightarrow\frac56 .
$$

The limit is a fraction of the available one-hole dimension. It describes an explicit sequence of array sizes and gives no positive asymptotic rate of logical qubits per emitter. The best protected dimension for general arrays with $N\ge10$ remains open.
