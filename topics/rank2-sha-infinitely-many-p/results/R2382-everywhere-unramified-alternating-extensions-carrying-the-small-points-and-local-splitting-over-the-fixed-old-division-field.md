# R2382 — Everywhere unramified alternating extensions carrying the small points and local splitting over the fixed old-division field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-everywhere-unramified-alternating-extensions-carrying-the-small-points-and-local-splitting-over-the-fixed-old-division-field.md)。以下保留全部证明正文。

# Everywhere unramified alternating extensions carrying the small points and local splitting over the fixed old-division field

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the data of [the ordinary branch and point-field theorem](../notes/2026-12-12-the-two-ordinary-branch-radii-and-an-everywhere-unramified-extension-generated-by-small-divided-points.md). Let $z_i$ be a finite list of rational usual classes of levels $n_i$, with the coherent one-sided marking; write $Z=\langle z_i\rangle$ and $A=\prod_i A_{n_i}$. Put $F=K^{\rm ab}$ and let $F_0$ be $F$ with all divisions of all points of $E(K)$ adjoined. As before $Q_i$ is a point of a small normalized Weil fiber and $[\bar\alpha_i]R_i=Q_i$ with $\deg[\bar\alpha_i]=n_i$.

**Theorem.** The torsion specializations and finite old-division base $B_0\subset F_0$ may be chosen so that the following hold. Let $M/B_0$ be the joint normal closure of the undivided points and $N/B_0$ the joint normal closure of the divided points.

* There is an elementary abelian $2$-extension $B_\pm/B_0$ inside $M$ (possibly trivial), such that $N/B_\pm$ is everywhere unramified and
$$
             \operatorname{Gal}(N/B_\pm)=Z^\vee\times A,
               \qquad \operatorname{Gal}(M/B_\pm)=A.                 \tag{1}
$$
Here $Z^\vee=\operatorname{Hom}(Z,\mathbf Q/\mathbf Z)$ after the same finite coefficient identifications as in the center theorem. Every place over any prescribed finite set of rational primes can be required to split completely in both extensions.
* Over $F_0$ itself the entire finite normal closure $NF_0/F_0$ splits locally at **every** finite place: under any choice of a local embedding the finite coefficients and all the resulting points lie in the local field obtained from $F_0$. Its Galois group still contains $Z^\vee\times A$ with index a power of two and has center $Z^\vee$. There is also a finite enlargement of $B_0$ inside $F_0$, by abelian extensions of $K$ alone, over which the whole normal closure is unramified, with the same lower group and center.
* The height bound, independent of the number and sizes of the additionally prescribed splitting primes, is
$$
    0<\widehat h(R_i)\ll_E
       {\sqrt{[K(T_i):K]}\log(2n_i)+\sum_{p\in P}\log p+1\over n_i},
       \qquad P=\{p:p\mid\prod_i n_i\}.                             \tag{2}
$$
In particular at a single common prime power it is $O_E(n_i^{-1/2}\log(2n_i))$. The point orbit and Gram calculations from [the center theorem](../notes/2026-12-12-the-center-and-the-degree-of-the-normal-closure-of-small-divided-points-recover-the-subgroup-of-usual-classes.md) apply over $B_\pm$. The $2\sum_i(n_i-1)$ independent rational directions given by the small differences and CM are already realized over the everywhere unramified finite extension $M/B_\pm$.

There is a variant with **finite base abelian over $K$, without old point divisions**, for a divisible usual group. If its corank at a fixed study prime $p$ is $r>0$, then for every $m\ge1$ there is a finite abelian extension $B/K$ and an everywhere unramified finite Galois extension of $B$ with group
$$
                     Y^\vee\times G,\qquad
       (A_{p^{m+c_p}})^r\ \subseteq G\subseteq(S_{p^{m+c_p}})^r.     \tag{3}
$$
The integer $c_p$ is independent of $m$. The $p$-group $Y$ maps onto $(\mathbf Z/p^m)^r$ by the Weil–Châtelet projection of genuine $p$-strict Selmer lifts. Thus the exact center $Y^\vee$ has at least $r$ elementary divisors of order at least $p^m$. The fields in (3) are the actual normal point fields, and (2) holds at their displayed thickness. A further finite extension inside $M$ of elementary $2$-power degree gives exact alternating group in the second factor as in (1).

The earlier branch theorem made the central extension of the individual point field unramified, with splitting at its research prime. Here the whole nonabelian normal closure becomes unramified. This uses the two interior *simple* branch values, control of their collisions under reduction, and explicit choices at the auxiliary cyclotomic ramification primes.

## Reductions at the primes away from the order

First take a fixed finite abelian extension $K'/K$ over which $E$ has good reduction everywhere. One may adjoin full torsion at a single good rational prime $r\ge5$. Away from $r$, the inertia image is finite, since $E$ has potentially good reduction. The subgroup congruent to the identity modulo $r$ in $\operatorname{GL}_2(\mathbf Z_r)$ is torsion-free. The Néron–Ogg–Shafarevich criterion then proves good reduction, and at $r$ the original model already had good reduction. This extension is abelian over $K$ by CM.

Let $a_i$ be the integral small representatives for the true $\beta_i=\bar\alpha_i$-slot, and first replace them by $a_i b_i^{n_i}$ with $b_i=\prod_{p\in P} p^{v_p(n_i)+2}$. This supplies the deep local condition at every study prime for every factor, by the branch theorem, and accounts for precisely the extra term in (2). The finite pre-existing base may contain $K'$, the full scalar and coefficient torsion and the finite old divisions needed to kill the local point classes at $P$, as in that theorem. Its ramified rational primes form a finite set. For the variant (3) only torsion is included at this point.

At $\ell\notin P$, each section $T_i$ retains exact order $n_i$ on any good model. The normalized scalar function on the good model has good reduction as a morphism of degree $n_i$ with unique zero and pole. Indeed the unit leading coefficient at $O$ removes a possible vertical component and those sections are disjoint. Its residual function is separable since $n_i$ is prime to $\ell$ and is the order of its zero. If a good local parameter differs from the given global parameter at $O$, normalizing the function multiplies it by an $n_i$th power of the derivative of the parameter change (or its inverse). Change the target constant by the very same factor. Its valuation remains a multiple of $n_i$ by virtuality of the radical. These observations apply at the finitely many original bad primes after passing to $K'$.

If the target has nonzero valuation, all the points of its fiber are unramified over the local scalar base. For positive valuation write $f=s^{n_i}H(s)$ at $T_i$, with $H$ an integral unit, and divide $s$ by a field element whose valuation is $v(\text{target})/n_i$. Over the maximal unramified extension the resulting equation has $n_i$ distinct nonzero residual roots and Hensel lifts them all. Apply the same argument at $O$ for a negative valuation. If the target is a unit and its reduction avoids the finite residual branch values, the entire fiber is also unramified by étaleness.

Outside a finite exceptional set for the original maps, both simple interior branches have distinct good reductions, distinct from the endpoints; their simple ramification and all the other unramified points in those fibers persist. This follows by spreading out the maps, the finitely many branch points and the points above them after a finite constant extension. Include all conjugates and all small residue characteristics in the exceptional set. At any remaining place a unit target equal on reduction to an interior branch value has exactly one double residual root and $n_i-2$ simple ones. Passing to the strict henselian unramified base fixes the simple roots. Thus the inertia group of the splitting field acts either trivially or by the one transposition on this factor. This conclusion holds for each factor, even if several specializations hit interiors at the same prime.

## Choosing the two cyclotomic primes

Form a finite list of exceptional rational primes: those of the preceding paragraph, the primes ramifying in the pre-existing base, the prescribed additional splitting places, and the primes dividing the discriminant of $K$ or equal to two. Places in $P$ are treated by the deep formula, so the residual conditions below concern the complementary places. Choose a new prime $l$ as in the small-fiber theorem and choose $\eta_i\in\mu_l$ so that the interior generic branch sets of the maps
$$
                         f_i(Q_i)=a_i b_i^{n_i}\eta_i t
$$
are pairwise disjoint. Also exclude the finitely many individual choices that make $t=1$ an interior branch value of any map. The prime $l$ can avoid the entire initial list and satisfy $l\equiv-1$ modulo every prime in $P$. These exclusions leave choices for a sufficiently large $l$.

Add $l$ itself to the local exceptional list. At every exceptional $\ell\notin P$ and every conjugate place, consider the unit targets in the local good normalization. The reductions of the branch values of the **special-fiber map**, divided by the reduction of the nonzero unit target at $t=1$, form a finite set in $\overline{\mathbf F}_\ell^\times$. This uses the actual residual branch values, allowing collisions and wild ramification in the residual map. All their multiplicative orders are finite. A primitive root $\zeta$ of prime order $l'\ne\ell$ reduces everywhere to the same exact order $l'$. Thus choosing $l'$ bigger than these finitely many forbidden orders avoids every such branch after $t=\zeta$, simultaneously at every conjugate place. Nonunit targets are covered by the separate Hensel argument above.

At the prime $l'$ itself the last root of unity reduces to one. Exclude the finitely many rational primes where the fixed targets at $t=1$ are nonunits or equal on reduction to an interior branch. This is possible because those equalities have already been excluded in characteristic zero and good branch reduction holds away from a finite set. These exclusions ensure that the undivided fibers are unramified at $l'$ over the scalar base. In particular neither of the new cyclotomic ramification primes introduces additional relative inertia. Take $l'$ arbitrarily large subject to all these finite exclusions and to $l'\equiv-1$ modulo the study primes. The torsion Hilbert theorem of Zannier used in the small-fiber theorem excludes only finitely many further roots of unity. Its application to the joint Galois cover therefore still gives the independent alternating lower bound (in fact the generic and cyclotomic joint groups are the full product of symmetric groups). These choices cost zero in absolute height. [Zannier, *Hilbert irreducibility above algebraic groups*, Theorem 2.1.](https://arxiv.org/abs/1001.3079)

## Removing the remaining inertia

Over the finite base $B_0$ with the finite local thickening at $P$, the previous results give
$$
  N=CM,\qquad \operatorname{Gal}(N/B_0)=Z^\vee\times G,\qquad
  A\subseteq G\subseteq\prod_i S_{n_i},
$$
where $C/B_0$ is the joint odd Kummer field and $C\cap M=B_0$. At the study primes even $N/B_0$ is completely split by the deep matching and the finite local old divisions. At every place away from $P$, $C/B_0$ is unramified by virtuality. At an exceptional prime or at either auxiliary cyclotomic prime $M/B_0$ is unramified by the choices above. At each other place its inertia has in each nontrivial projection exactly a transposition. Its intersection with $A$ is consequently trivial. Since $B_\pm=M^A$ is fixed by $A$, $B_\pm/B_0$ is elementary abelian of exponent at most two. Base change to $B_\pm$ removes all the remaining inertia in $M$ and preserves unramifiedness of $C$. This proves (1). To impose complete splitting at the finitely many additional prescribed primes, where the fields are so far unramified, one can first enlarge the finite scalar base by roots of unity supplying a multiple of all their residual splitting degrees. At a rational prime $\ell$, unramified extensions of any required degree are supplied locally by prime-to-$\ell$ roots of unity. For example $\mu_{\ell^d-1}$ contains a primitive root with residue degree $d$ over $\mathbf Q_\ell$ for $d>1$. Choose $d$ divisible by the finitely many absolute residue degrees that must be included. Repeat for the finite set; a subsequent base change preserves complete splitting already obtained. The enlargement is inside $F_0$. Hence the true character relations and alternating product lower bound are preserved, after which one takes the sign field as above.

Here is also the assertion directly over $F_0$. Away from the exceptional, auxiliary and study primes, $B_0/K$ before the optional subsequent enlargements is unramified locally. The joint inertia of the specialized factors has exponent at most two and is tame, so the absolute ramification index over the corresponding unramified local base is at most two. The compositum of the local maximal unramified extension and $\sqrt{\ell}$ absorbs every such extension, since a tame ramified quadratic extension over a strictly henselian discretely valued field of odd residue characteristic is uniquely specified by the square root of a uniformizer. Both the necessary unramified constants and $\sqrt{\ell}$ are available in $K^{\rm ab}$ locally. At the exceptional and auxiliary primes the new extensions were already unramified over $B_0$, and at the study primes they were split. Thus all the points of $N$ lie locally in $F_0$ at every place. Only finitely many of the remaining primes actually ramify in $N/B_0$; adjoining their $\sqrt{\ell}$ to $B_0$ removes all ramification even at finite level. The resulting base is still inside $F_0$. Restriction from $B_0$ to $F_0$ has the permutation and central groups specified by the center theorem. This proves the claimed local splitting without losing the global odd center.

## A finite abelian base for a divisible original direction

Fix $p$ and take compatible systems of the $r$ independent divisible directions, so their classes at level $p^m$ generate a copy of $(\mathbf Z/p^m)^r$. The rank-one local pro-$p$ group and a fixed old point $P_0$ supply the integer $c_p$ used in the branch theorem:
$$
 p^{c_p} E(\mathbf Q_p)^{\wedge}_p\ \subseteq\ \mathbf Z_p P_0 .
$$
For each original direction take a class of order $n=p^{m+c_p}$ in its divisible system which maps by multiplication by $p^{c_p}$ onto the requested class of order $p^m$. Lift at thickness $n$ to $y_i$. Its local point Kummer is represented by $X_i\in E(\mathbf Q_p)$. Choose an integer $a_i'$ with $p^{c_p}X_i-a_i'P_0\in nE(\mathbf Q_p)$. Now use the global finite lift
$$
                   y_i'=p^{c_p}y_i-\kappa_n(a_i'P_0)
                            \quad\text{at thickness }n.               \tag{4}
$$
Its restriction at $p$ is literally zero and its Weil–Châtelet image is the desired class of order $p^m$. The choice to keep thickness $p^{m+c_p}$ in (4) is essential for this strictness calculation. Project all these lifts to the chosen common CM slot and denote their span in finite coefficient cohomology over $K$ by $Y$ (multiplying each by the complementary unit in the local coefficient group gives the same span). The original rational group embeds through this projection on Weil–Châtelet images, so $Y$ maps onto $(\mathbf Z/p^m)^r$.

Use now only a finite $K$-abelian starting base with the full required torsion and scalar fields, followed by the cyclotomic specializations above. Restriction from $K$ to any such finite abelian base containing the coefficient field is injective on the selected coefficient group: the scalar in the abelian quotient acting by $u$ with $u-1$ a unit kills the inflation kernel by Sah's lemma. Hence the Kummer translation group of these lifts over the finite abelian base is $Y^\vee$, linearly disjoint from the undivided normal closure because its abelianization is a $2$-group. At $p$, (4) and the deep local matching already split all fibers over the coefficient base without any old point divisions. At the other primes the same treatment of exceptional places and simple transpositions applies. Adjoin the finitely many necessary rational square roots $\sqrt{\ell}$, still abelian over $K$, to remove all remaining tame inertia. These extensions introduce no new kernel on the original coefficient group, and the alternating product lower bound persists by comparison with $F$. Thus (3) holds on a finite $K$-abelian base. The center is exactly $Y^\vee$, since any permutation group between the product of alternating groups and the product of symmetric groups has trivial center in the labeled actions here.

The finite base and the degrees of its auxiliary abelian extensions may vary with the marks and thickness. The unramified group realizations above do not give a uniform upper bound for the odd centers over these varying fields.
