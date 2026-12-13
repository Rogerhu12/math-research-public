# R2986 — The whole ordinary sextic character packet has at most eight simple surviving components and full opposite Frobenius on both axes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-whole-ordinary-sextic-character-packet-has-at-most-eight-simple-surviving-components-and-full-opposite-frobenius-on-both-axes.md)。以下保留全部证明正文。

# The whole ordinary sextic character packet has at most eight simple surviving components and full opposite Frobenius on both axes

Continue with $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $D_{a,b}$ as in R2978. For every sufficiently large split prime $p$, identify the exponent-six tame characters with $(i,j)\in(\mathbf Z/6)^2$ using powers of the two native sixth-order quotient characters, with conjugation interchanging $i,j$. Let $J_6$ be their joint tame fixed field (the field for the maximal exponent-six quotient). For relative natural density one of these split primes the following assertions hold simultaneously.

* The twenty characters on the two coordinate axes or the two lines $j=i,-i$, counted without duplication, all have zero component in $\operatorname{Cl}(J_6)[p^\infty]$.
* The remaining sixteen characters form four orbits under conjugation and inversion. In each orbit at most one conjugate pair can survive, and each surviving component has order exactly $p$. In particular the entire ordinary $p$-class group of $J_6$ has exponent at most $p$ and rank at most eight.
* All the mixed zero components stay zero in every $D_{a,b}$, and every remaining mixed component is cyclic as a module over the two-dimensional finite wild group ring. There is a fixed union of old ray classes of positive rational prime density, with $p\equiv 13\bmod36$, on which these propagation assertions also hold for all pure nontrivial characters. The trivial tame character at wild depth is left unrestricted.

The class-length estimate underlying the second assertion holds outside $O_\nu(X^\nu)$ exceptions for any $\nu>0$ in $p\in[X,2X]$. The density-zero exceptional set additionally required for the diagonal is from a critical CM class number ratio. This packet concerns specified bounded-order weights. It does not contain the original elliptic character of order $p-1$.

## A relative class number bound in the single character field

Let $\lambda$ be an exact order-six character of the two tame axes, let $L/K$ be its cyclic sextic field, and put $L_2,L_3$ for its subfields of degrees two and three. Let $e$ count its nonzero coordinates, so $e=1$ or $2$. The two primitive characters $\lambda,\bar\lambda$ have conductor norm $O_E(p^e)$. At each active moving prime the conductor exponent is one, and all old factors divide a fixed modulus. Put
$$
       H=\frac{h(L)h(K)}{h(L_2)h(L_3)} .
$$
There is a constant $C$, independent of $\lambda,p$, such that the denominator of $H$ in lowest terms is at most $C$. Indeed the extension-of-ideals map from either smaller class group into $\operatorname{Cl}(L)$ has kernel bounded by $|H^1(\operatorname{Gal}(L/L_i),\mathcal O_L^\times)|$. This follows by taking a generator of the extended principal ideal and forming its unit cocycle; a coboundary descends the generator. The order of this cohomology is uniformly bounded for groups and unit ranks of bounded order and rank with bounded roots of unity: a cocycle is a tuple of bounded length in this finitely generated abelian group, and the cohomology is killed by the fixed group order. The intersection of the two images is contained in $\operatorname{Cl}(L)^{\operatorname{Gal}(L/K)}$, since the two subgroups generate the full Galois group. The cyclic ambiguous class number formula bounds this by $h(K)$ times the product of ramification indices; the number of ramifying primes and all indices are bounded. Taking the order of the quotient by the two images proves the denominator assertion. The same proof works for cyclic sextic fields over $\mathbf Q$ with a bounded number of ramified primes, including infinity.

Up to constants bounded in both directions independently of the fields, the class number formula gives
$$
 H \asymp N\mathfrak f_\lambda \,|L_K(1,\lambda)|^2\,
                                  R_{L_2}R_{L_3}/R_L .                \tag{1}
$$
Here $R_K=1$. The zeta quotient cancels exactly the nonprimitive factors, and conductor-discriminant gives the exact variable discriminant factor $N\mathfrak f_\lambda$. All degrees are bounded. We claim $R_L/(R_{L_2}R_{L_3})\gg(\log p)^2$. In logarithmic space the units of $L$ afford the regular representation of $C_6$ less its trivial character, because the base has one complex place and no real ones. The lower unit spaces are pairwise orthogonal for the invariant Euclidean metric, of ranks one and two. Their orthogonal complement has rank two and affords the primitive pair. These three spaces are defined using rational projectors with denominators dividing six. Consequently the sum of the intersections of the log-unit lattice with them has bounded index: multiplying by six realizes the projectors integrally. In either lower space its intersection differs from the actual embedded log-unit lattice by bounded index, since a unit fixed there modulo roots of unity has a power of bounded degree in the subfield. The embedding scalings of the log vectors and their regulator conventions cost only absolute bounded-degree factors.

Every nonzero log vector in the complementary lattice comes from a unit $u$ with $K(u)=L$. Otherwise it would be in a proper subfield of this cyclic sextic extension, hence in one of the two lower unit spaces. Thus $\mathbf Q(u)$ must ramify at $p$, since $K$ is unramified there and its compositum with $\mathbf Q(u)$ is ramified. The discriminant of its monic minimal polynomial is at least $p$ in absolute value, and bounded above by a fixed power of the multiplicative height times a fixed constant in bounded degree. Its logarithmic height and its log-vector length are $\gg\log p$. The rank-two complementary lattice has covolume $\gg(\log p)^2$ by the successive minima bound. This proves the claim.

Thorner–Zaman's fixed-base log-free zero density estimate with the short Euler product of R2970 and R2982 bounds each $|L_K(1,\lambda)|\ll_\nu(\log\log p)^2$ outside $O_\nu(X^\nu)$ primes. The primitive conductors distinguish different $p$, and there are at most $36$ characters per prime. It follows that
$$
          0<H\ll_\nu p^e(\log\log p)^4/(\log p)^2=o(p^e).
$$
For $p>6$ transfer and the two lower fields identify $v_p(H)$ with the sum of the class lengths of the $\lambda$ and $\lambda^{-1}$ components in the full tame field. The bounded denominator gives
$$
          \operatorname{length}(A_\lambda)+
          \operatorname{length}(A_{\lambda^{-1}})\le e-1.             \tag{2}
$$
Here $A_\lambda=e_\lambda\operatorname{Cl}(D_{1,1})[p^\infty]$ and length is over $\mathbf Z_p$. Thus pure exact order-six characters vanish. On the antidiagonal conjugation interchanges the two components in (2), and the bound one forces both to vanish. For all other mixed order-six characters (2) gives the claimed one-dimensional bound and exclusion of simultaneous inverse components.

For the lower orders the entire native cubic packet vanishes by R2982. A quadratic character cuts out a field over $K$ of absolute discriminant $O_E(p)$ on one axis, giving $h\ll_E\sqrt p(\log p)^{O(1)}<p$ by the class number formula and the fixed-degree bound at 1 (or the elementary ideal-counting Minkowski bound). The only mixed quadratic character is the cyclotomic quadratic one. Its compositum with $K$ is biquadratic over $\mathbf Q$ and all three rational quadratic subfields have discriminants $O_E(p)$ and class numbers $<p$ for large $p$. Transfer eliminates every component at this tame order.

## The diagonal sextic characters

Let $\chi$ be either exact order-six Dirichlet character of conductor $p$ and let $\epsilon$ be the quadratic character of $K$. The diagonal cyclic sextic field over $K$ is the compositum of $K$ with the rational cyclic sextic field of $\chi$. Every character of its abelian Galois group over $\mathbf Q$ factors through a quadratic or cubic subfield, or through a cyclic sextic field $U$ of either $\tau=\chi$ or $\tau=\epsilon\chi$, up to inversion, or through a lower order character multiplied by $\epsilon$. The latter new sextic possibilities $\epsilon\chi^2,\epsilon\chi^4$ give the cubic diagonal compositum already treated in R2982. Quadratic possibilities are covered by the preceding biquadratic argument. It remains to eliminate the primitive component of each of $\tau=\chi,\epsilon\chi$.

Put $U_2,U_3$ for the indicated subfields of $U$. The primitive conductor $f_\tau$ is $p$ or $3p$. Each nontorsion unit from the primitive log space of a totally real $U$ generates $U$ over $\mathbf Q$, hence has logarithmic height $\gg\log p$. The same rational projector argument as before applies, because a totally real Galois sextic field over $\mathbf Q$ also has the regular representation less the trivial character on log units. Thus for even $\tau$ the relative class ratio $h(U)/(h(U_2)h(U_3))$ is $o(p)$, with bounded denominator, and has valuation zero outside $O_\nu(X^\nu)$ exceptions.

For odd $\tau$, $U$ is CM with real subfield $U_3$ and imaginary quadratic subfield $U_2$. Write $w_F=|\mu(F)|$ and $Q_U=[\mathcal O_U^\times:\mu(U)\mathcal O_{U_3}^\times]\in\{1,2\}$. The precise ratio is
$$
 \frac{h(U)}{p\,h(U_2)h(U_3)}
       =\frac{w_U Q_U}{4\pi^2 w_{U_2}}\,
                        \frac{f_\tau}{p}|L(1,\tau)|^2.                \tag{3}
$$
Indeed $\zeta_U\zeta/(\zeta_{U_2}\zeta_{U_3})=L(\tau)L(\bar\tau)$, the square-root discriminant ratio is $f_\tau$, and $R_U/R_{U_3}=4/Q_U$. The factors outside $|L|^2$ belong to a fixed finite set of positive constants. The denominator bound proved above shows that if the primitive class component at $p$ is nonzero, then the left side of (3) belongs to the union of $(1/d)\mathbf Z_{>0}$ for $1\le d\le C$. Hence $|L(1,\tau)|$ must lie in a fixed locally finite closed subset of the positive reals, bounded away from zero.

For completeness the nonatomicity argument of R2982 works also at sixth order. For a degree-one prime $\mathfrak p$ of $K$, one may take $\chi(\ell)=(\ell/\mathfrak p)_6$; a conjugate or its inverse gives the same absolute $L$-value. This residue character has order six because $\mathcal O_K/\mathfrak p=\mathbf F_p$. On any fixed ray class, after finitely many refinements at the old rational primes, values at finitely many other $\ell$ are independent uniform in $\mu_6$. The Kummer characters of the separate $\ell$ have order six, and every nontrivial product is ramified at some such $\ell$ by its valuation. The dyadic prime mean-square tail estimate of R2982 holds word for word: off-diagonal Kummer characters of $\ell/r$ have polylogarithmic conductor in the smoothed range and remain nonprincipal after any fixed ray twist. At primes over $6$ the local sixth-power quotient is finite, and at the other variable primes the ramification is tame. Thorner–Zaman's approximation and Goldstein's fixed-base Siegel–Walfisz bound therefore give weak convergence of $\log|L(1,\tau)|$ to the real random log Euler product, with an additional fixed quadratic twist if present.

To see that this law has no atoms, use infinitely many random Euler terms at primes where that fixed twist is $+1$. At each, membership of the sixth root in $\{1,-1\}$ has probability $1/3$ independently. Almost surely infinitely many are so selected. Condition on all these memberships, the values at the other primes, and all unselected roots. At the selected primes the signs are independent fair signs, and the increase from $-1$ to $1$ in the real log term is strictly positive. For the first $N$ selected primes each atom has probability at most $\binom{N}{\lfloor N/2\rfloor}2^{-N}$ by the antichain argument of R2982, even conditional on the remainder. Let $N$ tend to infinity. The discrete set forced by (3) thus has limiting prime probability zero, also after imposing parity (a ray condition modulo four) and on any further fixed old ray class. This proves the diagonal assertion.

## Making opposite Frobenius generate the full sixth-order quotient

Use a primary generator $\alpha$ of $\pi$. As in R2982, put $\alpha\equiv2\bmod9$, so that $p\equiv4\bmod9$ and cubic reciprocity makes $\bar\alpha$ a cube modulo $\alpha$. Impose also $\alpha\equiv1\bmod2\mathcal O_K$. Write the actual CM Frobenius generator at $\pi$ as $\beta=u(\alpha)\alpha$; the generator at $\bar\pi$ is its conjugate. By varying the residue at the prime over $5$, the cubic part of $u(\alpha)\in\mu_6$ can be chosen nontrivial, since $E$ is the cubic twist by $15$ of $y^2=x^3+1$, which is good at $5$. Then $\beta\bmod2=z$ belongs to $\mathbf F_4\setminus\mathbf F_2$. At $2$ the finite character of the Hecke generator depends only on reduction modulo $2$: the integral curve $y^2+y=x^3$ has good reduction there and $E$ is its cubic twist by $30$. Indeed scaling $x$ by $(\sqrt[3]{30})^2$ and $y+1/2$ by $30$ gives the indicated equation. The extension at $2$ is tame of degree three. Thus varying the lift of the generator modulo $4$ while fixing its residue modulo $2$ leaves $u(\alpha)$ unchanged, with all other old moduli fixed.

Multiply $\alpha$ locally modulo $4$ by $1+2b$ for $b\in\mathbf F_4$. Since the norm is odd, its change mod four is $2\operatorname{Tr}(b)$ and the change of the Frobenius trace $t=\beta+\bar\beta$ is $2\operatorname{Tr}(zb)$, where both finite-field traces go to $\mathbf F_2$. These two linear forms are independent, and $t$ is odd since $\operatorname{Tr}(z)=1$. We can therefore enforce
$$
                     p\equiv1\bmod4,\qquad t\equiv1\bmod4
$$
alongside all the other prescribed residues. The Chinese remainder theorem produces a fixed nonempty ray class. Rational three-torsion on $E$ gives $t\equiv p+1\equiv2\bmod3$. Thus $t\equiv5\bmod12$. Write $4p=t^2+3v^2$ from the norm of the Eisenstein integer $\beta$. Since $t$ is odd, $\gcd(t,v)=1$: any common odd prime would have square dividing $4p$. Quadratic reciprocity now gives
$$
       (t/p)=(p/|t|)=(3/|t|)=-1 .
$$
The first equality holds also for negative $t$ since $p\equiv1\bmod4$, and $|t|\equiv5$ or $7\bmod12$ in the final symbol. Modulo $\pi$, the opposite Frobenius generator $\bar\beta$ equals $t$. Its quadratic component is therefore nontrivial. Its cubic component is nontrivial by the unit correction and the cubic reciprocity calculation, since $v_3(p-1)=1$. The opposite Frobenius generates the full $C_6$ quotient. Conjugation gives the same conclusion in the other orientation.

The conjugacy closure of the chosen ray class has positive rational prime density. All density-one estimates used above hold with relative density one there. The two-axis norm formula of R2978 now applies to every nontrivial pure character in the packet as well as to every mixed one. A module with zero coinvariants under a finite $p$-group is zero; one with coinvariants of order $p$ has one generator over its local wild group ring. Finally, counting the characters gives the stated bounds: the two axes outside the origin contribute ten, the two diagonal lines together contribute ten including the origin, and the sixteen others have exact order six and orbits of size four under conjugation and inversion.

Primary analytic sources: J. Thorner and A. Zaman, [An unconditional GLn large sieve](https://doi.org/10.1016/j.aim.2020.107529), Theorem 1.2; L. J. Goldstein, [A generalization of the Siegel–Walfisz theorem](https://doi.org/10.2307/1995404). The cubic density calculation and the norm comparison at wild depth are R2982 and R2978, respectively.
