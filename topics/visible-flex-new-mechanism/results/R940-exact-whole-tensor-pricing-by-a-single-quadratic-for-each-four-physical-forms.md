# Exact common-metric pricing on any moving closed surface using only determinants of order two

**Proved.** This applies directly to changing physical shapes, changing material clocks and changing initial shapes. It removes the static tensor unknown *without* first putting the poses in one conformal class. In particular the test includes the complete registered tensors of the five disks and arbitrary intermediate positions. It can also be used when some of the forms are to be prescribed in advance as limits of a sequence.

Let $G_t$ be continuous positive first forms on the same compact smooth material surface for $t$ ranging over a compact set. Fix $0<\epsilon<1$ and put $q=(1+\epsilon)/(1-\epsilon)$. There is a smooth static metric $g$ with
$$
                    (1-\epsilon)g<G_t<(1+\epsilon)g             \tag{1}
$$
everywhere if and only if the following two tests pass at every material point. The coordinates for determinants at a point are arbitrary but common to all its forms.

1. For every two forms $A,B$ in the family, $qB-A$ is positive definite.
2. For every four forms $A,D,B,C$ (repeats allowed), put
$$
 d_0=\det(qB-A)\det(qC-D),\qquad
 d_1=\det(qC-A)\det(qB-D),\qquad
 M=q^2\det(A-D)\det(B-C).
$$
Require
$$
                         M<(\sqrt{d_0}+\sqrt{d_1})^2.           \tag{2}
$$

One may skip test 2 whenever either same-side pair is comparable in the positive semidefinite order. In particular only two *indefinite* differences need be tested there. For interval tests with positive $d_i$, one may instead accept if $M<d_0+d_1$, or if $(M-d_0-d_1)^2<4d_0d_1$. Every determinant scales in the same way under frame changes.

## Why four poses and only one rotation

At a point put $H=(1+\epsilon)g$. We need $A<H<q B$ for all family members. Work in the three-dimensional space of symmetric matrices. The inequalities on unit vectors have normals $vv^t$ or $-vv^t$. Feasibility is equivalent to the following strict inequality for every nonempty cancellation of the normals with positive weights:
$$
     \sum_i A_i(v_i,v_i)<q\sum_j B_j(w_j,w_j)
                 \quad\text{if}\quad \sum_i v_i v_i^t=\sum_j w_j w_j^t.
                                                                  \tag{3}
$$
Here the weights have been absorbed into the vectors. For detail, minimize over $H$ the maximum of the violations $A(v,v)-H(v,v)$ and $H(w,w)-q B(w,w)$ for the unit-vector constraints. The function is continuous and coercive by the extreme eigenvalues and compactness. At a minimizer zero belongs to the convex hull of the active derivatives: otherwise strict separation and compactness permit a small improving step. In dimension three at most four active derivatives suffice, by elimination of affine dependencies. Their weighted sum of violations equals the minimum maximum violation. Thus failure of strict feasibility violates (3) with at most four terms in total.

If the common sum in (3) has rank one then all directions are collinear and test 1 suffices. Otherwise there must be exactly two vectors on each side. With $V=[v_1,v_2]$, $W=[w_1,w_2]$, the equality says $W=VO$ for an orthogonal $O$. Sign changes allow a rotation. For fixed rotation, (3) is precisely positive definiteness of
$$
     L=q(O\otimes I)\operatorname{diag}(B,C)(O^t\otimes I)
                       -\operatorname{diag}(A,D)
$$
on the four entries of $V$ ordered by columns, taking the convention for which $W=VO$. Rank-deficient nonzero matrices $V$ are also covered by test 1. If $A,D$ are comparable, replace both by the larger and use the two tests against $B,C$ together with equality of the sums of outer products. The analogous argument replaces $B,C$ by the smaller in a comparable pair.

## Eliminating the rotation exactly

Put $x=\sin^2\theta$ for the rotation angle. The determinant is
$$
                 \det L=(1-x)d_0+x d_1-x(1-x)M.                 \tag{4}
$$
To see this, the diagonal blocks are affine in $x$ and the off-diagonal block is $\pm q\sqrt{x(1-x)}(B-C)$. In expanding the determinant of the difference, terms using $j$ rows and columns from the rotated matrix are sums of products of its minors of size $j$ with complementary minors of $\operatorname{diag}(A,D)$. For $j=4$ the rotated determinant is constant, and for $j=3$ its cofactors are constant times entries of the rotated inverse. Only same-block entries then contribute. The $j=0,1$ terms are likewise at most affine. For $j=2$, row and column counts in each block must match for complementary minors to contribute, so off-diagonal factors only occur in pairs. These terms are at most quadratic. The coefficient of $x^2$ is symmetric in $A,D$ by interchanging the two blocks and replacing $x$ by $1-x$. Its pure terms are $q^2(\det A+\det D)\det(B-C)$ by the two diagonal block minors. The mixed term is symmetric bilinear and is determined by setting $D=A$: then the determinant is constant by simultaneous rotation of the repeated block. Polarizing gives exactly $q^2\det(A-D)\det(B-C)$ as the total coefficient. Evaluation at $0,1$ proves (4).

Test 1 starts the rotation at a positive definite matrix. By continuity it stays positive definite precisely when (4) stays positive. For $0<x<1$ divide by $x(1-x)$ and minimize $d_0/x+d_1/(1-x)$, obtaining (2).

## Uniform and numerical uses

A strictly feasible matrix at any one point extends in a coordinate frame to a neighborhood, by compactness of the time set. A finite smooth partition of unity gives (1) globally by convexity. Any common finite symmetry group may be averaged in as well. Thus the infimum of full static spectral errors is exactly the threshold in these tests, with strict slack permitting a smooth choice. At the endpoint of a numerical error window one should reserve slack or produce the actual reference. A pointwise non-strict conclusion also follows by taking convergent subsequences of bounded feasible matrices at that point as the tolerances decrease.

For example, at a fixed sample of the five-sphere motion, after any choice of label maps and scales, there are at most ten unordered distinct pairs per side and at most one hundred quadratic tests in addition to direct pair comparisons. No search over directions, reference matrices or sampled rotation angles is needed. The inequalities are also a way to identify which physical times and directions to change when the common metric is varied. At a singular interior rotation take a null vector of $L$ to obtain the two columns of $V$ and hence both pairs in (3). The test alone does not refine the motion at any fixed metric.
