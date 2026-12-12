# An unbounded conductor exclusion from the norm-seven pairing of ternary periods

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM, $p>37$ an actual nonsplit normalizer prime, with Cartan field $K=\mathbf Q(\sqrt{-3})$. Use either actual product $\theta=\eta\psi$ or $\beta\eta\psi$ of [the ternary direction theorem](R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md) under its hypotheses, and assume $\theta$ unramified at **both** two and three. Suppose the conductor away from $p$ is a product of an arbitrary finite set $U$ of primes of [the inertia class $\mathcal S_p$](R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md), with local unit character of order three at each. Write
$$
               N=p+1,\quad L=2^{v_2(N)},\quad P=3^{v_3(N)} .
$$
Then, with an absolute constant,
$$
                         L\ll P^2\,4^{\omega(N)}\log^7 p.             \tag{1}
$$
In particular, for every $\varepsilon>0$, if $L\ge P^2p^\varepsilon$, all sufficiently large original $p$ are excluded under the stated conductor hypotheses, even for integral $J$. Neither the size of the conductor nor the degrees of the Hecke fields occur in the threshold.

## 1. Fixed systems and the integral pairing

Fix $\alpha$ primitive of order $p-1$. In the marked space at discriminant three use the algebra $K+Kj$, $j^2=-1$, $jx=\bar xj$, the order $R=\mathcal O_K+\mathcal O_Kj$, and the residue character $\nu$ of order four as in [the ternary period proof](R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md). The unit group modulo signs is $H=S\rtimes\langle j\rangle$ where $S=\mathcal O_K^\times/\{\pm1\}$ has order three. Its action on the residue line at three is trivial on $S$ and equals $-1$ on $j$: $\zeta_3$ reduces to one and $j$ has projective residue of order two. Take the natural optimal embedding of $K$, so at $p$ one has $S\subset T$ and $j$ reverses $T$.

Work in the $H$-invariants of the tensor of $\nu$ with the homogeneous model $V_\alpha$, and in the dual model with parameters $\nu^{-1},\alpha^{-1}$. Use the same place above three in both models and intersect each invariant space with its usual function lattice. For invariant vectors $X,Y$ in these lattices the bilinear pairing
$$
                          [X,Y]=\frac13\sum_{x\in\mathbf P^1(\mathbf F_p)}
                                                    X(x)Y(x)         \tag{2}
$$
is integral: products are independent of representatives and constant on the free $S$-orbits. It reduces by summing one term per orbit. In particular it is well-defined on the reductions of the lattices. The Hecke operators away from $3p$ preserve both lattices by the left and right unit orbit computation in §2 of the inertia class proof. The two actions are adjoint in (2): inversion of a norm-$q$ element is quaternionic conjugation up to a scalar, permuting the norm-$q$ set and interchanging left and right orbits. Thus the pairing is zero between distinct complex eigenpackets. For each fixed type each packet contributes a single line in either space.

For $a\in\Gamma=(\mathbf Z/N)^\times$ use the actual angular character $\theta^a$ in the first model and $\theta^{-a}$ in the dual. Write $\mathcal F(a)$ for the systems having the joint Mordell–Weil vanishing of the ternary period theorem over the common actual field for this exponent. Both signs give the same vanishing by the reflection over $\mathbf Q$. The eigenvalues of the away Hecke operators for trivial central character are real, and the inverse finite types are isomorphic. Thus the same sets apply in the dual calculation. They are simultaneously permuted under multiplication on $\Gamma$, by extending automorphisms of $\mathbf Q(\zeta_N)$ trivially on $\mathbf Q(\zeta_{p-1})$ and then to all coefficients. Their common size $t$ is also independent of the chosen primitive $\alpha$. The operator argument of the ternary direction theorem and [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) give
$$
                                  t\ll\log p,                        \tag{3}
$$
trivially if $t=0$. Indeed if positive, this is precisely the count sufficient there for integrality and $1+h(J)\ll p^2\log p/t$, against $1+h(J)\gg p^2$.

## 2. Returning to the maximal order without losing a factor three

Let $\chi$ be the prime-to-three part of $\theta$. It factors through the ring class group of conductor $p$. Let $d$ be its angular order there and $g=N/d$. By the local calculation for the actual product,
$$
                                  g\le54P .
$$
We can assume $d>2$, since otherwise (1) follows. Let $w_a(x)=\alpha(N_{p^2/p}x)\kappa^a([x])$ denote the angular vector of $\chi^a$, where $\kappa$ is its local character of order $d$ with the appropriate inversion convention. Here $N_{p^2/p}$ is the finite-field norm. Let $J_0=\pi_\alpha(j)$ on the principal series alone. The initial vector, up to a nonzero scalar unit, is
$$
                                 W_a=(1-J_0)w_a .                    \tag{4}
$$
Indeed the maximal order of $K$ has one class, and averaging over $H$ reduces to the two $S$-cosets since $\kappa$ kills $S$. Use the dual formula for $W'_b$ with inverse characters.

We justify that there are integral characteristic-zero vectors $X_a,Y_b$, supported on $\mathcal F(a),\mathcal F(b)$ respectively, reducing to (4) and its dual. At each squarefree $m\mid\prod_{q\in U}q$ use the base classes of $\mathcal O_m$ with the $p$-angular vector, and the **sum over the unit orbit without repetition** for every class. In detail use the unnormalized sum over $H$ of the inertia class proof divided by $|\mathcal O_m^\times/\{\pm1\}|$, which is three at $m=1$ and one elsewhere. For the initial character $\chi^a$ at $m=1$ this is (4) as an integral identity, before reduction. For $m>1$ there is no division. At the final $m$ use the actual $\theta^a$, whose phases and angular vector reduce to the ones for $\chi^a$. If $U$ is empty the character already kills $S$ locally at $p$, by the global unit identity and unramifiedness everywhere else, and the same two-coset formula applies before reduction. These orbit sums are scalar multiples of the genuine projected period at the final conductor by the marked fibre formula, including the smaller fibre $T/S$ in the maximal-order case.

The residual recurrence is
$$
                   Z_{mq}=(T_q-z_q^a-z_q^{-a})Z_m,\qquad q\nmid m,
                     \quad z_q=\bar\chi(\mathfrak q),               \tag{5}
$$
for each added $q$. At $m>1$ this is §3 of the inertia class proof. At $m=1$ the two horizontal lines are fixed by $S$. The $q-1$ descending lines have free $S$-action since $q>p$ and a nontrivial unit has exactly the two eigenlines. Their orbits of three index the base classes of conductor $q$ by the order unit sequence. In the full $H$ sum each orbit contributes three identical translated $H$ sums, since the initial angular character is trivial on $S$. Dividing the initial sum by three therefore gives exactly one full sum per descending class. This proves (5) without dividing a residual identity by three. Equivalently this calculation may first use the prime-to-three character over characteristic zero and then reduce.

The operators in (5) are invertible on the reduced invariant lattice by (2) of the inertia class theorem. Apply inverse integral lifts separately to each final vector as in [the joint rank proof, §1](R2119-joint-residual-rank-forces-large-cyclotomic-subfields-in-the-actual-good-systems.md). They preserve the supports, which lie in the specified good sets by the genuine period and rank comparison. Do the same at the one chosen place with the dual data. This proves the assertion about $X_a,Y_b$.

## 3. Two off-normalizer terms of norm seven

Consider the integral matrix $[X_a,T_7Y_b]$. Over characteristic zero it factors with one rank-one term per good system as in [the rank conflict theorem](R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md), by §1. We compute its reduction on (4), lifting those initial vectors with prime-to-three characters to do the pairing. Put $\varpi=\sqrt{-3}$ and $h_\pm=2\pm\varpi j$. For norm seven, besides the two horizontal representatives in $K$, representatives for the **right** $H$-orbits are
$$
                             s h_\pm,\qquad s\in S .
$$
Indeed the two quadratic norms in $R$ must be $7,0$ or $4,3$ in some order, by the Eisenstein norm form. Right multiplication by $j$ interchanges the orders. The elements of norm four are twice units and those of norm three are $\varpi$ times units. Normalize the first coordinate to two by a right unit in the mixed case. The second coordinate then runs over $\varpi$ times the six units, with the squares of units giving the indicated three left translates for each sign. The representatives $sh_\pm$ have rational nonzero residue at three, so the residue character factors are all one.

Take $B\mid d$ a power of two and $a\equiv1,\ b\equiv v\bmod B$, $v$ odd and $v\not\equiv\pm1\bmod B$. The horizontal terms pair to zero by torus orthogonality: the two pairs of characters $\kappa^{\pm a},\kappa^{\pm b}$ are disjoint. The three translates by $S$ contribute equally to the ordinary sum pairing, cancelling the denominator three of (2). Conjugation by $j$ interchanges $h_\pm$, and $J_0$ and its dual both have sign $-1$ on the vectors (4), so the two pairings are equal. Moreover at $p$ conjugation by $\varpi$ interchanges $h_\pm$ and commutes projectively with $j$. Its eigenvalue on $w_a$ and on the dual $w'_b$ is the same sign for all these odd exponents because $[\varpi]$ has order two. Thus in the ordinary sum pairing, denoted by parentheses, simultaneous conjugation by $\varpi$ also allows changing $h_-$ to $h_+$ between either unprojected vector and its $j$-translate. Expanding (4) therefore gives exactly
$$
        4\big((w_a,\pi^\vee(h_+)w'_b)-
                              (w_a,\pi^\vee(h_+j)w'_b)\big),          \tag{6}
$$
where $\pi^\vee$ is the dual principal series. In detail the term with $j$ on both vectors changes $h_+$ to $h_-$, and the term with $j$ only on the left changes it to $h_-j$ projectively. All expansions after cancellation of the three translates are integral. This calculation is made at the initial lifts and then reduced, using the integrality on the saturated lattice of (2).

The two terms in (6) each have form (2) of the rank conflict theorem, with inverse character on the second factor, nonzero weights independent of the exponents, and projectivities given by the inverse matrices. Both are outside the torus normalizer, and they lie in **different** $T$ double cosets. In the model $z\mapsto az+b\bar z$, multiplication on either side preserves $N(b)/N(a)$. Here $j$ acts by conjugation times a scalar of norm $-1$, so the ratios are $-3/4$ and $-4/3$. Inversion preserves the ratio by the inverse matrix formula. These residues are distinct for $p>37$.

## 4. Rank contradiction

The lower bound (3) of the rank conflict theorem holds up to absolute constants for (6). Indeed isolate the first graph at the original positions after the two primitive filters, writing $S_0=B\,2^{\omega(d)}$. As there, its own shifts cost at most $2(g S_0)^2$ exceptional directions. The second graph costs at most another $2(g S_0)^2$: the same equation between projectivities cannot be an identity by the distinct double cosets. Column support is at most $2g S_0^2$. Hence every displayed block has rank at least
$$
                           \frac{N}{2(gS_0)^2}-2.                   \tag{7}
$$

Choose $B$ the smallest power of two exceeding $4\max(1,t)^2$, so $B\ll\log^2 p$. If $B\nmid d$, then $L<gB$, sufficient for (1). Otherwise (1) already follows if $N\le 8(gS_0)^2$. In the remaining range (7) is positive, so $t>0$. By (1) of the rank conflict theorem some such block has rank at most $tNB/L$. Comparison gives
$$
                  L\ll t B^3g^2\,4^{\omega(d)}
                            \ll P^2\,4^{\omega(N)}\log^7 p .
$$
This proves (1). Since $4^{\omega(N)}=p^{o(1)}$, the stated exclusion follows. No assertion about a common scalar field of definition for different Hecke lines is used.
