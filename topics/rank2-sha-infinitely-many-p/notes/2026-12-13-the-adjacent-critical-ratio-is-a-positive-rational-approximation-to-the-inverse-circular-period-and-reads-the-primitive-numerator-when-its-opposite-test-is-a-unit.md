# The adjacent critical ratio is a positive rational approximation to the inverse circular period and reads the primitive numerator when its opposite test is a unit

For the original $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$ and each $n\ge7$, $n\equiv1\bmod6$, take $J_{n-1}=\partial^{n-1}G(O)$ and the [opposite coefficient](2026-12-13-two-integral-auxiliary-isogeny-projectors-reach-the-moving-inverse-character-and-identify-its-precise-first-digit-with-the-adjacent-old-hecke-value.md) $b_{n-2}$. Then
$$
 Q_n=\frac{J_{n-1}}{(n-1)f^{n-1}b_{n-2}}
     =\frac{\sqrt3}{2\pi_{\rm real}}\,
       \frac{L(\bar\psi^n,n)}{L(\bar\psi^n,n-1)}
                    \in\mathbf Q_{>0}.                                \tag{1}
$$
Both functions use the original primitive old convention. The varying power of the complex CM period cancels between the two adjacent critical integers of the same Hecke character.

For a prime $\mathfrak l$ over seven put $z=\bar\psi(\mathfrak l)/\sqrt7$. Then
$$
 \frac{2\pi_{\rm real}}{\sqrt3}Q_n
             =1-12\,7^{-n/2}\operatorname{Re}(z^n)+O(13^{-n/2}).      \tag{2}
$$
Among $Q_n,Q_{n+6},Q_{n+12}$ at least one reduced positive denominator is $\gg7^{n/4}$ for all sufficiently large $n$ in the progression.

At every sufficiently large split prime $p$ write $t=v_{\lambda^c}D_\omega(T)$ for the genuine complementary valuation. If $t=0$, then $v_p(Q_p)=v_{\bar\pi}(J_{p-1})\ge2$, the reduced denominator is prime to $p$, and valuation less than four in the numerator implies finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$. In general one has exactly
$$
              v_p(Q_p)=v_{\bar\pi}(J_{p-1})-v_{\bar\pi}(b_{p-2}),
       \qquad v_{\bar\pi}(b_{p-2})=0\ \Longleftrightarrow\ t=0.       \tag{3}
$$

## The old Gauss sign and the common period

Use $\Lambda=\Omega\mathcal O_K$ and $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$. In the exact Fourier formula for $b_r$ the old finite transform at $w=\Omega d$ is $-f t(d)$, including its zero on nonunits, by the [original Gauss sign and primitivity](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Thus
$$
 b_{n-2}=6(n-2)!\frac{\bar\Omega}{A_\Lambda\Omega^{n-1}}
                                                     L(\bar\psi^n,n-1).
$$
Here $\bar d/d^{n-1}=\bar d^n/(d\bar d)^{n-1}$, and $t(d)^n=t(d)$ at the old units. The six generators give identical summands. The original lattice derivative is $J_{n-1}=6(n-1)!f^{n-1}\Omega^{-n}L(\bar\psi^n,n)$. Since $A_\Lambda/|\Omega|^2=\sqrt3/(2\pi_{\rm real})$, their quotient gives (1).

Both algebraic coefficients lie in $K$. This holds directly for $G$. For $b_r$, use the completed zeta as the second-coordinate generator over $K(E)$. For any nonzero $\alpha\in\mathcal O_K$ the function $E_1^*(\alpha X)-\bar\alpha E_1^*(X)$ is $K$-rational by the zeta addition and CM distribution formula. Taking a fixed old isogeny trace and its scalar spectral projector therefore uses only coefficients in $K$. The constant coefficient at $O$ is over $K$ by the old Weierstrass expansions. At the real arguments here the split Euler factors come in conjugate pairs, and the real factors at inert primes are positive because the Euler variables have absolute value $<1$. The ratio is strictly positive and belongs to $K\cap\mathbf R=\mathbf Q$. The [ordinary rank and parity bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md) and the moving opposite-coefficient formula give (3) and the stated primary test.

## The first error and the reduced denominators

For a good prime ideal of norm $q$ put $u=(\bar\psi(\mathfrak q)/\sqrt q)^nq^{-n/2}$. Its contribution to the ratio in (1) is $(1-qu)/(1-u)$. The two norm-seven primes together yield $1-12\,7^{-n/2}\operatorname{Re}(z^n)+O(7^{-n})$. The next possible norm of a good prime ideal is thirteen, since the conductor removes $2,3,5$. Sum the remaining $O(q^{1-n/2})$ by bounding the ideal zeta series at a fixed exponent $>1$ to obtain $O(13^{-n/2})$. This proves (2).

The number $z^6$ is not real. Otherwise $\bar\psi(\mathfrak l)/\psi(\mathfrak l)$ would be a root of unity although its split valuations differ. Put $v=1-7^{-3}z^6$. For every unit complex number $w$, at least one of $|\operatorname{Re}(wv)|,|\operatorname{Re}(wz^6v)|$ exceeds a fixed positive constant: the two real linear functionals are independent. Subtracting consecutive instances of (2), at least one of the two adjacent differences is nonzero for large $n$, while both are $O(7^{-n/2})$. Distinct reduced rationals differ by at least the reciprocal of the product of their denominators. This gives the lower bound without any transcendence estimate. The real approximation alone does not determine the $p$-part of its numerator at $n=p$.
