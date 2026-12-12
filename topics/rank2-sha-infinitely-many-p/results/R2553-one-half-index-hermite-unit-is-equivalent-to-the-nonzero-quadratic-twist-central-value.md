# R2553 — One half-index Hermite unit is equivalent to the nonzero quadratic twist central value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md)。以下保留全部证明正文。

# One half-index Hermite unit is equivalent to the nonzero quadratic twist central value

Put $E:y^2=x^3+225$, $C=s_{225}$, and use the physical section, derivative $h_j(C)$ and ordinary unit character reading $Z_p$ of the [two-index quadratic obstruction](../notes/2026-12-12-two-ordinary-hermite-moments-force-new-independent-rotation-primes-and-infinitely-many-natural-boundaries.md). For every sufficiently large prime $p\equiv1\bmod12$, set $s=(p-1)/2$. With $E^{(p)}$ the rational quadratic twist, one has
$$
               h_s(C)\not\equiv0\bmod p
                    \quad\Longleftrightarrow\quad
               L(E^{(p)},1)\ne0.                                                  \tag{1}
$$
If the central value vanishes the full tame character reading is zero. If it is nonzero that reading is a unit. In particular every sufficiently large $p$ in the density-$1/32$ set $\mathcal P_+$ of [the genus calculation](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md) gives this unit. All assertions are invariant under fixed nonzero rational normalization of $C$ after finite exclusions.

## The precise valuation, including the Gauss factor

Let $\Omega^+$ generate the real period lattice of $E$ for its fixed rational differential. Then, with the infinite valuation convention,
$$
                  2v_p Z_p=v_p\left(\frac{\sqrt p\,L(E^{(p)},1)}{\Omega^+}\right).
                                                                                  \tag{2}
$$
We justify the unit normalization in this equality. Write $\phi$ for the type $(1,0)$ CM character, $f=90$ for the conductor generator, $\Omega_E$ for the generator of the CM period lattice, and $\mathfrak p$ for the connected prime. Use the two-variable Katz measure on the good model with $\Omega=\Omega_E/f$ as in [the split diagonal formula (5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). First twist by the avatar of $\phi$ and take the anticyclotomic tame character $\theta$ of exponent $s$. This is $\chi_p\circ N$ for the quadratic Dirichlet character of conductor $p$ by the genus calculation. Both local components at $p$ are ramified.

The [ordinary angular transfer (6)](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) identifies the resulting value at principal exponent zero with $Z_p^2$ up to a unit at all sufficiently large $p$. To see the unit assertion explicitly, take positive weights $m\equiv s\bmod p-1$ tending to zero $p$-adically and to infinity ordinarily. The weights are multiples of six. In the unramified weight interpolation the Euler multipliers tend to one, the ordinary periods are units, and the [absolute square formula (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) contributes a fixed nonzero algebraic number and the $m$th power of another. Both are units outside fixed exceptions. The coordinate change from the common section to $C$ contributes only powers of fixed units. The inner-ball error for the ordinary series tends to zero. Thus the valuation is twice that of $Z_p$, including when it is infinite. This argument uses a fixed old period convention throughout.

At this finite character [Bannai and Kobayashi, Theorem 3.11](https://arxiv.org/pdf/math/0610163), with $(k,l)=(1,0)$, gives the primitive value divided by $\Omega$, times an ordinary period unit and the local multiplier
$$
                       \frac{\phi(\mathfrak p)}{p}
                              \sum_{a\bmod p}\chi_p(a)\zeta_p^{v a},
                     \qquad v\in\mathbf F_p^\times .
$$
Indeed removing the norm pullback of the first local character from $\phi\theta$ leaves $\phi$. This is the same local convention as the [weighted ordinary trace](../notes/2026-12-08-the-weighted-ordinary-isogeny-trace-and-one-quadratic-central-value-at-both-types-of-prime.md), now with algebraic weight zero and quadratic tame twist. Both Euler omissions are vacuous on the ramified character. The first fraction has valuation zero since $\phi(\mathfrak p)$ generates $\mathfrak p$. The sum has valuation $1/2$. The complex value $L_K((\phi\theta)^{-1},0)$ equals $L(E^{(p)},1)$ by $\phi\bar\phi=N$ and conjugation of ideals. Finally $\Omega^+/\Omega_E$ is fixed in $K^\times$ since the real period belongs to $\Omega_E\mathcal O_K$. This proves (2).

## Small rational integer and parity

There is a fixed integer $c>0$ with
$$
              b_p=c\sqrt p\,L(E^{(p)},1)/\Omega^+\in\mathbf Z,
                           \qquad |b_p|\ll_E p\log p .                              \tag{3}
$$
Here is an elementary verification. For the weight-two newform $f_E$ let $F(t)$ be the integral of $2\pi i f_E(z)\,dz$ from the cusp at infinity to the cusp $t$. The finite Fourier identity gives
$$
                    \sum_{a\bmod p}\chi_p(a)F(a/p)
                              =\tau(\chi_p)L(E^{(p)},1).
$$
It follows by the additive Fourier transform first above the real axis and passage to the cusp by the Mellin integral, or integration of the twisted cusp form along the imaginary axis. Since $p\equiv1\bmod4$, the Gauss sum is $\sqrt p$ up to sign and the sum is real. All the cusps $a/p$ in this sum represent the same cusp on $X_0(24300)$, since $p$ is prime to the level. In detail if $(a,p)=1$ there is a matrix with second column $(a,p)^{\rm t}$ and lower left entry a multiple of the level by Bézout. Subtracting one common cusp integral therefore gives integrals on closed cycles without changing the sum. Under the fixed modular parametrization of $E$ these integrals belong to a fixed rational multiple of the period lattice. Reality gives the first part of (3). For the bound, the continued fraction of $a/p$, $1\le a<p$, decomposes its path from infinity into $O(\log p)$ adjacent unimodular paths. Up to the level group these are a fixed finite set of paths, each of bounded integral. Summation gives the second part of (3).

When $b_p\ne0$, (3) implies $v_p b_p\le1$ for large $p$. But (2) makes it even: the ordinary Amice measure is integral over unramified integers and the quadratic character has rational values. Thus $v_p Z_p=0$. Since $\chi_p(x)\equiv x^s\bmod p$ on the whole disk and the ordinary period is a unit, the reduction of $Z_p$ is $\Omega_p^s h_s(C)$ modulo $p$. This proves (1).

## Consequence at a single degree of every prefix

In the rotation assertion of the two-index obstruction, take $p\in\mathcal P_+$ retained, $p\nmid b$. Already $N=s$ suffices. In fact
$$
                     b h_s(C)=\sum_\xi (1-\xi^s)h_s(A_\xi).
$$
At the selected place $s!$ is a unit and all terms are integral. Some term on the right is a unit. Its label contracts or has nonsquare residue, and its actual $s$th derivative is a unit. This is a constraint on precisely degree $s$, with no freedom to use a different entry of the prefix. It does not supply a nonzero **principal** derivative for the original untwisted curve.
