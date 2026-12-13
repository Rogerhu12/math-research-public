# R3115 — The exact deep local divisibility of the tame CM point after its unique formal torsion correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-deep-local-divisibility-of-the-tame-cm-point-after-its-unique-formal-torsion-correction.md)。以下保留全部证明正文。

# The exact deep local divisibility of the tame CM point after its unique formal torsion correction

Use the unramified inverse-weight point for $A=E_{225}$, its nonzero tame-level logarithm sum $S_p$, and the good holomorphic CM quotient of [the differential descent calculation](../notes/2026-12-13-the-tame-gauss-descent-of-the-one-level-heegner-differential-and-the-exact-fractional-valuation-of-its-original-cm-logarithm.md). We may shrink the strong ray by requiring $p$ to split in the fixed old coefficient and marking field. This still gives positive density, and the original coefficients $c_r$ are then integral scalars in $\mathbf Z_p$. Let $k_p=v_p(S_p)\ge1$. The nonzero value makes $k_p$ finite. Write $e_p\ge0$ for the comparison index of the chosen good integral eigenline and modular map, and set $e=p-1$.

There is a local class $Q_p$ on the one-dimensional connected formal CM factor over an extension $L$ of the local unramified field of ramification index exactly $e$. It is formed from the same marked points, the same old coefficients, and integral projectors. There is a unique formal torsion point $T_p$ such that $Q_p-T_p$ belongs to the domain of the formal exponential with parameter valuation strictly greater than $1/e$. It satisfies $[p]T_p=0$. In an integral formal parameter the precise valuation is
$$
                 v_p\big(t(Q_p-T_p)\big)=k_p+e_p+1/e.                  \tag{1}
$$
The largest integer $r$ for which $Q_p-T_p$ has a $[p]^r$-division point over the same $L$ **still in the strict exponential domain** is
$$
                              r=k_p+e_p-1.                              \tag{2}
$$
Thus for this map and integral model the case $[X]J_B(X,0)$ a unit is characterized by $r=e_p$. An infinite original usual primary forces $r\ge e_p+1$. This is local divisibility of a specified CM coordinate; other embeddings and global divisibility of a Mordell–Weil point are not needed.

## Integral local class

For a choice with integral CM projectors, take the Serre tensor model attached to the type $(1,0)$ character $\xi((\beta))=\Omega^{-1}((\beta))\beta\omega_p(\bar\beta)$. Relative to a fixed good CM elliptic curve, the character is a finite twist. Use the full ring of integers of its coefficient field acting on the multiplicity lattice, and compose a modular isogeny projection with an integral isogeny to this model. Such a model is obtained by starting with the tensor of the CM elliptic curve with the coefficient lattice over $\mathcal O_K$ and descending by the finite twisting character, which acts by units. The model lies in the holomorphic CM isogeny class. The necessary finite twist is unramified at $\pi$, hence becomes trivial over a finite unramified local extension. Its coefficient field lies in $K(\mu_{p-1})$, split at the chosen large $p$. In this model the projector for the selected coefficient embedding in the connected $p$-divisible group is integral, with one-dimensional height-one image. The integer $e_p$ is for this particular modular map. It absorbs changes of integral isogeny and no boundedness of $e_p$ is assumed.

After a finite unramified extension $L_0$, all old marked sources, the finite twist, and the chosen Igusa marking at level $p$ are defined in the requisite unramified or multiplicative structures. The actual point generator is defined over $L=L_0(\zeta_p)$; the old prime-to-$p$ isogenies preserve this property. Let $A_\xi$ denote the good quotient just chosen. In the local $p$-adic completion of $A_\xi(L)$, form the sum of the images of the old marked divisors, with coefficients $c_r\langle d_r\rangle^{1/2}\in\mathbf Z_p$. Project to the desired local CM factor and to the tame character using
$$
      \frac1{p-1}\sum_{\sigma_u\in\mathrm{Gal}(L/L_0)}
                                      \omega_p(u)^{-1}\sigma_u .
$$
Both projectors are integral and commute. One can first take the tame projector on the point group and then apply the CM idempotent on its formal reduction kernel. The differential pairing of the resulting point with the primitive integral eigenform is unchanged by these projections: on the coefficient line the CM projector acts as one, while the descended differential gives a logarithm with tame character $\omega_p$, by the actual marked-generator and Gauss calculation. The old coefficients are unramified. Consequently this scalar logarithm has valuation $k_p+e_p+1/e$. The finite Euler unit has valuation zero. The multiplicative scalar from changing between two primitive eigenline generators has valuation zero as well.

The tame-projected class reduces to zero. Inertia acts trivially on the residue field, whereas it acts by $\omega_p(u)$ on the projected point; choose $u$ with $\omega_p(u)-1\in\mathbf Z_p^\times$. This kills its class in the $p$-primary completion of the reduction group. For a good abelian scheme over a local field with finite residue field the kernel in the completed group is the usual formal group, with its finite formal $p$-torsion retained. This follows also by taking the formal kernel of the finite reduction map and passing to $p$-adic completion. Applying the coefficient idempotent gives the claimed genuine local class $Q_p$ in the one-dimensional connected formal factor. The primitive invariant differential is a unit multiple of $dt$ at its origin in a generating integral parameter $t$.

## Exact division radius

For a smooth one-dimensional formal group over unramified integers, the logarithm and exponential are inverse valuation-preserving maps on the disk of valuation strictly greater than $1/(p-1)$. Use a primitive differential so their linear coefficients are units. The logarithm of $Q_p$ has the valuation above, strictly within that disk. Thus
$$
              T_p=Q_p-\exp(\log Q_p)
$$
is a formal torsion point over $L$. Indeed the kernel of the formal logarithm over a finite local field is $p$-power torsion, by multiplying into the strict disk. The height-one formal group has no element of exact order $p^2$ over $L$: a primitive $p$-torsion parameter has valuation $1/(p-1)$ and a primitive $p^2$-torsion parameter has valuation $1/(p(p-1))$. These valuations follow from the Newton polygon of $[p](t)=pt+\cdots$ with coefficient of $t^p$ a unit, lower nonlinear coefficients divisible by $p$, and integral higher terms. The latter denominator is incompatible with the ramification index $p-1$. This proves the order bound for $T_p$. Uniqueness follows since the strict disk contains no nonzero torsion. The convergence and valuation of the exponential now give (1).

Within the strict disk the only possible $[p]^r$-division point is $\exp(p^{-r}\log Q_p)$. It is defined over $L$ and stays in that disk precisely if $k_p+e_p+1/e-r>1/e$. This proves (2). Combined with the [unit linear coefficient criterion](../notes/2026-12-13-one-tame-level-cm-divisor-with-a-unit-euler-factor-realizes-the-nonzero-inverse-weight-value-and-its-exact-valuation.md), it gives the assertions about the original primary. The integral modular comparison index and the possibility of additional local divisibility remain arithmetic quantities to control.
