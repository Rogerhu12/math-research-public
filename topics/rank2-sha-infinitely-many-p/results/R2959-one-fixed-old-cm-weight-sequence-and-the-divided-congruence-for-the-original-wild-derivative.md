# R2959 — One fixed old CM weight sequence and the divided congruence for the original wild derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-fixed-old-cm-weight-sequence-and-the-divided-congruence-for-the-original-wild-derivative.md)。以下保留全部证明正文。

# One fixed old CM weight sequence and the divided congruence for the original wild derivative

For $K=\mathbf Q(\sqrt{-3})$ and $A:y^2=x^3+225$, use the real-sign old CM test $D$ of [the rational line theorem](../notes/2026-12-13-a-rational-integer-line-for-the-true-cm-readings-with-one-uniform-denominator-at-all-old-primes.md). Use the orientation in which $\psi_B$ has holomorphic ideal part $a$ for $B:y^2=x^3+2025$. For $6\mid n$, $n>0$, define two holomorphic weight-$n+1$ forms of fixed old level by
$$
       G_n^+=\sum_{\mathfrak a=(a)}\Omega(\mathfrak a)a^n Q^{N\mathfrak a},
       \qquad
       G_n^-=\sum_{\mathfrak a=(a)}\Omega(\mathfrak a)\bar a^n Q^{N\mathfrak a}.
$$
Omit the old conductor. The powers are independent of the generator. For the fixed finite old test let $M_\pm(n)=D(G_n^\pm)$ on the old CM curves with differential, without an extra cyclic subgroup. Present each old translate as a quotient from the fixed base $B$ with differential transported to have pullback the base differential. Fixed factors in the weight-one test can be included in the fixed coefficients. These choices are made once for the two sequences.

Then $M_-(n)=0$ for every $6\mid n$. The sequence $M(n)=M_+(n)$ lies on one fixed rational line in $K$ and is independent of the study prime. For every sufficiently large split study prime $p$ and every positive multiple $n$ of $p-1$, let $j=v_p(n)$. Fix the Lie place $\mathfrak p=(\pi)$ and the compatible opposite root $\beta=\Omega(\bar{\mathfrak p})$. There is a finite old torus unit $u_\pi\in\mu_6$ and a nonzero Teichmüller unit $a_p^\circ\in\mathbf Z_p^\times$ such that, with $h_p$ the genuine scalar wild first reading of [the central-order comparison](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md),
$$
    (1-u_\pi\beta/\bar\pi)M(n)
       \equiv n\log_p(1+p)\,(a_p^\circ)^{n/(p-1)} h_p
                     \pmod {p^{2j+2}}.                                    \tag{1}
$$
The formula is in the Lie embedding. It gives the derivative up to a known nonzero local scalar from the same sequence at all such primes. In particular, along $n=(p-1)p^j$ the quotient on the left by $n\log_p(1+p)$ tends to $a_p^\circ h_p$. A nonzero limit proves finiteness of the whole usual primary at this $p$.

## The reverse sequence vanishes in every positive weight

Let $\rho_n$ be the unitary conductor-one character with $\rho_n((a))=(a/|a|)^n$. The units cause no ambiguity. At infinity use the CM orientation of the weight-one test, and at finite places use the same compact old torus and old translates. The automorphic inductions of $\Omega\rho_n$ and $\Omega^{-1}\rho_n$ are the unitary representations for $G_n^+$ and $G_n^-$, the latter identification following by conjugation of ideals. In weight $n+1$ use toric character $\mu_B\rho_n$. It has the matching archimedean torus weight by the choice of orientation and the same rational central compatibility. On **every finite compact torus unit** it equals $\mu_B$. Hence its old finite weights in the CM sum are exactly those of $D$.

More explicitly, $K$ has class number one, so representatives for each finite torus integral can be taken in $\widehat{\mathcal O}_K^\times$ after removing the infinite torus. At infinity the holomorphic weight line and the test character cancel on the compact circle, leaving evaluation at the oriented CM point. On a fixed finite old translate the conversion to algebraic evaluation using the differential transported through the old isogeny is a nonzero common scalar for the entire compact-unit average. The degree of the old isogeny, its possible determinant normalization, and the infinite period are independent of the averaging variable: the variable is a unit acting on the old marking before that isogeny. Thus vanishing of an individual translated toric integral implies vanishing of its algebraic finite sum in this normalization, even when the scalar depends on the translate or weight. This is the holomorphic CM evaluation version of the toric period formula; compare [Hsieh, *Special values of anticyclotomic Rankin–Selberg L-functions*](https://www2.math.ethz.ch/EMIS/journals/DMJDMV/vol-19/24.pdf).

For the reverse representation the character times the conjugate inducing character is $\mu_B\rho_n\cdot\Omega\rho_n^{-1}=\mu_B\Omega$. Its central factor is precisely $L(\psi_A,1)=0$. A nonzero toric period would force both degree-one central factors to be nonzero by Waldspurger. Thus every old translate has zero reverse sum, giving $M_-(n)=0$ also for their chosen linear combination. In the forward representation the constant factor is $\mu_B\Omega^{-1}$, giving the nonzero $C:y^2=x^3+25$ central reference instead.

Each $G_n^\pm$ has rational Fourier coefficients, by pairing conjugate ideals, and the same finite nebentype $\chi_K$ in these weights. As in the rational line theorem it is defined over $K$ in the old Tate marking convention, with a single fixed rational-conjugation sign. The divisor $D$ is fixed over $K$ and has a fixed conjugation sign. At old level there is no horizontal direction to reverse. Consequently $M(n)\in K$ and $\overline{M(n)}=\pm M(n)$ with one sign independent of $n$. This proves the rational line assertion.

## A divided congruence of ordinary sections

Denote by $H^{[p]}$ deletion of all terms of norm divisible by $p$ from a form $H$. This operation can be read on the canonical ordinary branch. Put $t=n/(p-1)$ and let $E_{p-1}$ be the normalized Eisenstein lift of Hasse, invertible on that formal branch. On every unit $x,\bar x$ in the Lie embedding one has
$$
  \frac{x^n-\bar x^n}{n\log_p(1+p)}
       \equiv\frac{\log_p(x/\bar x)}{\log_p(1+p)}
                            \pmod {p^{j+1}}.
$$
Indeed the Teichmüller parts disappear and the linear approximation of the exponential has error in $p^{2j+2}$ for $p>3$. The denominator has valuation $j+1$. Also $E_{p-1}^{t}$ has Tate expansion one modulo $p^{j+1}$. Comparing integral expansions as weight-one sections gives
$$
 \frac{(G_n^+)^{[p]}-(G_n^-)^{[p]}}{n\log_p(1+p)\,E_{p-1}^{t}}
                    \equiv D_p\pmod {p^{j+1}},                            \tag{2}
$$
where $D_p$ is the logarithmic form in the central-order comparison. Integrality of the divided section follows first from its Fourier expansion on the canonical ordinary branch and then the ordinary expansion principle. In particular the numerator before division is pointwise divisible by $p^{j+1}$ there.

Take the base differential over $\mathbf Q$. Each old isogeny is prime to sufficiently large $p$, and the Hasse invariant is functorial for its transported differential by functoriality of Cartier. Hence $E_{p-1}$ at all the individual old test points reduces to the **same** nonzero element of $\mathbf F_p$, the Hasse invariant of the base with this differential. Let $a_p^\circ$ be its Teichmüller lift. At every one of these points $E_{p-1}^t\equiv(a_p^\circ)^t\bmod p^{j+1}$. Multiplying (2) back and then taking the old weighted sum therefore gives
$$
 D((G_n^+)^{[p]}-(G_n^-)^{[p]})
     \equiv n\log_p(1+p)(a_p^\circ)^t h_p\pmod {p^{2j+2}}.               \tag{3}
$$
This use of the transported differential avoids an untracked change of ordinary period between different curves of the packet.

## Removing the two local roots on the horizontal CM test

For weight $k=n+1$, evaluating $V_p H(z)=H(pz)$ at the canonical horizontal subgroup multiplies evaluation on its quotient with pullback-normalized differential by $p^{-k}$. This follows on the Tate curve and also for repeated canonical quotients. Identify the quotient on the base curve by the endomorphism $[\pi]$. The differential supplies $\pi^k$, so the net scalar is $\bar\pi^{-k}$. On old markings the quotient acts by the old compact torus component of $\pi$. Reindexing the $\mu_B$-weighted unit sum contributes a root of unity $u_\pi$. Use this reindexing to define $u_\pi$ in either toric-character convention. Every old translate has the same multiplier, since translation of the old torus variable occurs before the old isogeny. The square step has multiplier $(u_\pi\bar\pi^{-k})^2$. Changing the generator of the prime changes these descriptions compatibly with weight and the toric character on global units.

The genuine depletions use the two Euler roots of the old normalized eigenform. For $G_n^+$ these are $\Omega(\mathfrak p)\pi^n$ and $\beta\bar\pi^n$; for $G_n^-$ they are $\Omega(\mathfrak p)\bar\pi^n$ and $\beta\pi^n$. Thus
$$
  D((G_n^+)^{[p]})=
       (1-u_\pi\beta/\bar\pi)
       \left(1-\frac{u_\pi\Omega(\mathfrak p)}{\bar\pi}
                            (\pi/\bar\pi)^n\right)M(n),\qquad
       D((G_n^-)^{[p]})=0 .                                               \tag{4}
$$
This is an exact characteristic-zero identity. All weights, curves and old coefficients are integral at sufficiently large $p$ in the chosen presentations: the level is fixed and prime to $p$, the Fourier coefficients of $G_n^\pm$ are integral, and all old differentials are generators there. The moving factor in parentheses in (4) differs from one by an element of valuation $n\ge 2j+2$. Equations (3) and (4) prove (1). Its fixed half factor is nonzero, since $|\bar\pi|_{\mathbf C}=\sqrt p>1$ while $u_\pi\beta$ is a root of unity.

In particular if $h_p=0$, all the stated weights satisfy $v_{\mathfrak p}((1-u_\pi\beta/\bar\pi)M(n))\ge2j+2$. If $h_p\ne0$, for $j\ge v_p(h_p)$ the exact valuation is $j+1+v_p(h_p)$. These alternatives concern the one fixed old CM sequence and the original wild derivative. The individual positive-weight central values alone have not determined which alternative occurs for infinitely many $p$.
