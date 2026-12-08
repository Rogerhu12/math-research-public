# The fixed .00060 polar source has a quantitative focal reserve

These bounds refer to the complete mathematical polar source and its exact radius-.94 offset before all later world deformations. Write $f=h_e(b(U))$, $e=.00060$, in the registered horizontal $U$ plane. The previous full-width proof gives $D^2 f\preceq.52I$. A new independent directed check proves $D^2 b\succeq-2I$ on every box meeting $b\le e$, and $|\nabla b|<.1$ wherever $-e\le b\le e$. The boxes cover $.08\le |a|\le.46$ and all four material quadrants. On the central hard graph the already established absolute Hessian bound is .312, and beyond the clipped graph the height is constant.

The sign tests are in horizontal metric coordinates. For the true parameter map $U$, let $B=D^2_{r,\theta} b-\nabla_U b\cdot D^2_{r,\theta}U$. The calculation checks the positive definiteness of $2(DU)^TDU+B$ by both principal minors and determinant. It encloses the two gradient components by solving the true horizontal Jacobian. Every box meeting $b\ge-e$ in the nonflat branch also satisfies the directed gradient-square threshold below .01. The modified verifier accepted 3459 leaves in 6916 visits, maximum binary depth 13. There is no finite-derivative sampling in this certificate.

Since $0\le P'\le1$ and $0\le P''\le15/8$, the least Hessian eigenvalue of $f$ is at least $-2-(15/8)(.1)^2/(2e)=-17.625$. The upward graph has $G=I+df\,df^T$ and $B_f=D^2f/\sqrt{1+|\nabla f|^2}$; hence all inner principal curvatures lie in $[-17.625,.52]$. Under the true positive normal parallel of radius $R=.94$ the map on eigenvalues is $k\mapsto k/(1-Rk)$, which is increasing on the whole range. Accordingly
$
-\frac{17.625}{1+.94(17.625)}\ \le\ \kappa_i^{\rm pole}\ \le\ \frac{.52}{1-.94(.52)}.
$
This gives $|\kappa_i^{\rm pole}|<1.017215$ over the whole original cap, i.e. focal radius at least .98307692 there. It is stronger than merely knowing the cap is part of the original .94-reach body. Any later physical ambient map needs its true first and second derivatives; the bound alone cannot be transferred to the transformed nineteenth carrier.
## Propagation through the actual ambient maps

An exact second-order calculation can propagate a certified interval from this raw polar parallel through a composition of world maps. In the horizontal-plane frame of the unshifted graph let $G,B$ denote its forms, with the shape operator $S=G^{-1}B$ and sign convention $I-RS$ for the differential of the parallel. The tangents to both surfaces span the same world plane. Measured on the original tangent vectors, the shape form of the parallel is
$
  B_R= \frac{G(G-RB)^{-1}G-G}{R}.
$
Indeed the shape operator there is $S(I-RS)^{-1}$. Choose local normal coordinates for the parallel whose first derivatives at the point are precisely these tangent vectors $E_1,E_2$. Its accelerations are $V_{ij}=(B_R)_{ij}N$. For every actual ambient map $P$ then propagate
$
 E_i\longmapsto DP\,E_i,\qquad
 V_{ij}\longmapsto DP\,V_{ij}+D^2P[E_i,E_j].
$
The transformed graph's two focal pencils follow from dotting with its transported unit normal and its new first fundamental form. This formula avoids differentiating the clipped graph a third time. A proof for the complete transformed pole requires directed enclosures for every world-map derivative on each box as well as the raw result above.

## Direct global pencils for the sharper radius

The direct mode of the [reproducible verifier](../scripts/r940_certify_the_actual_upper_and_lower_focal_bounds_of_the_widened_true_polar_parallel.mjs) certified the absolute raw parallel curvature bound .90 in 830,174 leaves, 1,660,346 node visits and maximum binary depth 27. Set $u=.90/(1+.94(.90))$ and $l=-.90/(1-.94(.90))$. On the true inner graph with six-jet metric $G$, let $H=(1-S)D^2_U b-S'\,db^2/(2e)$, pulled back to the actual chart. Its second form is $H/\sqrt{1+|\nabla_U f|^2}$. The test encloses the full two-by-two pencils $uG-H$ and $H-lG$ by their positive diagonal minors and determinants. The true square-root denominator is at least one, so both enclosing inequalities hold also for the second form. The curvature transformation then gives $|\kappa_i^{\rm pole}|<.90$ on the complete unmodified polar parallel, hence focal radius greater than $10/9$. The small analytic core and the constant flat region are covered separately as above. This conclusion concerns the original geometric source before the later world maps.
