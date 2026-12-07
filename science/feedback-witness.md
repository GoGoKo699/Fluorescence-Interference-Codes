# A photon-space witness for the exact message bound

The one-hole code needs eight messages for one array and 64 for two. This proof gives a rank bound for each individual exactly correctable photon effect. The [Householder receiver and full measurement characterization](exact-feedback.md) give achievability and identify the rays used by complete exact POVMs.

Use the same one-hole code $P=I_8-ww^\dagger$, with $w=\mathbf 1/\sqrt8$ and logical space $C=\mathrm{ran}(P)$. Write $E_m$ for the photon effect associated with message $m$. Its rank-one factors give the conditional atomic Kraus operators for that message. Exact recovery of the reference-complete register requires all within-message Kraus cross-Grams to be scalar on the logical space. Consequently, any traceless logical test pulls back to a Hermitian form that vanishes between every pair of vectors in the photon effect's range. [Correction criterion and normalization](exact-feedback.md#channel-and-resource-accounting)

For a real symmetric logical test $X=PXP$, the unnormalized pullback in the site photon basis is

```math
R(X)=(\mathrm{tr}X) I_8+X-2\mathrm{diag}X.
```

This follows from the site jumps or from the complementary channel in [Householder coordinates](exact-feedback.md#photon-operator-spaces-in-householder-coordinates). For product logical tests, the pullback is the product of the local pullbacks.

## One photon

Let $q=(e_1-e_2)/\sqrt2$ and $r=P(e_1+e_2)/\sqrt{3/2}$. The orthogonal complement of $q,r$ in $C$ is the five-dimensional subspace $Z$ supported on sites 3 through 8 with coordinate sum zero. Write $P_Z$ for its projector and set

```math
Y=-\frac72 qq^\dagger+rr^\dagger+\frac12 P_Z,\qquad L=\frac P7.
```

The trace of $Y$ is zero and the trace of $L$ is one. The positive matrix $G=R(L)$ has eigenvalue $3/4$ on $w$ and $25/28$ on $C$. Set $T=G^{-1/2}R(Y)G^{-1/2}$. The diagonal entries of $Y$ are $-11/8$ on sites 1 and 2 and $11/24$ elsewhere. Substitution gives the eigenvalue $-21/25$ on $q$, the eigenvalue $-7/15$ on $Z$, and this block on $(w,r)$.

```math
\begin{pmatrix}
 0 & 11\sqrt7/15\\
 11\sqrt7/15 & 238/75
\end{pmatrix}
```

Its characteristic polynomial $t^2-(238/75)t-847/225$ has signs $+,-,-,+$ at $-1,-7/15,0,7$, respectively. The negative root lies in $(-1,-7/15)$ and the positive root $p$ lies in $(0,7)$. Thus $T$ has one positive and seven strictly negative eigenvalues.

## Two photons

The traceless logical test $Y\otimes Y+\tfrac12(Y\otimes L+L\otimes Y)$ pulls back to a photon form congruent to

```math
M=T\otimes T+\tfrac12(T\otimes I_8+I_8\otimes T).
```

Its eigenvalues on product eigenvectors are $xy+(x+y)/2$ for eigenvalues $x,y$ of $T$. The pair $(p,p)$ gives a positive eigenvalue. For two negative eigenvalues $-a,-b$, both magnitudes lie strictly between zero and one, so $ab-(a+b)/2\lt0$. For a mixed pair the eigenvalue satisfies

```math
p(1/2-a)-a/2\le (p-7)/30\lt0
```

because $a\ge 7/15$. Hence $M$ has one positive and 63 strictly negative eigenvalues.

Congruence preserves the numbers of positive and negative eigenvalues. A subspace on which such a form vanishes projects injectively onto the single positive eigendirection, because its orthogonal complement is strictly negative. Thus every exactly correctable effect has rank at most one. Summing those effects to the photon identity requires eight effects for one array and 64 for two. Product Householder detection gives six fixed-length bits over the two charged emissions. [Integer and rational checks](../verification/README.md)
