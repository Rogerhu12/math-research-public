# Many nonzero cubic Rankin values in one prescribed principal type

**Theorem (proved).** In the setting of [the square-root range theorem](R2119-square-root-range-for-the-actual-ternary-rankin-moment.md) or the positive complementary branch of [its binary-switch extension](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md), write $R=3,6$ respectively, $C$ for the auxiliary conductor product in that theorem (thus $C_x$ for the binary switch), and $\varrho$ for the respective actual Artin representation. Assume the same positive sign and local regularity hypotheses, with $C\le p^{1/2-\delta}$ for fixed $\delta>0$. For **each** admitted principal character $\alpha$ at $p$, the number of distinct normalized complex weight-two newforms $g$ of level $R^2p^2$, trivial character, with the prescribed local types and $L(g\otimes\varrho,1)\ne0$, is
$$
                  \gg_{\delta,\epsilon} p^{1/4-\epsilon}C^{-1/2}
$$
for every $\epsilon>0$. This lower bound still holds on identifying the quadratic-twist pairs under $\chi=\chi_{-3}$. We count complex systems, with no identification under arbitrary coefficient conjugation. The non-CM assertions used in [the ternary height test](R2119-the-actual-ternary-integrality-and-height-test-through-square-root-support.md) and [the binary switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md) apply unchanged. For the plain case [R2070 §8](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md) already gives stronger height estimates by using a suitable type. The present claim concerns every individual indicated type and the rank on specified Hecke rows.

## 1. The moving seed and its spectral weights

Use the Poincaré series of the square-root range theorem and [the prescribed-type theorem](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md) with $M=p$, $\omega=\alpha^{-2}$. Take $u\equiv1\bmod R$, $(u,6pC)=1$ and $u\le p^{1/2}/C$. Use the seed $e(uz/R)v_1$. Its contracted scalar coefficients, before the $\alpha$ twist, are
$$
 A_m^{[u]}=\mathbf1_{m=u}-2\pi\sqrt{m/u}
       \sum_{p\mid c}c^{-1}J_1(4\pi\sqrt{um}/(Rc))K_c(u,m).
$$
Throughout, $c>0$. In the lifted formula for $K_c$, the change is from $e_Q(t+m/t)$ to $e_Q(ut+m/t)$, where $Q=Rc$. This is the ordinary weight-two Poincaré coefficient formula with its input frequency changed. Equivalently in the unfolded Fourier integral the reciprocal exponential has parameter $u$ and the linear exponential parameter $m$, giving the prefactor $\sqrt{m/u}$ and the product $um$ in the Bessel argument. Weight-two convergence for each fixed $u$ follows by the same argument, with a bounded extra factor depending on $u$ in the Kloosterman estimate.

We recall the spectral normalization, which will matter when comparing different $u$. Let $\mathcal M(u)$ be the primitive central Rankin functional on this series after the $\alpha$ twist, multiplied by $\sqrt u\,\alpha(u)^{-1}$. Then
$$
 \mathcal M(u)=\sum_g w_g\,\lambda_g(u)L(g\otimes\varrho,1),
 \qquad \lambda_g(u)=a_u(g)/\sqrt u,                              \tag{1}
$$
where $w_g$ are independent of $u$ and one may sum over a single representative of each $\chi$-twist pair, including singleton pairs.

Here are details avoiding any multiplicity assumption for the restriction to the finite special linear group. The order-four cuspidal type at three factors through $S_4/V_4$ on the standard two-dimensional representation. Its restriction to $\mathrm{SL}_2(\mathbf F_3)$ splits into the two distinct additive lines since $A_4/V_4=C_3$. At two the optional sign is one-dimensional. Thus the $v_1$ line is stable under all of $\Gamma_0(p)$. The series lies on this line. Scalar contraction and the variable change $z\mapsto Rz$ identify the corresponding space with a scalar subspace of level $pR^2$ and character $\omega$, up to one constant on Petersson norms independent of $u$. Indeed the subgroup diagonal modulo $R$ conjugates to $\Gamma_0(pR^2)$, the local characters are trivial on the determinant-one diagonal groups for $R=3,6$, and the index change is fixed. The scalar series are supported on $m\equiv1\bmod R$.

By the prescribed-type construction this subspace is contained in the span of the specified pre-twist newforms $f$. Conversely for each such $f$, projecting onto $m\equiv1\bmod R$ gives a member of this subspace. Before scaling, this is exactly projection of its split-diagonal vector to the additive line by the finite upper translations. The possible quadratic determinant twist at three is trivial on the special linear group. In the scalar expansion the projection is $(f+f\otimes\chi)/2$, since the bad coefficients at primes of $R$ vanish and the twist at three preserves the type and conductor. These projections span the subspace, by applying the same projection to its whole containing span. Distinct twist orbits give orthogonal vectors by newform orthogonality. Their $u$-th coefficients are $a_u(f)$. Unfolding against the seed gives the conjugate coefficient times a common constant divided by $u$ in the spectral expansion, since the height integral is $\int_0^\infty e^{-4\pi uy/R}dy=R/(4\pi u)$. The same unfolding follows by the weight-two convergence regularization. The central functional agrees on both members of a pair after twisting, since $\varrho\otimes\chi\simeq\varrho$. Finally $\overline{a_u(f)}=\alpha(u)a_u(g)$ for $g=f\otimes\alpha$ by reality of the trivial-character coefficients. These facts prove (1).

## 2. A uniform twisted first moment

Let $b_m$ be the coefficients of the Artin theta series at indices prime to $6pC$, equal at these indices to the ideal sum of the cubic character times the optional rational quadratic twist. Let $D_0$ be the limiting seed-one diagonal term of the relevant first moment, including the fixed local factor at two, if any. Thus $D_0\gg1/\log\log(3pC)$, with a positive absolute constant. We claim uniformly in the indicated range
$$
 \mathcal M(u)=D_0\frac{b_u}{\sqrt u}
              +O_\epsilon\bigl(p^\epsilon \sqrt u\,C/\sqrt p\bigr). \tag{2}
$$
The diagonal before taking the limit is the same smoothed Dirichlet sum as for $u=1$, multiplied by $b_u/\sqrt u$, with $X\asymp p^2C^2$ replaced by $X/u$. Partial summation using the omitted-prime character sum gives error $\ll_\epsilon(puC)^\epsilon |b_u|u^{-1/2}(u/X)^{1/4}$, which suffices since $|b_u|\le\tau(u)$. In the binary branch the weights $(-1/2)^j$ and scales $X/4^j$ preserve this estimate by absolute summation.

For the off-diagonal we give the changes to the square-root estimate explicitly. Use $m\asymp M$, $\tau=\sqrt M/p$, $v=\sqrt u$, $Q=pk=Rc$ and first $p\nmid k$. The factor $\sqrt u$ in the definition of $\mathcal M$ cancels the input prefactor $1/\sqrt u$. The continuous radial transform now has bound
$$
 \ll_A M\min(v\tau/k,k/(v\tau))\,(1+|\xi|/L)^{-A},
 \qquad L=v+k/\tau,                                               \tag{3}
$$
in the dual coordinate $\xi$ in units $1/Q$. Indeed for $v\tau/k\le1$ use the small-argument estimate for $J_1$ and its rescaled derivatives. For $v\tau/k>1$ the radial integral contains $J_1$ and the angular $J_0$. When their arguments are comparable, their product is $O(k/(v\tau))$ by the usual Bessel bounds. Away from that range, integrating the oscillatory Bessel expansion on the smooth rescaled annulus gives arbitrary inverse powers of the larger argument, with the bounded-argument factor left in the amplitude if necessary. This proves (3) with fixed rescaling constants. The central weights and dyadic cutoffs have uniformly bounded logarithmic derivatives.

At $p$ the changed coefficient of $t$ is still a unit, hence the conic bound and the exceptional zero-frequency bound are unchanged. Away from $p$, all gcd estimates have a changed target residue which need not be a unit. The weighted estimate uses only the number of integers in a residue class. For clarity, let $B\asymp C$ be the Fourier period away from $p$, $s=(B,k)$, and put
$$
             H=(Bh-Qb)/s\in\mathcal O_F^\vee,
$$
where $h$ is the Poisson variable and $b$ the finite Fourier label. Thus $\xi=sH/B$. The absolute finite Fourier coefficient is $\ll1/C$ by the same primitive character calculation as for seed one. Each $H$ occurs at most $s^2$ times. The gcd from completion is bounded, up to absolute local factors, by $s$ times a gcd modulo $k/s$ with a prescribed residue for $3N H$, since $B/s$ is a unit modulo $k/s$. At the fixed ramified place one may absorb a bounded loss from the different. The complete global zero $H=0$ still cancels by the norm-one change of variable in the original periodic integrand, which fixes both terms of the exponential. For $H\ne0$, $3N H$ is a positive integer with divisor-bounded multiplicity. Summing the gcd over $|\xi|\ll L$ thus costs, apart from $p^\epsilon$ on polynomial ranges,
$$
     \frac{s^3}{C}\left((CL/s)^2+k/s\right)
                   =sCL^2+s^2 k/C .                             \tag{4}
$$
Indeed for each divisor $a\mid k/s$ the number of possible positive integers in the required residue is $O(1+(CL/s)^2/a)$ even for a nonunit residue. The corresponding exceptional-frequency estimate when $p\mid H$, $H\ne0$, replaces $L^2$ by $L^2/p^2$ since $p\nmid k$. All assertions apply to successive enlarged boxes by (3).

Including the complete sums, the Poisson normalization and the remaining $1/(c\sqrt M)$, the ordinary contribution for one $k$ is consequently
$$
 \ll_\epsilon p^\epsilon
 \frac{\tau}{\sqrt p\, k^2}\min(v\tau/k,k/(v\tau))
                 \left(sCL^2+s^2k/C\right)
 \ll_\epsilon\frac{p^\epsilon}{\sqrt p\,k}
                        \left(vsC+s^2\tau/C\right).
$$
Here one splits at $k=v\tau$ for the first term and uses the minimum $\le1$ for the second. For $k\le p^{10}$, divisor expansion gives $\sum s/k\ll_\epsilon p^\epsilon$ and $\sum s^2/k\ll_\epsilon Cp^\epsilon$. As $\tau\le Cp^{\epsilon'}$ after the usual rapid-decay truncation, this gives the claimed error.

For $p\mid H$ the extra factor is at most $\sqrt p$. The first term of (4) simultaneously saves $p^2$. In the second term the lattice is empty unless $CL/s\gg p^{1-\epsilon'}$ after including a cutoff $p^{\epsilon'}$ in (3). Since $Cv\le p^{1/2}$, this requires $k\gg ps\tau/(Cp^{\epsilon'})$. Hence the minimum in (3) is at most $vCp^{\epsilon'}/(ps)$ and the exceptional second term costs at most $p^{O(\epsilon')}vs\tau/(pk)$, up to divisor losses. All negligible tails here can be discarded uniformly by taking the decay order in (3) sufficiently large after fixing $\epsilon'>0$.

At $p^2\mid c$ the same pointwise estimate as in the seed-one argument applies, with an extra factor at most $\sqrt u$ by the ordinary Kloosterman gcd bound, since $p\nmid u$ and all indices at $p$ are units. The small-argument Bessel majorant supplies another $\sqrt u$. The total is $\ll_\epsilon p^\epsilon u C^2/p$, within (2). The tail $c>p^{10}$ for $p\parallel c$ is negligible by the same estimate with the convergent tail extracted, e.g. the saving $p^{-10/4}$ from removing $c^{-1/4}$ leaves the convergent sum $\ll_\epsilon p^{-5/4+\epsilon}$ before multiplication by $uX$. This is $\ll_\epsilon p^{-7/4+\epsilon}u C^2$, within the claimed error. The sums over dyadic ranges and the central $d^{-1}$ weights cost only logarithms, and the additional binary weights are absolutely summable. Choosing the preliminary epsilons sufficiently small proves (2).

## 3. Inert-prime Gram matrix

Take $0<\kappa<\delta/2$ and $Y=p^{1/4-\kappa}C^{-1/2}$. Let $\mathcal I$ be the odd rational primes $i\le Y$ inert in $F=\mathbf Q(\sqrt{-3})$, excluding divisors of $6pC$. The prime number theorem in the fixed progression and omission of $O(\log p)$ primes give $|\mathcal I|\gg_\kappa Y/\log Y$ for sufficiently large $p$ in terms of $\delta,\kappa$. For $i,j\in\mathcal I$ we have $ij\equiv1\bmod R$, $b_{ij}=0$ for $i\ne j$, and $b_{i^2}=1$ from the sole ideal $(i)$, unchanged by a quadratic twist. By the unramified Hecke relation the matrix
$$
                 \left(\mathcal M(ij)+\mathbf1_{i=j}\mathcal M(1)\right)_{i,j\in\mathcal I}
$$
is a sum of rank-one matrices indexed by the nonvanishing systems in (1), with vectors $(\lambda_g(i))_{i\in\mathcal I}$. On the other hand (2) makes it diagonal with entries $D_0(1+1/i)$ up to an error matrix of maximum absolute row sum $\ll_\epsilon p^\epsilon Y^2 C/\sqrt p$. This is $o(D_0)$ for $\epsilon<2\kappa$, so the matrix is invertible. No positivity of the central values or spectral weights is needed. This proves the assertion after taking $\kappa$ small enough. It also shows that the vectors of inert-prime eigenvalues of the nonvanishing forms span the entire indicated coordinate space.
