# What one photon costs in accuracy

A detector that identifies the emitting site can recover the entire one-hole register with half-diamond error $1/N$. Interfering the light before detection reduces that error to

$$
\frac{1}{N\bigl(\sqrt{2-2/N}+\sqrt{1-2/N}\bigr)^2}.
$$

Both are exact optima after one emission. The comparison uses the same $N$-dimensional input, retains every port and allows an arbitrary port-dependent recovery on the emitters.

## Optimal recovery after a fixed measurement

Let $V$ encode $K$ logical dimensions isometrically into the one-hole sector. A rank-one photon measurement has unit mode vectors $u$ and weights $w_u$ satisfying $\sum_u w_u uu^\dagger=I$. In an orthonormal detector basis every weight is one. An arbitrary photon measurement can be refined to rank-one outcomes. A receiver can always ignore the extra classical information, so an upper bound for the refined problem also bounds the original measurement.

Write $L_u$ for the physical jump, and let $A=L_uV$. On the one-hole sector its effect is

$$
E_u=L_u^\dagger L_u=I+uu^\dagger-2D_u,\qquad
D_u=\operatorname{diag}(|u_1|^2,\ldots,|u_N|^2).
$$

The normalization of the single-emission instrument is $1/(N-1)$ in probability. The input may be entangled with an inaccessible reference. Denote by $F_e$ the overlap of the recovered joint state with the original maximally entangled logical-reference state. Optimizing the conditional atomic operation separately for each reported port gives

$$
F_e(V)=\frac{1}{K^2(N-1)}
\sum_u w_u\left(\operatorname{Tr}\sqrt{V^\dagger E_u V}\right)^2 .
$$

For a proof, take the polar decomposition $A=W|A|$, with nonzero singular values $s_i$ and corresponding right singular vectors $|i\rangle$. Let $R_l$ be the Kraus operators of any trace-preserving conditional recovery. The vector whose $l$th component is $\langle i|R_lW|i\rangle$ has Euclidean norm at most one, by trace preservation. The triangle inequality bounds $\sum_l |\operatorname{Tr}(R_l A)|^2$ by $(\sum_i s_i)^2$. Applying $W^\dagger$ on the image of $A$ and completing this operation to a channel attains the bound. This is the fixed-measurement polar recovery of Gregoratti and Werner, applied to each encoded jump. [Gregoratti and Werner, *Quantum Lost and Found*](https://arxiv.org/abs/quant-ph/0209025)

## Site detection on a code of any dimension

For site $i$, the jump removes the component with a hole at $i$. Set $p_i=(VV^\dagger)_{ii}$, so $\sum_i p_i=K$. The encoded effect $I_K-V^\dagger|i\rangle\langle i|V$ has eigenvalues $1-p_i$ and $K-1$ unit eigenvalues. Hence the contribution from the site is proportional to $(K-1+\sqrt{1-p_i})^2$.

This function of $p_i$ is concave on $[0,1]$. Jensen's inequality makes the optimal diagonal uniform. Any $K$ columns of the normalized Fourier matrix give a code with $p_i=K/N$ at every site, so the bound is attained. After simplifying, the minimum entanglement infidelity is

$$
1-F_{e,\mathrm{site}}(N,K)=
\frac{K-1}{N(N-1)\bigl(1+\sqrt{1-K/N}\bigr)^2}.
$$

This expression vanishes at $K=1$. At $K=N$ it equals $1/N$, which is also the optimal half-diamond error by the pinching argument below.

## Full register with coherent photon detection

For $K=N$, the two spectral moments

$$
\operatorname{Tr} E_u=N-1,\qquad
\operatorname{Tr}(E_u-I)^2=1
$$

are independent of the detector mode. For the second identity, the cross term in $(uu^\dagger-2D_u)^2$ cancels the trace of $4D_u^2$. Put

$$
a=2-2/N,\qquad b=1-2/N.
$$

Every eigenvalue of $E_u$ lies in $[0,a]$. Indeed, its eigenvalues have mean $(N-1)/N$ and the sum of their squared deviations from that mean is $(N-1)/N$. If the largest eigenvalue is the mean plus $t$, the other deviations sum to $-t$, and their squared sum is at least $t^2/(N-1)$. This gives $t\le(N-1)/N$.

For $N>2$, let $q$ be the quadratic which agrees with $\sqrt{x}$ in value and derivative at $b$ and in value at $a$. The interpolation remainder has the sign of $(x-b)^2(x-a)$ on $(0,a]$, since the third derivative of $\sqrt{x}$ is positive. Thus $q(x)\ge\sqrt{x}$ on $[0,a]$, including zero by continuity. The trace of $q(E_u)$ is fixed by the two moments. Evaluate it on the spectrum $(a,b,\ldots,b)$ to obtain

$$
\operatorname{Tr}\sqrt{E_u}\ \le\ \sqrt a+(N-1)\sqrt b .
$$

If $u$ has equal site intensities, $E_u=bI+uu^\dagger$ has precisely this spectrum. The Fourier interferometer supplies an orthonormal basis of such modes. Since $\sum_u w_u=N$, no general photon POVM improves on the Fourier value

$$
F_{e,\mathrm{full}}(N)=
\frac{\bigl(\sqrt a+(N-1)\sqrt b\bigr)^2}{N(N-1)}.
$$

For $N=2$ the physical output has only one two-hole state. Every normalized jump effect has rank one and unit trace. The optimum is $F_e=1/2$, also given by this formula.

## Worst-case error and time scale

Use half the diamond norm of the difference between the corrected channel and the identity as the reference-assisted worst-case error. For flat orthonormal detector modes let $P_u=uu^\dagger$. The polar recovery leaves the logical Kraus operator $(\sqrt b I+(\sqrt a-\sqrt b)P_u)/\sqrt{N-1}$ at port $u$. The resulting channel is

$$
(1-c)\,\mathrm{id}+c\,\mathcal D,\qquad
c=\frac{(\sqrt a-\sqrt b)^2}{N-1},\qquad
\mathcal D(\rho)=\sum_u P_u\rho P_u .
$$

The pinching $\mathcal D$ is the uniform mixture of the $N$ powers of a diagonal phase operator whose eigenvalues are the $N$th roots of unity. The identity contributes weight $1/N$, giving half-diamond error at most $1-1/N$ for pinching. Applied to one half of a maximally entangled state, these phase operators give mutually orthogonal outputs. The same input achieves the upper bound.

For any recovery, testing its output on that input against the original entangled state gives half-diamond error at least $1-F_e$. The Fourier protocol attains equality, so its optimal error is

$$
\epsilon_{\mathrm{full}}(N)=
c(1-1/N)=\frac{(\sqrt a-\sqrt b)^2}{N}
=\frac{1}{N(\sqrt a+\sqrt b)^2}.
$$

For site detection on the full register, the corrected Kraus operators are $(I-|i\rangle\langle i|)/\sqrt{N-1}$. They give the same pinching form in the site basis with $c=1/(N-1)$. This proves the corresponding optimum $\epsilon_{\mathrm{site}}(N)=1/N$.

At eight emitters, for example, allowing approximate storage of **all eight** dimensions gives an optimal full-register error of approximately $0.02609$ with a Fourier detector and $0.125$ with a site detector. The exact seven-dimensional code uses a different interferometer.

Each emitter decays at rate $\gamma$ when excited, so the first-click rate is $(N-1)\gamma$. If recovery immediately restores the excitation, the initial slope of full-register entanglement infidelity tends to $(3-2\sqrt2)\gamma$ for the Fourier scheme and $\gamma$ for site detection as $N$ grows. These slopes assume complete monitoring and ideal control. They concern the start of the storage interval and do not assert an optimized finite-time memory lifetime.
