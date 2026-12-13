# R2922 — One locally finite Northcott field splits every usual elliptic torsor with arbitrarily sparse tame ramification

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-locally-finite-northcott-field-splits-every-usual-elliptic-torsor-with-arbitrarily-sparse-tame-ramification.md)。以下保留全部证明正文。

# One locally finite Northcott field splits every usual elliptic torsor with arbitrarily sparse tame ramification

There exists a **single totally real Galois extension** $\mathcal L/\mathbf Q$ such that, for every elliptic curve $E/\mathbf Q$,
$$
 \operatorname{res}_{\mathcal L/\mathbf Q}\Sha(E/\mathbf Q)=0.           \tag{1}
$$
The field may be required to satisfy all of the following simultaneously.

* Its Galois group is a product $\prod_{j\ge1}S_{d_j}$ of independent symmetric groups of distinct degrees $d_j\ge7$. Every nontrivial finite inertia group has order two, is tame and belongs to just one factor. Over the compositum of the sign quadratic fields the extension is everywhere unramified.
* At every rational prime the local degree is finite. More precisely, for any preassigned increasing function $u(x)\ge1$ tending to infinity, the local degree at $\ell$ can be bounded by $u(\ell)$ for every prime $\ell$. Infinitely many primes split completely in the whole extension, and their reciprocal sum can be required to diverge.
* For another preassigned increasing function $v(x)$ tending to infinity, the number of finite ramified primes up to $x$ can be required to be at most $v(x)$ (enlarging $v$ to be nonnegative if necessary). Their reciprocal sum can be made smaller than any preassigned $\epsilon>0$.
* $\mathcal L$ has the Northcott property for the absolute logarithmic Weil height. In fact, for any preassigned positive $H_j\to\infty$, every element of the $j$th finite compositum outside the preceding compositum can be required to have height $>H_j$.

This gives global principalization of the *whole* usual groups, including hypothetical divisible elements, under simultaneous strong local and height restrictions. The second part constructs a free abelian integral module for the very same profinite group, carrying an invariant positive definite quadratic height with the Northcott property, for which the locally trivial first cohomology contains $\mathbf Q/\mathbf Z$. It shows explicitly which inference from these arithmetic restrictions would require additional information about elliptic Mordell–Weil groups.

## Real symmetric fields for any one locally soluble genus-one curve

The rational isomorphism classes of everywhere locally soluble genus-one curves form a countable collection. Enumerate them with repetitions if desired. A curve $C_j$ has a rational line bundle of some positive degree: use any projective embedding over $\mathbf Q$, or its period via the local Brauer obstruction argument of R2910. Take a positive tensor power to give any suitable multiple $d_j\ge7$ of this degree. The sequence can be chosen strictly increasing and with $j!\mid d_j$. In particular each fixed integer divides every sufficiently late degree. The projective embedding choice needs no prior determination of the size of any usual group.

We recall the needed specialization statement for this general setting. For a rational line bundle of degree $d=d_j$ on an everywhere locally soluble genus-one curve, and **any** prescribed finite set of rational primes, one can choose an $S_d$ splitting field $L$ with a real degree-$d$ curve point, totally real normal closure, complete splitting at all the prescribed primes, and at most $4d+1$ finite ramified primes. All nontrivial inertia groups are transpositions. One of these primes can be required to be unramified in any prescribed finite Galois field and to ramify in the sign field of $L$.

Here complete splitting is easier than the inert prescription of R2910. After identification of $C$ with its elliptic Jacobian over a local field, choose $d-1$ rational local points and take the last point to provide the prescribed divisor class. The points may be chosen distinct since the local group is positive-dimensional; the same construction at the real place gives a totally real reduced divisor. It works even at a bad place whose component number shares a prime with $d$. Weak approximation chooses a rational first section with all these separable local fibers. At the finitely many primes ramifying in that fiber there is a second rational section with completely split local divisors by the same argument. Choose the second section, with these open conditions, so the pencil has distinct simple critical values forming one rational orbit. This uses the length-four jet and irreducible critical-point incidence argument of R2910, valid for every $d\ge7$, both even and odd. Its branch polynomial has degree $2d$.

At exceptional primes of the pencil use the unramified fiber from the appropriate section; at all prescribed primes use the first fiber. The geometric monodromy of the connected simply branched cover is $S_d$. One auxiliary full-group Hilbert specialization and Chebotarev produce unramified primes giving a $d$-cycle and a $(d-1)$-cycle, at which one can impose the corresponding local parameter neighborhoods. At a new good prime splitting the branch-value and branch-fiber residue fields, impose first-order contact with one branch. This gives transposition inertia; the prime may avoid the discriminant of any finite Galois field. The two cycles and the transposition ensure the desired full group. The simple-branch model ensures every good ramified prime gives only transposition inertia. Prescribe complete splitting at $2$ as well, so these are tame. Finally, as in R2910, parametrize the finite and real open conditions by a rational arithmetic progression approaching the totally real first fiber at infinity. The dimension-one lower linear sieve for the one irreducible branch polynomial gives, outside the imposed local conditions, at most $4d$ prime factors in arbitrarily large sifted values; the only imposed ramified prime is the new one. This proves the statement.

## A common tower with simultaneous quantitative restrictions

Suppose the previous finite compositum is $M_{j-1}$. Write $D_j=[M_{j-1}:\mathbf Q]d_j!$. By Northcott there are only finitely many algebraic numbers of degree at most $D_j$ and height at most $H_j$. Let $J_j$ be a finite Galois field containing all of them and $M_{j-1}$. Include in the current completely split prime list every earlier ramified prime, $2$, and every $\ell$ with $u(\ell)<D_j$. Also include all primes up to a threshold $T_j$, increasing with $j$, so large that
$$
 v(T_j)\ge\sum_{k\le j}(4d_k+1),\qquad
 (4d_j+1)/T_j<\epsilon\,2^{-j}.
$$
One may add arbitrarily many other primes to this finite list. In particular, among the primes completely split in $M_{j-1}$ select a finite new block with reciprocal sum at least one, disjoint from previous blocks. Such primes have positive Chebotarev density and divergent reciprocal sum. Keep these primes completely split at this and all subsequent stages.

Apply the specialization statement with its fresh ramified prime unramified in $J_j$. Since every nontrivial Galois quotient of $S_{d_j}$ retains its sign quadratic subfield, $L_j\cap J_j=\mathbf Q$. Set $M_j=M_{j-1}L_j$. The groups multiply independently, and disjointness from $J_j$ implies $M_j\cap J_j=M_{j-1}$, as is seen by computing degrees after composition. Any $\alpha\in M_j$ has degree at most $D_j$ and thus cannot have height $\le H_j$ unless already in $M_{j-1}$. Taking the union proves the claimed height bounds and the Northcott property.

The finite ramification sets are disjoint and the ramification in the individual layer is only of index two. Once $\ell$ is ramified it splits entirely in every later layer. Its possible earlier unramified local extensions do not increase its ramification index. The threshold and the bound $4d_j+1$ give both assertions on the ramified set by counting stages with $T_j<x$ and summing their reciprocal budgets. For each fixed $\ell$, every stage after the last $j$ with $D_j\le u(\ell)$ is locally split, so the final local degree is at most $u(\ell)$; if there is no such stage it is one. The chosen disjoint blocks of completely split primes have divergent reciprocal sum also in the final field.

The compositum $\mathcal F$ of the sign quadratic fields has $\operatorname{Gal}(\mathcal L/\mathcal F)=\prod A_{d_j}$. Every finite inertia maps injectively to the corresponding sign, so its intersection with this group is trivial. All fields are totally real. Finally $C_j$ has a point over its individual degree-$d_j$ field, so over $L_j$ as well. Every usual torsor for every rational elliptic curve occurs in the enumeration, proving (1). Repeating each curve without bound gives splitting in arbitrarily late individual linearly disjoint factors too.

For a particular $E$, inflation-restriction now identifies its usual group with
$$
 \ker\left(H^1(G,E(\mathcal L))\longrightarrow
     \prod_{\ell\le\infty} H^1(D_\ell,E(\mathcal L_w))\right),           \tag{2}
$$
where $G=\operatorname{Gal}(\mathcal L/\mathbf Q)$, $w\mid\ell$ and each $D_\ell$ is a finite local decomposition group. Indeed the global inflation is injective onto the principalized Weil–Châtelet kernel, the local inflations are injective, and (1) supplies all the usual classes. The torsion of $E(\mathcal L)$ is finite by Northcott. Its torsion-free quotient is free abelian: the saturation of any finitely generated subgroup is finite rank and lies in its rational span with the Néron–Tate form (positive definite already over a number field containing its generators). Northcott makes that saturation a discrete lattice, hence finitely generated. Exhaustion by these pure finite-rank lattices with free successive quotients proves the assertion. These facts motivate checking the following exact module example.

## A divisible group invisible on all finite decomposition groups

Use the exact group $G=\prod S_{d_j}$ of the preceding construction. In each symmetric factor take a $d_j$-cycle. The diagonal map from $H=\widehat{\mathbf Z}$ to the product of their cyclic subgroups is a closed embedding, since every fixed integer divides all sufficiently late $d_j$. For a compact totally disconnected space $X$ let $C(X)$ be the discrete group of locally constant integer functions with its natural action when $G$ acts on $X$. Consider the integral discrete $G$-module
$$
 M=C(G)/C(G/H)
$$
using pullback on the right-coset space. The continuous cohomology of $C(G)$ is zero in positive degree and that of $C(G/H)$ is $H^*(H,\mathbf Z)$, by continuous Shapiro. For example both statements follow as direct limits of finite Shapiro at the finite quotients, using the finite permutation modules of functions on $G/U$ or $G/HU$ for open normal $U$. The connecting isomorphism gives
$$
 H^1(G,M)\simeq H^2(H,\mathbf Z)
       \simeq\operatorname{Hom}_{\rm cont}(H,\mathbf Q/\mathbf Z)
       =\mathbf Q/\mathbf Z.                                           \tag{3}
$$
The second isomorphism follows from the usual rational-coefficient vanishing in positive degree. Also $M^G=0$. A fixed free group of any prescribed finite rank can be adjoined with trivial action without changing (3).

The group $M$ is free abelian. The spaces are metrizable profinite sets; the surjection $G\to G/H$ has a continuous set-theoretic section. One direct construction uses successively finer finite quotients by nested open normal subgroups and chooses at each finite refinement coset representatives compatible with those already chosen. This gives an abelian splitting of the included function group. The group of locally constant integer functions on a second-countable profinite set is free by its increasing finite clopen partitions and split diagonal inclusions. A direct summand is again free. Moreover $M^U$ is finitely generated for every open $U$: both function modules have finite-rank $U$-invariants and $H^1(U,C(G/H))=0$ by the finite double-coset decomposition and the vanishing of continuous homomorphisms from profinite groups to $\mathbf Z$.

Every finite subgroup $D\subset G$ acts freely on $G/H$, since the procyclic $H=\prod_p\mathbf Z_p$ has no nontrivial torsion. A finite group acting freely on a metrizable profinite set has a clopen fundamental domain (take small clopen neighborhoods disjoint from all their nonidentity translates, and refine their finite cover). Thus the function module is coinduced from the trivial subgroup as a $D$-module; this holds for $C(G)$ as well. In particular $H^1(D,M)=0$. The entire divisible group (3) is locally trivial even on **all finite subgroups**, a stronger requirement than the particular list of decomposition groups in (2).

There is also exact individual-factor compatibility. Let $U_j$ be the kernel of the projection to $S_{d_j}$. Under (3) and Shapiro on the finitely many $U_j$-orbits in $G/H$, restriction corresponds on each component, up to conjugation, to restriction of the character of $H$ to $H\cap U_j=d_j\widehat{\mathbf Z}$. The regular function module still has zero positive cohomology on $U_j$. Therefore the kernel of restriction of (3) to $U_j$ is exactly the subgroup killed by $d_j$. Every fixed finite subgroup of (3) is killed by every sufficiently late independent individual factor, just as in the repeated arithmetic construction.

Finally $M$ admits a $G$-invariant rational positive definite quadratic form with the Northcott property and arbitrarily large successive height gaps. Exhaust the countable free group by finite-rank saturated $G$-stable sublattices: the orbit of any element is finite and the saturation of a finite-rank subgroup of a free abelian group is finitely generated. Over $\mathbf Q$ choose stable complements at each stage by finite-group averaging. Each projected quotient lattice is finitely generated and full in its complement, so choose a rational invariant positive form there and scale it to make the minimum norm of a nonzero projected lattice element exceed any chosen bound for that stage. Take the orthogonal sum of the forms. Finite balls now lie in finite-rank lattices and are finite. Thus freeness, finite-level finite generation, strong height gaps, finite local decomposition, and independent splitting at every finite depth are compatible with an infinite $p$-divisible subgroup for every $p$ in this integral module. The example is a cohomological test of a proposed inference; it is not a realization as the rational points of an elliptic curve.
