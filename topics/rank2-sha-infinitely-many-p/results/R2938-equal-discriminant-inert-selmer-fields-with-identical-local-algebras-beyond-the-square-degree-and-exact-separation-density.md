# R2938 — Equal-discriminant inert Selmer fields with identical local algebras beyond the square degree and exact separation density

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-equal-discriminant-inert-selmer-fields-with-identical-local-algebras-beyond-the-square-degree-and-exact-separation-density.md)。以下保留全部证明正文。

# Equal-discriminant inert Selmer fields with identical local algebras beyond the square degree and exact separation density

Work with $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the full CM ring $\mathcal O$. For all sufficiently large inert $p$ write
$$
 q=p^2,\qquad \mathcal O_p=\mathcal O\otimes\mathbf Z_p,\qquad
 S_a=\mathcal O/p^a,\qquad
 s=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
There are absolute positive constants $c,c'$ for this fixed curve with the following property. For every pair of integers $0\le b<a$ there exist at least
$$
             c' q^{(a-b)(s-1)}                                      \tag{1}
$$
pairwise nonisomorphic degree-$n=q^a$ fields over $K$, with the same discriminant and with isomorphic local étale algebras at every place of ramification and at every prime ideal of $K$ of norm at most
$$
                    X_b=c q^{b+2}\log q.                             \tag{2}
$$
The fields are the root fields defined by actual compact usual Selmer classes. The allowable directions for fixed $b$ are unions of residue neighborhoods independent of $a$. No conjectural analytic input is used. At $a=1$, (1) gives $\gg n^{1+\operatorname{corank}\Sha[p^\infty]}$ fields indistinguishable at every prime ideal of norm at most $c n^2\log n$. At arbitrary $a$ the entire discriminant family before sieving has at least $q^{a(s-1)}$ members.

Two distinct fields coming from directions congruent modulo $p^{a-1}$ have different local étale algebras on a set of prime ideals of natural density **exactly $2/n^2$**. At $a=1$ this applies to every pair of distinct directions. In particular the common initial local data come from fields with genuinely distinct relative permutation characters.

For the two fixed rational points alone one can at the same time require agreement at *every rational prime inert in $K$*, with no size cutoff. In that two-point construction (2) consequently holds for all rational primes $\ell\le X_b$, including those whose prime ideal in $K$ has norm $\ell^2$. After identifying the pairs of $K$-fields interchanged by complex conjugation, the indicated top-digit pairs in this subfamily have distinct rational Dedekind zeta functions and their exact rational prime separation density is also $2/n^2$. The result retaining the full exponent $s-1$ in (1) uses prime ideals of $K$ with the norm cutoff (2).

## The common field for the complete compact rational group

The usual inverse-limit Kummer sequence gives the compact Selmer lattice $\mathfrak S$ as an extension of $T_p\Sha(E/\mathbf Q)$ by $E(\mathbf Q)\otimes\mathbf Z_p$. For all sufficiently large $p$ this is free of rank $s$. Its reduction in $H^1(\mathbf Q,E[p])$ is injective on $\mathfrak S/p$: the lattice in $H^1(\mathbf Q,T_pE)$ is saturated, since the local quotient by the completed point group embeds in the torsion-free $T_p H^1(\mathbf Q_v,E)$ by local Kummer theory; the mod-$p$ cohomology sequence then gives injectivity. Finiteness of the finite Selmer groups and Mordell–Weil finite generation give the usual finite ranks here, without a finiteness hypothesis on the primary group.

Take an integral basis. Its residual classes restricted to $K$ are independent over $\mathbf F_q$. Restriction from $\mathbf Q$ is injective by corestriction, as $p$ is odd. A dependence with coefficients in $\mathbf F_q$ can be written as a real and a nonreal scalar times a real relation. The restricted classes are conjugation invariant, so subtracting the conjugate separates the two $\mathbf F_p$ relations. The mod-$p$ affine Kummer image over $K(E[p])$ is then all of $\mathbf F_q^s$, by the scalar row and $H^1(\mathbf F_q^\times,E[p])=0$ argument of R2934, equally valid for Selmer cocycles. Over the full torsion tower it still surjects modulo $p$ because that tower is abelian over $K$, whereas $-1$ acts by negation on translations. Compact Nakayama consequently gives the full image at all depths using one choice of compatible cocycles. The joint group over $K$ at level $a$ is
$$
                     (S_a^+)^s\rtimes S_a^\times .                   \tag{3}
$$
Every unimodular row $h$ modulo $p^a$, up to a unit, gives a degree-$q^a$ root field, by projecting the affine action to one copy of $S_a$. Its normal closure is characterized by the kernel of $h$ on the translations. Thus distinct projective rows give nonisomorphic fields over $K$. At most two may become isomorphic over $\mathbf Q$ since every such odd-degree extension of $K$ has $K$ as its unique quadratic subfield.

Use local Kummer to choose $p$-adic integral coordinates for the $s$ rational compact classes in the pro-$p$ completion of $E(\mathbf Q_p)$, a copy of $\mathbf Z_p$. After base change to $K_p$ the coefficient ring is $\mathcal O_p$. If the local vector is nonzero, divide its coordinates by their common maximal $p$-power (using a generator of the local free group), and let $\lambda\in\mathbf F_p^s\setminus0$ denote the resulting residue vector. It is nonzero here because the basis spans the rational point group, which has positive rank. Every row outside the residual hyperplane $h\cdot\lambda=0$ generates the same entire local $\mathcal O_p$-submodule. For two such rows a local CM unit identifies their completed point classes, hence, by lifting the unit modulo $p^a$ and translating a division, identifies their entire finite étale fibers as in R2934. At the fixed bad primes all local classes vanish for big $p$, by local point compactness; at every other good prime away from $p$ the usual unramified local condition gives unramified fibers. Thus all maximal rows have identical discriminants and local étale algebras at the possibly ramified places. Their number is $q^{a(s-1)}$: the complement of a hyperplane in $\mathbf P^{s-1}(\mathbf F_q)$ has $q^{s-1}$ points, each with $q^{(a-1)(s-1)}$ lifts. There is no assumption that the lattice spanned locally by the two known points is already the full local Selmer lattice.

## A uniform affine exclusion at each good prime

Use an integral lift of a Frobenius element in the common tower at $\mathfrak l\nmid pN_E$, and denote its coordinates by $(v,u)$ with $v\in\mathcal O_p^s$ and $u\in\mathcal O_p^\times$. In the field associated to row $h$, the Frobenius permutation is the affine map
$$
                       z\longmapsto uz+h v \quad\text{on }S_a.        \tag{4}
$$
Isomorphic permutations yield identical unramified local étale algebras. If two translation terms differ by a multiple of $u-1$, translation conjugates the maps. If they have the same $p$-adic order truncated at $a$, multiplication by a unit conjugates the maps. These are two separate sufficient tests.

For $b\ge1$ fix a maximal projective row modulo $p^b$ and use an affine chart with one coordinate fixed equal to one. For $b=0$ fix merely such a chart, in coordinates where the local maximal condition holds throughout the chart: use a change of basis over $\mathbf Z_p$ putting the nonzero residual rational vector $\lambda$ on the first coordinate, then normalize $h_1=1$. This change of basis preserves (3). For each place with $v_p(u-1)\le b$, all rows under consideration, agreeing modulo $p^b$, satisfy the translation-conjugacy test. This also applies to every row of the chart when $b=0$ and $u-1$ is a unit.

At any remaining place remove at most one affine hyperplane in the $s-1$ free coefficients of the first new residue digit; all other lifts give the same permutation, simultaneously at every $a>b$. Indeed, if $v=0$ nothing is required. Otherwise divide $v$ by $p^j$ where $j=\min_i v_p(v_i)$, obtaining $v'$. Write $h=h_0+p^b t$ in the free coordinates. If $h_0v'$ already has valuation less than $b$, all values have the same valuation. Otherwise the first possibly nonzero digit of $hv'$ is the affine functional
$$
            p^{-b}h_0v'+\sum_{i\ {\rm free}} t_i v'_i\pmod p.        \tag{5}
$$
This functional cannot be identically zero: if every free-coordinate coefficient vanishes, the fixed coordinate of $v'$ is a unit, hence $h_0v'$ is already a unit. For $b=0$ the same case gives a nonzero constant. Outside the possible zero hyperplane the valuation of $hv$ is identically $j+b$, so the unit-conjugacy test applies at every larger depth. In the $b=0$ chart $h_0$ denotes its point with all free coordinates zero. This proof uses actual Frobenius classes, so no equidistribution in the unknown translation extension is being assumed.

## Counting the necessary primes

It suffices to count primes of $K$ with $u\equiv1\bmod p^{b+1}$ and norm at most $X_b$. At a good prime away from $p$, the CM Grössencharacter gives $u$ as the image of an algebraic integer generating the ideal $\mathfrak l$ (changing the CM embedding only conjugates the congruence). In particular every such prime is in the principal ray class modulo $p^{b+1}\mathcal O$. This also follows from inclusion of the ray class field of this modulus in the full division field. Let $Q=q^{b+1}$ denote the norm of the modulus. Its ray class number is bounded below by a fixed positive multiple of $Q$, uniformly in $p,b$, by the ray class exact sequence and the finite unit group. The number-field Brun–Titchmarsh theorem of Hinz–Lodemann, Theorem 4, therefore bounds the required count by
$$
                         \ll_K \frac{X_b}{Q\log(X_b/Q)}.             \tag{6}
$$
Its error factor is bounded for $X_b/Q\to\infty$. With (2) the right side is at most $C_K c q$ for all large $p$, independently of $b$. Choose $c$ sufficiently small that this is at most $q/3$. A hyperplane costs at most $q^{s-2}$ of the $q^{s-1}$ next digits. Retain all other digits and all their higher lifts. This yields (1), with for example one half of the original digit space remaining, and proves the simultaneous local assertions. The constants are independent also of $s$.

## Exact density at the last digit

Take two different rows that coincide projectively modulo $p^{a-1}$; at $a=1$ take any two distinct rows. Coordinates and scaling arrange that the pair of translation evaluations of a uniform element of $(S_a^+)^s$ has the law
$$
                      x,\quad x+p^{a-1}z,
 \qquad x\ \mathrm{uniform\ in}\ S_a,\quad z\ \mathrm{uniform\ in}\ \mathbf F_q,
                                                                    \tag{7}
$$
independently. This follows by Smith reduction, with one unit row and second row independent in its last relative digit. For $a=1$ one can take the two outputs independent, which has the same law (7). For a scalar $u\ne1$ in $S_a^\times$ translation conjugacy makes the permutations identical because their evaluations differ by a multiple of $u-1$. At $a=1$ the same statement uses invertibility of $u-1$.

At $u=1$ the map is pure translation, whose cycle lengths are the additive order of its input. Different orders occur in (7) precisely when $x\in p^{a-1}S_a$ and exactly one of the two last digits is zero. The first event has probability $q^{-(a-1)}$, and conditionally the two final digits are independent uniform and have the indicated zero pattern with probability $2(q-1)/q^2$. Multiplying by the probability $1/((q-1)q^{a-1})$ of the scalar $u=1$ in (3) gives $2/q^{2a}=2/n^2$. Chebotarev supplies this exact natural density. In particular each pair has different relative Euler factors at infinitely many places.

## All rational inert auxiliary primes in the two-point construction

Restrict now to cocycles of two actual rational points, and choose only projective rows whose reductions are nonreal, meaning outside $\mathbf P^1(\mathbf F_p)$ in their original rational coordinates. These are maximal at the study prime by R2934. In the chart with one coordinate fixed at one there are $q-p$ such first digits; losing at most $q/3$ additional digits by (6) leaves a positive absolute fraction for large $p$. For $b\ge1$ start with any nonreal residual direction. The proof then proceeds unchanged.

Consider a good rational prime $\ell$ inert in $K$ and distinct from $p$. Write $F$ for its arithmetic Frobenius on the $p$-adic Tate module. It is conjugate-linear over $\mathcal O_p$ and satisfies $F^2=u$ for the scalar at the degree-two prime of $K$. Compatible rational Kummer cocycles give translations $w_i+Fw_i$ at $F^2$ for the two points. At the finite level put $h=\min(a,v_p(u-1))$. For $h=0$ no direction matters. On $\mathcal O/p^h$ the operator $F$ is an involution. Its invariant subgroup is a free rank-one module over $\mathbf Z/p^h$, generated by an $\mathcal O/p^h$ unit. Indeed at the residue level the nontrivial residue involution times a scalar of norm one has a one-dimensional fixed space over $\mathbf F_p$, by Hilbert 90. The idempotent $(1+F)/2$ gives the free direct summand of rank one over $\mathbf Z/p^h$ and lifts a nonzero residual element. In a generator of this common line the translations are represented by two elements $x,y\in\mathbf Z/p^h$. For every nonreal row $(c,d)$ the reduction of $c,d$ is independent over $\mathbf F_p$. Thus the valuation of $cx+dy$ truncated at $h$ is precisely the lesser of those of $x,y$, identically for all such rows. If the common valuation is below $h$, scaling by a unit matches the translation terms modulo $(u-1)$ and translation conjugacy finishes the comparison at level $a$. If it equals $h$, translation conjugacy alone applies. Hence the full local permutations over $K$ agree at every inert rational $\ell$, with no size constraint. The bad places already have identical algebras. For a rational prime split in $K$, each prime ideal has norm $\ell$; this proves the rational-prime initial interval (2) for the two-point case.

For completeness the density $2/n^2$ also counts rational primes separating two top-digit siblings among these nonreal rows, provided one does not compare a row with its Galois conjugate. Only rational primes splitting in $K$ can separate them. Conditional on splitting, one prime of $K$ has the computation (7), and the other has the same computation for the two conjugate rows on the first prime. The two exceptional events are disjoint. At $a=1$ the four kernel lines are distinct when the rows are different and are not conjugate; their intersections contain only the zero vector, which separates none. At $a>1$ separation in either pair implies that the residual translation vector is nonzero and lies on the common residual kernel of that pair. Indeed one of the two evaluated translations is zero and the other nonzero of valuation $a-1$, so the last-digit difference is nonzero and the vector is nonzero modulo $p$. The two conjugate residual kernel lines are distinct by the nonreal hypothesis. In each exceptional event one prime ideal has unequal permutations and the other equal permutations, hence the rational Euler factors differ. The two equal contributions and the splitting density $1/2$ give the claimed result. In particular these fields are genuinely distinguished by their rational zeta functions.

## Relation to the arithmetic question

The known two-point source already gives linearly many degree-$n$ fields at $a=1$. An additional divisible usual direction gives at least quadratically many at the same level, with the same ramified local algebras and the same initial unramified data. The estimates distinguish the two exponents; they do not furnish an upper bound for that multiplicity. R2368 treats split CM study primes and gives a common discriminant for strict affine extensions; R2934 gives the fixed conjugate point fields and local saturation at inert study primes. R2822 obtains long intervals of completely split primes in marked *class field quotients*. Equality of entire local algebras in the moving nonnormal Selmer fields, the two-parameter count (1)–(2) and the exact degree-dependent separation density here concern different fields.

* Jürgen Hinz and Martin Lodemann, [On Siegel zeros of Hecke–Landau zeta-functions](https://doi.org/10.1007/BF01301691), Theorem 4.
* Davide Lombardo, [Galois representations attached to abelian varieties of CM type](https://doi.org/10.24033/bsmf.2745), for the full local CM Cartan at all sufficiently large primes.
