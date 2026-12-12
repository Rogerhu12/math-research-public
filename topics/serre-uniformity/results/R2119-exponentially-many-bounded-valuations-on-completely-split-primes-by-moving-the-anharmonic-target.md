# Exponentially many bounded valuations by moving the anharmonic target

Let $p$ be an actual exceptional prime, $K$ the sign field, $F=K\mathbf Q(E[2])$ and $H=h(j(E))$. Use the notation of [the anharmonic rank theorem](R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height.md). For one profile put
$$
 X=J(t)\in K,\qquad \bar X=J(t'),\qquad
 A_a=J(a),\qquad V_a=\frac{X-A_a}{\bar X-A_a}\quad (a\in\mathbf Z,\ a\ge3).
$$

**Theorem (proved).** At every height, for all sufficiently large $p$ one can fix a single profile such that $X\notin\mathbf Q$ and
$$
                       H/\sqrt p\ll h(X)\ll H .
$$
For $N=\lfloor\exp(\kappa h(X))\rfloor$ with sufficiently small absolute $\kappa>0$, among the $V_a/V_3$ for $3\le a\le N$ one obtains $\gg N$ independent classes modulo $p$ by valuations at primes
$$
           N<q\le N^{C},\qquad q\text{ completely split in }F
$$
of good reduction for the same quadratic twist as in the anharmonic test. Here $C$ is absolute and all the entries on these rows have absolute value at most $C$. In particular one gets at least $\exp(cH/\sqrt p)$ independent classes and a matching of that size. The joint Kummer image of an independent selection over $Y$ of [the all-elliptic division theorem](R2119-odd-gluing-radicals-survive-all-rational-elliptic-division-fields.md) is the full product of copies of $\mathbf Z_p$.

These conclusions use a growing set of rational specialization targets. They are independent of any upper bound for the number of poles. They do not give the same rank for the original fixed targets or the original normalized theta evaluations.

## 1. A nonreal value of controlled height

Choose a profile with the estimates of the cited rank theorem, using its (3) if $\log^+|j(E)|\ge H/2$ and otherwise the finite-pole estimate of [the anharmonic test](R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md). Put $U=V_3/V_4$. In the former case $-\log|U-1|\gg H/\sqrt p$ since $H\gg p$ and $b\asymp\sqrt p$. In the latter case the sum of the normalized positive finite valuations of $U-1$ weighted by $\log q$ is at least $(b+g_r)H/(2p)$. Indeed the sum of the pole masses is at least $H/2$ and the valuations occur at all places over each pole by norm one. Thus in both cases $U\ne1$ and $h(U-1)\gg H/\sqrt p$ by the product formula. This excludes $X=\bar X$, and $h(U-1)\le4h(X)+O(1)$. The upper bound for $h(X)$ follows directly from the individual mark heights and the fixed expression for $J(t)$.

## 2. Projective distances at small primes

Write $h_0=h(X)$. At a finite place above $q$ normalize $v(q)=1$ and use
$$
  \delta_v(x,y)=v(x-y)-\min(v(x),0)-\min(v(y),0)
$$
with the projective interpretation at infinity. This is the valuation of the determinant of primitive homogeneous representatives. At archimedean places use minus the logarithm of the chordal distance with Euclidean norms. Sum with local degree weights divided by the global degree and with $\log q$ at finite primes. The total distance for distinct $x,y$ is $h(x)+h(y)+O(1)$ by the product formula. Every summand is nonnegative. We work over $F$ of degree at most twelve.

At all finite places,
$$
 \delta_v(X,A_a)\le
              \sum_{\sigma}\delta_v(t,\sigma(a))+O(v(2)),           \tag{1}
$$
where $\sigma$ ranges over the six anharmonic transformations. To see this use the two homogeneous polynomials $N_J=256(U^2-UV+V^2)^3$ and $D_J=U^2V^2(U-V)^2$. Their cross determinant on two variables is, up to sign, $256$ times the product of the six primitive determinants of the first variable with the transforms of the second. This follows by the six roots and comparison of leading coefficients in the first variable (the six transformed denominators multiply to $\pm D_J$). The two polynomials have no common projective zero modulo any odd prime, and making the output pairs primitive only decreases the determinant valuation. This proves (1).

For every $q\le N$, every place above it and every $\sigma$, remove one $a$ giving the largest $\delta_v(t,\sigma(a))$ among all $3\le a\le N$. This costs $O(\pi(N))=o(N)$ indices. For any other index the distance is at most $v_q(a-a_0)$, with $a_0$ the removed maximizer, by the ultrametric inequality and the integral unimodular transformations. The sum over the other indices is at most $2N/(q-1)$ by counting multiples of powers of $q$ on both sides of $a_0$. Summing (1), the remaining total small-prime contribution over the indices is $O(N\log N)$ by $\sum_{q\le N}(\log q)/(q-1)\ll\log N$ (also immediate from the binomial or factorial estimate for prime powers).

At infinity remove a closest $A_a$ to $X$ at each embedding. The other distances contribute $O(\log N)$ per index, since the $A_a$ are distinct rational numbers of height $O(\log N)$, hence have mutual chordal separation at least $N^{-C_1}$ for absolute $C_1$. Consequently for all but at most $N/4$ indices, taking $\kappa$ sufficiently small and $p$ large, the contribution at $q>N$ is at least $h_0/2$. Here we used the total $h_0+h(A_a)+O(1)$ for each index.

## 3. Removing common and nonsplit contributions

At $q>N$ each $A_a$ is integral and the $a$ are pairwise distinct modulo $q$. For any given place at most six indices have positive $\delta_v(X,A_a)$, by the degree of $J$ with good reduction. The mass common to $X,\bar X$ at such places, summed over all indices, is at most
$$
     \sum_{v\mid q,\ q>N}^{\rm weighted}
             \sum_a\min(\delta_v(X,A_a),\delta_v(\bar X,A_a))
                      \le 6(2h_0+O(1)).
$$
Indeed the minimum is at most $\delta_v(X,\bar X)$ by the ultrametric inequality. The notation includes the finite logarithmic weights. A prime nonsplit in $K$ contributes only common mass. After subtraction we can retain $\gg N$ indices each with positive excess mass at least $h_0/4$ at primes split in $K$.

Suppose such a prime does not split completely in $F$. Its decomposition group at the chosen place acts over $K$ and gives a nonidentity anharmonic transformation $\eta$ on $t$. For any $\sigma$,
$$
           \delta_v(t,\sigma(a))\le
                       \delta_v(\sigma(a),\eta^{-1}\sigma(a)).
$$
Indeed applying the decomposition element preserves the distance to the rational point; then use the isometry $\eta^{-1}$ and the ultrametric inequality. The two rational points on the right are distinct since $a\ge3$. Sum over the finitely many possible $\eta,\sigma$, using (1) and the product formula. Such primes cost $O(\log N)$ per index. Reducing $\kappa$ if necessary leaves $\gg N$ indices with positive excess at some completely split $q>N$. True poles cannot occur since $X,\bar X$ both have negative valuation there by §2 of the anharmonic test and the targets here are integral at $q$. The same twist argument as there gives good reduction.

## 4. A sparse matrix

Choose one place over each retained $q$. Form the rows
$$
                    d_{q,a}=\delta_v(X,A_a)-\delta_v(\bar X,A_a).
$$
Changing the chosen place can only negate the row. It contains at most twelve nonzero entries. The entries are integers since $q$ splits completely. By the projective height sum and $[K:\mathbf Q]=2$ each of the two terms is at most $2(h_0+O(\log N))/\log q$. Thus every nonzero entry is absolutely bounded and lies at $q\le N^{C_2}$ with $C_2$ absolute. Increasing $p$ makes all these entries nonzero modulo $p$ whenever nonzero over $\mathbf Z$.

The row span modulo $p$ has dimension $\gg N$: the union of supports of a basis of rows contains every nonzero column and there are $\gg N$ such columns. Subtracting column $3$ from every column decreases rank by at most one. This gives exactly the valuations of $V_a/V_3$ since the projective normalization terms for $X,\bar X$ cancel between columns. A residual minor yields both the matching and the independent classes. The claimed joint translations now follow from the all-elliptic division theorem and Kummer duality.
