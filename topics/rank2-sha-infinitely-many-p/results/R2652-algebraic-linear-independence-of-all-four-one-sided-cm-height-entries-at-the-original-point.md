# R2652 — Algebraic linear independence of all four one-sided CM height entries at the original point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-algebraic-linear-independence-of-all-four-one-sided-cm-height-entries-at-the-original-point.md)。以下保留全部证明正文。

# Algebraic linear independence of all four one-sided CM height entries at the original point

Let $E:y^2=x^3+225$ have CM by $\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, and choose independent rational points $P_1,P_2$. Fix a sufficiently large good split $p$, an embedding of $\overline{\mathbf Q}$ in $\mathbf C_p$, and the corresponding prime of $K$. In Perrin-Riou's original single-CM-slot height pencil, take the direction whose local restriction to principal units is $\log_p$ at that prime and zero at its conjugate. Use the projections of the two rational points in the first CM slot, and their conjugate projections in the other slot. **The four entries of this one-sided height matrix are linearly independent over $\overline{\mathbf Q}$.** This holds even modulo the $\overline{\mathbf Q}$-linear span $\mathcal B_p$ of algebraic constants, ordinary abelian logarithms of algebraic points against algebraic invariant forms, and multiplicative logarithms of algebraic local units.

More generally, for $d$ rational points independent over the geometric CM ring, the resulting $d^2$ entries are independent in $\mathbf C_p/\mathcal B_p$. Equivalently, all upper-triangular entries of the symmetric cyclotomic matrix together with all strictly upper-triangular entries of the skew-symmetric anticyclotomic matrix are independent there. The result uses the scalar normalizations of the height directions specified below. It is unchanged by multiplying either coordinate by a nonzero algebraic number. We work with height pairings of actual points on the original curve.

## Removing the two products separately

Put $J=\sqrt{-3}$ and $j=\iota_{\mathfrak p}(J)$, with $J^\dagger=-J$. Write $z_i=\omega(\log_E P_i)$ for one fixed algebraic invariant form. Lift $P_i$ to an algebraic point of $E^\natural$ and denote the unit-root Lie coordinates of its logarithm by $(z_i,h_i)$ as in [R2644](../notes/2026-12-12-a-nonzero-anticyclotomic-height-of-two-independent-rational-cm-points-in-every-large-ordinary-characteristic.md). The action of $J$ on these coordinates is $(z,h)\mapsto(jz,-jh)$. The normalized Ribet logarithm of [R2640](../notes/2026-12-12-a-nonzero-ribet-logarithm-and-the-de-rham-determinant-of-two-independent-rational-points.md) satisfies
$$
                     W(A,B)=h_Az_B-z_Ah_B.
$$
When an argument has the form $JA$ we use the lift $J\widetilde A$. The identity for $W$ was proved from the Poincaré laws and holds also for dependent arguments. In particular
$$
        2h_jz_i=W(P_j,P_i)+j_0^{-1}W(P_j,JP_i),
        \qquad j_0=\iota_{\mathfrak p}(J).
\tag{1}
$$
Here and below the subscript $j$ on a point or a Lie coordinate is an index; $j_0$ is the fixed algebraic scalar denoted $j$ above. Both summands on the right are values of algebraic invariant differentials at logarithms of algebraic points on extensions by $\mathbf G_m$. This includes the case $i=j$. Formula (1) uses two different fixed Ribet extensions so that it recovers the individual product, including its symmetric part.

We normalize the cyclotomic and anticyclotomic idèle characters to have coefficient $+1$ on $\log_p$ of local principal units at the selected place, and respectively $+1$ and $-1$ at its conjugate. For $b=P_j$ or $b=JP_j$ put $L_{i,b}=\eta_{\widetilde b}(\log_{G_b}t)$ with any fixed algebraic frame $t$ over $(P_i,b)$. Choose a rational frame when $b=P_j$, and a $K$-rational frame for $b=JP_j$. The local canonical unit-root logarithmic splitting is
$$
                    \lambda(P_i,b;t)=L_{i,b}-h_bz_i.
\tag{2}
$$
This is the vertical change-of-connection formula from R2644. In the cyclotomic case $b=P_j$, the two $p$-places add to twice (2) on a rational frame. In the anticyclotomic case $b=JP_j$, conjugation negates $b$ and the local character; using the biextension product of $t$ and its conjugate gives twice (2) plus a multiplicative logarithm, as in R2644. Away from $p$, only finitely many fixed frame and bad primes contribute. The class-number-one product formula expresses their terms as rational linear combinations of logarithms of algebraic units at $p$. Thus in both cases the indicated global height modulo $\mathcal B_p$ is
$$
           2L_{i,b}-W(b,P_i)-j_0^{-1}W(b,JP_i).
\tag{3}
$$
This calculation identifies the actual canonical heights for the stated normalization.

## Torus characters on one fixed abelian base

Order the coordinates of $E^d$ as $(P_1,\ldots,P_d)$. For an algebraic point $u$ in $E^\vee$ write $u e_i$ for the dual class supported on the $i$-th factor. These symbols now specify classes of algebraic torus extensions, before any numerical evaluation. For $b=\beta P_j$, where $\beta$ is $1$ or $J$, form the three torus extensions occurring in (3) by pullback to this common base. Their extension classes, in the displayed order, are
$$
 \beta P_j e_i,\qquad
 \beta P_j e_i-\overline\beta P_i e_j,\qquad
 -J\beta P_j e_i-\overline\beta JP_i e_j.
\tag{4}
$$
For the second formula use the Ribet construction above the point $(P_i,b)$ with dual extension class $(b,-P_i)$, then pull back by the maps to $P_i$ and $\beta P_j$. The adjoint of $\beta$ on $E^\vee$ is $\overline\beta$. For the third formula replace $P_i$ by $JP_i$ in this construction, taking its adjoint $-J$ on the first extension coordinate. These pullbacks are still valid on coinciding indices and then the classes in the same coordinate add.

In a fiber product of all the extensions take all the fixed algebraic frames and normalized Ribet points together. Their common base point is Zariski dense in $E^d$ under multiplication since the $P_i$ are independent over $\operatorname{End}_{\overline{\mathbf Q}}E$. Denote by $T'$ the torus in the connected cyclic Zariski closure of the combined point. If a rational character of the ambient torus vanishes on $T'$, its extension class in $(E^d)^\vee\otimes\mathbf Q$ is zero. Indeed the pushed-out subgroup still maps onto the abelian base, with at worst a finite toric kernel; an isogeny then splits the pushed-out extension. The converse is not required. One can adjoin arbitrary algebraic points in split tori, vector groups or abelian varieties for the finitely many terms of any proposed linear relation with $\mathcal B_p$. The new abelian closure surjects onto the old base and the pullback on dual abelian varieties has finite kernel. Projection off added vector groups preserves the toroidal obstruction since there is no nontrivial algebraic map from a torus to a vector group. Thus, even after these additions, the linear map from torus characters to extension classes factors through their restriction to the torus of the connected closure, after rationalization. The assertion persists after extending scalars to $\overline{\mathbf Q}$.

For each term $L$ or $W$, the defining invariant differential restricts to $d\log$ on its torus. Hence for the linear form (3) the resulting linear combination of its three extension classes is
$$
             (1+J/j_0)
              \bigl(\beta P_j e_i+\overline\beta P_i e_j\bigr).
\tag{5}
$$
Here $J$ operates on the algebraic points in the rational vector space of dual points tensored with $\overline{\mathbf Q}$, and $j_0$ is a coefficient scalar. The two operations are distinct. Put $D_{ij}=(1+J/j_0)P_j e_i$. All $D_{ij}$ are linearly independent over $\overline{\mathbf Q}$ in this space. In each fixed $i$ coordinate, the $2d$ rational vectors $P_j,JP_j$ are independent by the CM independence assumption; scalar extension preserves their independence. On the image of $1+J/j_0$, the endomorphism $J$ acts by $j_0$.

Write $U_{ij}=H_{\rm cyc}(P_i,P_j)$ and $V_{ij}=H_{\rm ac}(P_i,JP_j)$. Their class vectors in (5) are therefore
$$
                U_{ij}\longmapsto D_{ij}+D_{ji},
         \qquad V_{ij}\longmapsto j_0(D_{ij}-D_{ji}).
\tag{6}
$$
The independent vectors in (6), using $i\le j$ for $U$ and $i<j$ for $V$, form a basis of the span of the $D_{ij}$. Any nonzero algebraic linear combination of these forms consequently has nonzero restriction to the torus of the combined cyclic closure. If their logarithmic values satisfied a relation modulo $\mathcal B_p$, the $p$-adic analytic subgroup theorem applied to this combined algebraic point would force its connected cyclic closure to have Lie algebra in the hyperplane of the relation. This contradicts the torus restriction. More explicitly one first takes a positive multiple of the combined point in the logarithm neighborhood and applies the algebraic-subgroup form of the theorem; taking a multiple does not alter its connected closure. The proof needs only finitely many exclusions for the fixed height and Ribet frames. Auxiliary ordinary abelian points can always be moved into a logarithm neighborhood and multiplicative inputs are local units by definition.

## The actual single-slot height and its algebraic zeros

Put $e_\pm=(1\pm J/j_0)/2$ on $E(K)\otimes\mathbf Q_p$. With matched bases $e_+P_i,e_-P_i$ define the two single-slot matrices
$$
 C_{ij}=H_{\rm cyc}(e_+P_i,e_-P_j),\qquad
 A_{ij}=H_{\rm ac}(e_+P_i,e_-P_j).
$$
The same-slot pairings vanish by Rosati equivariance. Conjugating the cross terms and using the two signs gives $C_{ij}=U_{ij}/2$ and $A_{ij}=-V_{ij}/(2j_0)$. Thus $C^t=C$, $A^t=-A$, and their independent entries have just been proved independent over $\overline{\mathbf Q}$ modulo $\mathcal B_p$. Taking $\rho=(\rho_{\rm cyc}+\rho_{\rm ac})/2$ gives a one-sided idèle character with restrictions $+\log_p$ and zero on the two sets of principal units. Its matrix is $(C+A)/2$, whose $d^2$ entries are independent by the invertible change of coordinates. The one-sided normalization is deliberate: changing the logarithmic parameter by an arbitrary transcendental scalar need not preserve the comparison subspace $\mathcal B_p$.

There is a direct classification of the resulting bilinear zeros. Let $(x:y)\in\mathbf P^1(\overline{\mathbf Q})$ and take nonzero column vectors $v,w\in\overline{\mathbf Q}^d$. Then
$$
              v^t(xC+yA)w \in \mathcal B_p
        \quad\Longleftrightarrow\quad
                  x=0\ \text{and}\ v,w\ \text{are proportional}.
\tag{7}
$$
To prove this, separate the symmetric and antisymmetric coefficients of $v\otimes w$. If $v,w$ are independent, its symmetric part and its exterior part are both nonzero in characteristic zero. If $v,w$ are proportional, only the symmetric part is nonzero. The independence already proved gives (7), and on the right the numerical value is zero by skew-symmetry. In particular when $d=2$ every algebraic tangent direction has no nonzero algebraic vector in its radical. A hypothetical singular cyclotomic matrix would have a transcendental kernel slope; proving that a quadratic expression in these independent logarithmic values is nonzero would require additional input.

For the original rank-two problem, [R2648](../notes/2026-12-12-two-simple-anticyclotomic-factors-and-the-exact-quadratic-jet-criterion-for-the-original-katz-function.md) already ensures the true-point minor is nonzero in the pure anticyclotomic direction. The present result locates that minor among a full independent system of first-order point heights. The extra rational Selmer directions, when present, have no known realization by the algebraic points used in (3). Their absence for infinitely many $p$ remains to be shown.

## Earlier instances and scope

For E225 the [December 9 mixed-height theorem](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) already proves nonvanishing of the single alternating point-height entry. In the companion two-curve project, [the 243rd supplement to R57](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R57-two-hundred-forty-third-supplement-the-ordinary-mordell-weil-pfaffian-and-the-original-first-moment.md) proves independence of the four one-sided entries for each of two Gaussian CM curves, and jointly for their eight entries. The present formula uses the symmetric and alternating Ribet products (1) on the Eisenstein curve, realizes all $d^2$ coefficients of an arbitrary independent point set in one common torus calculation, and gives the algebraic-vector classification (7).

## Sources

* The normalized Ribet logarithm and its formal pairing identity are established in [R2640](../notes/2026-12-12-a-nonzero-ribet-logarithm-and-the-de-rham-determinant-of-two-independent-rational-points.md). The cited $p$-adic analytic subgroup theorem is the algebraic-subgroup version of C. Fuchs and D. H. Pham, *The $p$-adic analytic subgroup theorem revisited*. [Original paper](https://arxiv.org/abs/1502.00768).
* C. Rivera Arredondo, *Height pairings of 1-motives*, Theorem 4.4 and Corollary 4.7, for the logarithmic local biextension splitting. [Published paper](https://ems.press/content/serial-article-files/44113).
* B. Perrin-Riou, *Arithmétique des courbes elliptiques et théorie d'Iwasawa*, ch. III and ch. V, for the one-sided height and the transpose on conjugating its direction. [Original memoir](https://www.numdam.org/article/MSMF_1984_2_17__1_0.pdf).
