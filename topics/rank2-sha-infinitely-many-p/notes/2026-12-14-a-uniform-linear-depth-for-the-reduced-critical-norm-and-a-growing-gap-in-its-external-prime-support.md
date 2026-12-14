# A uniform linear depth for the reduced critical norm and a growing gap in its external prime support

Use $f_p=G/\Theta_p$ on the original CM curve, $n=p-1$, $d_b=p^{b-1}(p-1)$, and $B_b=\prod_{\operatorname{Ann}(T)=(\pi^b)}f_p(T)\in K^\times$ as in [the connected norm theorem](2026-12-14-the-reduced-norm-of-the-original-source-divided-by-its-moving-critical-derivative-has-external-denominators-on-every-deep-connected-shell.md). There are constants $A,C>0$ depending only on the original data such that the following holds simultaneously for every sufficiently large ordinary $p$ and every $b\ge Cp$. Set $Y=p^{b/(Ap)}$, with the constants chosen so $Y\ge p$.

No rational prime strictly between $p$ and $Y$ divides either the numerator or the denominator of $B_b$. With the standard absolute heights over $K$, the reduced numerator above $Y$ has logarithmic height $O_G(d_b)$, and the reduced denominator at rational primes at least $Y$ has logarithmic height
$$
                 d_b\bigl(\tfrac12 p\log p+O_G(p)\bigr).
 \tag{1}
$$
Primes equal to the real threshold may be included on the upper side throughout. In particular one can let $b$ and $p$ tend to infinity together, with $b$ as small as a fixed multiple of $p$. All statements concern the product after global cancellation.

## Geometric exclusion up to the threshold

Choose one fixed number field $F$ containing the old marking over which $E$ has good reduction everywhere. Such an extension exists because the CM curve has potentially good reduction at the finitely many bad places. At a finite place use the smooth proper elliptic model. The reductions of the horizontal supports of the divisors of $G$ and $\Theta_p$ together have at most $M p$ geometric points, for a fixed $M$. They are stable under residue Frobenius even when several points coalesce. Each such point therefore has residue degree at most $M p$. The rational residue degree of the base place is at most $[F:\mathbf Q]$.

At any place where the $\pi^b$ kernel is étale, a primitive $T$ reduces to a point of integer order $p^b$. If its reduction belongs to the above union, Hasse's bound gives
$$
                  p^b\le 4\,\ell^{[F:\mathbf Q]Mp}
 \tag{2}
$$
at the underlying rational prime $\ell$. This includes the place over the opposite factor of $p$. Choose $A>[F:\mathbf Q]M$ with room to absorb the factor four. For $\ell<Y$ there are consequently no such intersections. Each $f_p(T)$ has at that place exactly the vertical valuation of $f_p$, the order of the rational function along the integral special fiber. This argument excludes all reductions of the horizontal support, including points where factors cancel in the reduced rational presentation.

At good primes outside finitely many fixed old exceptions the vertical valuation of $G$ is zero. At a split $\ell$ the reduction of $\partial^nG$ is a nonzero scalar times $\partial^aG$ with $1\le a\le\ell-1$ and $a\equiv n\bmod(\ell-1)$, so that the vertical valuation of $f_p$ is precisely $v_\ell(n!)$. At an inert $\ell$ it lies between zero and $v_\ell(n!)-\lfloor n/\ell\rfloor$. For the upper bound use the supersingular divisibility of the unscaled derivative. For the lower bound its first polar Laurent coefficient at an old simple pole is $n!$ times a unit. These assertions and the sum of inert costs are proved in [the full zero-height calculation](2026-12-14-the-total-canonical-height-of-the-original-critical-zero-divisor-is-one-half-n-log-n-up-to-linear-error.md). In particular the vertical valuation is zero at every good unexceptional $\ell>p$. At the connected place over the study prime every primitive $f_p(T)$ is a unit by [the marked Cartier calculation](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md). At the opposite place one can apply (2) directly with $\ell=p$ on increasing $C$ so the threshold is strictly larger than $p$.

At a fixed exceptional place the vertical valuation is $O_G(n)$. To see both bounds, take a good Weierstrass equation over the fixed extension and write $G=P_0(x)/Q(x)$ in lowest terms. Rescaling the invariant derivation to an integral one costs $O_G(n)$ in order. After fixed coefficient scalings, the polynomial $Q^{n+1}\partial^nG$ for even $n$ is integral up to a fixed scalar to the power $O(n+1)$ and has degree $O_G(n)$. At a characteristic-zero old simple pole $P$ off the branch locus its evaluation equals
$$
                  (-1)^n n! P_0(x(P))(\partial Q(P))^n .
$$
This is nonzero. Evaluating a polynomial of degree $O_G(n)$ at this fixed point bounds its Gauss valuation from above by the valuation of its displayed value plus $O_G(n)$. The reduction of $x$ is transcendental on the good fiber. Hence the respective Gauss valuations compute vertical orders and the desired bound follows. Fixed old primes again cost $O_G(n)$ after including the factorial.

It follows that the sum over finite places below $Y$ of $-n_v\log|B_b|_v/d_b$ is $\frac12 n\log n+O_G(n)$, uniformly. Here $n_v$ denotes the absolute local degree weight. This proves the gap between $p$ and $Y$ as well.

## Uniform control of the complex product

Let $\lambda$ be the mean-zero Green function of the origin on the complex torus, with logarithmic singularity $-\log|z|$. The signed sum of its translates over the poles minus the zeros of $f_p$, with multiplicities, differs from $\log|f_p|$ by a real constant $c_p$. We have $|c_p|\ll_G p$ at each embedding. Indeed take a fixed compact disk near a unique strictly nearest pole of $G$, avoiding the pole and the zeros of $G$. The nearest-pole expansion of $\Theta_p$ gives $|\log |f_p||\ll_G p$ there. The integral of the absolute value of every translate of $\lambda$ over that disk is uniformly bounded, and the divisor has degree $O_G(p)$.

The mean-zero normalization gives the exact archimedean distribution law $\sum_{T\in E[\pi^b]}\lambda(Z-T)=\lambda([\pi^b]Z)$ away from the poles, by matching singularities and means. For each nontorsion point $Z$ in either divisor, the local contribution on the primitive shell is therefore the difference of its Green values at $[\pi^b]Z$ and $[\pi^{b-1}]Z$. Uniformly in all these $Z$ and complex embeddings we have, for some fixed $A_0$,
$$
                    |\lambda([\pi^j]Z)|\ll_G
                       (p+1)^{A_0}(1+j\log p)^{A_0}.
 \tag{3}
$$
Indeed $[K(Z):\mathbf Q]\ll_G p$ by the divisor degree, and $\widehat h(Z)\ll_G p\log p$ by the full zero-height calculation. Write $\pi^j=a+c\omega$ in the fixed CM basis with $|a|+|c|\ll p^{j/2}$. The elliptic logarithm of $[\pi^j]Z$ reduced to a fixed fundamental parallelogram is an integer linear form in the logarithms of $Z,[\omega]Z$ and two periods. Its period coefficients are $O(1+p^{j/2})$. It is nonzero because $Z$ is nontorsion. David's archimedean bound, for two logarithms, is polynomial in the field degree, the two canonical heights and $1+\log$ of the maximum coefficient. This gives (3), since $\lambda$ differs from minus the log of distance to the period lattice by a bounded function near zero and is bounded on its complement.

[Vincent Bosser and Andrea Surroca, *Upper bound for the height of S-integral points on elliptic curves*, Theorem 4.2, stating David's elliptic logarithm estimate](https://arxiv.org/abs/1208.2693).

The torsion divisor points belong to a fixed finite set by [the torsion zero theorem](2026-12-14-all-but-boundedly-many-zeros-of-the-original-moving-critical-derivative-are-simple-nontorsion-points-of-uniformly-positive-canonical-height.md). Excluding finitely many study primes, every nonzero such point stays in a fixed bounded set away from the origin under $[\pi^j]$. For $Z=O$ the primitive Green sum is $-\log|\pi|$ by taking the regularized limit in the difference of the two full-kernel laws. Dividing all these bounds by $d_b$, even after summing $O_G(p)$ terms, makes the errors in (3) tend uniformly to zero for $b\ge Cp$. In particular $|\log|B_b||/d_b\ll_G p$ at both complex embeddings.

## Reduction of the norm fraction

The product formula now gives the signed denominator height at primes at least $Y$, divided by $d_b$, as $\frac12 n\log n+O_G(n)$. To pass to its positive part, the total external numerator height there is $O_G(d_b)$. Such primes exceed $p$ and all fixed old primes. The primitive torsion labels cannot reduce to an old torsion pole of $G$ since their prime-to-residue-characteristic orders differ. The unscaled integral derivative has a unit factorial denominator at these primes and has no pole away from the old pole reductions. Therefore a positive valuation of $f_p(T)$ is bounded by the positive valuation of $G(T)$ and comes from contact with the fixed zeros of $G$. Torsion zeros give no contact. For each fixed nontorsion zero $W$ the good-reduction kernel identity of the connected norm theorem bounds the total contact, after summing over these places and labels, by the sum of the local heights of $[\pi^b]W$ over good places. This is at most $p^b\widehat h(W)+O_G(1)$ by the canonical-height decomposition and the fixed lower bounds at the other places. There are only finitely many $W$, with fixed multiplicities, and $p^b/d_b$ is bounded. This proves (1). It controls the determinant of multiplication on the genuine connected orbit. A bound at the marked place for the additive trace of the moving derivative remains necessary for the corresponding central criterion.
