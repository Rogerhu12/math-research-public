# Exact verification of the finite half-shrink skin

The input consists of a finite list of three-coordinate binary64 centers \(c_i\), binary64 positive squared radii \(q_i^2\), and shrink \(t=1/2\). In this statement the supplied bit patterns define exact dyadic rationals. The ordering and array hashes specify the finite object. No assertion about exact closure of a generating Frenet curve is needed to verify this object.

## The proposed regular triangulation

Set \(w_i=2q_i^2\), \(\ell_i=|c_i|^2-w_i\). A floating interface to an exact-predicate regular triangulation proposes a tetrahedron list. The following verification of that list uses only integers after multiplying coordinates by \(2^E\) and the weights by \(2^{2E}\). Every proposed tetrahedron has nonzero oriented volume and is oriented positively. Every indexed internal facet occurs twice with opposite vertices on opposite sides; every boundary facet occurs once and supports the entire given point set. Every input site occurs. On each internal shared triangle the opposite vertex of its second tetrahedron is on or above the affine lifted hyperplane of its first, tested as a weighted power difference. Flat lifted folds are allowed.

To verify covering, choose a rational generic point in the interior of one tetrahedron and count all tetrahedra containing it by exact face predicates. Require one containment and no boundary containment. The multiplicity of positive tetrahedra is constant on the interior of the convex hull away from facet images: along a generic path it changes by cancellation of the two oppositely oriented internal faces, and no boundary face lies in the interior. Lower dimensional crossings can be avoided by a perturbation. Hence the count is one at every generic hull-interior point. Each tetrahedron is contained in the hull, and compactness covers their closures. The resulting affine interpolation of \(\ell_i\) is convex: along each generic line in the covered hull its slope is nondecreasing at each interior interface by exactly the local lifted-sign test. Continuity extends convexity to all lines. Equivalently its tetrahedral pieces are lower faces of the lifted configuration, subdividing ties where necessary. A conforming simplicial complex is proposed by the regular triangulation routine; positive volume, the oriented chain, degree and local regularity are checked independently. In particular no power center of a verified tetrahedron requires an approximate clearance sign.

## Rational affine powers on every simplex

For a simplex \(\sigma=(i_0,\dots,i_d)\) put \(e_j=c_{i_j}-c_{i_0}\), \(G_{jk}=e_j\cdot e_k\). Its affine weighted circumcenter is \(a=c_{i_0}+\sum_j u_j e_j\), where
\[
 2Gu=(|e_j|^2+w_{i_0}-w_{i_j})_j.
\]
All \(d\le3\) systems are solved with integer determinants. Let \(R_\sigma=|a-c_{i_0}|^2-w_{i_0}\) and \(\lambda=(1-\sum u_j,u_1,\ldots,u_d)\). The test \(a\in\operatorname{Vor}(\sigma)\) uses \(\ell_j-\ell_{i_0}-2a\cdot(c_j-c_{i_0})\ge0\) for every input site. The closed power face is used, including ties.

Let \(A_\sigma,B_\sigma\) be the infimum and supremum of the common power on its dual face. For a tetrahedron both equal \(R_\sigma\). In lower dimension \(A_\sigma=R_\sigma\) if the affine center passes the halfspace test. Otherwise the minimizing point belongs to a boundary of the dual face, so \(A_\sigma\) is the minimum of the values on incident immediate cofaces. A triangulation of a flat lifted cell can give coincident dual faces; some immediate coface then has the same minimum, which the recurrence permits. The universal affine lower bound \(A_\sigma\ge R_\sigma\) also permits taking \(A_\sigma=R_\sigma\) if that value already equals the inherited minimum. The dual is unbounded exactly for simplices lying on a supporting boundary facet. Such a support normal gives a dual recession ray, and any dual recession direction makes the original sites lie on a common supporting hull plane. In the bounded case its largest power is achieved at a dual vertex, so \(B_\sigma\) is the largest power of the incident tetrahedra. The program obtains this number by downward propagation.

The primal-side power interval is \([L_\sigma,U_\sigma]\), with \(L_\sigma=-\max_{i\in\sigma}w_i\). Its upper endpoint is the maximum over the barycentric simplex of
\[
 \sum_i\lambda_i(|c_i|^2-w_i)-|\sum_i\lambda_i c_i|^2 .
\]
At an interior relative maximum the weighted powers of all support vertices agree, so the value is \(R_\sigma\) when the affine-center barycentrics are nonnegative. A boundary maximum is covered recursively by its subfaces. This yields the verified \(U_\sigma\) using only rational comparisons.

For half shrink the zero surface meets a mixed cell precisely when
\[
 \max(A_\sigma,-U_\sigma)\le\min(B_\sigma,-L_\sigma).
\]
Over those cells the minimum of the left endpoint is \(\theta\). The half-shrink reach identity gives \(\operatorname{reach}^2=\theta/2\). This is an equality particular to half shrink. The resulting rational squared reach is retained as an integer numerator and denominator. Printed decimal square root bounds are obtained by integer square roots, independently of floating square roots.

## Diameter and topology

Every skin body point is in \(\operatorname{conv}\{c_i\}+B_{q_{\max}}\) by the variational skin formula, so the diameter is at most \(\max|c_i-c_j|+2q_{\max}\). If the maximizing pair consists of maximal-weight sites, the opposite supporting ball points attain this upper bound: each belongs to the body by taking its pure weight and lies on a supporting plane of the containing convex set. The program checks all center pairs by integer squared distances and tests the weights at the farthest pair. A diameter upper bound suffices for the reach ratio.

The exact zero-threshold alpha subcomplex consists of the simplices with \(A_\sigma\le0\). Once that threshold is fixed by rational signs, the boundary matrices over \(\mathbb F_2\) are reduced independently as integer bitsets. The regular skin-body/weighted-alpha homotopy theorem identifies its Betti numbers with those of the body. For a nonempty regular compact body in three-space, Betti numbers \((1,1,0)\) imply that the boundary is a connected torus: the body is connected, the absence of second homology implies the exterior is connected by Alexander duality, and connectedness on both sides gives one boundary component. The oriented boundary then has Euler characteristic twice that of the body, hence zero. The finite verification supplies its own reach and topology. Connecting this body to a continuous marked ribbon, an exact material flow, or strictly smooth embeddings is a further mathematical problem.
