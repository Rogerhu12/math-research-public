# A single rational three-term CM reference attaining the native disk bound on the original target

Let $U=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ be the fixed physical sections on $E_1$, with $V(0)=1$, and $R_n=h_n(U)/h_n(V)$. For a fixed $90\mid L$ let $J_m^V(L)$ be the sum of numerator ideals of the nonzero admissible minors of $R_{L(x+y)}/(x+y)^2$, $x+y\ge2m$. Fix the usual finite normalization set $S$ and the common finite set $\mathcal P(L)$ of possible supporting rational primes outside $S$, including all native primes $p-\chi_K(p)\mid L$, from [the fixed support theorem](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md).

There is one additional reference $V_*$ for this stride, independent of $m$, with the following construction on the same target. Take $u\in K^1$, $s\in\mathcal O_K[1/2]$, $s+\bar s=1$, and set in the reduced additive frame
$$
 V_*(z)=(1-s)^2V(u^{-1}z)+2s(1-s)V(z)+s^2V(uz).                  \tag{1}
$$
These are three actual CM pullbacks on a common raised line. Clearing the CM denominator by a fixed integer $M$ makes the three maps have the same norm $M^2$. The target is then pulled back by $[M]$ as well, so the ratio of jets is unchanged by the common raise. Write
$$
 D(n)=u^{-n}(1-s+s u^n)^2
      =\operatorname N_{K/\mathbf Q}(1-s+s u^n).
$$
Then $V_*(0)=1$ and $h_n(V_*)=D(n)h_n(V)$. Each jet multiplier is rational; this introduces no new coefficient field. We can arrange that $D(n)$ is nonzero for all positive integers. Use the additional ratio $h_n(U)/h_n(V_*)$ to form $J_m^{V_*}(L)$, with the same tail and the same admissible lists. Define the sum of **these two** numerator ideals
$$
                        I_m(L)=J_m^V(L)+J_m^{V_*}(L).              \tag{2}
$$
At every nonnative good prime and every coefficient place there, $vI_m(L)=0$ in every size. At a native place carrying the original bounded physical measure $\mu$ of transform $F$, the conclusions are as follows, with $v(p)=1$ and $\tau=1+v_pL$. A simple native zero gives $vI_m(L)=0$ in every size. In the double-or-higher case, let $h$ be the first positive depth on which some disk of $\mathbf Z_p$ has nonzero mass or first moment for $\mu$; put $d=p^{h-1}$. Then
$$
           \lim_{m\to\infty}\frac{vI_m(L)}{m^2}
                       =\tau+\frac{v_p(d!)}d.                       \tag{3}
$$
In fact $V_*$ alone attains (3). This gives the bound on all large sizes without assuming a fraction of active parents for the initial pair. At every such native place the new transform has the **same first derivative** as $F$. The construction changes only the reference and uses no additive correction to the sequence of jet ratios.

## The normalized resolvent on native disks

Put $\delta^2=-3$. Choose $u=(t+\delta)/(t-\delta)$ with $t\in\mathbf Z$. At each native rational $p\in\mathcal P(L)$ prescribe $v_p(t)=1$. Thus $u$ is a unit of norm one and its principal logarithm has valuation exactly one, at both places in the split case. If $g_p$ is the marked generator of the ordinary principal units or the inert principal norm-one units, then $b=\log\langle u\rangle/\log g_p\in\mathbf Z_p^\times$. This remains a unit for either common orientation. On the native weight grid, (1) gives exactly the following multiplier of $F$ in the bounded group algebra with $X=1+T$:
$$
                         H_s(X)=\frac{X^b}{(1+s(X^b-1))^2}.
                                                                    \tag{4}
$$
Indeed the weight-$n$ evaluation of $X^b$ is $u^n$ whenever $p-\chi_K(p)\mid n$. In the split case the same formula multiplies the analytic unit-part ratio, with the original ordinary Euler quotient on the positive integer values. One can also see this directly by pushing the two unit measures under the unit homotheties $u,u^{-1}$ on the disk. They commute with the original Euler homothety. All parameters $s$ used below are integral at $p$ and (4) is an integral Iwasawa unit of augmentation one. Thus $FH_s$ has the same zero order and the same mass-zero first derivative as $F$.

For any discrete quotient $\mathbf Z/p^j$ encode the disk masses as an element of its group algebra in characteristic zero. The disk first moments are encoded in the same way by using $X\,d/dX$ before reducing to the quotient. The latter derivation is applied **before** projection. Masses of a convolution multiply in the finite quotient. The first moments obey the product rule with the original masses. Since (4) is invertible, the simultaneous vanishing of all masses and first moments at a level is preserved in both directions. Hence the minimal $h$ is identical for the two ratios.

At this $h$ consider the rational function of $s$ given by $H_s$ in the finite group ring after scalar extension to the coefficient field. Its values span that entire ring. In detail its expansion at $s=0$ has coefficient
$$
                   (-1)^j(j+1) X^b(X^b-1)^j
$$
in degree $j$. The first $p^h$ of these form a basis: $b$ is prime to $p$, the powers of $X^b$ through degree $p^h-1$ form a basis, and the change to powers of $X^b-1$ is triangular. If a linear form kills the rational function identically, it kills this basis. For any nonzero finite vector $M$, each single coordinate of $M H_s$ is therefore a nonzero rational function of $s$, since multiplication of $M$ by suitable group elements brings a nonzero coordinate to that position. If the original level-$h$ mass vector is nonzero, exclude the finitely many parameter zeros to make **every** child mass nonzero. If all masses are zero, use the nonzero first-moment vector: the other term in its product rule vanishes identically at this level, and the same exclusion works. The marked parameters $s=(1+\delta l)/2$, $l\in\mathbf Z$, form an infinite set even on any nonempty integer congruence class for $l$. One parameter works for every one of the finitely many native coefficient places where the comparison is imposed.

Every parent modulo $d$ is now active. The [simultaneous active disk estimate, (1), and its native lower bound](2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) give (3) on the physical $V_*$ grid. Their proof needs a bounded ratio with double zero, the disk masses and first moments just computed, and the analytic-grid comparison. At ordinary $p$, (4) is integral on the full native disk and the original positive integer Euler factors approach one at rate $p^{-L(x+y)}$ in norm, so the same tail comparison applies. At inert $p$ it is exact. The lower bound $\tau+v_p(d!)/d$ applies also to the initial pair even without all parents active. Taking the lesser valuation in (2) therefore leaves (3) unchanged. The original simple-zero anti-diagonal proof already removes a native good prime from (2) in every size.

## Choosing a single reference for the nonnative places as well

It suffices to handle nonnative rational primes $q$ in $\mathcal P(L)$: outside this finite set the first summand in (2) already has exponent zero. Put $r=q-\chi_K(q)$ and $a=v_qL$. Select the local unit $u$ to have primitive norm-one tame residue and principal logarithm of valuation one at $q$. Such a unit exists in the split and inert quadratic étale algebras. Its reduction differs from one. Cayley inversion $t=\delta(u+1)/(u-1)$ yields a rational $q$-adic integer, since conjugation in the quadratic algebra sends $u$ to $u^{-1}$. A congruence modulo $q^2$ realizes the two required properties. The Chinese remainder theorem imposes these conditions and the native ones above on the same integer $t$. One may add an auxiliary congruence to ensure $u$ is not a root of unity if the lists of test primes are empty.

At nonnative $q$ use the class $k\equiv1\bmod r/\gcd(L,r)$; then $\overline{u}^{\,L}\ne1$. On this angular component the appropriate $q$-adic unit depending on the weight $k$ is
$$
                       U_q(k)=\omega(u)^L\langle u\rangle^{Lk}.
$$
It is an analytic bijection from $\mathbf Z_q$ onto one open coset of the norm-one group of logarithmic depth $a+1$ (a closed residue ball). Indeed $v_q(L\log\langle u\rangle)=a+1$ and this element spans the local rank-one logarithm lattice at that depth. At either split place the statement uses the indicated projection to $\mathbf Q_q$, with the reciprocal at the conjugate place. All images have residue different from one.

Choose $s$ so that $v_s=(s-1)/s=-\bar s/s$ lies in this image. For example take the initial local point $s_0=1/(1-u^L)$, of trace one and integral in the quadratic étale algebra. A sufficiently close congruence on the rational parameter $l$ in $s=(1+\delta l)/2$ suffices. Thus there is a unique $k_q\in\mathbf Z_q$ with $U_q(k_q)=v_s$. As $l$ varies in such a congruence, the resulting $k_q$ values are distinct, because $s\mapsto(s-1)/s$ is injective there. Impose that the original angular numerator and reference are nonzero at $Lk_q$, and that $k_q\ne0$. Each of these conditions excludes finitely many values: the two analytic angular interpolations in [the pole test](2026-12-10-a-meromorphic-pole-test-for-the-support-of-the-unmodified-physical-hankel-numerator.md) have only finitely many zeros on the closed disk and neither is identically zero. For the target the same nonvanishing argument as for the reference uses its nonzero original section, its rotation character and the nonzero spherical Euler multipliers at large positive weights. It works simultaneously at all coefficient places above each $q$. One can alternatively see it by approximating regular true high weights on this same progression. At split conjugate places the equation on the norm-one algebra is the inverse equation on both sides, so imposes the same rational integer parameter condition.

All the congruences on $l$ can be imposed simultaneously. To exclude exact integer zeros of $D(n)$, if necessary choose an additional split prime outside these moduli and outside the finite support of $u$. At one of its places prescribe $1+\delta l=0$ in the residue field, so that $s$ is nonunit there and $\bar s=1-s$ is a unit. Then $v_s$ cannot be an integral power of $u$. Dirichlet's theorem or the ordinary infinitude of split primes supplies such an auxiliary prime. Finally discard the finite list of forbidden integer values from the native resolvents and nonnative disk zeros. This leaves a single allowed $l$ and the single additional reference (1).

At the point $k_q$, $U_q(k)^{-1}(1-s+sU_q(k))^2$ has a double zero, since $L\log\langle u\rangle$ is nonzero and $s$ is a unit. The true new angular ratio divided by $k^2$ has a pole there. The anti-diagonal construction of the pole test gives a negative actual minor in every size, with the same ordinary Euler corrections in the split case. This proves the nonnative assertion for (2).

Both the initial and the new target are the identical physical $U$ with the normalizations just specified. The expansion into three CM maps affects the reference only. The ideal in (2) allows either of two complete matrices for its minors; equation (3) is not an upper bound for the exponent of the original single-reference ideal. Nor does the local construction give a bound uniform in $L$ on the total weighted number of native primes with double zeros. Those remain global arithmetic questions.
