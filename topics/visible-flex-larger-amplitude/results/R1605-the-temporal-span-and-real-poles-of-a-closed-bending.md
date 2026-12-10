# R1605. The temporal span and real poles of a closed bending

**Conclusion on [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md).** Any exact nonrigid material movie starting there must have at least **three independent differences of mean curvature fields**. A second form, or even just a mean curvature, polynomial in one common real clock on an interval forces rigidity on that interval, at **every** fixed finite degree. The same applies to finitely many polynomial pieces. For a rational path with common scalar denominator every real projective pole is removable; in particular a common denominator of degree at most two gives only rigid motions. These statements concern actual spatial $C^2$ immersions, with no initial time differentiability assumption. They do not exclude approximation with growing degree or the unrestricted continuous motion.

The proof uses a closed-surface alternative for a continuous rank-one Codazzi tensor. [R827](R827-clamped-rank-one-Codazzi-rigidity-and-finite-tilt-determinant-cost.md) uses finite exit or additional weak hypotheses on a particular annulus. There is no finite exit here. We use an invariant measure along complete geodesics, with a regularity argument on the nonzero set.

## 1. The rank-one alternative

Let $M$ be a compact connected oriented boundaryless surface with a $C^3$ metric and no nonempty open set on which $K=0$. Suppose $A$ is a **continuous** weak Codazzi tensor with $\det_g A=0$. If $\operatorname{tr}_g A$ has a strictly positive value anywhere, it has one at a point with $K>0$. The same is true for a strictly negative value.

Write $\lambda=\operatorname{tr}_g A$. On $\lambda>0$, the contravariant cofactor $T^{ij}=\lambda g^{ij}-A^{ij}$ equals $\lambda U^i U^j$ with a local continuous unit field spanning the null line of $A$. Weak Codazzi implies $\operatorname{div}_g T=0$ distributionally. We first prove that the line is $C^1$, its integral curves are geodesics, and the flow preserves $\lambda\,dA_g$ there.

### Continuous coefficients suffice

Use coordinates $(x,y)$ with $U^1\ne0$ locally, and write
$$
 \sqrt{\det g}\,T=a
 \begin{pmatrix}1&w\\w&w^2\end{pmatrix},\qquad a>0,\qquad
 c_j=-\Gamma^j_{ik}v^iv^k,\quad v=(1,w).
$$
For continuous $a,w$ we have
$$
 a_x+(aw)_y=ac_1,\qquad (aw)_x+(aw^2)_y=ac_2 .
$$
Set $z(x,y)=\int_{y_0}^y a(x,h)\,dh$. It is $C^1$ because
$$
 z_x=-aw+(aw)(x,y_0)+\int_{y_0}^y ac_1(x,h)\,dh .
$$
This identity follows first in distributions, for example by testing against a smooth $x$ test and integrating in $y$ with continuous flux at both ends. The displayed right side is continuous. In coordinates $(x,z)$ put $f=z_x+wz_y$. Then $f$ is continuous and $\partial_z f=c_1$ is continuous. The second conservation equation becomes
$$
 \partial_x\widehat w+\partial_z(f\widehat w)=\widehat c_2,
$$
where hats denote substitution of the inverse coordinates and $f_z=\widehat c_1$. This follows by changing variables in the weak equation, since $a\,dx\,dy=dx\,dz$ and $C^1$ tests are allowed by approximation.

Let $z=Z(x,z_0)$ solve $Z_x=f(x,Z)$ with $Z(x_0,z_0)=z_0$. This is a local $C^1$ coordinate map and $J=Z_{z_0}>0$ satisfies $J_x=\widehat c_1(x,Z)J$. Using tests in $(x,z_0)$ gives
$$
 \partial_x[\widehat w(x,Z)J]=\widehat c_2(x,Z)J .
$$
The equality holds along every such curve, by integration and continuity in the initial coordinate. Therefore along each path in the original chart
$$
 y'=w,\qquad w'=c_2-wc_1.
$$
These are precisely the geodesic equations with $x$ as parameter.

For any fixed sufficiently small $h\ne0$, the endpoint $y(x_0+h)$ is $C^1$ in $y(x_0)$ by the flow of $f$ and the coordinate change. The ordinary geodesic endpoint as a function of initial ordinate and initial slope is $C^1$; its derivative in slope is $h+O(h^2)$ locally. Inverting for the slope gives $w(x_0,\cdot)\in C^1$. Propagation by the geodesic equations, using the same local flow coordinates, gives $w\in C^1$ jointly. Thus the unit field is $C^1$ and $\nabla_U U=0$. Contracting $\operatorname{div}T=0$ with $U$ gives $\operatorname{div}(\lambda U)=0$ weakly. Its $C^1$ flow preserves $\lambda\,dA_g$ locally, by testing in flow coordinates. Neither $\lambda$ nor the second form has been differentiated classically.

### Completeness and the sign test

Use the two-sheeted direction cover of the positive set so the geodesic direction is globally chosen. Its flow preserves the lifted finite measure. Along a leaf the transverse Jacobi factor $j$ from a unit normal transversal satisfies
$$
 j(0)=1,\quad j''+Kj=0,\quad j>0,\quad
 \lambda(\gamma(t))j(t)=\lambda(\gamma(0)).
$$
Indeed the unit flow direction is parallel, so its area Jacobian is this transverse component, and the last identity follows from measure preservation and continuity. This holds on every compact subinterval of existence. At a finite endpoint the Jacobi equation gives a bounded $j$; thus $\lambda$ stays bounded away from zero. The complete ambient material geodesic then continues in the same open set. The lifted flow is consequently complete in both directions.

Suppose the positive set is nonempty but avoids $K>0$. Choose a relatively compact open patch in it with $K<0$, possible by the flat-interior hypothesis. Above it take the initial directions with $j'(0)\ge0$, a set of positive measure since the two signs give opposite initial derivatives. Shrink the patch to have $K\le-\eta<0$ on all these geodesics for a common short time $a>0$. Then $j''\ge0$ always and $j'(a)\ge a\eta$. For $t>a$ the entire selected set maps into
$$
 0<\lambda\le \max_M|\lambda|/[1+(t-a)a\eta].
$$
The measure of this target tends to zero, a contradiction. Apply the result also to $-A$.

## 2. A compactness constraint in every finite-dimensional space

Assume that the initial immersion has the same definite sign at **all** points of $K>0$; choose the normal to make that sign negative. It stays negative there along an exact strong spatial-$C^2$ path by Gauss. For every finite-dimensional real linear space $V$ of continuous symmetric tensors, the subset given by
$$
 \text{weak Codazzi},\quad \det_g B=K,\quad B<0\text{ where }K>0,
 \qquad \int_M\operatorname{tr}_g B\,dA_g=c
$$
is compact. The set is closed since the determinant prevents degeneracy at each positive-curvature point. Otherwise normalize an unbounded sequence by its sup norm and pass to a uniformly convergent subsequence. The limit is a nonzero weak Codazzi tensor with determinant zero, nonpositive trace on $K>0$, and integral of trace zero. Section 1 excludes any positive trace anywhere. The trace must vanish identically, which with determinant zero is impossible for the normalized limit. This argument needs no preferred coordinates, angular bandwidth or meridian symmetry.

Here is why the last integral is constant on any regular parameter arc of realized second forms used below. If the forms are $C^1$ in that parameter in spatial $C^0$, the realizations can be taken $C^1$ into spatial $C^2$ by fixing one point and oriented frame and integrating the Gauss-Weingarten equations along coordinate paths, as in [R1510](R1510-single-temporal-harmonic-second-form-rigidity.md). This works locally on a finite cover using the same basepoint and fixed connecting paths. Actual realizability makes the local normalized choices agree. At a velocity $V_0$, let $dV_0=\Omega\times dF$. As in R1510 the rotation field is $C^1$ and
$\dot B_{ij}=\nu\cdot(\Omega_i\times F_j)$.
Thus in oriented orthonormal coordinates
$$
 \operatorname{tr}_g\dot B\,dA_g=-d(\Omega\cdot dF),
$$
and the integral is constant by Stokes. This does not claim differentiability of the original clock.

## 3. Real clocks and planar families

For a tensor polynomial $B(t)$ on a realized interval, the Gauss, Codazzi and integrated trace identities hold on the entire real axis, by polynomial identity (test weak Codazzi against arbitrary smooth fields). The sign on $K>0$ persists along the real axis. Compactness in its coefficient span implies that this polynomial is constant. If a common rational denominator is allowed, extend on the real projective line toward the first possible real pole from the realized interval. The same identities and sign hold until the pole. Boundedness makes it removable, also for a pole approached in the coordinate $1/t$. Continuing shows that **no real projective pole survives**. A nonconstant function with only nonreal poles is not excluded in general.

Suppose now that the affine span of the second forms of a connected path starting at a strictly star-shaped member has dimension at most two. A nonconstant line segment is impossible by the polynomial result. In an affine plane write $B=B_*+aU+bV$. The parameter image is contained in a real conic: take one pointwise determinant equation that does not hold identically. Such an equation exists: the whole plane satisfies weak Codazzi by its affine span. If all determinant equations held identically, take any nonzero line direction in the plane annihilated by the scalar integrated trace functional. The full line through the initial form would retain Gauss, sign, Codazzi and the trace integral, contrary to Section 2.

A nonconstant connected path in a degenerate real conic must contain a line interval. Otherwise it contains an arc of an ellipse, parabola or hyperbola. On this arc every material determinant identity and the integrated trace identity extend analytically along the connected real component; the elliptic-region signs persist too. The component is bounded by Section 2, ruling out the latter two curves. An ellipse has a parametrization $S+A\cos t+B\sin t$. A nonconstant path in it starting at the given member contains a one-sided arc arbitrarily close to that member. Ordinary strict star-shapedness is open under the normalized frame reconstruction, so R1510 excludes this arc as well.

On a material sphere the statements transfer verbatim to the half-trace: the trace is injective on the linear space of weak Codazzi tensors. Indeed a continuous trace-free weak Codazzi tensor is in isothermal coordinates the real part of a distributionally holomorphic quadratic differential, hence holomorphic, and on the sphere it vanishes. See [R940B11](../../visible-flex-new-mechanism/results/R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md). Taking a basis of the actual span and lifting by this linear injection preserves affine dimension and any common scalar polynomial or rational representation. For a common denominator of degree at most two, boundedness at infinity forces numerator degree at most the denominator degree after cancellation. The scalar coefficient functions lie in a space of dimension at most three containing the constant, hence affine dimension at most two. Constant oriented forms and metric give congruence of the labelled realizations by frame uniqueness.

## 4. Verification for the actual fourfold input

[R1597](R1597-the-diagonal-mirror-obstruction-on-a-full-fourfold-metric.md) gives the two oriented forms as a positive multiple of $II_0$ plus or minus the same perturbation. Their determinants agree. If $Q=0$ the determinant is nonpositive. When $Q>0$ the only way for the determinant to be positive requires opposite definite signs, excluded at all such points by R1600. For $Q<0$, $II_0$ is negative definite. The two forms at positive determinant must both be negative definite: one positive and one negative of equal determinant cannot have negative definite sum by strict determinant monotonicity. This sign also holds at any positive-curvature pole by continuity. The open cylinder has real analytic $K$ and its waist expansion in R1600 is nonzero off the waist sufficiently close to it, so there is no open flat set. The R1600 polar expansions give a $C^3$ metric as in [R1601](R1601-the-full-connection-residual-controls-a-closed-fourfold-movie-and-its-tube.md).

The weighted support used to get the tube is not substituted for ordinary star-shapedness. The [separate directed test](../scripts/r1605/ordinary.py) checks $F\cdot(F_q\times F_x)>0$ with the exact R1600 first derivatives and positive cell enclosures for $0\le x\le12$, $0\le 2q\le\pi$; the other finite angles follow by the original spatial mirrors. All 6144 meridian intervals passed in 6526 angular boxes visited, maximum bisection depth one. Propagation and full-cell bounds use the same differentiated inverse-radius equation as R1600. The tail estimates of R1601 give $r<.05$, $h\le2r^2$, $.5<u<.6$, $0<P\le .5704$. The new terminal check gives $z(12)>.1$. Thus for $x\ge12$, the vertical coordinate $z+e b\cos2q>.09$. Also
$$
 (F_q\times F_x)_z/r^2
 =u+e h(u+2P)\cos2q-\tfrac34e^2 h^2(u+2P)\sin^22q>.49 .
$$
The vertical product is positive, so ordinary support dominates the already strictly positive weighted support there, including the pole by the regular polar normal. Horizontal reflection covers the other hemisphere. This verifies all hypotheses on one physical input.

[Whole-clock tests](../notes/2026-12-10-r1605-physical-clock-and-support.md) use finite polynomial approximants on this very metric. None gives a sufficiently accurate film. The theorem does not imply a degree-independent numerical floor.
