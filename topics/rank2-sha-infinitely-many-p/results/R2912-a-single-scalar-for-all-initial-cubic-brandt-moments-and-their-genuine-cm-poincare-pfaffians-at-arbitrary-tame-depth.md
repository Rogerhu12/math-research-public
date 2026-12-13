# R2912 — A single scalar for all initial cubic Brandt moments and their genuine CM Poincaré Pfaffians at arbitrary tame depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-scalar-for-all-initial-cubic-brandt-moments-and-their-genuine-cm-poincare-pfaffians-at-arbitrary-tame-depth.md)。以下保留全部证明正文。

# A single scalar for all initial cubic Brandt moments and their genuine CM Poincaré Pfaffians at arbitrary tame depth

Fix $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the integral cubic-marked Brandt vector and Artin labeling of R2684, and a sufficiently large study prime $p$ of either CM type. Choose a marked CM coefficient residue field $k_0$, a fixed ordered rational basis of $S=\operatorname{Sel}_p(A/\mathbf Q)$, its duality orientation and the embedding into $k_0$. Write $\dim_{\mathbf F_p}S=2k$. No bound on $k$ in terms of $p$ is imposed in this note.

At finitely many distinct good split primes $q$ simultaneously regular for $A$ and the reference curve $C:y^2=x^3+25$, take angular coordinates $G_q=C_{p^{b_q}}$, $b_q\ge1$, with compatible generators on subquotients. Put $X_q=\sigma_q-1$. For the fixed bounded cubic table let $T_\Sigma$ be the actual marked period on $\prod_{q\in\Sigma}G_q$. Let $h_q$ be its deletion Hecke factor at augmentation:
$$
                h_q=a_q(B)-\Omega(\mathfrak q)-\Omega(\mathfrak q)^{-1},
                         \qquad B:y^2=x^3+2025 .
$$
The prime $\mathfrak q$ denotes the chosen split place. Each $h_q$ is a unit at $p$ by simultaneous regularity and R2684. In the residual group ring
$$
       \mathcal R_\Sigma=k_0[X_q:q\in\Sigma]/(X_q^{p^{b_q}}:q\in\Sigma)
$$
use total augmentation degree. Write $D_q$ for the rational alternating first Bockstein matrix on $S$, in the chosen angular variable and the common residual duality, extended to $k_0$. Equivalently it is the coefficient of the differential after pushing out the usual complex to the dual numbers in the $q$ direction. Use the same orientation for this matrix and the group label.

**Theorem.** There is one $u_p\in k_0^\times$, independent of all supports, auxiliary primes, coordinates with their induced transformations, and tame depths, such that the terms of $T_\Sigma$ of degree less than $k$ vanish and
$$
       \left[\frac{T_\Sigma}{\prod_{q\in\Sigma}h_q}\right]_{\deg k}
           = u_p\operatorname{Pf}\!\left(\sum_{q\in\Sigma}X_q D_q\right)
                                      \qquad\text{in }\mathcal R_\Sigma.  \tag{1}
$$
This is an identity of normalized coefficients, including the mixed coefficients that survive truncation. The number $u_p$ can be calibrated at one single regular prime of depth $b$ with $p^b>k$. Its definition uses the fixed table and ordered basis; no constancy in $p$ is assumed.

On the simultaneous testing families of R2908, each matrix in (1) is read on genuine Poincaré fibers of CM points representing **all** rows of $S$ over the compositum of inert angle fields. At $k\ge p$ one uses the saturated representatives of R2609 and R2904. The geometric readings use the local tame normalization of the first Bockstein. Thus the single scalar can be used on all these actual point readings once their angular orientations are normalized. For instance, there are $k$ distinct order-$p$ split letters such that the completely mixed coefficient of $X_1\cdots X_k$ in (1) is $u_p$ times the product of $k$ prescribed nonzero two-row readings. On omitting any letter, the whole degree-$k$ form for this prescription vanishes.

More generally, among split letters all of angular order $p^b$, the minimum possible number of letters for a nonzero residual total-degree-$k$ coefficient is precisely
$$
                           \left\lceil k/(p^b-1)\right\rceil .            \tag{2}
$$
For unequal orders the corresponding capacity is $\sum_q (p^{b_q}-1)$. For any prescribed list of capacities with sum at least $k$, actual distinct regular primes attaining nonvanishing can be chosen. This is a result for the initial moment, not a nonvanishing assertion for a particular arbitrarily prescribed conductor.

## The linear pencil and deletion

At every such finite product R2421 gives a minimal alternating presentation of the usual angular CM complex of size $2k$. Its residual augmentation is zero. The differential to first order at the augmentation is the first connecting map under twisting by the sum of the specified angular characters. These are separate cotangent coordinates in the product group ring. With the same rational basis of the residual Selmer group and the dual identifications, this linear part is the pencil $\sum X_q D_q$, up to a simultaneous invertible congruence and an overall duality normalization. Indeed one may identify the degree-one basis at the residue field with the fixed basis and the degree-two basis with its dual via compact Selmer duality. The alternating model uses the same paired obstruction up to the common invertible normalization of the alternating structure (R2421). A change in its residual degree-one basis multiplies the Pfaffian by only its determinant. Alternatively the canonical pencil in the fixed coordinates is computed by restricting the connecting map separately to every axis. The remaining old and extra regular places contribute the same usual residual condition, since their residual local complexes vanish. This gives the same $D_q$ whether other letters are present or omitted.

R2684 gives equality of the principal ideal of the integral bounded-table period with that of the Pfaffian. In a local ring generators of one nonzero principal ideal are associates: writing each as a multiple of the other shows that either a multiplier is a unit or the generator is zero. After reduction modulo $p$, total degree $<k$ of the Pfaffian vanishes, and degree $k$ is the Pfaffian of its linear part, taken in the indicated truncated ring. The same is true of the period up to a nonzero scalar depending at first on the finite product. If the entire degree-$k$ part vanishes this assertion is valid with any nonzero scalar. This argument does not divide by $k!$, use differentiation of order $k$ in characteristic $p$, or require an individual coordinate longer than $k$.

For a deleted prime $v$ the exact split Hecke law of R2684 multiplies the period on the smaller support by
$$
                a_v(B)-\Omega(\mathfrak v)\rho_v
                         -\Omega(\mathfrak v)^{-1}\rho_v^{-1},
$$
where $\rho_v$ is the Frobenius translate in the remaining coordinates. Its constant term is $h_v$. Consequently the homogeneous degree-$k$ part of $T_\Sigma/\prod h_q$ projects **exactly** to the normalized degree-$k$ part at the smaller support. The positive-degree terms of the Hecke multiplier multiply terms of degree $<k$ and hence contribute zero here. Projection to a smaller positive order at the same prime is ordinary angular projection, with its compatible generator and truncation. Both projection rules also hold for the Pfaffian pencil.

Choose a calibration prime $q_*$ at depth $b$ with $p^b>k$, whose split first Bockstein is nonsingular. Existence with simultaneous companion regularity, full old local splitting, and residual Frobenius $-1$ follows from the first-obstruction prescription in R2820 or R2908 with the additional fixed cyclotomic depth. Its $X_*^k$ term is nonzero. Take the ratio of the normalized degree-$k$ term there to the fixed-basis Pfaffian coefficient to define $u_p$. For any other finite product take its union with this coordinate, using the larger valid depth and common orientation if the prime is already present. Restriction from the union to the calibration axis forces the union multiplier to be $u_p$. Restriction back to the original product proves (1), including products on which the initial form is identically zero.

## Geometric readings and realization of capacities

For each of the $2k$ basis lines take its positive-density minimum inert conductor as in R2609. Its order-$k$ derivative for $k<p$, or its saturated primitive point followed by the permutation embedding for arbitrary $k$, has restricted Kummer class equal to the given row after normalization. Over their common field the alternating central primitives on the fibers $(U_i,JU_j)$ are the arithmetic alternating cup primitives up to ordinary multiplicative characters, by R2908. These can be absorbed into fixed fiber lifts or killed on the testing primes. This comparison uses only the residual elliptic cocycles, so the proof is unchanged for saturated representatives at $k\ge p$.

For precision about the scalar in (1), the local matrix is the normalized *paired connecting map*. When read from actual reduced lifts one uses their mod-$p$ torus Kummer coordinates: if a lift is first multiplied into the torus by $\#A(\mathbf F_q)$, divide by this known unit, then alternate the two ordered entries. Multiply by the tame local Tate factor for the chosen angular character, with the marked place and common duality as in the split first-obstruction calculation. This factor is the local invariant of the chosen tame generator paired with a unit unramified Frobenius reading, with the fixed CM and conjugate-place identifications. It is nonzero. Equivalently choose the angular cotangent coordinate to give the chosen unit tame pairing. This accounts for changes of angular generator before comparing different primes. Formula (1) does not assign the same number to unnormalized discrete logarithms made using unrelated generators.

For any desired finite list of matrices choose the letters successively using the full residual evaluation module and central commutators of R2908. Each letter can split the fields for the point representatives and all old cubic fields, have prescribed cyclotomic depth, and have any required alternating matrix. The preceding proof of (1) does not require that the different letters split each other's angle fields; the nonconstant deletion translates have already disappeared in the initial degree. If the matrices are disjoint symplectic planes in the ordered basis, one per letter, the Pfaffian of the pencil is the product of their actual entries times $X_1\cdots X_k$, with the sign fixed by the chosen plane order. Each proper face misses at least one plane. For the capacity assertion split the $k$ symplectic planes into groups of $e_q\le p^{b_q}-1$ planes, assigning the $q$ matrix those planes alone. The pencil has Pfaffian a nonzero multiple of $\prod X_q^{e_q}$, which survives. Conversely the indicated truncated polynomial ring has no nonzero monomial of total degree beyond its capacity; this proves sharpness.

R2391 identifies a normalized determinant initial form for the squared toric construction in its range. Here the simultaneous calibration is on the unsquared bounded cubic table itself, the arbitrary-depth truncations are retained, and the entries can be genuine mixed point residues even for original non-point classes. To prove finiteness of the usual primary for infinitely many different study primes one still needs information that forces a nonzero original low-degree moment independently of the value of $k$.
