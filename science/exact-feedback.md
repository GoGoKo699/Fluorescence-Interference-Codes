# Exact feedback for one and two one-hole arrays

For the uniform hyperplane on eight equal-rate emitters, one first emission requires exactly eight classical messages for reference-complete recovery. Two independent copies require exactly 64 messages. The two-copy converse allows an arbitrary joint photon POVM and joint atomic recovery. Product Householder detection attains the bound.

## Physical model and message supports

Let $e_i$ denote the one-hole state at site $i$, and let $f_{ij}=f_{ji}$ denote the two-hole state on distinct sites $i,j$. The site jump satisfies $J_i e_i=0$ and $J_i e_j=f_{ij}$ for $i\ne j$. Set

```math
w=\frac{\mathbf1}{\sqrt8},\qquad Q=ww^\dagger,\qquad P=I_8-Q,\qquad C=\operatorname{ran}P.
```

The atomic channel conditioned on the first emission has site Kraus operators $J_i|_C/\sqrt7$ with orthogonal photon-path labels. The total rate is $7\gamma$, and the no-jump term is scalar on the initial sector. With the other photon modes identical across the paths, the optical environment can be represented by the eight-dimensional path space. Two arrays have independent paths and stop independently after their first emissions. Each trial uses two emissions, including every outcome. The decoder holds both survivor systems. The helper has a classical output and no entanglement shared with the decoder.

For $k=1,2$, set $A(u)=\sum_{\mathbf i}u_{\mathbf i}\bigotimes_{a=1}^k (J_{i_a}|_C)$ for coefficients $u\in(\mathbb C^8)^{\otimes k}$. This convention suppresses the common jump factor $7^{-k/2}$. A photon effect $E_m$ can be factored into rank-one positive matrices. With photon bras supplying the jump coefficients, the resulting coefficient vectors span $U_m=\operatorname{ran}(\overline{E_m})$. An exact recovery for message $m$ requires

```math
A(u)^\dagger A(v)=c(u,v) I_{C^{\otimes k}}\qquad(u,v\in U_m).
```

Indeed the corrected positive Choi operators sum to the rank-one Choi operator of the identity channel. The corrected map for each message is therefore a nonnegative multiple of the identity channel. The Knill–Laflamme condition then applies to the uncorrected message subchannel and its entire Kraus span. This includes coherent effects of any rank and any fine detector outcomes represented by the same message. [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034) · [Gregoratti and Werner](https://arxiv.org/abs/quant-ph/0209025)

For a real symmetric logical matrix $X=PXP$ embedded in the site space, define the photon matrix

```math
R(X)=\operatorname{tr}(X)I_8+X-2\operatorname{diag}(X).
```

The site-jump identities $J_i^\dagger J_i=I_8-e_i e_i^\dagger$ and $J_i^\dagger J_j=e_j e_i^\dagger$ for $i\ne j$ give $\operatorname{tr}(X A(u)^\dagger A(v))=u^\dagger R(X)v$ for one array. Tensoring gives the corresponding relation for products of real symmetric logical tests on two arrays. In particular, a traceless such test gives a photon Hermitian form that vanishes on every pair of vectors in $U_m$.

## Householder detection and product cross-Grams

Let $h_i=e_i-\mathbf1/4$ be the columns of the Householder matrix $I_8-2Q$. Write $B_i=\sum_j(h_i)_jJ_j|_C$ and $p_i=Pe_i$. The cross-Grams, before the common jump normalization, are

```math
\begin{aligned}
B_i^\dagger B_i&=\frac78 I_C,\\
B_i^\dagger B_j&=-\frac18I_C+\frac12(p_i p_i^\dagger+p_j p_j^\dagger)+p_j p_i^\dagger
\quad (i\ne j).
\end{aligned}
```

The diagonal identity makes each detector port equiprobable at $1/8$. The atomic recovery inverts the associated scaled isometry on its range. For $i\ne j$, the expectation of the cross-Gram on $(e_i-e_j)/\sqrt2$ is $-1/8$. On $P(e_i+e_j)/\lVert P(e_i+e_j)\rVert$ it is $5/8$. Thus the cross-Gram is nonzero and nonscalar. A tensor product of nonzero matrices is a scalar identity only if both factors are scalar identities. Consequently all $\binom{64}{2}=2016$ unordered distinct pairs of product Householder outcomes have nonscalar cross-Grams. The 64 product branches each occur with probability $1/64$.

## A traceless test for arbitrary photon effects

Take the orthogonal decomposition of $C$ with unit vectors $q=(e_1-e_2)/\sqrt2$, $r=P(e_1+e_2)/\sqrt{3/2}$, and the five-dimensional subspace $Z$ supported on sites $3,\ldots,8$ with coordinate sum zero. Define

```math
Y=-\frac72 qq^\dagger+rr^\dagger+\frac12 P_Z,\qquad L=\frac{P}{7}.
```

Here $\operatorname{tr}Y=0$ and $\operatorname{tr}L=1$. The diagonal of $Y$ is $-11/8$ on sites 1 and 2 and $11/24$ elsewhere. The positive-definite photon matrix $G=R(L)=(25/28)I_8-Q/7$ has eigenvalue $3/4$ on $w$ and $25/28$ on $C$.

Whiten the photon test by setting $T=G^{-1/2}R(Y)G^{-1/2}$. On $q$, $T$ has eigenvalue $-21/25$, and on $Z$ it has eigenvalue $-7/15$. Its block on $(w,r)$ is

```math
\begin{pmatrix}
0 & 11\sqrt7/15\\
11\sqrt7/15 & 238/75
\end{pmatrix}.
```

The block polynomial $f(t)=t^2-(238/75)t-847/225$ has signs $+,-,-,+$ at $-1,-7/15,0,7$, respectively. Its negative root lies in $(-1,-7/15)$ and its positive root $p$ lies in $(0,7)$. Thus $T$ has one positive eigenvalue, seven negative eigenvalues, and no zero eigenvalues.

For two arrays use the traceless logical matrix

```math
X_2=Y\otimes Y+\tfrac12(Y\otimes L+L\otimes Y).
```

The resulting photon form is congruent, by $G^{-1/2}\otimes G^{-1/2}$, to

```math
M=T\otimes T+\tfrac12(T\otimes I_8+I_8\otimes T).
```

For eigenvalues $x,y$ of $T$, the eigenvalue of $M$ on the corresponding product is $xy+(x+y)/2$. The pair $(p,p)$ gives a positive value. Any two negative eigenvalues are $-a,-b$ with $0\lt a,b\lt 1$, giving $ab-(a+b)/2\lt0$. A mixed pair gives $p(1/2-a)-a/2\le(p-7)/30\lt0$ since $a\ge7/15$. Hence $M$ has one positive and 63 negative eigenvalues with no zero eigenvalue.

For a nonsingular Hermitian form with just one positive eigenvalue, projection onto its positive eigenspace is injective on any subspace on which the form vanishes. A nonzero vector in the kernel of that projection would have strictly negative quadratic form. Therefore the vanishing conditions for $Y$ and $X_2$ give $\dim U_m\le1$ for one and two arrays, respectively. The invertible whitening preserves the positive and negative indices. Every nonzero effect has positive probability on the maximally mixed logical input because the photon density there is $(G/7)^{\otimes k}$ and $G$ is positive definite. Completeness requires the effects to sum to $I_8$ or $I_{64}$, so at least eight or 64 effects are needed. This proves the converse directly in the photon space. The isotropic dimension step is also a special case of Li and Sze’s general inertia theorem. [Li and Sze, Theorem 3.1](https://arxiv.org/abs/0706.1536)

## Matched comparison with the two-hole affine code

The two-hole comparison uses the code with a uniform matching at each nonzero binary displacement $d\in\mathbb F_2^3$. There are seven logical levels per array. Its normalized conditional site jumps $W_i$ have $W_i^\dagger W_i=I$ and $W_i^\dagger W_j=S_{i\oplus j}/3$ for $i\ne j$, where $S_t$ is translation by $t$ compressed to the nonzero labels. The eight $S_t$ have disjoint matrix supports. Their tensor products give independent logical tests, forcing every nontrivial photon translation to compress to zero inside an exactly correctable message support. A rank-one Fourier-character projector consequently compresses to $P_m/64$ on that support, where $P_m$ is its projector. This forces rank at most one. Measuring both emitting sites attains 64. [Two-hole exact recovery theorem](https://github.com/GoGoKo699/Spontaneous-Emission-Record-Cost/blob/fffedff02cd3702bab55490ffec4beafdc6a5295/science/exact-recovery.md)

Both codes recover the whole 49-dimensional register with an optimal fixed-length six-bit record across the two first emissions. The one-hole converse uses the signature of a joint logical test, and the two-hole converse uses the translation algebra.

## Verification

The exact verifier checks the eight Householder branches and all 2,016 distinct product cross-Grams against the physical site-jump matrices. It also verifies the local spectral block and the rational sign tests used in the joint converse. [Run the verifier](../verification/README.md#verify-the-exact-feedback-bound)
