# R40. Two consecutive possible valuations for a complete quartic sum on each original Robert derivative

**Status: proved intermediate result. The original simultaneous usual Tate–Shafarevich problem remains open.**

Let $K=\mathbf Q(i)$, $p=\pi\bar\pi\equiv5\bmod8$ be a sufficiently large good study prime, $\pi$ primary and connected at the designated embedding, and $m=p-1$. Use exactly the marked functions $f_d=\partial\log R_d$ for $d=137,219$, the common invariant derivative, $T=\iota(\xi-1)$ generating $E_1[\pi]$, $\xi$ a primitive $p$th root, and the ordinary period $\Omega$ and measure $\mu_d$ of [053b R6](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Set $\chi(a)=(a/\pi)_4=\omega(a)^{m/4}$ with $\mu_4\subset K$ and the indicated $\pi$-adic reduction. For $e=1,3$ put
$$
 S_{d,e}=\sum_{a\in\mathbf F_p^\times}\chi(a)^e(\partial f_d)([a]T).
$$
One has
$$
 v_\pi(S_{d,1})\in\{3/4,7/4\},\qquad
 v_\pi(S_{d,3})\in\{1/4,5/4\}.                                      \tag{1}
$$
In either case the larger option forces $S_{d,e}$ to be a unit at every place over the opposite Gaussian prime $\bar\pi$. Formula (1) is a bound on the entire sum for each original $d$.

**Nonvanishing.** The function $f_d$ is even. Since $m/4$ is odd, $\chi^e(-1)=-1$. The two orientations in 053b R6 (6),(7) therefore still add with the derivative of order one. More explicitly $v=y/x=-U(P)-U(T_0-P)$ in that source, with the complete old markings paired by $P_b\mapsto T_0-P_b$, and $a\mapsto-a$ supplies a second minus sign to the differentiated second term. At a complex embedding with lattice $\beta O_K$ write $T=\beta u/\pi$. The same CRT on $d\bar\lambda,\pi$ as there (with $\lambda=(1+i)^3$) gives
$$
 S_{d,e}=4(d\bar\lambda\pi/\beta)^2 (p/d)\chi(d\bar\lambda u)^{-e}
                  L^{(2d\pi)}(1,\eta),\qquad
 \eta((b))=(Nb/d)\chi(b\bmod\pi)^e\,\bar b/b
$$
on the unique primary generator $b$. In the original $\chi$ convention this is the $j=1$ formula with just the finite character replaced. To justify the boundary interpretation, continue the differentiated $K_1(P,0,s)$ identity of 053b R6 to $s=1$ after making the CRT in its absolute convergence domain. Both $\eta,\eta^2$ have nontrivial infinite angular component, and their $L$-functions are holomorphic at one. Equivalently, decomposing their Dirichlet series into fixed-conductor residue classes gives finite sums of the positive-index continued $K_2,K_4$ exactly as in the cited boundary proof (the finite character only changes the coefficients). For $\sigma>1$ the nonnegative trigonometric polynomial $3+4\cos x+\cos2x$ gives
$$
 \zeta_K^{(2d\pi)}(\sigma)^3 |L^{(2d\pi)}(\sigma,\eta)|^4
                 |L^{(2d\pi)}(\sigma,\eta^2)|\ge1 .
$$
The simple pole of the first zeta excludes a zero of $L^{(2d\pi)}(1,\eta)$. Reindexing the order-four subgroup gives the exact sector
$$
 \tfrac14\sum_{\epsilon\in\mu_4}\chi(\epsilon)^e
                       (\partial f_d)([\epsilon]P)
  =\tfrac12\partial\!\left(f_d(P)+\frac{\chi(i)^e}{i} f_d([i]P)\right).
$$
For $e=1$ the sign is plus at $p=5\bmod16$ and minus at $p=13\bmod16$, with the signs exchanged for $e=3$. This identity uses the derivative of the composite on the right.

**Uniform integrality and descent.** All actual poles of $\partial f_d$ belong to the fixed finite old group and have order at most two. The origin is regular. Over $K$ the level-$\bar\lambda$ marks on $E_1$ are rational. An automorphism over $K$ acts on the old torsion by a Gaussian unit at its finite modulus, congruent to one at the dyadic part. It carries the old Jacobi weights to themselves times the single old sign $(Ns/d)$ for its finite multiplier $s$. See also [this session R39, final paragraph](R39-a-nonzero-two-character-katz-determinant-and-three-local-orders.md). It preserves $\partial$ and $\mu_4$, and on $E_1[\pi]$ acts by a scalar $u_\sigma\in\mathbf F_p^\times$. Consequently $\sigma S_{d,e}=(Ns/d)\chi(u_\sigma)^{-e}S_{d,e}$, so $S_{d,e}^4\in K$.

A fixed integer $D_d\ge1$ makes every $D_d S_{d,e}$ integral. One may pass to a fixed coefficient extension with all old marks and good reduction at the potential-good dyadic place. The fixed rational functions $\partial f_d$ have only fixed vertical denominator contributions in good models, removable by $D_d$. Away from residue characteristic $p$, a nonzero $p$-division argument reduces to order $p$ and is disjoint from the reductions of the fixed bounded-order poles, including at the fixed exceptional places. At residue characteristic $p$, either $T$ reduces to the origin or it has order $p$. All old poles remain distinct there, outside the fixed exceptional primes, and the origin is regular. This proves the assertion at all finite places, including primes dividing $2d$. At $\bar\pi$ the $E_1[\pi]$ points are étale over the unramified local field, and the fixed old marks are unramified for large $p$. Hence $v_{\bar\pi}(S_{d,e})\in\mathbf Z_{\ge0}$ at every extension of this opposite valuation.

**Archimedean bound and the tame fractional part.** At every complex embedding the $E_1[\pi]$ points (or their conjugate subgroup) form a rotated square mesh of spacing $|\beta|/\sqrt p$ in the fixed torus. Each old pole lies in the mesh of denominator $C\pi$ for a fixed integer $C$, and does not coincide with a term. The smallest pole distance is $\gg_d p^{-1/2}$. A shell of radii $k/\sqrt p$ and $(k+1)/\sqrt p$ contains $O_d(k+1)$ points by disjoint packing with disks of radius comparable to $p^{-1/2}$. A pole of order two contributes in absolute value $O_d(p/(1+k)^2)$ there, after treating the initial shell by the minimum distance. Summing up to $O_d(\sqrt p)$ proves $|S_{d,e}|\ll_d p\log p$, without cancellation. The nonzero Gaussian integer $(D_d S_{d,e})^4$ has positive rational norm $\ll_d p^8(\log p)^8<p^9$ for sufficiently large $p$. Thus $4v_\pi(S_{d,e})+4v_{\bar\pi}(S_{d,e})\le8$.

Over an unramified local extension containing $\iota$'s coefficients, $\xi-1$ is a uniformizer of the tame first-division extension and inertia sends $T\mapsto[u]T$, $\xi\mapsto\xi^u$. Equivalently the computation uses the ordinary height-one formal group after unramified base change. For a nonzero element of uniformizer order $b$, the reduction of $\sigma_u(S)/S$ is $u^b$: factor out the uniformizer and use inertia triviality on residue units. The old sign is trivial on inertia. Therefore $b\equiv-em/4\bmod m$. Together with integrality and the norm bound this proves (1) and its opposite-unit assertion.

**Precise original Fourier coefficient and branch.** Write $k=m-em/4$ and $\mathcal G_e=\sum_{a\ne0}\chi(a)^{-e}\xi^{-a}$. Binomial expansion of $\xi^{-a}$ gives $v_\pi(\mathcal G_e)=em/(4m)=e/4$, since the first nonzero tame power is $em/4$. The disk indicator used in 053b R6 consequently identifies
$$
 \Omega\mathcal G_e S_{d,e}/p
   =\int_{\mathbf Z_p^\times}x\,\chi(\bar x)^{-e}\,d\mu_d
   =\int_{\mathbf Z_p^\times}\langle x\rangle\omega(\bar x)^{1-em/4}\,d\mu_d
$$
with valuation zero or one. The first-division jet in [R36 (7)](R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md), applied to $\partial f_d$, gives
$$
 S_{d,e}\equiv-\Omega^k\frac{\partial^{k+1}f_d(0)}{k!}(\xi-1)^k
            \pmod{(\xi-1)^{k+1}}.
$$
Here only an integral finite jet is used. Namely, expand $(\partial f_d)\circ\iota(X)$ through degree $k<p-1$ and then put $X=(1+Z)^a-1$. Modulo $p$, the coefficient of $Z^r$ is a polynomial in $a$ of degree at most $r$; its weighted sum against $\chi(a)^e$ vanishes for $r<k$. At $r=k$ only its top coefficient survives, with weighted sum $-1$. This top coefficient is $\Omega^k\partial^{k+1}f_d(0)/k!$, as follows by using the formal identity with $\Omega\log(1+X)$ only through degree $k$. All tails are integral and $p$ has $(\xi-1)$-order $m>k$, so evaluation at $\xi-1$ gives the displayed congruence. No infinite logarithm is evaluated at a nonzero torsion point.

For large $p$, $k+2\le p-1$. The lower option in (1) is equivalent to this actual Taylor coefficient being a unit. For $p=5\bmod16$ take $e=1$, and for $p=13\bmod16$ take $e=3$. Then $k+1$ is a multiple of four in the range $4,\ldots,p-5$ for all sufficiently large $p$, and that coefficient occurs in the marked $H$ of R36 (1). Neither conclusion selects the lower option across primes. On precisely the two choices giving a marked $H$ mode, the branch has exact order $n=m/4$. In the first case $n=1\bmod4$ and $\gcd(4n,1-n)=\gcd(4,1-n)=4$, since $\gcd(n,1-n)=1$. In the second $n=3\bmod4$ and $\gcd(4n,1-3n)=\gcd(4,1-3n)=4$. On the other choices the analogous gcd is two, giving order $2n$. All these branches are nontrivial for large $p$. Thus this does not establish nonvanishing of the complete weighted trace in R36 (5) or finiteness of either original usual primary group.
