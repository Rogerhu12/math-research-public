# R3063 — Exact conductor lengths and ordinary CM differential values for every character of the horizontal Heegner quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-conductor-lengths-and-ordinary-cm-differential-values-for-every-character-of-the-horizontal-heegner-quotient.md)。以下保留全部证明正文。

# Exact conductor lengths and ordinary CM differential values for every character of the horizontal Heegner quotient

Use the two actual fixed old weight-one forms and the single horizontal cyclic marking of [the Gauss-free weight-zero quotient](../notes/2026-12-13-a-gauss-free-weight-zero-value-at-one-horizontal-cyclic-cm-subgroup-gives-the-entire-genuine-heegner-point-quotient.md). Take the retained family of short split conductors $q\asymp X$ with $p=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, outside the fixed old exceptions. Here $p$ is the study prime and $q$ is the prime for the ordinary modular differential operator. Work on the quotient of order $p$. Take the place above $q$ at which the marked cyclic $q^2$-subgroup on the horizontal quotient is connected. At this place the first horizontal isogeny producing that quotient is étale because it used the opposite split CM factor.

For every nontrivial character $\chi$, let $G_\chi,E_\chi$ be the actual two horizontal rational Dirichlet-twist evaluations, including their common $1/q$. Write $h_{A,\chi},h_{C,\chi}$ for the ordinary $q$-primary lengths on the same angle in [the exact Artin and Eisenstein conductor formula](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md), with its compatible CM orientation. Put $e_\chi=(h_{A,\chi}+h_{C,\chi})/2$ and $v_q(q)=1$. Then
$$
                v_q(qG_\chi)=e_\chi,\qquad
                v_q(qE_\chi)=h_{C,\chi}.                               \tag{1}
$$
In particular the normalized actual modular form values are both units exactly on the simultaneous empty components. Each is individually integral at this place. At the other conductor place the Gauss factor need not remove the fractional slope.

There is an exact ordinary differential description of the ratio, with an elementary precision estimate. Let $d\in\{1,\ldots,q-2\}$ be determined by $\chi(n)=\omega_q(n)^d$, with $\omega_q$ the Teichmüller character at the chosen place. Thus $d=j(q-1)/p$ for a unique $1\le j<p$. Write $P$ for the old-marked ordinary CM quotient after forgetting its new marking. Together with the old Fourier component it belongs, up to isomorphism, to a fixed finite list. Let $\delta^n f(P)$ denote the algebraic CM value of the $n$th Maass–Shimura derivative evaluated in one fixed nonzero algebraic invariant differential of this old curve. Use the two old forms on the component indexed by $q\bmod m$, where $m$ is the fixed full old level. Define
$$
                   R_n(P)=\frac{\delta^n(F_B)_{[q]}(P)}
                                  {\delta^n(F_C)_{[q]}(P)}
$$
when the denominator is nonzero. Then, with $n_r=dq^r$, one has
$$
 \begin{aligned}
       G_\chi/E_\chi&=\lim_{r\to\infty}R_{n_r}(P),\\
 v_q(R_{n_r}(P)-G_\chi/E_\chi)
       &\ge r+1-h_{C,\chi}-\max(0,h_{C,\chi}-e_\chi)
                 \quad\text{if }r+1>h_{C,\chi}.                        \tag{2}
 \end{aligned}
$$
In particular at a simultaneous empty component its actual reduction is the ratio of the two ordinary $d$th CM derivatives. Moreover both individual $d$th algebraic CM derivatives are units on this component. Conversely, if both are units then both primary lengths are zero. The algebraic differential on each fixed curve is taken integral and generating away from fixed old exceptions. Any such fixed choice gives the same unit assertions and the same ratios.

## The integral ordinary component

At the selected conductor place choose a trivialization of the connected $q$-divisible group of the ordinary CM quotient by $\mu_{q^\infty}$ over the completed strict unramified integers. Such a choice exists since the Cartier dual is étale there. It can be chosen to carry the standard root-of-unity marking at level $q^2$ to the given generator: after one trivialization, the comparison is multiplication by a unit modulo $q^2$, which lifts to $\mathbf Z_q^\times$. This treats the generator as an isomorphism on the multiplicative group scheme. The point corresponding to an individual standard primitive root of unity is not asserted to be rational over the unramified integers. The chosen ordinary point and the resulting differential trivialization are defined on the unramified Igusa base. Its old tame level and the old toric coefficients are unramified outside the fixed old primes. The coefficients $\chi(n)$ lie in $\mathbf Z_q$ because $p\mid q-1$.

Pass to the ordinary Igusa functions for the two original forms in this trivialization. The weight operator $\theta$ has ordinary Fourier normalization $Q_0\,d/dQ_0$ at width one. The full old width parameter is $Q=Q_0^{1/m}$, so $m\theta$ has multiplier $n$ on $Q^n$. The universal ordinary operator acts integrally on this tower. The classical primitive rational twist on its multiplicative level component agrees there with the ordinary function whose Fourier multiplier is $\omega_q(n)^d$ on $q$-units and zero otherwise. For detail, the classical form of level $q^2$ gives a rational function of the ordinary trivialized data by restricting the level-$q^2$ marking to $\mu_{q^2}$ and evaluating in the canonical differential. Its expansion at the standard multiplicative Tate marking is exactly the original twisted series. In the ordinary algebra this is the integral limit of $(m\theta)^{dq^r}f$: on a $q$-unit,
$$
                 n^{dq^r}\equiv\omega_q(n)^d\bmod q^{r+1},
$$
and on a multiple of $q$ the same power is zero modulo $q^{r+1}$. The congruence holds at the constant term as well since $d>0$. The ordinary Fourier expansion principle on the geometric component identifies these functions, including the stated uniform precision. Equivalently apply the expansion principle after a fixed local denominator to the classical restriction and then compare with this integral limit. For the integral Igusa model, its canonical differential and the componentwise expansion principle see [Howe, section 3.4](https://www.cambridge.org/core/journals/compositio-mathematica/article/spectral-padic-jacquetlanglands-correspondence-and-a-question-of-serre/7398F4C0CFA138C6C5CAA4C16ABD2415). For the differential operator and ordinary CM comparison see [Bertolini, Darmon and Prasanna, section 1.3 and Proposition 1.12](https://dept.math.lsa.umich.edu/~kartikp/research/BDP1.pdf).

Evaluation in the old transported differential instead of the Igusa differential multiplies each weight-one twist by the same unramified unit. Indeed the starting old differential generates away from a fixed set and the initial horizontal isogeny is étale at this place. Hence $qG_\chi,qE_\chi$ each have integral valuation and are integral. The characterwise identities of the preceding note give their valuations as the corresponding undepleted valuation minus $v_q(\Gamma_\chi)$ plus one. The undepleted valuations are $e_\chi-d_\chi/p$ and $h_{C,\chi}-d_\chi/p$, where the Lie jump $d_\chi$ is strictly between zero and $p$. The nontrivial tame Gauss valuation also lies strictly between zero and one. The only integer strictly between $e_\chi-1$ and $e_\chi+1$ is $e_\chi$; the same applies with $h_{C,\chi}$. This proves (1) without identifying an angular exponent implicitly with the opposite inertia label.

## Old algebraic jets and precision

At an ordinary CM point the unit-root splitting and the complex CM splitting of the Hodge filtration are the two realizations of its algebraic CM eigenspace splitting. Thus the ordinary $\theta^n$ value is the algebraic CM Maass–Shimura value in the Igusa differential. This is the cited CM comparison, obtained from Gauss–Manin and Kodaira–Spencer using the same splitting. Passing to the fixed algebraic differential multiplies the two values of weight $1+2n$ by the same unit at $q$, and the multiplier $m^n$ is also a common unit. These factors cancel in each ratio $R_n(P)$. The target $P$ can be represented in a fixed finite list since the original CM order and old level are fixed, and the first isogeny is horizontal.

In the Igusa differential the two approximations at $n_r$ have errors of valuation at least $r+1$. Their limits have valuations $e_\chi$ and $h_{C,\chi}$ by (1). If $r+1>h_{C,\chi}$ the approximate denominator has the same valuation as the limiting one. Subtracting the two ratios gives lower bound $\min(r+1-h_{C,\chi},\,r+1+e_\chi-2h_{C,\chi})$, proving (2). At $r=0$ the two residues of the individual Igusa derivatives agree with the limiting residues. This gives both directions of the unit criterion. The input supplies arithmetic information at the conductor $q$ for the full Heegner quotient at each angle. Its linear coefficient at the different prime $p$ remains to be controlled.
