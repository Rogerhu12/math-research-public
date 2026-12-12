# R2552 — A one-branch rational torsor family of minimal degree and the two equal prime-support sieve weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-one-branch-rational-torsor-family-of-minimal-degree-and-the-two-equal-prime-support-sieve-weights.md)。以下保留全部证明正文。

# A one-branch rational torsor family of minimal degree and the two equal prime-support sieve weights

Fix either rank-two Gaussian curve $E$ and a sufficiently large study prime $p$. Put $n=p^e$, $e\ge1$, $R=\mathbf Z/n$ and $O_n=\mathbf Z[i]/n$. The finite coefficient
$$
                    V=E[n](-1)=\operatorname{Hom}(\mu_n,E[n])
$$
is free of rank one over $O_n$. Choose an $O_n$-generator $w$, and put $M=\mathbf Q(w)$. Thus at a split study prime both components are units. Define
$$
 D=[M:\mathbf Q]=
 \begin{cases}
       \varphi(n)^2,&p\equiv1\bmod4,\\
       p^{2(e-1)}(p^2-1),&p\equiv3\bmod4 .
 \end{cases}                                                        \tag{1}
$$

There is a family of actual $E$-torsors over $\mathbf Q(t)$ of period $n$ with just one closed branch point, of degree $D$. This degree is minimal for a constant-Jacobian rational parameter family to give, outside its finite bad set, a primitive order-$n$ ramified local value at a rational auxiliary inert in $\mathbf Q(i)$. For the constructed family the extra good primes of an integral specialization are precisely the prime factors of a single irreducible norm polynomial whose exponents are not multiples of $n$, outside a fixed finite set. The only prime types that can occur there are the full division-splitting primes of [R2536](../notes/2026-12-12-the-study-place-compensates-a-genuine-anti-invariant-brauer-value-with-exact-density-at-both-prime-types.md) and the Gaussian inert primes $q=-1\bmod n$ of [R2544](../notes/2026-12-12-genuine-two-place-genus-one-splitting-at-the-sharp-period-and-the-exact-price-of-the-index.md). Each type contributes exactly one half to the coefficient of $\log\log X$ in the sum of local first-order failure probabilities. Increasing $p$ or the required depth does not reduce this coefficient.

Replacing the one rational parameter by a general element of $M$ gives an arithmetic construction of an actual torsor with just the two allowed rational places from a degree-one prime ideal divisible by $n$ in the $p$-inverted class group. We give the ideal condition at the end.

## The unique horizontal branch and its minimal degree

The large CM image over $\mathbf Q(i)$ on the original $E[n]$ is $O_n^\times$. On $V$ a Cartan element acts by $a/\operatorname{Norm}(a)=1/\bar a$, so its image is again all of $O_n^\times$. The rational image adds coefficient conjugation up to a unit and has order $2|O_n^\times|$. In particular the orbit of $w$ is the set of all $O_n$-generators, of cardinality (1).

Take an integral primitive element $\theta$ for $M$ with monic minimal polynomial $f$. Over $M(t)$ push the Kummer class of $t-\theta$ along $w:\mu_n\to E[n]$, then take corestriction:
$$
  c(t)=\operatorname{cor}_{M(t)/\mathbf Q(t)}
       \big(w_*\kappa_n(t-\theta)\big)\in H^1(\mathbf Q(t),E[n]).
$$
Its image in $H^1(\mathbf Q(t),E)$ is the family. The tame residue at the closed zero of $f$ equals $w$ under the identification of its residue field with $M$: over the geometric point labelled by $\theta$ just the corresponding conjugate has valuation one. All other finite horizontal residues vanish. Near infinity write $t-\theta=t(1-\theta/t)$. The second factor is an $n$th power over the local field $M((1/t))$, and the first transfers with coefficient the sum of all conjugates of $w$. This rational invariant is zero by the central scalar $-1$. Thus even the finite class is locally zero at infinity. Passing to the Weil–Châtelet group preserves the horizontal residues because point Kummer classes at these characteristic-zero good-reduction valuations are unramified. The branch has order exactly $n$, which proves the period assertion.

For the minimality statement take any finite-order family in $H^1(\mathbf Q(t),E)$ and retain its $p$-primary part. Choose a finite coefficient lift at an exponent killing that part. At a horizontal closed point with residue field $B$ the tame residue is a $B$-rational vector in $E[p^h](-1)$ for a suitable $h$. Outside finitely many rational primes the horizontal branch points form a finite étale divisor with disjoint geometric reductions, and the cover and multiplication map spread out away from it. At a specialization approaching a simple root of a horizontal point at a good rational prime, its inertia value is the reduced tame residue multiplied by the local order of vanishing. To recall this formula, pass to a strict henselian neighborhood at the smooth branch, choose its local parameter $z$, and trivialize the prime-to-residue-characteristic torsion there. Subtract the Kummer class of $z$ times the residue. The difference extends unramified across the branch by tame purity. Evaluating $z$ at the parameter value multiplies the inertia map by its valuation. This argument also applies on the chart at infinity.

A ramified order divisible by $n$ consequently needs a branch whose residue has order at least $n$, and a residue-field place of degree one at the relevant rational prime. Taking the suitable $p$-multiple of the residue gives a $B$-rational vector of order $n$ in $V$. At a rational prime inert in $\mathbf Q(i)$ its Frobenius interchanges the two slots when $p$ splits, up to units. A fixed order-$n$ vector therefore has two unit components there; if either component were divisible by $p$, so would the other be. When $p$ is inert an order-$n$ vector is already an $O_n$-generator. In either case its field of definition has degree $D$ by (1), so $[B:\mathbf Q]\ge D$. The assertion is about good specializations away from the finitely many vertical exceptions of the chosen family.

## Exact specialization and root counts

Let $t=b\in\mathbf Z$. Outside primes dividing $nN_E\operatorname{disc}(f)$, a rational $q\mid f(b)$ has exactly one prime of $M$ where $b-\theta$ has positive valuation. That prime has degree one and its valuation is $v_q f(b)$. Indeed the monogenic order is étale there, and the residue root $\theta=b$ specifies one degree-one factor. At all other primes above $q$ the Kummer class comes from a unit and is unramified. Since $E$ has good reduction its unramified local Weil–Châtelet group is zero. At the singled-out prime the tame coefficient is an $O_n$-generator. Corestriction from that local factor is the identity under the degree-one identification, so the specialized torsor has local order exactly
$$
                        \frac{n}{\gcd(n,v_q f(b))}.
$$
The formula includes $q\nmid f(b)$ with local order one.

Let $r(q)$ be the number of roots of $f$ modulo an unramified good $q$, equivalently the number of $O_n$-generators fixed by Frobenius on $V$. A Cartan element fixes such a vector precisely when it is the identity. This is equivalent to full splitting on $E[n]$. Then $r(q)=D$ and these primes have density $1/(2D)$. Outside the Cartan the action on $V$ has the form $x\mapsto u\bar x$. A unit is fixed exactly when $\operatorname{Norm}(u)=1$. Indeed $x/\bar x$ on $O_n^\times$ has kernel $R^\times$ and image all norm-one units, by surjectivity of the norm on the split or unramified quadratic unit ring over $R$. There are $\varphi(n)$ solutions in this case. Since the determinant on $V$ is inverse cyclotomic, the determinant $-\operatorname{Norm}(u)$ shows that these are exactly the inert $q=-1\bmod n$. This second population has density $1/(2\varphi(n))$, either from the Cartan count or the independent elementary progressions. All remaining primes have $r(q)=0$.

For a uniformly sampled integer parameter, $q\parallel f(b)$ has density $r(q)(1-1/q)/q$, by lifting the simple roots modulo $q^2$. In each of the two populations the sum of these densities up to $X$ is $(1/2+o(1))\log\log X$, by Chebotarev and partial summation for fixed $p,e$. These first-order events give genuine local period $n$. For a finite prime list they are independent by the Chinese remainder theorem. Given any fixed bound $h$, the upper natural density of integer parameters with at most $h$ such failures in the first population is zero: truncate to a finite list with mean tending to infinity; the variance is at most the mean, and Chebyshev bounds the probability that the truncated count is at most $h$. The same holds for the second population separately, also after fixing finitely many local congruences in a nonempty progression. No uniformity of Chebotarev in growing $p,e$ is used. This zero-density assertion concerns integer parameters; it does not imply zero density for the rational primes obtainable as the sole new failure.

## Producing a two-place curve from an ideal

For a good Gaussian inert $\ell=-1\bmod n$ choose any degree-one prime $\mathfrak l$ in $M$ above $\ell$, available from the fixed-vector calculation. Suppose that $[\mathfrak l]\in n\,\operatorname{Cl}(\mathcal O_M[1/p])$. There is $\alpha\in M^\times$ with valuations outside $p$ equal to one modulo $n$ at $\mathfrak l$ and zero modulo $n$ at all other primes. Use the actual corestriction $\operatorname{cor}_{M/\mathbf Q}w_*\kappa_n(\alpha)$. Its torsor has exact local order $n$ at $\ell$. At all other good rational primes away from $p$ every local valuation is a multiple of $n$, so the local torsor over $M$ is trivial by unramifiedness and good reduction and remains trivial after corestriction. At the finitely many bad rational primes of $E$ the group $H^1(\mathbf Q_q,E)[p^\infty]$ is zero for all sufficiently large $p$ by local Tate duality and the structure of $E(\mathbf Q_q)$. Hence the torsor is soluble everywhere outside $\{p,\ell\}$ and has global period $n$.

In particular use $n=m$ and an old-point candidate of R2544. Every primitive singular character at $\ell$ gives a unit multiple of the prescribed pair on the two rational points. A global unit multiple of the constructed torsor gives precisely the desired marked Brauer values, and reciprocity determines the opposite pair at $p$. When the old study-place logarithmic index is one, the primitive order-$n$ marked class already spans all possible two-place constant obstructions; the index is then $n$ by the Picard–Brauer argument of R2540. The ideal divisibility condition is sufficient. An archimedean count of generators or the existence of a degree-one prime by itself gives no lower bound for the proportion of candidates meeting it uniformly through depth or across study primes.