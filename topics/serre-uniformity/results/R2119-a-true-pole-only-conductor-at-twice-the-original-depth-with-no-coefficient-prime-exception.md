# A true-pole-only conductor at twice the original depth with no coefficient-prime exception

**Theorem (proved).** Suppose $E/\mathbf Q$ is non-CM, $p>37$, the actual normalizer depth is at least $n\ge1$, and $J=j(E)\notin\mathbf Z$. Let $K$ be the actual Cartan field with absolute discriminant $D$ and class number $h_K$. Suppose two ramifies in $K$. Write $\delta$ for the sign of the action on $E[2]$. On inertia over $K$ at two suppose this sign equals the order-at-most-two character obtained by cubing the projective rotation on $E[p]$ (identify its possible nonidentity value with $-1$).

For every true pole $q$ put $d_q=-v_q(J)$ and $s_q=v_p(d_q)$. Define
$$
          k=\min\big(2n-1,\min_q s_q\big),\qquad
          C=\prod_{q:\ d_q\ {\rm odd}\ \text{or}\ s_q<2n}q .
$$
Then, for every $\epsilon>0$,
$$
       1\ll_\epsilon (DC)^\epsilon h_K\sqrt D
                    \left(p^{-n}+\frac{C}{p^{2n+k}}\right).        \tag{1}
$$
In particular for any fixed $\xi>0$ and $D\le p^{(1-\xi)n}$ one has, as $p^n\to\infty$,
$$
                            DC\ge p^{(2n+k)(1-o(1))}.              \tag{2}
$$
If all pole orders are divisible by $p^{2n}$ this gives the exponent $4n-1$ up to the indicated relative error on the radical of the **odd** pole orders, with no additive primes in the conductor. In that case $C=1$ if all orders are even. One can apply the result independently at every smaller attained depth, with its own cutoff. No restriction at $p$ beyond the original normalizer hypothesis is imposed.

## 1. An angular quotient for all the allowable variations

Put $m=p^n$, $L=m^2$, and $r=p^k$. By [the doubled-depth construction](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md) the projective diagonal coefficient is a homomorphism
$$
                A:G_K\to T_L=(O/LO)^\times/(\mathbf Z/L)^\times .
$$
It is trivial on rational idèles by transfer. Identify $O$ with $\mathcal O_{K,p}$ in the orientation of [R2118 at twice the depth](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) and use geometric Artin for idèlic units. In this convention
$$
                 A_p(z)=[z]\,\epsilon_p(z)\quad(z\in O^\times)
$$
with $\epsilon_p$ of exponent dividing six: the linear correction has order dividing twelve and its sixth power is scalar. We use the same convention for every character. Simultaneous inversion under the other convention does not affect the central values.

Project $A$ first to $T_r$ and then modulo $T_r[6]$. The result $\Xi$ is unramified outside $p$. Indeed every potentially good inertia element away from $p$ has order dividing twelve before taking the projective character, with sixth power scalar. At true poles the diagonal coefficient is scalar modulo $p^{s_q}$ up to the precision $L$, by the Tate transvection with scalar twist. At $p$ on units $\Xi$ is exactly the natural projection. Thus $|T_r[6]|\le6$ is sufficient, uniformly across all ordinary classes. The cutoff $2n-1$ ensures that twisting a primitive character of $T_L$ by these variations always preserves primitivity.

## 2. The sign and the actual conductor

Choose a faithful complex character $\lambda_*$ of the cyclic group $T_L$ and put
$$
                   \lambda_0=\lambda_*^3,\qquad
                   \theta_0=\lambda_0(A)\,\delta|_{G_K}.
$$
The residual sign computation of [the binary ring-class test, §1](R2119-the-complete-binary-ring-class-test-and-the-single-dyadic-sign.md) applies at all odd potentially good places away from $p$. Indeed the finite inertia in $G_K$ injects under reduction on the original $p$-torsion after removing the kernel of potential good reduction. A projective element of order three is killed by cubing, and one of order two comes from order four and acts as a transposition on $E[2]$. Thus the two signs cancel, including at three. The same cancellation at two is our hypothesis.

At $p$ write $d=v_p(\Delta_{\min})$. By [R294, (294.4)–(294.5)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) and the exact Teichmüller correction of R2118, $\lambda_*^3(\epsilon_p)$ is trivial for even $d$ and the tame quadratic for odd $d$. In the latter case $d=3,9$, the linear correction has order four, and $p\equiv3\bmod4$ since the supersingular reduction has $j=1728$. Thus its image modulo scalars has order two and is detected by $\lambda_*^3$. The sign $\delta$ cuts out the squareclass of the discriminant, so has this same restriction on inertia at the unramified quadratic place. Hence $\theta_{0,p}$ on units is exactly $\lambda_0$ even there.

Finally at every true pole $q$ the binary character on inertia is nontrivial exactly for $d_q$ odd, and the projective diagonal term after applying $\lambda_0$ has order $p^{\max(0,2n-s_q)}$. The former statement uses the Tate action on $E[2]$ and the fact that $K$ is unramified there. The latter follows from primitivity on the wild part and the doubled-depth theorem. The orders are coprime and both characters are tame at $q$, so each prime in the union contributes exactly exponent one to the ring conductor. This proves that the prime-to-$2p$ conductor is precisely $C$.

## 3. Simultaneous zeros and the inequality

For each character $\eta$ of $T_r/T_r[6]$, the actual character for $\lambda_0\eta$ and the binary sign is exactly $\theta_0(\eta\circ\Xi)$. Its $p$-unit order is divisible by $p^{2n-1}$, so its square has order greater than two. By [simultaneous central zeros](R2119-simultaneous-central-zeros-at-every-matched-wild-supercuspidal-system.md) every matched form at $4L^2$ has zero central value for its indicated character. Apply the ramified case of [wild toric nonvanishing](R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line.md) to obtain (1).

For (2), suppose $DC\le p^{(2n+k)(1-\delta')}$ with fixed $\delta'>0$. The class number bound $h_K\ll\sqrt D\log(2D)$ and $2n+k<4n$ make both terms on the right of (1) tend to zero after taking $\epsilon$ sufficiently small in terms of $\xi,\delta'$. This proves the assertion. The inequality is a necessary condition. In particular for nonprincipal fields the [many trace planes bound](R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md) already places the discriminant outside the small-discriminant range asymptotically.
