# Matching both high-frequency cap boundaries without losing angular derivatives

Let $g=dt^2+p(t)^2du^2$ on a compact annulus $0\le t\le d,\ u\in\mathbb R/(2\pi\mathbb Z)$, with $p>0$ of class $C^2$. Use the orthonormal frame $(p^{-1}\partial_u,\partial_t)$ and write $(\ell,m,n)$ for a symmetric second form. For each frequency $|k|\ge k_0$, arbitrary triples at the two boundary circles have a simultaneous extension satisfying both Codazzi equations. The extension vanishes outside two endpoint intervals of length $\lambda/|k|$. Its three components are bounded by the three boundary components in every weighted angular Wiener norm with the same weight. This construction applies to the radial profile in the [first J12 whole-bridge and disk return](../notes/R938-the-first-full-J12-bridge-and-positive-disk-fit-returns-a-nonclosed-physical-development.md). The nonlinear Gauss equation remains an independent condition.

## The two scalar transport equations

Write signs using signed Fourier coefficient $k\ne0$, with $\partial_u\mapsto ik$, and put
$$
 B=p^2m_k,\quad g_1=p'/p,\quad
 D=p\ell_k-\frac{g_1B}{ik},\qquad H_k=\frac{k^2+pp''-p'^2}{p^2}.
$$
The identities $(p^2m)_t=p\,n_u,\ (p\ell)_t=m_u+p'n$ give
$$
 B'=ikp\,n_k,\qquad D'=\frac{i}{k}H_k B .
$$
Thus the three physical endpoint components prescribe exactly the two endpoint values $B_e,B'_e$ and the value $D_e$ at each end. In particular the normalizations include both powers of $p$. At $k=0$ the mean of $p^2m$ is conserved and cannot be changed by any such extension.

Choose constants $0<a\le p\le A,\ |p'/p|\le G$, and $k_0$ so that $|pp''-p'^2|\le k_0^2/2$ and $2\lambda/k_0<d$. Then
$$
 \frac{k^2}{2A^2}\le H_k(t)\le\frac{3k^2}{2a^2}.
$$
The endpoint intervals are disjoint. We consider the left endpoint first. Set $h=\lambda/|k|,\ s=t/h$ and on $0\le s\le1$ use
$$
 \phi=(1+4s)(1-s)^4,\qquad \psi=s(1-s)^4,\qquad \eta=s^2(1-s)^4 .
$$
Extend by zero for $s>1$. Take
$$
 B(t)=B_0\phi(s)+h B'_0\psi(s)+c\,\eta(s),\quad
 c=\frac{-kD_0/i-\int_0^h H_k(B_0\phi+hB'_0\psi)\,dt}
          {\int_0^h H_k\eta\,dt}.
$$
The value and first derivative at zero equal $B_0,B'_0$ exactly. The remaining scalar imposes $D(h)=0$ when $D$ is integrated forward from $D_0$. Consequently $B,B',D$, and therefore the entire shape mode, vanish in the middle. At the right endpoint use $s=(d-t)/h$, replace the raw term by $B_d\phi-hB'_d\psi$, and prescribe $\int_{d-h}^d H_kB\,dt=kD_d/i$. Integrate $D$ from zero to $D_d$. This establishes both complete traces. Real boundary data have conjugate signed Fourier coefficients, and these formulas preserve that relation.

## A bound on the extension and on input errors

At either end put $Q_e=|\ell_{k,e}|+|m_{k,e}|+|n_{k,e}|$. Define
$$
 C_B=A^2+\lambda A,\qquad C_D=A+GA^2/k_0 .
$$
Then $|B_e|\le A^2Q_e,\ h|B'_e|\le\lambda A Q_e,\ |D_e|\le C_D Q_e$. The raw Hermite profile has supremum at most $C_B Q_e$. Because $\int_0^1\eta\,ds=1/105$, its correction denominator is at least $\lambda |k|/(210A^2)$. In particular
$$
 |c|\le C_PQ_e,\qquad C_P=210A^2\left(C_D/\lambda+\frac{3C_B}{2a^2}\right).
$$
Write $P_0=C_B+C_P$ and $P_1=(20A^2+4\lambda A+4C_P)/\lambda$. The derivative bounds $|\phi'|\le20,\ |\psi'|\le4,\ |\eta'|\le4$ give $|B|\le P_0 Q_e$ and $|B'|/|k|\le P_1 Q_e$. From the second scalar equation, integrated from the actual endpoint in either direction,
$$
 |D|\le \left(C_D+\frac{3\lambda P_0}{2a^2}\right)Q_e .
$$
Using $m_k=B/p^2,\ n_k=B'/(ikp),\ \ell_k=(D+g_1B/(ik))/p$ gives
$$
 |\ell_k|+|m_k|+|n_k|
 \le\left[
 \frac{C_D+3\lambda P_0/(2a^2)+GP_0/k_0}{a}
 +\frac{P_0}{a^2}+\frac{P_1}{a}
 \right](Q_0+Q_d).
$$
This constant is independent of the harmonic number and of the two boundary triples. Linearity gives the same inequality for a perturbation of both traces at fixed $p$. Multiplication by $(1+|k|)^\sigma$ and summation proves the asserted $A^\sigma$ estimate for any $\sigma\ge0$. Absolute convergence uniform in $t$ extends continuous traces through the endpoints even though the layers accumulate there. Each finite partial sum satisfies Codazzi; uniform convergence passes both first derivatives in distributions. With summable differentiated series the corresponding equations hold classically. One physical radial derivative of a boundary profile can cost a factor of $|k|$; this result claims no uniform bounds on arbitrarily many radial derivatives. The compact profiles have three continuous derivatives across the interior cut and their first derivatives have two. The low harmonics are a finite separate problem; when both physical output traces are chosen from the same positive disk, the usual real mean-shear condition still applies.

## The particular J12 radial profile

The fixed returned profile is $p=p_b e^v$. Here $p_b'$ is a degree-six Bernstein polynomial in $x=t/d$, $d=5/4$, with the seven controls in the [original global BVP source](../scripts/r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk.py). They have one sign change from positive to negative, $|p_b'|<.71$, $|p_b''|<1.7$, and $1/\sqrt 2\le p_b<1.04$. Indeed the positivity/negativity change persists at most once by Descartes' rule in $x/(1-x)$, the endpoint values give the lower bound, and integration of the positive Bernstein controls gives the upper bound. The two derivative estimates follow from the maximal control and the first-difference bound $6\max|\Delta b_i|/d$. The four returned coefficients of $v$ multiply the degree-nine Bernstein basis functions numbered 3 through 6. All are in $[-.044,.172]$, with the other six Bernstein coefficients zero. Thus $|v|\le.172$, $|v_t|\le9(.216)/d$ and $|v_{tt}|\le72(.432)/d^2$. The nominal exact polynomial and exponential defined by the saved coefficients consequently obey
$$
 .59<p<1.25,\qquad |p'/p|<2.6,\qquad
 |pp''-p'^2|=p^2|(\log p_b)''+v_{tt}|<37 .
$$
The nominal profile uses the true marked outlet time stated in the parent definition; the outward-rounded decimal margins also contain the saved binary64 controls. These bounds concern the formula, independently of rounding during any floating evaluation. The choices $k_0=26$ and $\lambda=2.5$ satisfy both hypotheses. The [new hard-rim operator](../scripts/r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace.py) uses this construction on exactly the even angular harmonics $k\ge26$. Its Gauss quadrature and finite angular reads remain numerical.

A periodic boundary function need not have an analytic Fourier tail for the unweighted conclusion. For either signed coefficient convention using the normalized complex Fourier transform, let $f$ denote one physical boundary error with $\|f\|_\infty\le\epsilon$ and $\|f'\|_{L^2(du/2\pi)}\le G_1$. Parseval and Cauchy–Schwarz, with any integer $J\ge1$, give
$
 \sum_{|k|>J}|\widehat f_k|\le \sqrt{2/J}\,G_1,\qquad
 \sum_{k\in\mathbb Z}|\widehat f_k|\le \sqrt{2J+1}\,\epsilon+\sqrt{2/J}\,G_1 .
$
Here $\sum_{k>J} k^{-2}\le1/J$. One may choose $J$ near $G_1/\epsilon$ when both are positive. These inequalities apply independently to all three errors. For the real positive-frequency convention used in the program the paired sum of conjugate magnitudes is exactly the magnitude of the doubled coefficient, except for a single finite Nyquist term of the native interpolation. An enclosure of each true inlet value on 256 labels gives no angular Wiener-tail estimate by itself. A certified sum of true Fourier coefficient errors would instead propagate with the constant above, without differentiating a pointwise error or introducing a $k^2$ multiplier. The true whole-disk shape, the pointwise Gauss equation, registered global development and reach all require their own evidence.