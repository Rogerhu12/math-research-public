# The split class group controls nondivisibility under restriction through the entire projective tower

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair. Use $K_m,\Gamma_m,N,U,R_m,R,D_R,k$ of [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md) and the prime set $\mathcal A$ of [the all-receivers theorem](R2119-all-admissible-receivers-in-the-single-factor-estimates.md). Put $n=p+1$, $s=p^{m-1}$, $a_m=|\Gamma_m|$, and use the class group dimensions $h_0(m),h_1(m)$ of [the arbitrary-height theorem](R2119-the-same-residual-classes-lift-to-arbitrarily-high-selmer-levels-after-restriction.md). In particular
$$
                   h_0(m)=\dim_{\mathbf F_p}\operatorname{Hom}
                          (\operatorname{Cl}(\mathcal O_{K_m}[1/p]),\mathbf F_p).
$$

Use the fundamental localization at a receiver $t$. Let
$$
       D_{t,m}=\left(\Sha(K_m,J_t)[p]/
                        p\Sha(K_m,J_t)[p^2]\right)_{\mathfrak m_t},
       \qquad D_{t,\infty}=\varinjlim_{\rm res}D_{t,m}.
$$
Let $Q_{t,m}$ be the additive image in $D_{t,m}$ as in [the simultaneous splitting theorem](R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md). Write $F_{t,m}\subset Q_{t,m}$ for the image from scalar characters unramified everywhere and split at all places over $p,t$. Thus the input space for $F_{t,m}$ is a subspace of the one counted by $h_0(m)$.

**Theorem.** There is an integer $0\le f_0\le k$ with
$$
                h_0(m)=f_0 a_m+O(s^2),\qquad
                h_1(m)=(k-n)a_m+O(s^2).                                  \tag{1}
$$
For a relative natural density-one set of fixed $t\in\mathcal A$, at all sufficiently high levels,
$$
 \begin{split}
    \dim\operatorname{im}(F_{t,m}\to D_{t,\infty})
                                 &=f_0 a_m+O_t(s^2),\\
    \dim\operatorname{im}(D_{t,m}\to D_{t,\infty})
                                 &\le(f_0+k-n)a_m+O_t(s^2).
 \end{split}                                                              \tag{2}
$$
In particular when $k=n$ the upper bound is attained to its leading order even by the indicated split classes. Moreover $\varinjlim_{\rm res} F_{t,m}$ admits a $U$-equivariant surjection onto
$$
                         C(U,\mathbf F_p)^{f_0} ,                          \tag{3}
$$
where $C$ denotes continuous functions with the left regular action. These assertions do not require good reduction at $p$ up to twist.

If $f_0>0$ the classes counted in the first line of (2) remain independent and nondivisible at **every** higher projective level, by choosing preimages of a basis. If $f_0=0$ the rank and arbitrary-height alternative (3) of [the cyclic-path theorem](R2119-arbitrary-selmer-heights-for-every-exceptional-pair-via-the-different-of-a-single-cyclic-path.md) holds unconditionally for every $t\in\mathcal A$ with infinite-order projective Frobenius. In general the coefficient $n-4$ in that estimate may be replaced by $n-4-f_0$ without any class-tower assumption.

## 1. The rank of the split characters

Let $\phi_m:R_m^k\to X_m^0$ be the regular source of the matrix of fractions. Its kernel and cokernel have dimensions $O(s^2)$ by §1 there and (1) of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md). Indeed the composite there has a submatrix of full rank over $D_R$, and a fixed matrix over $R$ of rank $r$ over $D_R$ has rank $r a_m+O(s^2)$ upon reduction. For the latter assertion choose $r$ independent rows, clear denominators to obtain a right inverse up to a nonzero scalar for this submatrix, and clear denominators in independent left kernel vectors for the upper bound. Multiplication by any fixed nonzero scalar of $R$ loses only $O(s^2)$ dimensions by §1 of the original projective module.

Use the column $A$ of compatible Shapiro cocycles in §2 of the matrix of fractions. At each $v\mid p$ of $K_1$ choose a decomposition group and elements $\sigma_{v,i}$ mapping to generators of its maximal pro-$p$ quotient. Such a finite list exists by local class field theory and the pro-$p$ generator criterion. Consider the finite system in a row $x$ of length $k$ and scalars $z_v$,
$$
            x A(\sigma_{v,i})=z_v(\bar\sigma_{v,i}^{-1}-1)
                            \qquad\text{for all }v,i.                     \tag{4}
$$
All entries are over $R$, using left coefficients. At every level the projection of its solution space onto the $x$ coordinates consists exactly of rows whose image under $\phi_m$ is split at $p$. Indeed these are the coboundary equations, since a cocycle with the regular action factors together with the action through a finite $p$-group by the affine representation. Local Shapiro accounts for all the places above $v$.

At finite level the kernel of this projection has dimension the number of places over $p$, namely $O(s^2)$ by §2 of the original projective module. It consists of the invariant vectors for the local permutation actions. Over $D_R$ this projection is injective since at each $v$ the decomposition image in $U$ is infinite by the same local estimate. Define $f_0$ to be the dimension of the solution space of (4) over $D_R$. The fixed-matrix estimate gives the first assertion of (1), since the kernel and cokernel costs for $\phi_m$ also bound those on the inverse image of the split characters. The second assertion follows from (7) of the arbitrary-height theorem and $\dim X_m^0=k a_m+O(s^2)$.

Choose a basis of the solution space of (4) over $D_R$, clear common left denominators, and let $P_0\in M_{f_0,k}(R)$ be its matrix of $x$ coordinates. Its rows are independent over $D_R$. They give compatible split classes at $p$ at every level.

## 2. A compatible absolute pairing on the split rows

Assume $f_0>0$. Work in one class $\mathcal T'$ of finite $e$ from §1 of the all-receivers theorem. Fix $u\in\mathcal T'$. Multiply $P_0$ on the left by a nonzero scalar of $R$ to obtain $P$ whose rows also split at $u$ at every level. This is the common left multiple construction of §3 of the matrix of fractions: make each Frobenius value a right multiple of $\bar\sigma_v^{-1}-1\ne0$ in the sense of belonging to $R(\bar\sigma_v^{-1}-1)$. The cocycles are unramified there and the Frobenius elements are those over $K_1$ as in §2 of the all-receivers theorem.

Let $B_{u,m}$ denote the actual alternating second-lift pairing. Its pullback by
$$
                     x\longmapsto\phi_m(xP)
$$
is defined on the whole regular source $R_m^{f_0}$, since vanishing at $p,u$ and unramifiedness elsewhere suffice for the Selmer conditions. It is represented by a skew matrix over $R_m$ via the identity coefficient of $x G_m y^*$. The matrices are projections of one fixed $G\in M_{f_0}(R)$.

For the compatibility, corestriction on the indicated classes is induced by group-ring projection. Restriction from level $i$ to $m$ is induced by the additive transfer
$$
                 \mathrm{tr}_{m/i}(g)
                         =\sum_{\tilde g\mapsto g}\tilde g
                    \qquad(g\in\Gamma_i).
$$
Indeed lift the row arbitrarily to level $m$ and use restriction of corestriction as the norm. The pairing satisfies the restriction-corestriction identity by §3 of the arbitrary-height theorem. Thus applying it at level $m$ to $\mathrm{tr}_{m/i}x,y$ gives the level-$i$ pairing of $x$ with the projection of $y$. The identity coefficient against a transferred row computes exactly the pairing with the projected matrix, proving compatibility.

Now let $t\ne u$ vary in the same class. Use $\Theta_t,C$ from the matrix of fractions with §2 of the all-receivers theorem. For a relative density-one set of these $t$ the matrix
$$
                              G+P\Theta_t P^*                              \tag{5}
$$
is invertible over $D_R$. Indeed $PC$ has independent rows, and the limiting probability is invariant by the translations $C Z C^*$. For any fixed skew shift the perturbation $(PC)Z(PC)^*$ makes the matrix invertible almost surely by §3 of [the single-factor theorem](R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md), using $D_R$ itself in its radical argument. Averaging and the closedness of the singular locus on the compact parameter set give the claim by weak convergence.

Fix such a $t$. Choose a further nonzero scalar $b\in R$ so the rows $bP$ split at $t$ too, by the same construction as for $u$. Put $\psi_m(x)=\phi_m(x bP)$. The actual $B_{t,m}$ on these rows is the projection of a single integral matrix $M_t$ by the compatibility just proved. Moreover
$$
                            M_t=b(G+P\Theta_t P^*)b^*.                     \tag{6}
$$
Indeed on these simultaneous splitting rows the difference of the absolute forms is the difference pairing, and the approximation error in the matrix of fractions has degree at least $s-p^{e-1}$, tending to infinity. Thus (6) holds in the division ring. In particular $M_t$ has rank $f_0$ over $D_R$ and its projections have ranks $f_0 a_m-O_t(s^2)$.

## 3. Persistence and the quotient of the direct limit

At level $m$, evaluate a lifted Selmer class against the tests $\psi_m(y)$ by $B_{t,m}$. This gives a map
$$
                         D_{t,m}\longrightarrow (R_m^{f_0})^\vee .
$$
It is well defined since the inverse image of $p\Sha[p^2]$ admits second Selmer lifts by the Kummer diagram, hence pairs to zero as in §1 of the simultaneous splitting theorem. The Selmer map to localized $\Sha[p]$ is surjective. The evaluation maps commute with restriction on the left and duals of projection on the right by the pairing identity of §2. The latter transition maps are injective. Hence the rank on $F_{t,m}$, already at least $f_0 a_m-O_t(s^2)$ by (6), is a lower bound for its image in the direct limit. The opposite bound follows from $h_0(m)$. This proves the first line of (2).

The target direct limit is (3) by identifying the duals of the finite regular bases with functions on $\Gamma_m$. The induced map on $\varinjlim F_{t,m}$ is surjective. Indeed test its image on the classes supplied by all the rows $\psi_m(x)$. A linear functional on the target is a compatible system of vectors $y_m\in R_m^{f_0}$, hence a row $y\in R^{f_0}$. Vanishing on those images implies $M_t y^*=0$ by the nondegenerate identity-coefficient pairing at every finite level. This forces $y=0$ by (6). Algebraic linear duality gives surjectivity, and equivariance follows from invariance of the pairings.

For the upper bound in (2) use (2) of the cyclic-path theorem with $l=1$. A subspace of the full residual Selmer group of codimension at most $h_0(m)+h_1(m)+O_t(s^2)$ restricts into the second-lift image at a higher level. Thus the image of the whole residual Selmer group in $D_{t,\infty}$ has dimension at most this cost, proving the assertion by (1). The same cyclic-path estimate for all $l$ and (1) give the final arbitrary-height assertion of the theorem.

Passing from the finite-$e$ classes to $\mathcal A$ uses the tail estimate in §1 of the all-receivers theorem. The proof identifies classes that persist under restriction separately from classes allowed to disappear or become divisible at later levels.
