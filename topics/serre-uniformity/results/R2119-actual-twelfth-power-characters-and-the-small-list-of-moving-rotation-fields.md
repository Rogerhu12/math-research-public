# Actual twelfth-power characters and a small exceptional list of moving rotation fields

**Status: proved structural input; no additional coverage is counted.** The stronger [antipodal plane-model theorem](R2119-the-antipodal-plane-model-and-sparsity-of-all-original-exceptional-invariants.md) already bounds *all* original exceptional pairs in a height box by $O_\epsilon(X^\epsilon)$, with an explicit subpower growth rate. The weaker total count below is retained only as a separate arithmetic argument. Its useful output is the exact oriented twelfth-power class-group ambiguity, a list defined by quadratic characters independently of the original curve and the level, and the common residue collision estimate while the rotation field varies. None of them alone excludes an individual point.


Let $\mathcal E(X)$ consist of the non-CM rational $J$ of multiplicative height at most $X$ for which some elliptic curve over $\mathbf Q$ with invariant $J$ has some nonsurjective prime $p>37$. Then

$$
                         \#\mathcal E(X)\ll_\epsilon X^{1/4+\epsilon}.       \tag{1}

$$
Both the field and the prime may vary with $J$. Count distinct invariants once. The proof also puts all but $O_\epsilon(X^\epsilon)$ of the invariants in a list of $O_\epsilon((\log X)^{C_\epsilon})$ possible rotation fields. The list uses quadratic Dirichlet characters alone. On each listed field of absolute discriminant $D$ and at each sufficiently large $p$, the original points satisfy two separate bounds

$$
 \ll_\epsilon X^\epsilon
       \min\!\left\{|\mathrm{Cl}(K)[p+1]|,\ 1+\sqrt{X/D}\right\}.           \tag{2}

$$
A fixed finite window of primes contributes finitely many rational invariants. The bounds do not preclude an infinite sequence of original exceptional primes.

## 1. Congruence conditions on the same invariant

Put $J=A/B$ in lowest terms with $B>0,\ |A|,B\le X$. By [R1](R1-exact-remaining-image.md) the image of an exceptional $p>37$ is the full nonsplit normalizer $N$. Write $C$ for its Cartan, $K$ for the imaginary quadratic field of $N/C$, and $D_0$ for the odd part of $D=|\operatorname{disc}K|$. The prime $p$ is unramified and inert in $K$ by [R5](R5-quadratic-self-twist-and-inertness.md).

At a pole $q$ of $J$, make the local quadratic twist to the Tate curve; scalar twists preserve both the normalizer and its quotient. The case $q=p$ is impossible: inertia is in $C$ by unramifiedness in $K$, but Tate inertia is triangular and has a nontrivial ratio of diagonal characters (the mod $p$ cyclotomic character is surjective on inertia). An element of $C$ with two eigenvalues over $\mathbf F_p$ is scalar. For $q\ne p$, the Tate unipotent over inertia must be trivial since $p\nmid|N|$. Over the maximal unramified extension all units have $p$-th roots, and ramification in the Kummer extension for the $p$-th root of the Tate period is thus trivial exactly if $p$ divides its valuation, which is $-v_q(J)$. Inertia on the original representation here is scalar, so $K$ is unramified at the pole. It follows that $B=b^p$ for a positive integer $b$.

Every odd ramified prime of $K$ ramifies in the two-division sign field of the original curve by [R1318, §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). This sign field is $\mathbf Q(\sqrt{J-1728})$, with the trivial sign allowed. At an odd ramified prime $q$, the preceding paragraph excludes $q\mid B$, so $v_q(A-1728B)$ is positive odd. Since odd ramification in a quadratic field has discriminant exponent one,

$$
       D_0\mid A-1728B,\qquad D\le8D_0\le 8\cdot1729 X.                  \tag{3}

$$
The case $A=1728B$ is CM. Masser–Wüstholz, main theorem (a), with its logarithmic Weil height of $j$, gives $p\le c(1+\log X)^\gamma$ with absolute $c,\gamma$. All quadratic twists have the same height input. For any constant $P$, the union for $37<p\le P$ is finite by the genus and Faltings argument in [the fixed-field count](R2119-subpolynomial-counts-at-a-fixed-two-division-sign-or-rotation-field.md). That paper also proves the two finite-field counting ingredients we use below (the second in the special case of trace zero). [Masser–Wüstholz, *Galois properties of division fields of elliptic curves*, Bull. London Math. Soc. 25 (1993), 247–254, main theorem (a); author preprint](https://archive.mpim-bonn.mpg.de/id/eprint/2936/1/preprint_1991_39.pdf).

At $q>3,\ q\ne p$, any finite $J\bmod q$ other than $0,1728$ has a good local twist, given by $y^2=x^3-3ux-2u$, $u=J/(J-1728)$. Include the three residues $0,1728,\infty$ throughout. An inert $q$ forces trace $0\bmod p$, since the external coset of $C$ is traceless. At a split $q$, any Frobenius on such a good twist belongs to $C$.

Here are the precise residue counts. For one semisimple conjugacy class of matrices of determinant $q\bmod p$, the number of nonspecial $j_0\in\mathbf F_q$ admitting it is at most

$$
  \frac{2H_{p,q}}{|Z_{\rm SL_2}(g)|},\qquad
  H_{p,q}=q+1+2g_p\sqrt q,\qquad g_p=1+(p-6)(p^2-1)/24.                \tag{4}

$$
Indeed on the full-level curve for a fixed primitive pairing, $B'\mapsto \sigma(B')g^{-1}$ descends the component to $\mathbf F_q$, since $\det g=q$. The power given by the order of $g$ restores the usual Frobenius action on that component. The centralizer in $\mathrm{GL}_2$ has surjective determinant (split or nonsplit torus, or all of $\mathrm{GL}_2$ for a scalar). Therefore a basis with matrix $g$ can be chosen with the prescribed pairing. Its $|Z_{\rm SL_2}(g)|$ translates, modulo the geometric automorphisms $\{\pm1\}$, give at least $|Z_{\rm SL_2}(g)|/2$ distinct points of the twist. The Weil bound gives (4). All noncentral semisimple centralizers here have size $p-1$ or $p+1$. In particular the trace-zero residue set (including the three extra residues) has size at most $Cq/p$ for $q>4p^6$. [Castryck–Hubrechts, §2, eq. (1)](https://arxiv.org/pdf/0902.4332).

For the union of all classes meeting $N$, without specifying $K$, the residue count is

$$
       \le (1/2+O(1/p))H_{p,q}+3.                                       \tag{5}

$$
In the Cartan, the characteristic polynomial is irreducible or the matrix is scalar. The number of traces $s$ with $s^2-4q$ nonsquare is $\le(p+1)/2$: the sum of the quadratic symbol of $s^2-4q$ is $-1$, by counting factorizations $(s-y)(s+y)=4q$. Nonzero such traces come in pairs $s,-s$. At a nonspecial invariant either choice can be realized whenever its negative can, by quadratic twisting over $\mathbf F_q$. Thus each pair costs at most $2H_{p,q}/(p+1)$ by (4) for just one member. The trace-zero case (including the external coset) costs $2H_{p,q}/(p-1)$. The at most two scalars cost $4H_{p,q}/|\mathrm{SL}_2(\mathbf F_p)|$. This proves (5), in particular uniformly

$$
                   \nu_N(q)\le (1/2+O(1/p))q\qquad(q>4p^8).             \tag{6}

$$

## 2. Sieve a moving set of inert primes without summing over fields

Fix $0<\eta<1/10$, let $Q=X^\eta$, and use primes $\sqrt Q\le q\le Q$. Let $I(\chi)$ be the sum of $(\log q)/q$ on this interval over the inert primes of a primitive quadratic character $\chi$. Apart from $O_\eta((\log X)^{C_\eta})$ characters of conductor at most $8\cdot1729 X$, one has $I(\chi)\ge c_0\log Q$ for an absolute $c_0>0$.

To see this, cover all but a bounded logarithmic length of the interval by disjoint full dyadic intervals $[Y,2Y)$. On any such interval let $M\asymp Y/\log Y$ be its prime count. Choose an integer $r>6/\eta$ so $Y^r\ge (8\cdot1729 X)^2$ for all large $X$. Write $(\sum_{Y\le q<2Y,\ q\ {\rm prime}}\chi(q))^r=\sum_{n\le(2Y)^r}a_n\chi(n)$. Each $a_n\le r!$ by unique factorization, and $\sum a_n=M^r$, hence $\sum |a_n|^2\le r!M^r$. The multiplicative large sieve therefore bounds the number of primitive characters with absolute prime sum $>M/3$ by

$$
    (3/M)^{2r}\big((8\cdot1729 X)^2+(2Y)^r\big)r!M^r
                    \ll_\eta(\log X)^r .

$$
For clarity, the multiplicative inequality follows from the additive large sieve at reduced fractions $a/m$, $m\le8\cdot1729X$, with spacing at least $(8\cdot1729X)^{-2}$. For primitive $\chi\bmod m$, its Gauss sum has absolute value $\sqrt m$, and $\tau(\bar\chi)\sum a_n\chi(n)=\sum_{a\bmod m}^*\bar\chi(a)\sum a_n e(an/m)$. Bounding the sum of their squares by character orthogonality over all characters gives at most $\varphi(m)/m$ times the sum of the additive squares at the reduced fractions for this $m$. [H. L. Montgomery–R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 1, equation (1.4), p.119](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf).

Only $O_\eta(1)$ primes of a dyadic interval divide a given conductor of the indicated size. Thus every primitive quadratic character outside the union of the exceptional lists has at least $M/4$ inert primes in every full interval, for $X$ large. Each full interval contributes $\gg1$ to $I(\chi)$; summing proves the claim, and also describes the list independently of any curve or prime $p$.

For a fixed $p$, take all $N_0$ distinct original $J$'s with actual character outside the list, and let $n_q$ count those for which $q$ is inert. The finitely many $p$ below any fixed threshold can be set aside. All primes in the interval exceed $4p^8$ for $X$ large, by the height bound. Put $w_q=(\log q)/q$. Then $\sum_q w_qn_q\ge c_0 N_0\log Q$, and $\sum_q w_q\ll\log Q$. By Cauchy's inequality,

$$
                   \sum_q w_q n_q^2\gg N_0^2\log Q.

$$
At $q$, the $n_q$ inert points all reduce to a single common trace-zero set of at most $Cq/p$ residues in $\mathbf P^1(\mathbf F_q)$, irrespective of their different fields. Hence their colliding pairs number at least $(p n_q^2/(Cq)-n_q)/2$. Distinct rational invariants have nonzero primitive coordinate determinants of absolute value at most $2X^2$. Summing the collision lower bound weighted by $\log q$ and comparing with these determinants gives

$$
               c pN_0^2\log Q\le N_0^2\log(2X^2)+O(N_0 Q)

$$
with absolute constants. If $p>P_\eta$ for a sufficiently large constant depending only on $\eta$, then $N_0\ll Q/\log X$. The polylogarithmic number of candidate primes proves the asserted subpower count outside the list (reduce $\eta$ to absorb all logarithms).

## 3. The number of admissible twelfth-power characters for a listed field

Fix $K,p$ with $p$ inert, and one identification $\mathcal O_K/p=\mathbf F_{p^2}$. The actual Cartan character $\lambda$ on $G_K$ can be replaced by its conjugate $\lambda^p$, without changing Frobenius traces. By [R63, §2, (63.8)](R63-all-prime-classes-and-quotient-discriminant-growth.md), after this orientation choice $\mu=\lambda^{12}$ is unramified away from $p$ and its ideal character on the fractional ideals $I^{(p)}$ prime to $p$ satisfies

$$
               \mu((\alpha))=(\alpha\bmod p)^{12}
                        \quad(v_p(\alpha)=0).                           \tag{7}

$$
R63 derives this using the two possible twelfth-power inertia signatures and local reciprocity; its §2 applies also to class number one. It allows all reduction types at the primes away from $p$. There is no requirement of full tame inertia on the original linear representation. For every prime ideal $\mathfrak q\nmid p$, its image under $\mu$ has finite-field norm equal to $(N\mathfrak q)^{12}\bmod p$, by the determinant of the representation and the cyclotomic Frobenius value. This holds also at original bad reductions since $\mu$ is unramified and inertia has determinant one there.

If two actual oriented $\mu$'s occur for this $K,p$, their quotient is trivial on all the principal ideals in $I^{(p)}$ and takes values in the norm-one subgroup of order $p+1$. The quotient of $I^{(p)}$ by these principal ideals is exactly $\mathrm{Cl}(K)$: the unique missing prime ideal is $(p)$, hence principal. This bounds the number of possibilities by $\#\operatorname{Hom}(\mathrm{Cl}(K),\mathbf Z/(p+1))=|\mathrm{Cl}(K)[p+1]|$, whether or not any such extension exists.

For a fixed possibility $\mu$, an inert $q\nmid 6pD$ still gives just trace zero. For a split $q$, fix either prime $\mathfrak q\mid q$. Frobenius on a good twist has an eigenvalue $u\in\mathbf F_{p^2}^\times$ satisfying $u^{12}=\mu(\mathfrak q)$; the other eigenvalue is $u^p$. A quadratic twist changes only signs and leaves $\mu$ unchanged. There are at most twelve choices of $u$, each specifying at most one semisimple conjugacy class. This includes the scalar case. At every $q\nmid 6pD$ above $4p^8$, (4) now gives a residue set of size $O(q/p)$, uniformly in $\mu,D,p$, including $0,1728,\infty$.

Apply the ordinary projective collision estimate to $J$ at all primes in $[\sqrt Q,Q]$ apart from divisors of $6pD$. Their excluded weight $\sum(\log q)/q$ is $O(\log(6pD)/\sqrt Q)=o(1)$. Pair determinants are still at most $2X^2$. As in §2 (now every point has the small residue set at every allowed prime), at most $O_\eta(X^\eta)$ invariants occur for each $\mu$, for $p>P_\eta$. Consequently the first bound in (2) holds with $\eta$ in place of $\epsilon$. This count works for every individual field in the entire conductor range, including fields having few small inert primes.

## 4. The interval forced by actual ramification

For a fixed field and a fixed $p>P_\eta$, there are at most $X^{1/p}\le X^\eta$ denominators $B=b^p$, after increasing $P_\eta$. For one such denominator (3) gives $A=1728B+D_0 m$, with $m$ lying in an interval of length at most $2X/D_0$. Put $V=2+2X/D_0$. If $V<X^\eta$, the trivial $O(V)$ count suffices. Otherwise choose $R=V^{1/2+\eta}$, and use primes $R^{\eta/10}\le q\le R$ away from $6pBD$. All these primes exceed $4p^8$ for large $X$. Reduction $m\mapsto A/B=1728+(D_0/B)m$ is bijective on $\mathbf F_q$. Therefore (6) gives at most $(1/2+\eta/10)q$ possible residues of $m$ for $p$ sufficiently large in terms of $\eta$. The omitted divisor-prime weight is $O(\log(6pBD)/R^{\eta/10})=o(1)$. The prime number theorem and partial summation give

$$
  \sum_{q\ {\rm used}}\frac{\log q}{\nu_N(q)}
    \ge \frac{(1-\eta/10+o(1))\log R}{1/2+\eta/10}
    >(1+c_\eta)\log V.

$$
The last strict inequality follows on substituting $\log R=(1/2+\eta)\log V$. As $|m_i-m_j|\le V$, Gallagher's collision argument gives $O_\eta(R/\log V)$ possibilities at this denominator. Including the small $V$ case and summing denominators yields

$$
     \ll_\eta X^{3\eta}\big(1+\sqrt{X/D}\big)                           \tag{8}

$$
for each pair. Here $D/D_0\le8$. This proves the second estimate of (2) after decreasing $\eta$.

For completeness, $h_K\ll\sqrt D\log(2D)$: Minkowski's bound gives a representative of norm $O(\sqrt D)$ for each ideal class. In a quadratic field the number of ideals of norm $n$ is at most the divisor function (check split, inert and ramified prime powers multiplicatively), and summation gives the bound. Combining this with §§3–4, the smaller of the bounds at each listed field is

$$
    \ll_\eta X^{4\eta}\min\big(\sqrt D,\ 1+\sqrt{X/D}\big)
       \ll_\eta X^{1/4+4\eta}.

$$
Indeed divide at $D=\sqrt X$. The list has polylogarithmically many fields, as does the prime range. Choosing $\eta$ sufficiently small relative to $\epsilon$, adding the finite small-prime window and the count from §2 finishes (1).

The proof gives a test on an individual original pair as well. For $p>P_\eta$, either its field appears in the character list, with odd discriminant part dividing $A-1728B$, or the original's traces vanish modulo $p$ (or give one of the three distinguished residues) on a set of primes in $[X^{\eta/2},X^\eta]$ of weight at least $c_0\eta\log X$. Neither alternative forces a contradiction for a single exceptional point.
