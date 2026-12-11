# A saddle connected to the upper convex cap, with two physical parameters for its closure

For the [reverse rolling cores](R940-a-reverse-roll-has-an-all-phase-steiner-area-window-for-two-complete-flat-marked-balls-and-an-independent-planar-control.md) the obstruction from [flat fillings](R940-any-isometry-of-two-convex-spheres-with-isolated-zero-total-curvature-islands-descends-to-the-true-convex-fillings.md) can be removed by changing the actual positive cap. Here the new negative-curvature region belongs to the same connected closure of the nonzero-curvature set as a cap of signed mass \(2\pi\). The construction also permits exact preservation of area and signed total mean curvature by two scalar physical parameters. Thickness and material amplitude after choosing those parameters depend on explicit additional inequalities given below.

### One common place on the true shell

The rolling core is cut out by a smoothed maximum of an axial cylinder defining function \(A(x,z)\), a sphere defining function and the strictly convex dual barrier of the moving mandatory cloud. The last two functions have positive definite Hessians. Keep \(y\) as the axial coordinate. At any support point whose normal has \(n_y>0\), one of the last two functions has positive derivative weight: the cylinder alone has no \(y\) derivative. Convexity of the smooth maximum then gives a positive definite Hessian at that point. Each such direction has exactly one support point; a support segment would contradict local strict curvature. The normal map therefore sends this portion of the outer parallel one-to-one onto the open upper hemisphere. Its curvature integral is \(2\pi\). The unique \(+y\) support point depends continuously on a compact family of these kernels. This conclusion also holds when the squared distance in the dual entropy construction is measured by a positive definite diagonal quadratic form. On an outer parallel of radius \(r\), the two principal rates on the open cap are positive and strictly smaller than \(1/r\).

Every point of the protected cylindrical footprint has normal with zero axial component. For a convex outer parallel the normal is \(1/r\)-Lipschitz in world distance by firm nonexpansiveness of projection to the inner body. Hence the top support point has world distance at least \(\sqrt2\,r\) from every protected cylindrical foot. All the following changes have support disjoint from those feet.

### A negative point that cannot be cut off as a zero-total island

Near the upper support point write the outer surface as the graph of \(y=h(x,z)\), with horizontal coordinates centered at that point and positive outward normal \(+e_y\). Let \(A_0=-D^2h(0)>0\). On a small disk replace \(h\) by \(h(0)-\tfrac12 v^TA_0v\), cutting back to the original on the double disk. The replacement has arbitrarily small \(C^2\) error: for a cutoff at radius \(b\), the Taylor remainders in orders \(0,1,2\) are \(o(b^2),o(b),o(1)\). The entire transition remains strictly positively curved with rates \(<1/r\). These statements are uniform on a compact continuous family in the \(C^2\) topology.

Take a square \(|x|,|z|<L\) inside the exact quadratic disk. Use \(B(\xi)=(1-\xi^2)_+^4\), \(0<d\ll L\), and the compactly supported twice primitive \(P\) of
\[
 P''(x)=\frac{B(x/d)-(d/L)B(x/L)}{1-d/L}.
\]
The integral is zero and the first moment vanishes by evenness, giving the compact primitive with zero exterior values. It satisfies \(P''(0)=1\), \(-d/(L-d)\le P''\le1\), \(\|P'\|_\infty=O(d)\), \(\|P\|_\infty=O(dL)\). Replace the quadratic graph by
\[
 h+(1+\delta)\alpha P(x)B(z/L),\qquad
 \alpha=(e_x^TA_0^{-1}e_x)^{-1}.
\]
At the center its signed shape is exactly \(A_0-(1+\delta)\alpha e_xe_x^T\), with negative determinant. The matrix \(A_0-\alpha e_xe_x^T\) is positive semidefinite and singular, by conjugation with \(A_0^{-1/2}\). Thus the negative rate can be made arbitrarily small, and the positive rate remains below the original strict ceiling. On the whole square the mixed and \(zz\) costs of the added term are \(O(d/L)\). The \(xx\) contribution to the shape only increases its largest eigenvalue by \(O(d/L)\); its negative part beyond the semidefinite threshold is \(O(\delta)\). Passing from the graph Hessian to its true shape costs \(o(1)\) as \(L\to0\), uniformly even when the small eigenvalue of \(A_0\) depends on phase, by compactness and strict positivity of the cap. First choose \(\delta\), then \(L\), then \(d/L\). This gives a true negative point at every phase, a prescribed arbitrarily small bound on the negative rate of this graft, and arbitrarily small positional and normal changes. The center moves only in the axial direction and its normal stays \(+e_y\).

On each open subdivision \(-L<x<-d,\ -d<x<d,\ d<x<L,\ |z|<L\), the determinant of the graph Hessian is real analytic. Close to \(z=\pm L\) the original strictly definite Hessian is recovered. No such subdivision contains an open set of zero curvature. Thus the entire square belongs to the closure of the new nonzero-curvature set, and that closure joins the unchanged positive cap. The disk replacement has the same signed total curvature by Gauss–Bonnet on its unchanged collar. The resulting connected closure carries the complete old upper hemisphere region with signed mass \(2\pi\). In a closed surface with only the other previously isolated zero-total islands and a convex base, a flat cutting annulus cannot surround this new negative point inside a disk of zero total curvature. It would have to contain that whole connected upper cap; remaining bare contributions are nonnegative and each additional connected zero-total island is either wholly included or wholly omitted.

### The two signed tube directions

Let \(D,b\) bound the position and unit-normal changes relative to the convex parallel, and \(\Lambda\) the largest differential length increase. All may be made arbitrarily close to \(0,0,1\) for the cap construction. Retain any other grafts with their own signed bounds. Suppose the full modified surface has shape eigenvalues in \([-k_-,k_+]\), \(\bar k=\max(k_-,k_+)\). For an old chord \(c<s<2r\), the new intrinsic distance is at most \(L_* =2\Lambda r\arcsin(s/(2r))\); take \(L_*<\pi/(2\bar k)\). On its new minimizing geodesic one has \(N(0)\cdot N(v)>0\). Integration of \(X''=-{\rm II}(T,T)N\) gives the one-sided upper normal component \(k_-L^2/2\), and integration of tangent angles bounds the squared chord below by \(L^2\operatorname{sinc}(\bar kL/2)^2\). For \(c\ge s\), convexity makes the old **outward** normal component nonpositive. The new outward reach therefore has lower bound
\[
 r_+\ \ge\ \min\left\{\frac{\operatorname{sinc}(\bar k L_*/2)^2}{k_-},
 \frac{(1-2D/s)^2}{2b/s+4D/s^2}\right\}.
\]
For the inward direction use the old \(c^2/(2r)\) comparison instead and the usual near-foot bound \(1/\bar k\). The small disk modification is embedded by its single height graph and its distance from the rest of the surface, equivalently by an ambient local diffeomorphism equal to identity outside a tubular coordinate box. These one-sided Federer bounds give a common injective signed normal interval \((-r_-,r_+)\): an offset point has the original foot as its unique nearest point on its own side. The local curvature inequalities rule out focal loss in the open interval.

### Exact joint correction and the real rolling clock

For any such signed closed sphere before the last change, write \(A\) for its area and \(M=\int H\,dA\) for its signed total mean curvature. As long as \(d\in(-r_-,r_+)\), the signed parallel at \(d\) has area \(A+2dM+4\pi d^2\) and integral \(M+4\pi d\), by the parallel Jacobian and Gauss–Bonnet. For \(E=M^2-4\pi A>0\) and fixed target \(E_*>0,M_*\), set
\[
 s=\sqrt{E_*/E},\qquad d=(M_*/s-M)/(4\pi).
\]
The real closed surface \(s(X+dN)\) has exactly the common values \(M_*\) and \((M_*^2-E_*)/(4\pi)\), and a complete tube at least \(s\min(r_-+d,r_+-d)\). For a purely convex core \(K\) one may equivalently use \(sK+R\mathbb B\) with external parallel radius \(R>0\), using its core values in the two equations. Minkowski's inequality is strict for the nonspherical cores. A sufficiently small positive-cap graft leaves this discriminant strictly positive. The signed-interval and diameter requirements must be checked on any chosen family and chosen targets.

On the unchanged rolling patch of an original core \(K\) eroded from a unit-speed plane curve \(\gamma(v)\) by \(r_c\), the new transverse curve is \(s\gamma(v)+(R-sr_c)n(v)\), with \(n'=\kappa T\) and turning angle \(\theta\). Its genuine material arclength is
\[
 \xi=sv+(R-sr_c)\theta(v)+k(t).
\]
Whenever \(s+(R-sr_c)\kappa>0\), this formula has a unique inverse on its range. Write \((\xi,\eta)=\operatorname{Rot}_{\phi(t)}m\) and use \(\eta/s\) as the input axial coordinate to the core. Where these feet lie on the exposed cylinder, the new Gram is exactly \(I\) despite the varying homothety and signed offset. This is an exposure condition on the transformed feet, not just on the original ones.

The [finite comparison](../scripts/r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll.py) used \(r_c=.955\), fixed tail ends \((-5.92,5.18)\), an initial sphere radius \(3.77\), sixteen anisotropic cloud enlargements and nine physical phases. It gave final scale .806521, offset \(R=1.158861\), smallest sampled \(R=.955\), and candidate signed fits \(2.961139,2.875660\) at the same terminal phase. One inverted foot lies .19495 beyond the previously certified developed union; the test does **not** certify those hard displacements. The sampled outer polytope moments serve as proposals, with the smooth-kernel phase and all-time tube still requiring directed evaluation. [Input](../computations/20261211-a-two-scalar-steiner-closure-and-the-restored-material-arclength.json), [field and all candidate models](https://github.com/Rogerhu12/math-research-public/actions/runs/48724355427/artifacts/16490874736), ZIP SHA-256 fa8605f371a3ab983243c9f4c8038218929eeecffc73af26234daabc1c880caa.
