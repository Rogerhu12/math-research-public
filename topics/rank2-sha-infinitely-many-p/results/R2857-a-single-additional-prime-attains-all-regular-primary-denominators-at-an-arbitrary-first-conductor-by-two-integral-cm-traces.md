# R2857 — A single additional prime attains all regular primary denominators at an arbitrary first conductor by two integral CM traces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-additional-prime-attains-all-regular-primary-denominators-at-an-arbitrary-first-conductor-by-two-integral-cm-traces.md)。以下保留全部证明正文。

# A single additional prime attains all regular primary denominators at an arbitrary first conductor by two integral CM traces

Use $K=\mathbf Q(\sqrt{-3})$ and $A,B,C$ of coefficients $225,2025,25$. Take an arbitrary good split rational prime $q$ outside the fixed old exclusions. Let $n\mid q-1$ be supported on sufficiently large primes $p$ with $p\nmid\#A(\mathbf F_q)\#B(\mathbf F_q)\#C(\mathbf F_q)$. One may take the **whole** part with this property. For $p^a\Vert n$ put
$$
 v_p^*=\tfrac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|
$$
when finite and $v_p^*=\infty$ otherwise. We construct a pair of rational numbers with least common denominator $D(q,r)$ using one further split conductor $r$. It has no prime divisor outside $n$.

Take as $r$ a simultaneous [involution prime](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md) at every $p^a\Vert n$, with the two angular fields of order $n$ splitting at each other's conductors over $K$. There are positive-density choices. The largest denominator in the divisibility order is **attained** and equals
$$
                    \boxed{\,D_{\max}(q,n)=
                    \prod_{p^a\Vert n}p^{(a-v_p^*)_+}.\,}                  \tag{1}
$$
In particular this holds even if the original first moments on $q$ vanish at all these places. The conditional natural density of simultaneous attainment is at least $\varphi(n)/n$. The exact density and distribution are given below. The additional prime can be taken away from any prescribed finite set. Neither the condition on the primes nor the construction of the rational numbers uses the sizes of the original primaries.

## Removing both conductor denominators in a product

Use the two old weight-one tests of [the integral Artin comparison](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md). Use the full product of the first descending strata of conductors $q,r$, each projected to order $n$. Let $F/K$ be the product angular field with group $\langle\sigma\rangle\times\langle\tau\rangle=C_n^2$, and $b,c\in F$ the identity-label entries of the undepleted Artin and Eisenstein tables respectively. Their full lists are their translates in the same convention, by the common CM projective action. Denote by $N_q,N_r$ the sums in the two cyclic coordinates. Use the following **integral correction**, on both entries:
$$
   L=\left(1+\frac{q-1}{n}N_q\right)
                  \left(1+\frac{r-1}{n}N_r\right),\qquad b'=Lb,\quad c'=Lc .
$$
At every $p\mid n$ it is a group-ring unit because its augmentation is $qr$. At each conductor it multiplies the component missing that letter by that conductor, and fixes each component active at that letter. The uncorrected trivial component at just one letter need not be zero on the product.

Set
$$
                   T_{ij}=qr\,\operatorname{Tr}_{F/K}
                                  (b'\sigma^i\tau^j c').
$$
One fixed positive integer $d$ clears their denominators. Away from the moving conductors use integrality of the old forms and the prime-to-residue-characteristic evaluations as in [the one-letter mixed trace](../notes/2026-12-13-one-rational-mixed-trace-with-no-conductor-denominator-and-the-exact-linear-index-of-every-regular-order-prime.md). At a place over $q$, $qb$ and $qc$ are integral: the extra $r$ is prime to $q$ and the strictly descending $q$ isogenies have étale kernel there, so the only cost is the one weight-one factor $1/q$. The $q$ inertia is exactly the $q$ angular factor. Its conjugates of each of these integral numbers have the same residue. Applying the $q$ factor of $L$ therefore multiplies that residue by $1+(q-1)=q$. Thus $qb',qc'$ have positive valuation at **every** place over $q$. The product of two such elements, with any translate on the second, still has positive valuation. Its trace to $K$ has integral valuation at least one there. This proves integrality of $T_{ij}$ at $q$ and the identical argument works at $r$. This trace proof needs no division by the cardinality of any other inertia group.

As in the one-letter construction $\overline{T_{ij}}=\epsilon T_{-i,-j}$ with a fixed sign. For $s=1,2$ choose $\gamma_s=1$ if $(-1)^s\epsilon=1$ and $\sqrt{-3}$ otherwise. With $i,j$ ranging from $0$ to $n-1$ define
$$
 \begin{split}
 R_1&=\frac{d\gamma_1}{n}\sum_{i,j} i(T_{ij}-T_{-i,-j}),\\
 R_2&=\frac{d\gamma_2}{n}\sum_{i,j}ij(T_{ij}+T_{-i,-j}),\\
 D(q,r)&=\operatorname{lcm}(\operatorname{den}R_1,\operatorname{den}R_2).
 \end{split}                                                            \tag{2}
$$
Both numerators before division by $n$ are ordinary integers, by conjugation and the conductor calculation. In particular $D(q,r)\mid n$.

## Reading the two coefficients

Fix $p^a\Vert n$ and project both angular coordinates to order $p^a$. Summing the Galois translates with the same projected labels gives the true smaller arrays. The correlation array of $T_{ij}$ is $qr$ times the group-ring product of the inverted first array and the second array, with the convention for the two generators chosen accordingly. It therefore projects by the same group homomorphism. The correction $L$ also projects to the corresponding integral correction since each norm sum is repeated $n/p^a$ times. The Eisenstein array has unit augmentation by regularity and the Artin array has zero augmentation.

In this product the Artin table generates the same ideal as the original bounded cubic period. Explicitly the proof of the integral comparison linked above works over $O[C_{p^a}^2]$: the missing-letter multipliers are units on both letters. Append its one fresh variable of increasing depth to this fixed product. The two normalized square roots have equal squares and nonzero common residual series up to sign, by the invertible residual tangent on the fresh axis. One sum or difference is regular over the finite local coefficient algebra by the maximal-ideal filtration argument there. Specializing and cancelling the fresh deletion unit gives the same ideal on this product. The point quotient generates the Pfaffian ideal there by [the integral product comparison](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md), as does the cubic table. All three curves are regular at $r$ by the chosen old splitting and scalar.

The $Y$ coefficient at the $r$ axis is zero. Hence multiplication by any unit preserves the ideal generated jointly by the $X$ and $XY$ coefficients, as does inversion. The two numerators in (2) read these same two coefficients up to units modulo $p^a$, since replacing $i,j$ by their negatives introduces the signs $-1,+1$ respectively. Consequently
$$
        v_p D(q,r)=a-\min\big(\ell_p,\nu_a b(q,r)\big),                  \tag{3}
$$
where $\ell_p$ is the truncated valuation of the original first coefficient at $q$ and $b(q,r)$ is the original two-letter coefficient of [R2853](../notes/2026-12-13-every-regular-first-conductor-tests-the-whole-primary-with-one-additional-involution-prime-and-the-exact-joint-law-of-the-two-coefficients.md). In particular $D(q,r)$ does not depend on angular generators.

## Simultaneous Frobenius variation

The variables on the right of (3) have the same independent laws as if the additional primes had been chosen separately. We verify compatibility because the different governing fields need not be disjoint over $K$.

Over $K$ use as abelian base the compositum $D$ of the $A[p^a]$ fields and the old cubic field. The element acting by $-1$ on every indicated torsion module and trivially on the cubic field exists by CM reciprocity: use the scalar local units $-1$ at the study primes and identity elsewhere. Equivalently one can prescribe them by the ray class theorem, with fixed old conductor data. Over $D$, all the finite governing fields of R2853, including the old angular quotients, normalized primitive cochains and auxiliary radicals, have prime-power degrees for their respective $p$. This follows by compositing the prime-power extensions in that proof with $D$. They are thus disjoint over $D$ for different $p$. A lift of order two of the specified base action exists since the kernel has odd order. It fixes the angular and radical tests as required. This proves existence of the simultaneous primes.

For the independent translations in the counting argument of R2853, the old $q$-angle directions remain available over $D$ by ramification at $q$. The kernel of the combined abelian base and old angles still has full ordinary point evaluations at each required precision. In the rational Galois group of the compositum the simultaneous minus scalar fixing the old angles is central and acts by minus one on the corresponding residual torsion, giving the same restriction injection and surjectivity as before. The commutator inputs over $D$ for each $p$ can now be chosen to be trivial on all other prime components by disjointness. Thus they preserve every other test and shift the chosen primitive coordinate with its full precision. The finite counting argument therefore gives (3) with
$$
          \min(\ell_p,\nu_a b(q,r))
                  \ \sim\ \min(\ell_p,v_p^*+\nu_a z_p),
       \qquad z_p\text{ independent uniform in }\mathbf Z/p^a .
$$
This argument counts on the prescribed base fiber, so no independence of the base Frobenius conditions is being presumed. The simultaneous attainment density is exactly
$$
                          \prod_{\ell_p>v_p^*}(1-1/p),
$$
which proves (1).

For an arbitrary first conductor the nontrivial denominator primes are therefore precisely accessible by one further conductor, with no loss of first-layer or higher precision. Producing infinitely many distinct denominator primes still requires information on the original sums beyond the conditional distribution.
