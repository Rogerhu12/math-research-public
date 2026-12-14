# R4519 — The passive zonal theta series calibrates the ramified Hecke generator and both signed Fermat digits

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-passive-zonal-theta-series-calibrates-the-ramified-hecke-generator-and-both-signed-fermat-digits.md)。以下保留全部证明正文。

# The passive zonal theta series calibrates the ramified Hecke generator and both signed Fermat digits

Let $p$ be sufficiently large and inert in $\mathbf Q(\sqrt{-3})$. On the complete good-Hecke block of $f_0=\eta(3z)^2\eta(9z)^2$ in weight $2p$ and level $27$, the integral relation $T_p^2=p u_p$ of the [two-shell theorem](../notes/2026-12-14-two-primitive-quaternion-norm-shells-read-the-original-fermat-first-digit-through-the-ramified-quadratic-hecke-block.md) satisfies
$$
                             u_p\equiv1\pmod p.                            \tag{1}
$$
In particular the coefficient field on this block is $\mathbf Q_p(\sqrt p)$, with full ring of integers $\mathbf Z_p[\sqrt p]$. For the original signed first orbits of both Fermat curves one has the absolutely calibrated reading
$$
       \frac{U_{q,p}}{p}\equiv -S_{q,p^2}^*(Q_p(Na))\pmod p,\qquad
                           q=19,37.                                      \tag{2}
$$
The sign and scale hold also when either reading vanishes. They are obtained from the passive input alone.

## The unscaled passive row

Let $S^0_m$ be the shell at norm $m$ on the maximal order $\mathcal O_K+\mathcal O_K J$ weighted by the passive conductor-$27$ matrix coefficient at $3$. Its mass at $m=1$ is one: use maximal left-unit classes without an active ring-class divisor and the normalization $\ell(v)=1$. At $(m,3)=1$ it satisfies
$$
                           S^0_m(1)=a_m(f_0).                             \tag{3}
$$
Indeed in the scalar definite space the passive vector spans the line of $f_0$; the full integral norm-$m$ Hecke correspondence, with all its elementary-divisor types, has eigenvalue $a_m(f_0)$ in weight two. This convention includes the central scalar at $p^2$. Equivalently the $p^2$ norm shell comprises the spherical distance-two correspondence and the one central class. Both sides vanish by definition at multiples of three.

Use the [zonal theta construction](../notes/2026-12-14-a-single-integral-weight-twice-the-prime-zonal-theta-series-has-the-full-original-fermat-form-as-its-katz-derivative.md) with the passive marked point at both ends. For $d=p-1$ the resulting cusp form $H^0$ of weight $2p$, level $27$, has coefficients
$$
              a_m(H^0)=m^{d}\,S^0_m\!\left(P_d(1-2Na/m)\right).
$$
In this formula $a$ is the first coordinate of an integral quaternion of norm $m$, and $P_d$ is the Legendre polynomial with $P_d(1)=1$. The same torus-fixed unit vector at both ends gives this matrix coefficient by the spherical harmonic addition formula. Its degree is even, so the twelve old maximal units preserve the vector. The old finite-type test is the actual passive test of $f_0$. Jacquet--Langlands with the weight $2d+2$ coefficient gives the stated classical cusp form, and $m^d$ converts the unitary good Hecke normalization to the classical one. Here there is no prior division by $p$.

The homogeneous polynomial has coefficients $c_i=(-1)^i\binom{p-1}{i}\binom{p-1+i}{i}$ on $(Na)^i m^{p-1-i}$. Thus $c_0=1$, $c_i\in p\mathbf Z$ for $1\le i\le p-1$, and $c_{p-1}/p\equiv-1\bmod p$. Integrality follows on all shells. Let $A$ be the normalized Hasse invariant. For $p\nmid m$ the reduction of $a_m(H^0)$ equals (3). For $p\mid m$ every term of the homogeneous polynomial is zero mod $p$. At such indices $a_m(f_0)\equiv0\bmod p$ too, by the good Hecke recurrence and $a_p(f_0)=0$. Hence
$$
                       H^0\equiv A^2 f_0\pmod p.                          \tag{4}
$$

## Two coefficients determine the unit

Put $T=T_p$ and use the full integral weight-$2p$ Fourier lattice $V$. Equation (4) gives $T H^0\in pV$, since $T$ acts as $U_p$ on reduced expansions. The full-lattice Cartier identity $(T-T^3)V\bmod p\subset\mathbf F_p A^2 f_0$ from the two-shell theorem can thus be applied to $T H^0/p$. The result is on the marked block; projecting first there and using $T^2=p u_p$ computes it as
$$
                (T^2-T^4)H^0/p\equiv u_p A^2 f_0\pmod p.                \tag{5}
$$
On expansions $T$ agrees with $U_p$ modulo $p^2$. The first coefficient on the left therefore equals $(a_{p^2}(H^0)-a_{p^4}(H^0))/p\bmod p$.

For $m=p^2,p^4$, the homogeneous expansion modulo $p^2$ reduces to its last monomial. On the $p$-primitive quaternions inertness makes both coordinates units since their norms sum to zero modulo $p$. All nonprimitive quaternions are divisible by the rational scalar $p$; its central action is trivial on the old scalar, and division identifies these classes with the full norm-$m/p^2$ shell. It follows that
$$
       \frac{a_m(H^0)}p\equiv
           -\big(a_m(f_0)-a_{m/p^2}(f_0)\big)\pmod p.                   \tag{6}
$$
The three exact coefficients $a_1(f_0),a_{p^2}(f_0),a_{p^4}(f_0)$ are $1,-p,p^2$. Consequently (6) gives one and zero on the respective shells. The first coefficient of (5) proves (1).

Hensel's lemma gives a unique $b_p\in1+p\mathbf Z_p$ with $b_p^2=u_p$. Thus $T/b_p$ squares to $p$ and generates the same full integral quadratic algebra as $T$. Substituting (1) in the [single-sphere formula](../notes/2026-12-14-one-inert-sphere-and-fixed-rational-functions-with-disjoint-divisors-read-both-original-fermat-digits.md) gives (2), and removes the common scalar in the two weight-two Artin product rows as well. The passive unit computes the relative scale; nonvanishing of an active signed sum for infinitely many inert primes remains open.
