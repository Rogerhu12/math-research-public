# A physically changing free shell with exact common area and a complete tube

Start with the fixed-ended rolling carrier and three moving graph patches in [the Hamiltonian sphere construction](R940-the-real-expanding-core-forces-an-area-error-under-every-marking-and-a-new-hamiltonian-rolling-sphere-preserves-the-whole-area-form.md). Here the free convex part of the physical shell changes with time, in addition to the prescribed rolling marks and the two distinguishable concave patches. On the same new family we obtain
\[
 D_0<8.840016759,\qquad {\rm reach}(S_t)>.8841269938,\qquad
 {\rm reach}(S_t)-D_0/10>.0001253180 .
\]
Both signed marked displacements at the terminal phase exceed \(2.8409948,2.9173711\), respectively. The images at the two ends are incongruent. There is a fixed material sphere, agreeing with the prescribed hard motion, on which the **entire area form** is constant. The remaining full metric problem has two independent local strain components.

### Two exact support functions

Use \(n=(x,y,z)\) for the outward unit normal, with \(y\) the cylinder axis. Write \(b=(4x-3)_+^6,\ f_1=b y^3,\ f_2=b y^3 z\). Define
\[
 {\cal Q}(f)=\int_{\mathbb S^2}\!\bigl(\tfrac12|\nabla f|^2-f^2\bigr)\,d\omega,\qquad
 c=\sqrt{{\cal Q}(f_1)/{\cal Q}(f_2)},\qquad
 \alpha={757710209\over 1099511627776}.
\]
For \(0\le t\le1\) set \(f=\alpha[f_1\cos(\pi t/2)+c f_2\sin(\pi t/2)]\). The hard rolling phase remains \(.86t\). At every point of the earlier shell, including its nonconvex parts, apply
\[
 X_f=X+f(N)N+\nabla_{\mathbb S^2}f(N).
\]
The input here has \(C^2\) normal on the smooth convex part, by the \(C^3\) defining functions and the normal of its outer parallel in a regular spatial chart. The map is the identity on a neighborhood of each physical graft. All time slices are \(C^2\), continuously in time. On the entire hard cylinder both \(f\) and its differential vanish along \(y=0\), so the developing position on every protected patch stays exact.

The two fields have zero mixed quadratic form by the reflection \(z\mapsto-z\). With \(x=\cos\vartheta\), \(y=\sqrt{1-x^2}\sin\theta\), the two angular factors are \(\sin^3\theta\) and \(\sin^3\theta\cos\theta\). Their squared integrals divided by \(\pi\) are \(5/8,5/64\), and those of their angular derivatives are \(9/8,1/2\). Integration of polynomials over \([3/4,1]\) gives
\[
 {\cal Q}(f_1)/\pi={8951253\over121081692160},\qquad
 {\cal Q}(f_2)/\pi={1257573\over713744711680}.
\]
In particular \(c=6.47750153747170\ldots\). For the original convex body with support \(h\) the area under this perturbation is exactly
\[
 A(h+f)=A(h)+\int f\,(\Delta h+2h)\,d\omega-{\cal Q}(f).
\]
This follows by expanding \(\det(\nabla^2 h+hI)\) for a smooth strictly convex approximant. The spherical cofactor is divergence free, and integration by parts gives the quadratic term \(-{\cal Q}(f)\). Smooth support approximation, continuity of convex surface area and distributional convergence of the linear term give the formula also with flat faces and cylindrical regions. The original convex body is symmetric in \(y\), while both fields are odd in \(y\), so the linear term vanishes. The area decrement is the same positive number \(\alpha^2 {\cal Q}(f_1)<1.1030\,10^{-10}\) at every time.

This convex calculation gives the area change of the actual grafted, sheared body. The two graph-plane normals have horizontal \(x\)-components bounded by the sine of the final directrix angle, or zero; their gradients increase this bound to less than \(.245948\). The sector has smaller gradient. Shear acts only at world \(X_x\le-2.45\). The original convex carrier contains its sphere center \(O=(.67,0,.91)\), since it contains the \(.90\)-ball about the true inner triangle centroid, at distance below \(.417\) from \(O\). It lies in the \(4.42\)-ball about \(O\). For \(n_x\ge.74\) any point in that shear region has
\[
 (X-O)\cdot n\le -3.12(.74)+\sqrt{4.42^2-3.12^2}\sqrt{1-.74^2}<-.20299 .
\]
Such a normal cannot support the original convex body there. The normalized sheared normal changes by less than \(.001\), by the previously verified differential bound \(81\,2^{-24}\). Hence the sheared and grafted regions are motionless under the new support transform, and the change on their complement agrees exactly with the convex transform. The preceding area identity applies to the actual sphere, including its original moving rigid planar profiles. The same argument before adding these profiles gives constant bare area.

### Geometry and material coordinates

Use the [double rolling-ball transfer for normal supports](R940-anisotropic-affine-world-changes-and-odd-normal-supports-preserve-a-global-separation-of-all-opposite-normal-sheets.md). In the present notation \(\|\nabla^2 f+fI\|\le\delta\) changes a complete bilateral radius \(r\) to at least \(r-\delta\). The two auxiliary support functions at the old inner and outer centers are \(r+f(n)\) and \(r-f(-n)\). Their Minkowski difference has support \(2r\); the old opposite centers are at least this far apart. The two new convex bodies therefore have disjoint interiors. At each paired new contact these supports supply opposite balls of radius \(r-\delta\). If two new points coincide, their normals must agree by the opposite ball test, whence their original positions also agree. This argument includes the nonconvex parts of the actual surface. The normal of the new regular surface at each corresponding point is \(N\). In direction \(e\) the new maximum support is the old maximum plus \(f(e)\): each maximizing point has outward normal \(e\) and the old maximizing point is an admissible candidate. Thus \(\Delta D\le2\|f\|_\infty\).

Directed evaluation on \(144\times48\) rectangles in one reflected quadrant, with the full polar endpoint, bounds \(\|f\|_\infty/\alpha<.0104032070\) and \(\|\nabla^2 f+fI\|/\alpha<1.158797604\), uniformly over the phase circle. Applied to the old actual bounds \(r>.88492556\), \(D_0<8.84000242\), these prove the displayed new geometry. The free convex part remains convex since its original parallel radius is \(.90\). It creates no new strongly concave umbilics. On the other regions the old change in separation of the two identifiable strong umbilics is unchanged, and exceeds \(.0298\). At \(n=(.96,\sqrt{1-.96^2},0)\) the **ambient hull support of the free shell** changes by more than \(5.3143863\,10^{-6}\) between endpoints. The support there belongs to the unchanged convex part of the *input* before its deformation, as follows from the separation of normals just proved.

The original smooth star in material coordinates is still an exposed cylinder throughout the motion. The bare area capacity in the preceding construction exceeds \(77.91134-1.1030\,10^{-10}>\pi(4.4)^2\). Choose a reference sphere of that common area. Use one preliminary coordinate map to the original bare shell which agrees with its development on the protected star, then compose with the time-dependent support map. Their area forms are positive. The following choice supplies the two material derivatives needed by the area correction. To avoid differentiating the old shape operator twice at a glued piece, use local graph coordinates for the transformed convex body: its normal is \(C^2\) in the original regular charts where \(f\ne0\), and the horizontal projection of \(X_f\) is \(C^2\) and has a \(C^2\) inverse. The transformed normal in projected coordinates is \(C^2\), hence the transformed graph height is \(C^3\). Globally one may use **spatial rays** from the old inner centroid on the convex region; the perturbed convex body still contains a ball of radius \(>.89\) there by support comparison. This yields a \(C^3\) atlas and a preliminary \(C^3\) parameterization varying continuously with \(t\), agreeing with the previous simple chart on the unchanged hard set: use rays on the convex body before shear and grafts and use the same fixed spatial ray directions for each new convex body. In particular the fixed spatial ray to any hard point hits the same exposed cylindrical point at every time. Composition with the fixed shear preserves this construction. The area correction from the preceding paper then gives \(J_t\) agreeing with the prescribed plane on the protected star. The actual material position uses \(J_t\) at round angle advanced by \(.86t\); the three fixed-material graphs add identical plane terms at all times. This proves pointwise preservation of the area form on the complete material sphere.

The [directed source](../scripts/r940_build_a_moving_normal_support_on_the_rolling_sphere_with_exact_common_area_and_a_closed_tube.py) and [its input](../computations/20261211-two-moving-normal-supports-on-the-whole-equal-area-rolling-sphere.json) give the exact area constants and the uniform tensor and reach estimates; run 48706458459, artifact 16483656555, ZIP SHA-256 84a7166a4fe7aed0c07f19ceae391cd29b8520075751ccfedd17e383fe8a902f.


### A direct area coordinate on the free disk

For the reference and physical sphere charts use \(U_i(r,\theta)=\int_0^r a_i(s,\theta)ds\) and \(M_i(\theta)=U_i(r_{\rm south},\theta)\). Both area forms are \(dU_i\wedge d\theta\), and the total angular integrals of \(M_i\) agree. Choose a smooth \(b(\theta)\) above the protected column mass and below both \(M_i\), and a constant \(\ell>0\) below the remaining uniform gap. Both exist because the hard star lies strictly inside these polar charts. Preserve \(U,\theta\) up to \(b\). For a smooth increasing step \(B\) which is zero near zero and one near one set
\[
 W_i(s,\theta)=b+s\ell+B(s)(M_i-b-\ell),\qquad
 C_i(s,\theta)=\int_0^\theta\partial_s W_i(s,u)\,du .
\]
Solve \(W_0(s,\theta)=U_0\), then solve \(C_1(s,\theta_1)=C_0(s,\theta)\), and return \(U_1=W_1(s,\theta_1)\). The two inversions are strictly increasing, and the full angular integrals coincide. Wedging the angular equation with \(ds\) gives equality of area forms. Near the seam the map preserves \(U,\theta\); near the opposite pole it preserves \(\theta\) and deficit \(M_i-U_i\). In a local Cartesian radius \(z\), the latter is \(z^2\int_0^1 v d_i(vz,\theta)dv\), where \(d_i\) is a positive \(C^2\) Cartesian density. The positive radial scale between the two charts is \(C^2\) by the implicit function theorem applied at the pole.

The first [finite implementation](../scripts/r940_price_the_global_periodic_rolling_clock_by_two_monotone_angular_and_latitude_area_integrals.py) on the **preceding stationary shell** used inner-core rays. Two angular meshes produced areas \(156.4091\) and \(110.2532\), rank-deficient sampled first derivatives and hard-position errors up to \(.03636\). These results fail to resolve a regular disk chart. In particular, the latitude and angular steps interpolated their common column totals differently, allowing an out-of-range latitude near the south pole. Sharp core-ray variations also impair quadrature. The exact equations above use the identical column totals in both steps. Run 48704963787, artifact 16482517769, ZIP SHA-256 2e1ede25ff9d308f7570a837f3a38d15edecb2ff7fc1d951801d6f81c4af08bb.


The [actual spatial-ray continuation on the moving supports](../scripts/r940_price_the_changing_area_support_shell_in_spatial_rays_with_a_single_positive_column_mass.py) uses the same positive column mass at both endpoints and an analytically flat radial prefix. Its two new grids returned \(120.83137\) and \(119.70986\) for the bare areas, with all spatial rays solved. On 94 independent positions the hard error was at most \(5.11\,10^{-7}\), sampled material Jacobian positive on both grids. At the terminal phase the fine-grid pullback still had eigenvalues as extreme as \(.0000036362\) and \(66774.22\), with sampled area-factor error \(13.00\). This finite coordinate realization does not resolve the exact area form. The [later flat-ray comparison](R940-a-real-moving-strictly-convex-material-front-replaces-the-incompatible-first-flat-rays-on-a-complete-equal-area-rolling-sphere.md) explains why even ideal registration cannot give exact full Gram with these same physical cylindrical cuts. Run 48708478187, artifact 16484812425, ZIP SHA-256 4e1bf913d8888bf1bae49e4501acef7407ddda342cf4045c797793d75434ab33.
