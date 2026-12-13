# R3031 — The exact fiber sum left out by every common-level slope comparison at an arbitrary number of successive conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-fiber-sum-left-out-by-every-common-level-slope-comparison-at-an-arbitrary-number-of-successive-conductors.md)。以下保留全部证明正文。

# The exact fiber sum left out by every common-level slope comparison at an arbitrary number of successive conductors

Use the complete diagonal-unit ring class groups and actual undepleted Artin and Eisenstein mixed arrays $T_S$ of [the squarefree fixed-level calculation](../notes/2026-12-13-the-fixed-weight-two-system-at-every-squarefree-conductor-and-the-exact-new-prime-residue-of-an-entire-old-angular-moment.md). Fix a nonempty initial support $S_0$ and abbreviate $T_{S_0}$ to $T_0$. Fix a finite list of old slopes, all prime to $S_0$. It may include several separately chosen lifts of **every** class of $D_{S_0}$. No element of the initial support has to carry a study-prime angular character for the fiber identities below.

Let $p>3$ avoid the old denominators, $m=p^a$, and work modulo $m$. Consider new split regular comparison primes $r_1,\ldots,r_k$ selected successively as follows. At each $r_j$ the fixed weight-two Jacobians for the prescribed finite slope list and the three curves have scalar $-I$ on $m$-torsion. The old marking field, including the finite CM characters, splits there, and $r_j$ splits in the full ring class field belonging to the **preceding** support. In particular $r_j=1\bmod m$. These are directed splitting conditions. They impose no full mutual splitting on the later angular fields.

Put $S_I=S_0\cup\{r_i:i\in I\}$ for $I\subseteq\{1,\dots,k\}$. On $D_{S_{\{1,\ldots,k\}}}$ form the actual integral-at-$p$ array
$$
          E_k(z)=\sum_{I\subseteq\{1,\ldots,k\}}4^{\,k-|I|}
                            T_{S_I}(\operatorname{pr}_{I}z),
             \qquad E_0=T_0.                                            \tag{1}
$$
The argument of each term denotes the corresponding complete group label, not an evaluated character. There are two exact assertions modulo $m$:
$$
    E_k(t(\alpha))=0\quad(k>0)\quad
                 \text{at every prescribed common old slope }\alpha,     \tag{2}
$$
and as complete arrays under the projection deleting the last prime,
$$
             \operatorname{pr}_{k-1,*} E_k=16 E_{k-1},\qquad
             \operatorname{pr}_{0,*}E_k=16^k T_0.                       \tag{3}
$$
Here projection of an array sums **every physical lift** in a fiber. In particular whenever an old entry is a $p$-unit, on its full fiber the aggregate left after all the prescribed common-level sections have been removed is the unit $16^k T_0(x)$. This remains true if whole sections over every old label were prescribed. The integer $16$ in the pushforward and the scalar $-4$ in the individual comparisons have different origins.

## Deleting the last angular prime

First append a single $r$ to a nonempty support of degree $d$. The fiber size of the map of full ring class groups is $r-1$, because both groups divide by the one global diagonal $\mu_3$. Projection of the two CM tables separately is their descending sum at $r$, hence the difference between the good Hecke operator and the two horizontal ideals. Splitting at the old labels makes both horizontal group translations trivial on the entire preceding group. Splitting in the finite CM markings makes the two old Hecke eigenvalues at $r$ both $2$. The scalar Frobenius gives $a_r(B)=a_r(C)=-2\bmod m$. With the weight-one normalizations it follows that
$$
              \operatorname{pr}_* b_{\rm new}=4 b_{\rm old},\qquad
              \operatorname{pr}_* c_{\rm new}=4 c_{\rm old}\pmod m .
$$
For example the first multiplier before reduction is $2-a_r(B)/r$. Summing the mixed array on the entire fiber is the correlation of these two separately projected arrays times $dr$. The extra factor relative to the old normalization is $r=1\bmod m$. This gives $\operatorname{pr}_* T_{\rm new}=16 T_{\rm old}$. This holds for every subcollection of the preceding primes because the splitting condition descends.

In contrast one physical label defined by a fixed slope on both supports uses matched pairs of descending lines, with only the same three global unit choices. The formula [at a scalar prime](../notes/2026-12-13-simultaneous-unit-pairs-at-prescribed-positions-in-the-full-two-conductor-sum-with-its-exact-conditional-primary-law.md) gives $-4$ on this common-level reading. It follows also from the squarefree formula: $a_r(f)=-2$ and the common horizontal scalar is $h_r=2\bmod m$. Thus $T_{S_I}(t(\alpha))=(-4)^{|I|} T_0(t(\alpha))$ on the prescribed list. Inserting this in (1) gives (2). The old fixed spectral denominators are excluded from $p$, or one imposes the scalar condition to a greater precision by their fixed valuations.

For (3) push each term of (1) down the last fiber. Terms with index $k\notin I$ are constant on it and each is multiplied by $r_k-1=0\bmod m$. For $k\in I$ the pushforward is $16T_{S_{I-\{k\}}}$ pulled back to the surviving group. Indeed each lift on the smaller indicated support is seen once in summing the last coordinate, with the same old diagonal unit convention. This proves the first equality of (3) and iteration proves the second.

## Complete old weights and positions in the comparison

For any integral weight function $w$ on the old complete group, (2) and (3) give
$$
       \sum_{\text{all }z\text{ outside the marked sections}}
                       w(\operatorname{pr}_0z) E_k(z)
           =16^k\sum_{x\in D_{S_0}} w(x)T_0(x)\pmod m .                 \tag{4}
$$
The excluded sections can overlap. Only their union is removed, and (2) vanishes there identically modulo $m$. Rational weights with a fixed denominator can be read by increasing the starting precision before dividing. For a fixed large old short conductor choose the old shifted complete moment of [the two-digit bound](../notes/2026-12-13-a-two-digit-bound-for-the-complete-original-index-weighted-sums-at-short-conductors-and-the-exact-residual-degree-of-all-their-integral-lifts.md) that is nonzero in characteristic zero, and pull its weights back to the full old group. The right hand side of (4) is then a unit for all sufficiently large study primes in the scalar family below. In particular one obtains actual nonzero omitted aggregates even with a complete old weighted sum.

The conditions used for (2)–(4) occur for a positive-density set of study primes for each fixed initial configuration and finite list. On a fixed product of the requisite Jacobians and elliptic curves the uniform homothety argument of [the prescribed-label result](../notes/2026-12-13-a-single-true-mixed-cm-slope-is-a-unit-at-positive-density-study-primes-with-arbitrary-prescribed-angular-labels-and-depth.md) puts $-I$ in the image over the fixed old and initial field on such primes. Indeed one chooses the study primes to split in the fixed field giving the requisite fixed-order root of $-1$. Chebotarev first gives $r_1$. At subsequent stages the joint division field over the initial marking field is unramified at the previously chosen new primes, which were chosen away from the fixed levels and $p$. The ring class extension for the preceding squarefree support, over its initial ring class field, is generated by inertia at the preceding new primes. This follows directly from the local product description: each new unit factor supplies an inertia group, and their joint quotient recovers the initial group. After enlarging by the fixed initial normal marking field unramified at all new primes, these inertia factors still generate the new kernel. Consequently its intersection with the joint division field is contained in the initial compositum. One can impose splitting in the whole preceding ray data while keeping the prescribed scalar. This gives positive-density choices at each of any prescribed number of steps, at every specified depth.

For example, whole sections may also be given arbitrary positions in the order-$m$ quotients at the successive new primes. Before choosing $p$, realize each of the desired old class lifts by a separate prime generator of $K$, with different prime supports, by degree-one primes in ray classes. Their ratios to their conjugates are independent modulo $p^a$th powers over the old cyclotomic coefficient field at all sufficiently large $p$, by their distinct valuations. The joint Kummer prescription is disjoint from the fixed division data over the common cyclotomic base by the nontrivial central homothety proof in the prescribed-label result. It is unramified at the previously chosen new primes, so the preceding inertia argument still imposes the directed splitting. The Frobenius $-I$ has trivial cyclotomic multiplier, hence allows the prescribed exponents. The study prime family here is chosen **after** the full finite list of lifts has been fixed.

Formula (4) weights by the old projection of $z$. Replacing that weight on the whole support by the actual new logarithm of $z$ adds the discrepancy of those two weight functions on the omitted lifts. Agreement at every prescribed point of every old section does not remove this discrepancy. The relations thus determine exactly the omitted mass for the old moment, while the new intrinsic first angular coefficient still requires its logarithm-weighted sum.
