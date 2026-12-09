# Summing all joint quadratic-sign fibres at the Steinberg cusps

**Status.** Proved. This is a weighted curve-dependent conductor bound and does not give an absolute bound for the original exceptional primes.

Use the notation of [the squarefree shallow-pole theorem](R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window.md), its integral Steinberg component result, and [the original joint-sign projection](R2119-first-exit-and-all-levels-at-the-lowered-sturm-window.md). Let $T$ consist of the poles shallow for the selected $p$ at its first escaping precision $p^{h+1}$. Choose any $D\subseteq T$. Put $L=N_{\rm pg}\prod_{q\in D}q\prod_{q\in T\setminus D}q^2$, $I=[{\rm SL}_2(\mathbf Z):\Gamma_0(L)]$. Let $e_0$ count the prime divisors of $N_{\rm pg}$ with positive even exponent. Write $H$ for the compositum of the actual quadratic fields $K_s$, $A={\rm Gal}(H/\mathbf Q)$, and $c$ for the restriction of complex conjugation. Define
$$
 \kappa_U=\prod_{q\in U}{\rm Frob}_H(q),\qquad
 M(a)=\prod_{s:\chi_s(a)=-1}s^{h_s}\quad (a\in A,\ U\subseteq D)
$$
with the empty product equal to one. For every $a_0\in A$, in particular for $a_0=c$, one has
$$
  2^{e_0}\sum_{U\subseteq D}\bigl(2M(a_0\kappa_U)-1\bigr)\ \le\ I/6.       \tag{1}
$$
Each retained squarefree-level cusp contributes even when its Frobenius signs are nontrivial in $H$. Taking $D=T$ makes the shallow-pole contribution to the level squarefree.

## Simultaneous integral lifts

Put $b=v_\pi(p^{h+1})$, with $\pi$ a uniformizer of a common coefficient DVR large enough for all finitely many components. For each character $\eta$ of $A$ choose an integral characteristic-zero Fourier lift $g_\eta$ of the actual finite system of $E_0^\eta$ modulo $\pi^b$ at $L$ in the span from the preceding theorem. All $g_\eta$ have the same Atkin–Lehner sign at each of the $e_0$ places. At a retained pole $q\in D$ the exact characteristic-zero eigenvalue of $W_q$ on this entire span is $-\epsilon_q\eta(q)$. No requirement that $g_\eta$ be a single eigenform enters. Define
$$
  F_a=|A|^{-1}\sum_{\eta\in\widehat A}\eta(a)g_\eta .
$$
These Fourier expansions are integral since $|A|$ is prime to $p$. At an index $n$ with nonzero coefficient modulo $\pi^b$ the sign vector is $a$. More explicitly, a factor at a potentially-good conductor prime or a depleted pole annihilates the coefficient, and at retained $q$ the coefficients are $(\epsilon_q\eta(q))^j$. At a good selected $p$ odd powers have zero coefficient and even powers are sign-neutral; at a nonquadratic own $p$ the $U_p$ is zero. At omitted poles and good primes use the same Euler coefficients and multiplicativity as in §4 of the original joint-sign proof. In particular every such $n$ satisfies
$$
                         n\ge2M(a)-1.                                     \tag{2}
$$
Indeed assign each $s$ occurring in $M(a)$ to an odd-exponent prime factor $r$ inert in $K_s$. Its assigned product $M_r$ divides the nonzero good elliptic trace if $r$ is good. An assigned prime cannot coincide with a good attained prime of odd exponent by supersingularity. If $r$ is a pole, $M_r\mid r+1$ by the actual Tate lines, regardless of its Fourier stabilization. Hence $r\ge2M_r-1$: in the good case $r\ge M_r^2/4$ and $M_r\ge41$, while in the pole case $M_r$ is odd and $r+1$ is even. Multiply using $(2x-1)(2y-1)\ge2xy-1$ for $x,y\ge1$. When $M(a)=1$ this just says $n\ge1$.

Every $F_a$ is nonzero at precision $\pi^b$. Let $F$ be the selected projective field. When $\chi_p(a)=-1$ choose any Galois element $\gamma$ over $a$. It is exterior to the selected Cartan, so its trace is zero modulo $p^h$. The actual first-exit map remains onto $W$ on $G_{FH}$, as $[FH:F]$ is a power of two. The nonzero pairing with the residual exterior element in [the lowering theorem §3](R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md) shows that either $\gamma$ or $u\gamma$ for some $u\in G_{FH}$ has nonzero trace modulo $p^{h+1}$. This preserves the prescribed $a$. When $\chi_p(a)=1$, the residual projective element is a rotation. The image of $G_H$ in $\operatorname{Gal}(F/\mathbf Q)$ contains its commutator subgroup since $H/\mathbf Q$ is abelian. It therefore contains the squares of the rotation group, of order $d/\gcd(d,2)>2$ for the original rotation order $d\ge(p+1)/3$. Multiplication by these rotations keeps the prescribed $a$ and varies the projective Cartan value through more than two possibilities. Among projective Cartan elements zero trace corresponds to the unique line of nonzero trace-zero elements of $\mathbf F_{p^2}$. Some resulting choice has nonzero trace even modulo $p$. In both cases Chebotarev at a good prime in the finite joint field yields a nonzero coefficient as asserted. This proves $d_a=\min_n v_\pi([q^n]F_a)<b$ for every $a$. Let $s_a$ be the first unit index of $\pi^{-d_a}F_a$. Its coefficient at $s_a$ before normalization was nonzero modulo $\pi^b$, so $s_a\ge2M(a)-1$. Distinct $a$ may have different $d_a$.

## Contribution of every cusp indexed by a subset

For any $a_0\in A$ and $U\subseteq D$,
$$
       F_{a_0}|\prod_{q\in U}W_q
       =\left(\prod_{q\in U}(-\epsilon_q)\right)F_{a_0\kappa_U}.
$$
This equality holds on the chosen characteristic-zero lifts. Multiply also by arbitrary products of the $e_0$ even-conductor operators, which act by common scalars. These are $2^{e_0+|D|}$ different exact-divisor cusps. In the complete level-one coset norm of $F_{a_0}$, normalize the expansions at each coset separately over a common extension of the coefficient DVR. For an exact divisor $Q$ obtained this way the width is $Q$, and the $Q$ translations above its cusp have normalized first order $s_{a_0\kappa_U}/Q$ in the ordinary Fourier parameter. Indeed the exact-divisor representative has decomposition $W_Q=\gamma_Q\left(\begin{smallmatrix}Q&b'\\0&1\end{smallmatrix}\right)$. Under the weight-two slash, the expansion at $\gamma_Q$ is a nonzero scalar times that of $F_{a_0\kappa_U}$ in the translated parameter of width $Q$. Translation multiplies coefficients by roots of unity and preserves valuations. The factor $Q$ and any power of $\pi$ used at one cusp may differ from those at another. The orders just computed survive the individual normalizations. This is the coset norm of [the even-conductor theorem](R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window.md), also at $p\mid L$.

The normalized norm is a scalar multiple of an integral level-one form of weight $2I$ with nonzero reduction. Its order after reduction is at least $2^{e_0}\sum_{U\subseteq D}s_{a_0\kappa_U}$. Level-one Sturm bounds that order by $I/6$. Substituting (2) gives (1).
