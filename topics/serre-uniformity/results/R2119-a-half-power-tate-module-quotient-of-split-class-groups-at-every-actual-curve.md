# Compatible unramified class-group quotients at all powers, including arbitrarily many true poles

Consider an actual exceptional pair $(E,p)$ as in the [residual unramified theorem](R2119-two-contact-divisions-and-a-common-base-for-the-unramified-class-group-quotients.md). Use the same vertical points $S_i$, the characters $\delta_i$, the Cartan character $\varepsilon$, the field $L=\mathbf Q(E[p])$, and $\mathcal S$ consisting of infinity, $p$ and all true poles. Put $s=\omega(\operatorname{den}j(E))$. We will use integral independence instead of residual independence and keep track of the loss explicitly.

Take any $m$ independent vertical points from the indicated family, with no pair of distinct characters $\delta,\delta\varepsilon$ among them. In particular we can take $m=p^{1/2+o(1)}$ for **every** actual pair by the [matched rank theorem](R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs.md), retaining the larger group in each such pair if necessary. For each character separately take the lattice spanned by its points in the rational Mordell–Weil group and its saturation. In Smith bases the former has basis
$$
                   P_j=c_j R_j,\qquad b_j=v_p(c_j)
$$
where the $R_j$ form a basis of the saturation and $c_j>0$. Thus every $P_j$ is an integral combination on a **single** twist, whose character we label $\delta_j$. Keep the index set of all $m$ basis vectors.

**Theorem (proved).** There is a subset $I$ of at most four indices, independent of $k$, such that with nested compatible divisions
$$
 \begin{aligned}
 B_k&=\mathbf Q(E[p^k],\,\mathbf Q(\delta_i),\, [p^k]^{-1}P_i:\ i\in I),\\
 B_{k,\delta}&=B_k\mathbf Q(\delta),\qquad
 B_{k,*}=B_k(\mathbf Q(\delta_j):1\le j\le m),\\
 [B_k:\mathbf Q]&\le32(p^2-1)p^{12k-4}
 \end{aligned}
$$
there are compatible Galois-equivariant quotients
$$
 \begin{aligned}
 \operatorname{Cl}_{\mathcal S}(B_{k,\delta})/p^k
    &\twoheadrightarrow\bigoplus_{j\notin I,\ \delta_j=\delta}
                             p^{b_j}(E[p^k]\otimes\delta),\\
 \operatorname{Cl}_{\mathcal S}(B_{k,*})/p^k
    &\twoheadrightarrow\bigoplus_{j\notin I}
                             p^{b_j}(E[p^k]\otimes\delta_j).
 \end{aligned}                                                     \tag{1}
$$
Here $\operatorname{Cl}_{\mathcal S}$ kills the classes of all primes above the finite places in $\mathcal S$. These extensions are everywhere unramified and split completely at all places over $\mathcal S$. The additional splitting at rational primes $q\ne p$ with $q\not\equiv\pm1\bmod p$ persists as well. The relative norm kernels over $B_k$ suffice for the summands nontrivial on the quadratic part over $B_k$, as in the residual theorem.

In particular, with $x_+=\max(x,0)$,
$$
 \begin{split}
 v_p|\operatorname{Cl}_{\mathcal S}(B_{k,*})|
     &\ge 2\sum_{j\notin I}(k-b_j)_+,\\
 \varprojlim_k\operatorname{Cl}_{\mathcal S}(B_{k,*})/p^k
     &\twoheadrightarrow \bigoplus_{j\notin I}(T_pE\otimes\delta_j).
 \end{split}                                                       \tag{2}
$$
This gives a quotient of $\mathbf Z_p$-rank at least $p^{1/2-o(1)}$ even without a residual rank bound and with **no** pole restriction. For a residually independent choice all $b_j=0$. More generally,
$$
 \sum_{j=1}^m b_j\le m\log_p(C\sqrt{pm}\,(1+s)^{5/2})             \tag{3}
$$
with an absolute $C$, where $\log_p$ is a real logarithm to base $p$.

## 1. Joint translations of the saturated points

Put $M=L(\mathbf Q(\delta_j):1\le j\le m)$. The points $R_j$ are independent on reduction in the direct sum of the rational twists by saturation. We first prove that their joint translation image is full even over
$$
                       M_\infty=M\,\mathbf Q(E[p^\infty]).
$$
In the residual image choose a scalar distinct from $\pm1$. Such scalars exist because the determinant of the rotation subgroup has index at most two in $\mathbf F_p^\times$ by cyclotomic surjectivity, and the product of a rotation and its conjugate by a reflection is its scalar norm. Lift this scalar to $\operatorname{Gal}(M_\infty/\mathbf Q)$, embedded by the Tate module and the quadratic signs. Its successive $p^j$ powers converge to an element acting on $T_p E$ by the corresponding Teichmüller scalar. Indeed after removing that scalar the matrix is in $1+pM_2(\mathbf Z_p)$, where these powers tend to one. The quadratic components remain unchanged. The limit is central and acts on every $V_\delta=E[p]\otimes\delta$ by a scalar different from one. Consequently the first cohomology of this Galois group with values in $V_\delta$ vanishes. For a cocycle $c$ and the central element $z$ one has $(z-1)c(g)=(g-1)c(z)$, so $c$ is a coboundary.

By inflation-restriction the independent mod-$p$ classes remain independent on $G_{M_\infty}$. The simple-module argument of §1 of the residual unramified theorem gives the full simultaneous residual image, using the exclusion of the pairs $\delta,\delta\varepsilon$. On $G_{M_\infty}$ the compatible division cocycles are homomorphisms to the direct sum of the twisted Tate modules. Their joint image is a closed $\mathbf Z_p$-submodule, since it is a compact additive subgroup. Its reduction is full, so it is the full module by Nakayama. In particular at level $p^k$ the joint image for $R_j$ is full already over $M_k=M\,\mathbf Q(E[p^k])$.

At this finite level the joint image over $M_k$ for $P_j$ is **exactly** the product with factors $p^{b_j}(E[p^k]\otimes\delta_j)$. Indeed the Kummer maps are additive and the effect of each Smith coefficient is multiplication by $c_j$. The statement concerns the full set of factors before adjoining any of their divisions.

## 2. Local conditions at all levels

The pro-$p$ completion of $E^\alpha(\mathbf Q_p)$ for each of the four quadratic local twists is a free rank-one $\mathbf Z_p$-module by the open subgroup argument of §2 of the residual theorem and the absence of local $p$-torsion. Identify each $P_j$ with a point on its corresponding local twist. In each local group with nonzero images choose one index whose image in the completion has least $p$-adic valuation in a rank-one basis. This spans all the images in that group over $\mathbf Z_p$. Thus in each quotient modulo $p^k$ it suffices to divide this single point. Use these indices for $I$. No identification of the paired horizontal and vertical slots is made at level $p^k$. All fields in (1) are Galois over $\mathbf Q$ since the relevant division fibres are torsors under the twisted $p^k$-torsion, trivialized as modules after adjoining the torsion and character fields. The degree bound follows because $\mathbf Q(E[p^k])/L$ has degree at most $p^{4(k-1)}$, and each chosen index costs at most $2p^{2k}$.

Every $P_j$ is formal at every true pole in the sense of having a principal-unit Tate representative after splitting. This holds for all the selected original points by the [first local term theorem](R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md) and is preserved under integral combinations on the same twist. Consequently $P_j$ is divisible locally by every $p^k$ there, since each residue characteristic is different from $p$ and the unique principal-unit root descends. We do not need this for $R_j$. At any other prime $q\ne p$ the good reduction argument of §3 of the residual theorem works unchanged with $[p^k]$ finite étale, and its local surjectivity argument at $q\not\equiv\pm1\bmod p$ iterates. These arguments give the required local conditions at all places, including over $p$ by the preceding choice of $I$.

## 3. Reciprocity and indices

Adjoining the divisions indexed by $I$ to $M_k$ gives $B_{k,*}$ and kills exactly those coordinates in the product of §1. The remaining projections are full in their indicated factors at that level, so the projection to any single character is already full over $B_{k,\delta}$, where the same Smith coefficients still give the upper inclusion. Artin reciprocity now gives (1), as in §4 of the residual theorem. The same proof with $c-\sigma c$ gives the relative assertion for a character negated by $\sigma$ over $B_k$.

For compatibility, the action on a $p^k$-division is obtained from that on the corresponding $p^{k+1}$-division by multiplication by $p$. On ideal classes restriction of these Artin actions agrees with the ideal norm from the higher base field, also seen prime by prime from the residue degrees in the Frobenius norm formula. Each finite collection of compatible target values can be lifted by lifting the highest one and taking norms. Compactness of the product of finite class groups gives surjectivity on inverse limits. The target summand there is $p^{b_j}(T_pE\otimes\delta_j)$, isomorphic as a Galois module to $T_pE\otimes\delta_j$ by scaling. This proves (2), including the order bound by counting the factors.

Finally in the norm $\sqrt{\widehat h/H}$ every rational twist has minimum $\gg(1+s)^{-5/2}$ on its nonzero points, by [the finite-pole packing argument, §3](R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) and its archimedean counterpart in the matched rank theorem. The normalized heights of the original selected points are $\ll p$. The covolume of their lattice in the direct sum is therefore at most $(C_1\sqrt p)^m$ by Hadamard, while that of its saturation is at least $(c_1(1+s)^{-5/2}/\sqrt m)^m$ by packing. Their ratio is divisible by $p^{\sum b_j}$. This proves (3).

The base fields and their characters vary. The growth in (2) is a necessary condition on the tower of these fields, and does not by itself contradict general upper bounds on class numbers.
