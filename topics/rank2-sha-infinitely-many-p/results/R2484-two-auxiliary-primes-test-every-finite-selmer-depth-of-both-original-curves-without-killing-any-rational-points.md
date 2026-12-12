# R2484 — Two auxiliary primes test every finite Selmer depth of both original curves without killing any rational points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-auxiliary-primes-test-every-finite-selmer-depth-of-both-original-curves-without-killing-any-rational-points.md)。以下保留全部证明正文。

# Two auxiliary primes test every finite Selmer depth of both original curves without killing any rational points

Use the Gaussian curves $E_1=G_{137}$, $E_2=G_{219}$, where $G_a:y^2=x^3-a^2x$. Both have rational rank two. Over $D_1=\mathbf Q(\sqrt{685})$ and $D_2=\mathbf Q(\sqrt{1095})$ respectively their comparison twist is $G_5$ of rank one, with a fixed nontorsion point $P=(-4,6)$. Thus $E_i(D_i)$ has rank three. These facts and the common residual Galois representation with its two independent twist characters are given in [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md).

Fix any finite set $\mathcal P$ of sufficiently large primes. Take $s\ge2$ ordered auxiliary rational primes, each splitting in both $D_i$ and in $\mathbf Q(G_5[p]:p\in\mathcal P)$. Exclude bad and study primes and select one embedding of each $D_i$ at each auxiliary prime. Use compatible choices when equating a list of reductions to a single point. Equivalently take degree-one places of the common splitting field above the rational primes, with their uniform Chebotarev distribution; this gives a statement about rational primes equipped with these choices. We will give a version independent of all these choices.

At each study prime $p$ and depth $m\ge0$, use the finite subspace
$$
   S_{i,m}=\operatorname{im}\bigl(\operatorname{Sel}_{p^{m+1}}(E_i/\mathbf Q)
                                   \longrightarrow \operatorname{Sel}_{p}(E_i/\mathbf Q)\bigr)
$$
defined by multiplication by $p^m$ on torsion coefficients. For each $z\in S_{i,m}$ test whether some **one point** of $E_i(D_i)$ agrees modulo $p$ with $z$ simultaneously at all the $s$ reductions. Different classes may use different points. Mark the curve at depth $m$ if every member meets this test. Only the first-layer division and evaluation fields are used by the auxiliary primes, even when $m$ varies without bound.

Write $W_i=E_i(\mathbf Q)/pE_i(\mathbf Q)$ as a Kummer subspace, $A_i=\Sha(E_i/\mathbf Q)[p^\infty]$, and $\delta_i=\operatorname{corank}_{\mathbf Z_p}A_i$. Let $h_{i,m}=\dim_{\mathbf F_p}S_{i,m}/W_i$. A true plateau means $A_i[p^{m+1}]=A_i[p^m]$, taking $A_i[p^0]=0$. Every true plateau is marked for every tuple. With the embeddings chosen uniformly, the relative density that *all* marks for both curves at *all* depths and at *all* the study primes classify their true plateaus correctly is at least
$$
                 \prod_{p\in\mathcal P}(1-2p^{-2(2s-3)}).
$$
The phase includes no restrictions on the reductions of any rational point. In particular one pair of auxiliary primes suffices with summable exceptional probabilities. For a choice-free test allow each particular point to use either embedding at the different places. Then the same assertion holds with the factor $2$ in the error replaced by $2^s$, for sufficiently large study primes. Thus this version concerns plain rational prime tuples and still has a summable error. In both versions the test is on the entire true quadratic Mordell–Weil group.

## The finite flag and the first plateau

The Kummer exact sequences at depths $m+1$ and $1$ map to each other. On rational point quotients the map is ordinary reduction modulo $p$ and is onto; on the Weil–Châtelet quotients it is multiplication by $p^m$. Consequently
$$
    S_{i,m}/W_i\simeq p^m A_i[p^{m+1}]
                  \simeq A_i[p^{m+1}]/A_i[p^m].
$$
The subspaces $S_{i,m}$ decrease with $m$. The usual primary group is cofinitely generated; write its finite quotient by its maximal divisible subgroup as a direct sum of groups of orders $p^{e_j}$. Then
$$
                     h_{i,m}=\delta_i+\#\{j:e_j>m\}.
$$
The finite quotient carries a perfect alternating Cassels–Tate pairing, so each exponent occurs an even number of times. The two original curves have even $\delta_i$ by the established $p$-parity statement and their rational ranks. Thus every positive $h_{i,m}$ is at least two. A true plateau is exactly $h_{i,m}=0$ and the existence of any such plateau is exactly finiteness of the original usual primary group. All levels before the first true plateau, or all levels if there is none, contain a single smallest positive-dimensional quotient in this flag: the dimensions are decreasing nonnegative integers and nested finite-dimensional subspaces of equal dimension coincide. The eventual intersection has dimension $\delta_i$.

## The joint evaluation in the finite first layer

Use the common first-layer splitting field just specified. Mark the two full first Selmer spaces and the Kummer class of $P$ on $G_5$. The argument in R2480 gives all independent evaluation maps on the three source spaces, simultaneously at all $p\in\mathcal P$. Explicitly the scalar $-1$ in the independent $p$-Cartan gives injectivity upon restriction, the two quadratic characters and the trivial one separate the three marks, and matrix units on the absolutely irreducible two-dimensional residual module identify the translation image with the full two-coordinate dual of each source. This holds for the full residual Selmer spaces just as it holds for any marked subspaces. Different auxiliary places give independent draws in the natural density of tuples (for instance the iterated natural prime densities, or independent prime choices up to a common bound tending to infinity). Repetitions have zero limiting probability.

For a given $i,p$ the reductions take values in $B=(\mathbf F_p^2)^s$. Fix all evaluations on $W_1,W_2$ and the point $P$, separately at the $s$ places, and choose bases of complements to the rational points in the original first Selmer spaces. The images of these complements are independent uniform linear maps to $B$. The image $L_i$ of $E_i(D_i)$, taking the **same** point in all coordinates, is spanned by the two old Mordell–Weil vectors and one comparison vector, up to harmless large-prime indices. Hence $\dim L_i\le3$. In particular each actual rational point has its image in $L_i$.

For a fixed level of quotient dimension $h$, the chance that the whole Selmer subspace lands in $L_i$ conditional on the marked points is exactly $p^{-(2s-\dim L_i)h}$. This follows by testing a quotient basis modulo $L_i$. If any positive-dimensional quotient in the decreasing flag lands there, the smallest positive-dimensional quotient does too. Its dimension is at least two, so the probability of even one false positive for this curve over the whole infinite list of finite depths is at most $p^{-2(2s-3)}$. Taking a union for the two curves and using the independence at distinct study primes proves the first density bound. It holds for any fixed sign configuration in the uniform marked-place model. For genuine rational tuples the test can allow either sign at each place, class by class. A priori this gives a union of $2^{s-1}$ possible subspaces $L_i$ (the common global sign does not change the span).

There is a point to check in the last version: each separate basis vector could choose a different sign configuration. Put $J=2^{s-1}$. All images must be in the union of the $J$ possible subspaces. A vector subspace over $\mathbf F_p$ cannot be covered by fewer than $p$ proper linear subspaces, since their union then has cardinality at most $J/p$ times its size. For $p>J$ the image of the tested Selmer subspace is therefore contained wholly in one of the possible $L_i$. For this rational, unlabelled version take the additional union bound by $J$, giving the stated $2^s$ coefficient. Throughout one may keep $s=2$ fixed if all sufficiently large study primes are to be admitted.

The distinction from one place is arithmetic. At one fully split auxiliary place the images of the two old rational points already span the two-dimensional local group with probability $(1-p^{-2})(1-p^{-1})$. On this event every residual Selmer class for that curve passes at that place regardless of its depth. Two places permit the fixed quadratic point group to have positive codimension without any conditioning on old points.

## A finite-data horizontal criterion

For a finite window $\mathcal P$ and a common finite depth $m$, let $N_m$ count the primes for which at least one curve is marked. Write $C(\mathcal P)$ for the number of primes where at least one original usual primary is finite. The indicators increase with $m$, on the very same tuple, and their expectations have
$$
       C(\mathcal P)\ \le\ \sup_{m\ge0}\mathbf E N_m
                \ \le\ C(\mathcal P)+2^s\sum_{p\in\mathcal P} p^{-2(2s-3)}
$$
for the unlabelled test. Indeed one finite level captures every true finite-group plateau in a finite window, while a prime at which both primaries have positive corank can contribute only a false mark. The expectation uses only reductions of actual finite Selmer images at a specified finite $m$. Thus unbounded means along some finite windows and finite depths are equivalent to infinitely many primes solving the original pair alternative, and hence at least one fixed member working infinitely often. The estimate does not establish unbounded means or bound the first plateau depth of a finite primary group.
