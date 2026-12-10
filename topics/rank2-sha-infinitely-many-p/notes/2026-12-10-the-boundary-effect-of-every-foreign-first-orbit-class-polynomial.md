# The boundary effect of every foreign first-orbit class polynomial

In the [class-polynomial construction](2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md), take a product $M=\prod_{q\in S_1} C_q^{b_q}$ with $b_q$ nonnegative integers and the same normalization $M(0)=1$. A good prime $p\notin S_1$ outside the fixed old exceptions has a particularly simple boundary action. This holds even when a $q$-neighbor specializes to one of the marked endpoints at $p$.

Indeed all the maximal-order source surfaces with their polarizations and old structure are fixed, and have good reduction outside a fixed set. For $p\ne q$ their whole $q$-torsion is unramified at $p$ over the old field, by finite étaleness. Every cyclic quaternionic $q$-neighbor, its quotient and its coarse moduli point are therefore defined over an unramified extension. The height-independent consequence for every geometric root of the multiplier is
$$
                           v_p(t(y))\in\tfrac13\mathbf Z .        \tag{1}
$$
Here $t^3$ is the coarse parameter, and the fixed coefficient field is itself unramified at $p$. Fixed level structures or the choice of a polarization can be dealt with before forgetting the mark, over the same unramified torsion field. No assertion of unramifiedness of the cubic coordinate $t$ itself is needed.

Set $e=p-\chi_K(p)>3$, $\varpi^e=p$. Count with multiplicities the roots of $M$ with positive valuation, let $s$ be their number, and put $a=\prod_{v_p(t(y))>0}(-1/t(y))$, again with multiplicity. This subset is stable over the marked local base, so its product lies in that base. Equation (1) gives the exact coefficientwise reduction
$$
          (a\varpi^s)^{-1} M(\varpi z)\equiv z^s,\qquad
          -v_p(a)=\sum_{v_p(t(y))>0}v_p(t(y))\ \ge\ s/3.        \tag{2}
$$
In fact each positive valuation is strictly greater than $1/e$, and its factor, after dividing by $-\varpi/t(y)$, reduces to $z$. For every remaining factor the unit constant alone survives. This computes the Gauss coefficient and its sign with the original constant-one polynomial.

For an active reduction type and one of the actual rows, the original normalized boundary is $c z^7/(1+\gamma z^e)^r$, $c\gamma\ne0$, with $r=1$ or $3$ as in [the marked boundary computation](2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). Thus, whenever $n=s+7+je$ is in the window and the binomial $\binom{j+r-1}{r-1}$ is a unit,
$$
                    v_p([t^n]M f)=v_p(a)-j .                    \tag{3}
$$
If $\deg M\le N-7$, a largest admissible $j$ loses at most two from $\lfloor(N-s-7)/e\rfloor$, except when this floor is zero or one, in which case $j=0$ is always available. By (2), the common denominator exponent at every such foreign prime is at least
$$
                         (N-7)/e-O(1).                           \tag{4}
$$
The offset from moving the index by $s$ is already paid by $-v_p(a)\ge s/e$. This bound is uniform in the entire multiset of foreign CM packets.

In particular let $Q=c\sqrt N$ and $M=M_N$ be the original explicit product with exponent three. It has degree $o(N)$. Sum (4) over active primes $Q<p\le N+1$. The bounded roundings cost $O(N)$. Combining with the proven upper bounds yields the exact costs
$$
 \log D_{M_N f_+}(N)=\tfrac12 N\log N+O(N),\qquad
 \log D_{M_N f_-}(N)=\log D_{M_N f_0}(N)+O(N)
                    =\tfrac14 N\log N+O(N).                       \tag{5}
$$
Thus true down-isogeny packets remove their own first poles, while at every foreign prime their normalized boundary factor is precisely the single monomial in (2). The [small-degree lattice construction](2026-12-10-the-sharp-degree-cost-for-reducing-the-common-denominator-of-the-marked-horizontal-window.md) improves on (5) by using simultaneous local congruences for coefficients of a polynomial. Equation (3) measures genuine window denominators, at shifted indices depending on $p$. The separate study-coefficient transport is still required at the designated original index.

## Sharp height cost of the complete geometric packets

There are positive constants $c_1,c_2$ such that for all sufficiently large $q$,
$$
            c_1q\log q\ \le\ h(C_q)\ \le\ c_2q\log q .            \tag{6}
$$
In fact each target has height comparable to $\log q$. Here are the local differentials in the lower estimate. For a maximal-order CM source $A$ and a downward quaternionic isogeny $\phi:A\to A'$, the stable Faltings isogeny formula gives
$$
 h_F(A')-h_F(A)=
 \begin{cases}
       \log q,&q\ {\rm split},\\
       (1-2/(q+1))\log q,&q\ {\rm inert}.
 \end{cases}                                                     \tag{7}
$$
Use stable good reduction after finite extension. In the formula the archimedean term is $\tfrac12\log\deg\phi=\log q$. The finite conormal correction is supported above $q$. The full action at $q$ is $M_2(\mathbf Z_q)$, so Morita equivalence gives two copies of the conormal length of an order-$q$ line in the one-dimensional height-two factor. In the split case the two idempotents of the maximal CM order split the two height-one factors into the connected and étale lines. A downward line projects nontrivially to both generic factors, and maps isomorphically to the étale special component: all its geometric points have distinct reductions there. Its conormal length is zero, also after conjugation interchanges the two CM labels. In the inert case the factor is the height-one formal module over the unramified quadratic integers. Its nonzero $q$-torsion coordinates have valuation $1/(q^2-1)$ in any integral parameter. This also follows by the Newton polygon of its Lubin–Tate $[q]$-series. The monic Weierstrass equation of the kernel line has derivative at zero equal up to a unit to the product of its $q-1$ nonzero torsion coordinates. Its normalized conormal length is $1/(q+1)$ at every place over $q$. Doubling gives the correction in (7), using $v_q(q)=1$. For the isogeny formula see [Faltings, Lemma 5](https://doi.org/10.1007/BF01388432) and [Raynaud](https://www.numdam.org/item/AST_1985__127__199_0/).

On a fixed finite polarized cover the theta height and Faltings height are comparable up to fixed multiplicative and additive constants, by the same height comparison on the compact Shimura image used for the upper bound. Any bounded-degree adjustment of polarization changes $h_F$ by $O(1)$. Since both the $t$-height and the pulled-back ample modular height are heights of ample bundles on this fixed curve, they bound each other linearly up to constants. Consequently (7) gives $h(t(y))\gg\log q$ uniformly. There are $\gg q$ distinct roots in (3) of the class-polynomial construction: already the $e=q-\chi_K(q)$ distinct local first-orbit parameters on the uniformizing $t$-chart occur there. The upper cardinality is $O(q)$.

For a normalized polynomial with roots $\alpha_i$, the logarithmic height of the full coefficient vector differs from $\sum_i h(\alpha_i)$ by $O(\deg M)$. At finite places this is Gauss multiplicativity. At an archimedean place compare the coefficient maximum with the Mahler measure, using the elementary symmetric-function upper bound and Jensen's formula together with the circle $L^2$ bound in the other direction. This proves (6). It also proves for arbitrary products of the selected packets, after omitting a fixed initial set of primes,
$$
                    h(M)\asymp\sum_{q\in S_1} b_q q\log q .      \tag{8}
$$
In particular a height budget $h(M)\ll N$ implies $\sum_{q\in S_1}\log q/q$ from $q>\sqrt N$ is only $O(1)$, since $1/q<q/N$ there. Among the smaller primes, the sum is at most $\tfrac12\log N+O(1)$ for both splitting types combined and $\tfrac14\log N+O(1)$ for a single type. For $\deg M\le N-7$, summing (4) over all unselected active primes yields the lower bounds in (5) for **every** such choice of complete CM packets, even if the choice depends on the splitting type and $N$. Taking all packets up to $c\sqrt N$ attains the leading constants. This optimization concerns genuine global zero divisors. The polynomial satisfying local congruences and the geometric-period Taylor multiplier in the companion estimates have different zero divisors.
