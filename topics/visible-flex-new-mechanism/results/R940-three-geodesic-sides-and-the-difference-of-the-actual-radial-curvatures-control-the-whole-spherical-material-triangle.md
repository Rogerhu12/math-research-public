# Three side lengths and one radial curvature function control the whole metric of a physical geodesic triangle

Let two smooth embedded metric spheres have marked, nondegenerate, strongly convex geodesic triangles with corresponding vertices \(A,B,C\). Use the fractional arc length \(s\in[0,1]\) on the opposite side \(e(s)=BC\). For each \(s\) join \(A\) to \(e(s)\) by its unique minimizing geodesic and use the fractional arc length \(x\in[0,1]\) on that segment. Assume these fans give homeomorphisms of the closed triangular sectors, with regular charts for \(x>0\). Small strongly convex triangles of uniformly positive shape are a practical regime for this test. The construction can also be verified by the actual exponential map, signed angular sweep and injectivity radius on each patch.

Write \(L=|BC|\), \(\ell(s)=d(A,e(s))\), and \(k(x,s)=\ell(s)^2K(x,s)\), with \(K\) evaluated on that surface's own geodesic fan. Solve
\[
  j_{xx}+kj=0,\qquad j(0,s)=0,\quad j_x(0,s)=1.
\]
Polar geodesic coordinates have metric \(dR^2+J(R,\theta)^2d\theta^2\). Here \(R=x\ell(s)\) and \(J(x\ell,\theta)=\ell j(x,s)\). At \(x=1\) the speed of the opposite side is exactly \(L\). Consequently the metric on the entire triangle, including the mixed entry, is
\[
 G=d(x\ell)^2+
     (L^2-\ell'^2)\left({j(x,s)\over j(1,s)}\right)^2ds^2. \tag{1}
\]
The Hessian of distance in the angular direction is \(J_R/J\). Because \(e\) itself is geodesic, its radial distance therefore obeys a scalar boundary value equation
\[
 (\ell^2/2)''=L^2+
       \left({j_x(1,s)\over j(1,s)}-1\right)(L^2-\ell'^2),
 \qquad \ell(0)=|AB|,\quad \ell(1)=|AC|. \tag{2}
\]
In particular, there is no angular derivative of curvature in (1) or (2).

## Explicit comparison

Choose the same positive length scale \(H\) for both triangles, with \(aH\le\ell_i\le H\), \(L_i\le H\), and put
\[
  Y_i={\ell_i^2\over2H^2},\quad v_i={\ell_i'\over H},\quad
  \lambda_i={L_i\over H},\quad
  b\le\sqrt{\lambda_i^2-v_i^2}.
\]
The shape lower bounds \(a,b>0\) are required only on this local comparison. Suppose \(|k_i|\le k\le1/4\), \(|k_1-k_0|\le d\) throughout the two matched fans. Define
\[
 C=(1-k/6)^{-1},\quad m=1-kC/6,\quad
 D={d C\over6(1-k/20)},\quad
 E={kC\over3m},\quad
 F={d C/3+kD/5\over m}+{kCD\over3m^2}.
\]
The Volterra equation for \(j\) gives \(mx\le j_i(x)\le Cx\) and \(|j_1-j_0|\le Dx^3\). The last estimate follows by inserting the unknown upper coefficient of \(x^3\) for the difference in the Volterra equation and using \(\int_0^x(x-z)z^3\,dz=x^5/20\). Also \(j_x(1)-j(1)=-\int_0^1 z k(z)j(z)\,dz\). Thus \(|j_x(1)/j(1)-1|\le E\) and the difference of these coefficients is at most \(F\). For \(Q_i=j_i(x)/j_i(1)\) and \(x>0\), the same bounds give \(|\log(Q_1/Q_0)|\le 2D/m\) and \(x/Q_0\le C/m\).

Let \(b_0=\max_{s=0,1}|\Delta Y(s)|,\ b_1=|\Delta Y(1)-\Delta Y(0)|,\ t=|\lambda_1^2-\lambda_0^2|\), where \(\Delta\) means surface 1 minus surface 0. All three are computed from the three side lengths. Require \(P=1-2E(1/(2a)+1/(8a^2))>0\). Set
\[
 B=\{(1+E)t+F+2E(b_1/a+b_0/a^2)\}/P,\qquad
 Y=b_0+B/8,\qquad U=b_1+B/2,\qquad V=U/a+Y/a^2.
\]
These bound \(\|\Delta Y''\|_\infty,\|\Delta Y\|_\infty,\|\Delta Y'\|_\infty,\|\Delta v\|_\infty\), respectively. In fact the Dirichlet Green kernel on \([0,1]\) and its first derivative have \(L^1\) norms at most \(1/8\) and \(1/2\). Also \(|v_i|\le1\) by the first variation of distance, and
\[
 |\Delta v|\le |\Delta Y'|/a+|\Delta Y|/a^2.
\]
Subtract (2) after division by \(H^2\), use \(\lambda_i^2-v_i^2\le1\), and collect the unknown second derivative with the positive coefficient \(P\).

From (1) an oriented orthonormal coframe in the chart is obtained by multiplying \((dx,ds)\) by \(H P_i\), where
\[
 P_i=\begin{pmatrix}\ell_i/H & xv_i\\ 0 & Q_i\sqrt{\lambda_i^2-v_i^2}\end{pmatrix}.
\]
For the diagonal entries of \(P_1P_0^{-1}\), the first differs from one by at most \(e_1=Y/a^2\); the logarithm of the second has absolute value at most \(z=(t+2V)/(2b^2)+2D/m\). The absolute off-diagonal entry is at most \(e_{12}=C(V+e_1)/(mb)\). With
\[
 \eta=\sqrt{e_1^2+(e^z-1)^2+e_{12}^2}<1
\]
both relative metric eigenvalues on the whole fan belong to \([(1-\eta)^2,(1+\eta)^2]\). Limits at the tip can be taken sectorwise. Identical side lengths and identical functions \(k(x,s)\) give exact equality, including triangles with nonzero curvature. The finite bound contains the difference of the sampled or certified scaled curvatures. A common curved reference does not leave an additive \(h^2\) error when the physical triangles agree.

## Attaching triangles and smoothing the material registration

Use one marked triangulation of the sphere and continuously varying realizations of its vertices and short geodesic edges on all physical frames. On each closed triangle use the chart above with the same abstract choice of apex at each time. Both definitions restrict to fractional arc length on every shared edge. If all fans have a consistent orientation and degree one and the open triangles form a genuine triangulation at every time, these maps give one global piecewise registration. The triad of side lengths alone does not check those hypotheses. Uniform injectivity, shape and fan bounds over the closed time interval are needed for a continuous construction.

For smooth nondegenerate fans the vertex limits of the maps are positively homogeneous of degree one in physical normal charts, with piecewise smooth angular profile and one-sided limiting derivatives. This follows by expanding the source and target exponential maps at a fan apex. At either end of the opposite edge the local sector maps have ordinary one-sided first derivatives. Suppose the piecewise relative metric on both sides of every edge satisfies \((1-e)I\preceq G\preceq(1+e)I\) in orthonormal frames, with \(0<e\le1/10\). At a vertex the sectorwise tangent map in polar variables is \(r A(\theta)\), where \(A(\theta)=m(\theta)e_{\theta+\psi(\theta)}\). The hodograph is continuous and has degree one around the vertex. The two columns \(A,A'\) have the same spectral bound. Hence \(\sqrt{1-e}\le m\le\sqrt{1+e}\), \(|m'|\le e/\sqrt{1-e}\), and
\[
 (1-e)/(1+e)\le 1+\psi'=\det(A,A')/m^2\le (1+e)/(1-e).
\]
It follows on the full angular star that the differential is within \(30e\) in operator norm of a single rotation relative to the fixed orthonormal tangent planes. For instance measure \(\psi\) from one reference ray on an arc of length at most \(\pi\), and write the two derivative columns in the radial and angular bases. At an open edge the same argument uses the two half-plane tangent maps. The constants here are deliberately conservative.

Smooth the resulting map on a fixed material sphere by positive averaging at small scale in smooth charts, then use a smooth target projection. In a sufficiently small chart the averaged derivatives differ by an arbitrarily small uniform amount from averages of the one-sided derivatives in fixed orthonormal frames. Partition derivatives and the target projection give a uniformly vanishing error as the smoothing radius tends to zero. For a convex average \(\bar A\), its Gram is the mean Gram minus the matrix variance. Where smoothing meets an edge or vertex the variance is at most \((30e)^2 I+o(1)\), using the single rotation above. On compact subsets of open cells it tends uniformly to zero. Uniformity in time follows from the continuous smooth physical charts and compactness, including their nondegenerate sector data at the finitely many vertices. Thus for arbitrary positive \(\zeta\) the space-smooth, time-continuous family can be taken in the relative metric window \([1-e-900e^2-\zeta,1+e+\zeta]\). For \(e\) small enough that its lower bound is positive and \(30e<\sqrt{1-e}\), orientation and degree one give a diffeomorphism. Finitely many prescribed vertices can be sent to their original images by smooth local corrections with vanishing \(C^1\) cost, using disjoint target neighborhoods. An exact isometry given by the equalities above is a distance isometry of the whole smooth metrics and hence smooth.

This conditional criterion applies to free material registration on complete physical spheres. It still requires verified triangles, their true side lengths, the full scaled curvature comparisons, a common reference, and the separate reach and displacement certificates on the same movie. The numerical graph distances of the sixth-degree sphere do not supply these continuous comparisons. Dyer, Vegter and Wintraecken give a different curvature-size bound for individual Karcher triangulations in their Theorems 11 and 14. [Riemannian Simplices and Triangulations, SoCG 2015](https://doi.org/10.4230/LIPIcs.SOCG.2015.255).

## Removing the unknown interior ray lengths from a curvature comparison

The criterion also works with the ordinary Gaussian curvature fields compared at the same fractional fan coordinates. Suppose \(H^2|K_i|\le\kappa\le1/4\) and \(H^2\sup|\Delta K|\le\delta\). Use \(k=\kappa\) in the constants above and denote by \(f\) the value of \(F\) computed with \(d=1\). Thus \(F=f d\). Define
\[
 B_*=\{(1+E)t+2E(b_1/a+b_0/a^2)\}/P .
\]
The actual unknown \(d=\|\Delta(\ell^2K)\|_\infty\) satisfies \(d\le\delta+2\kappa\|\Delta Y\|_\infty\). From (2),
\[
 d\le \delta+2\kappa b_0+\kappa B_*/4+\kappa f d/(4P).
\]
If \(\kappa f<4P\), division gives an explicit upper bound for \(d\) involving only the three measured edge lengths, the shape margins and the pulled-back ordinary curvature difference. In particular, equal sides and equal curvature fields in the true fans suffice for an exact isometry of the triangle. This comparison uses no time or space derivative of curvature.

## Signed radial and angular curvature integrals

Oscillations of curvature need not prevent the full tensor from agreeing to a prescribed finite tolerance. With \(k_i=\ell_i^2K_i\) let
\[
 F_s(x)=\frac{\int_0^x (k_1-k_0)j_1 j_0\,dz}{j_1(x,s)j_0(x,s)},\quad
 u_i(s)=j_{i,x}(1,s)/j_i(1,s)-1 .
\]
The Wronskian gives \(u_1-u_0=-F_s(1)\) and
\[
 \log{Q_1(x,s)\over Q_0(x,s)}=\int_x^1 F_s(z)\,dz .
\]
Set \(Z=\sup_{x,s}|\int_x^1F_s(z)\,dz|\). These are signed integrals of the physical curvature on each ray, weighted by the two physical Jacobi fields. Bounded curvature and \(j_i(x)\sim x\) ensure integrability at the apex. One can measure the first scalar from the two endpoint logarithmic derivatives, and the second directly from the two normalized Jacobi fields.

There is also cancellation along the opposite side. Write \(\delta_L=\lambda_1^2-\lambda_0^2\), keep its sign, and define
\[
  p(s)=\delta_L(1+u_1(s))-F_s(1)(\lambda_0^2-v_0(s)^2).
\]
Let \(z''=p,\ z(0)=z(1)=0\), and bound \(\|z\|_\infty\le Z_0,\ \|z'\|_\infty\le Z_1\) from the two one-dimensional signed Dirichlet integrals. The remaining equation is
\[
 \Delta Y''=p-u_1(v_1^2-v_0^2).
\]
With the same \(E,P,a,b\) and side differences as above,
\[
 V=\frac{(b_1+Z_1)/a+(b_0+Z_0)/a^2}{P},\qquad
 Y=b_0+Z_0+EV/4
\]
bound \(\|\Delta v\|_\infty,\|\Delta Y\|_\infty\). This follows from the two Dirichlet estimates applied only to the final remainder, whose absolute value is at most \(2EV\). In the coframe test (1) use \(e_1=Y/a^2\), \(e_{12}=C(V+e_1)/(mb)\), and \(z=(|\delta_L|+2V)/(2b^2)+Z\). The resulting two-sided tensor bound can use cancellation in both coordinate directions. It does not infer pointwise curvature agreement from a small metric error. The finite vertex and shooting computation still needs independent checks of its integration, short geodesics and full cell bounds.

## One signed Gauss density and three edge lengths

There is a formulation in which the two unknown Jacobi weights cancel entirely. In each actual fan choose the orientation so that its area element is positive. Put \(\mu=K\sqrt{\det G}\), the signed Gauss density in coordinates \((x,s)\). For the convention \(S=dN\) this is also the oriented Gauss area density \(N\cdot(N_x\times N_s)\) in a positively oriented physical fan. Put \(w=\sqrt{\det G}/\ell\) and \(b_e=\sqrt{L^2-\ell'^2}\). Then
\[
 w_{xx}=-\ell\mu,\quad w(0)=0,\quad w(1)=b_e,\qquad
 w(x,s)=x b_e+\ell(s)\int_0^1G_D(x,z)\mu(z,s)\,dz ,
\]
where \(G_D(x,z)=\min(x,z)[1-\max(x,z)]\) is the positive Dirichlet Green kernel of \(-\partial_x^2\). The endpoint derivative gives \(w_x(1)=b_e-\ell C(s)\), \(C(s)=\int_0^1 z\mu(z,s)\,dz\). Substituting in (2) eliminates the radial Jacobi fields:
\[
 Y''=\lambda^2-\sqrt{2\lambda^2Y-(Y')^2}\ C(s),\qquad
 Y(0)={|AB|^2\over2H^2},\quad Y(1)={|AC|^2\over2H^2}.
 \tag{3}
\]
The recovered full metric is \(d(x\ell)^2+w^2ds^2\). Thus three sides and one ordinary signed curvature measure suffice in this specific geodesic gauge. The measure can change if the vertices and hence the geodesic fans change, even on a fixed physical image.

Here is an explicit signed comparison requiring no pointwise proximity of the two curvatures. Write \(A_i=\sqrt{2\lambda_i^2Y_i-(Y_i')^2}\), so \(ab\le A_i\le1\) under the previously stated shape bounds. Compute the solution of the one-dimensional Dirichlet problem
\[
 z''=\delta_L-A_0(C_1-C_0),\qquad z(0)=z(1)=0,
 \qquad Z_0=\|z\|_\infty,\quad Z_1=\|z'\|_\infty.
\]
Set \(c=\|C_1\|_\infty/(2ab)\) and require \(5c/4<1\). If
\[
 B={c[2(b_0+Z_0)+|\delta_L|+2(b_1+Z_1)]\over1-5c/4},\quad
 Y=b_0+Z_0+B/8,\quad U=b_1+Z_1+B/2,\quad V=U/a+Y/a^2 ,
\]
then \(\|\Delta Y\|\le Y,\ \|\Delta Y'\|\le U,\ \|\Delta v\|\le V\). Indeed the residual in (3) after subtracting \(z''\) is \(-C_1(A_1-A_0)\), whose absolute norm is at most \(c(2\|\Delta Y\|+|\delta_L|+2\|\Delta Y'\|)\), using \(|Y_i'|\le1\). The elementary Dirichlet bounds absorb this residual.

For \(\mathcal P[h]=x^{-1}\int_0^1G_D(x,z)h(z,s)dz\), take \(M=\|\mathcal P[\mu_0]\|_\infty,\ d=\|\mathcal P[\mu_1-\mu_0]\|_\infty\). A lower bound \(\beta>0\) for \(w_0/(Hx)\) may be checked directly, or taken as \(bm/C\) from the earlier absolute curvature comparison (here \(C,m\) are its Volterra constants). With \(e_1=Y/a^2\), the relative coframe now satisfies
\[
 |T_{11}-1|\le e_1,\quad
 |T_{12}|\le(V+e_1)/\beta,\quad
 |T_{22}-1|\le \big[(|\delta_L|+2V)/(2b)+d+MY/a\big]/\beta .
\]
The Frobenius norm of these three bounds gives the same multiplicative singular-value and full tensor estimates. This form uses only linear signed integrals of the difference of the two physical Gauss densities. Small curvature-size and positive fan shape ensure the contraction on sufficiently short, shape-regular triangles. For example \(|C_i|\le\kappa C/(3m)\) if \(H^2 |K_i|\le\kappa\), since \(\sqrt{\det G_i}/H^2\le x C/m\). Exact equality of the three sides and the signed densities in this gauge gives exact equality of all metric entries.

These charges can be measured by Gauss-image boundary data on any normal patch avoiding one spherical antipode. If \(d\omega=\mu\,dx\wedge ds\) is the pullback of a regular spherical area primitive, then
\[
 \int G_D\mu\,dz=-\int(\partial_zG_D)\omega_s\,dz
                   -\partial_s\int G_D\omega_z\,dz,\quad
 C(s)=\omega_s(1,s)-\int\omega_s dz-\partial_s\int z\omega_z dz.
\]
The integrals are at fixed \(s\); the kernel is split at \(x=z\). Normal patches may be subdivided and their boundary contributions retained. These identities concern one actual matched fan. Three side lengths and an unregistered total Gaussian mass alone do not determine a material metric.

## Physical columns for all the curvature tests using first derivatives of the load

Assume smooth physical data and a fan away from conjugate points. Write \(S=dN,\ b=g(S\cdot,\cdot)\). Take a normal motion \(fN\) with independently moving geometric triangle vertices. In a material gauge following the normal motion, the metric variation is \(h=2fb\). On each true geodesic parametrized by its travel fraction \(z\), let \(T=\gamma_z/L\), \(E=JT\) be an oriented parallel frame, and \(V=vT+wE\) the tangential variation of the points of the geodesic in this material gauge. Its endpoint values are the actual tangential endpoint velocities. The variation of length is
\[
 \dot L=\langle V(1),T(1)\rangle-\langle V(0),T(0)\rangle+
                  L\int_0^1 f b(T,T)\,dz .
\]
The variation of the Levi-Civita connection gives the forced Jacobi equations
\[
 v''=-L\,\partial_z(f b_{TT}),\qquad
 w''+L^2Kw=-L\,\partial_z(f b_{TE})
                  -L^2[b_{TE}T(f)-b_{TT}E(f)] .
\]
To verify the transverse forcing use
\(\langle\dot\nabla_T T,E\rangle=(\nabla_T h)(T,E)-\tfrac12(\nabla_E h)(T,T)\) and the Codazzi identity. Longitudinal forcing follows from \(\langle\dot\nabla_TT,T\rangle=\tfrac12(\nabla_T h)(T,T)\). A Green kernel with the two endpoint values integrates the displayed \(z\)-derivatives by parts. This procedure needs the shape operator and one derivative of \(f\), without differentiating the shape operator. The normal motion of the opposite side is handled first by this same boundary value problem; at \(e(s)\) its computed tangential velocity then supplies the endpoint value for the radial problem. An ambient velocity with a tangential component is put in this gauge by adding that component at the moving vertices.

On the true swept fan the normal varies as \(\dot N=-\nabla f+S V\) at a point moving with tangential velocity \(V\). Let \(\xi_j=N\cdot[\dot N\times\partial_j N]\), for \(j=x,s\). The basis columns needed to evaluate \(dN\) are \(X_x=\ell T\) and \(X_s=x\ell'T+w_e E\) with the signed orientation fixed as before, \(w_e=\sqrt{\det G}/\ell>0\). Differentiating the pullback of spherical area gives \(\dot\mu\,dx\wedge ds=d\xi\). For any fixed smooth test \(P(x,s)\),
\[
 {d\over dt}\int P\mu\,dx\,ds
      =\oint P\xi-\int dP\wedge\xi .
\]
Both Jacobi boundary problems and this single flux integral are linear in all normal loads and all vertex velocities. They price actual physical columns even where \(K\) changes sign. Across a shared edge the boundary contributions cancel when the test traces agree and both sides use the actual same moving arclength correspondence. The formula prices weak residuals; promoting finitely many of these tests to the uniform radial and angular bounds above requires a separate enclosure of the unresolved test functions. A geodesic crossing of the cut locus likewise requires a new patch or branch check.

## Rebuilding all triangles of the fifth physical sphere

The fifth physical layer was sampled from its actual Cartesian evaluator in six overlapping raw-direction charts. A sphere triangulation contains 162 ordinary vertices and all six strict material witnesses, 498 geodesic edges and 332 fans. In each of three training poses a geodesic shooting solve supplies the opposite edge and all radial geodesics, their endpoint first variations and radial Jacobi fields. The mesh topology is the same at all poses. The shooting and the signed fan orientation below are finite computations on fifth-degree Cartesian interpolation patches.

At the middle and terminal poses two physical endpoint-variation solves each adjust the free vertex positions to reduce the maximum absolute log edge-length ratio to the initial true edges. All six witness vertices remain fixed at their assigned images. At half time the edge objective decreases from 0.7490470 to 0.6426781; at the terminal time it decreases from 1.1306400 to 1.0009734. This objective by itself does not control the full tensor. On the three-pose training audit, before moving the vertices, the full relative spectrum over the sampled fans is [0.08477880,60.39231]. After moving the vertices it is [0.02164638,19.25166]. The smaller eigenvalue moved farther from one.

The accepted vertex displacements define a continuous material-vertex clock at all times by piecewise-linear interpolation in three-dimensional raw-ray displacements, projection to the parent ray tangent planes, and unit normalization. Independently rebuilding the physical interpolants on 65-by-65 face grids, using twelve integration steps per ray and adding times 1/4 and 3/4, gives [0.02164293,19.25157] over the five clocks and all 2,988 interior fan samples per clock. All recorded Jacobi fields beyond the tip, signed fan orientations and Schur complements are positive there; the largest shooting endpoint error is below 3.0e-10. The least terminal Schur complement is about 0.00492854. The mid-gap time 3/4 gives a larger maximum edge error of 1.100847. Proof of minimal branches, injectivity of complete geodesic triangles and whole-cell tensor bounds is outstanding. The next physical and material correction must retain both extreme eigenvalues in addition to signed curvature primitives.

[Physical ray shooting and Jacobi integration](../scripts/r940_short_geodesic_shooting_and_jacobi_fields_on_raw_physical_spherical_rays.py), [all material triangles and vertex clock](../scripts/r940_rebuild_the_entire_changed_spherical_registration_from_actual_geodesic_edges_and_jacobi_fans.py), and [frozen physical mesh and both resolutions](../computations/20261212-the-true-geodesic-sides-and-radial-curvatures-on-both-complete-spherical-disks.json). Run 48953451426, artifact 16607659948, ZIP SHA-256 `7c1fa88bb0abd171276b14fd686362c5cdfbaa53d1c808b4f6da183c53a16d4d`.

## A joint physical and geodesic change with a frozen initial target

Keep the fifth initial sphere, the six actual material witnesses and every initial fan tensor fixed. At each of four positive knots, select eight smooth Gaussian fields on the parameter sphere from the worst triangles. Add their scalar combination along the outward normal of the fifth physical parametrization and move all unconstrained fan vertices. Interpolate the signed fields and the tangent corrections between the five knots. The normal at each material direction has unit length. Thus a uniform bound on the sum of the absolute scalar coefficients bounds the physical displacement even before a new tube is established. Interpret each stored Gaussian axis by its unit direction. This defines a smooth spatial field, including at its center.

Eight joint steps were accepted. The independent audit solves the true geodesic boundary and radial shooting problems on charts with 65 nodes per direction, with 12 Runge–Kutta steps, at nine physical times. The worst sampled eigenvalue interval relative to the *same initial fan metric* changes from [0.02164294,19.25156] to [0.04004433,17.26108650]. The signed Gauss first-moment error at the worst sampled point decreases from 0.9081131 to 0.7918784. The maximum radial Green-primitive error decreases from 0.6025024 to 0.4559225. The worst opposite-edge log ratio decreases from 1.13813082 to 0.97530425. At the intermediate time 1/8, the lower log error rises from 0.55185 to 0.57759. This check includes both sides of the tensor and both primitives at all 332 triangles; the numerical samples do not certify the intervening sites or global geodesic convexity.

The maximum sampled signed curvature times the conservative radius 0.727055 is 1.036645; the sampled material target and the complete target reach are still open. This radius comes from the conservative fifth initial diameter bound, and this single peak does not disprove the smaller unknown radius defined by the exact diameter. The saved end field has absolute coefficient sum below 0.038614. For a directly checkable larger bound, eight fields of absolute coefficient at most 0.008001 give a displacement at most 0.064008; this leaves positive signed and unmarked margins relative to the fifth initial sphere. The latest shape and vertex arrays, including all five endpoint interpolation data, are independent of the four-stage complete initial tube.

[Physical position and geodesic correction](../scripts/r940_jointly_change_the_entire_physical_sphere_and_all_free_geodesic_vertices_by_signed_gauss_density_primitives.py) and [frozen controls](../computations/20261212-joint-physical-fields-and-all-geodesic-fan-vertices-with-signed-curvature.json). Run 48955103934, artifact 16608922475, ZIP SHA-256 `4d81293e554f61e5dfd2fd749b8475a92534b21b08d75613dc436cd6dca7a8c2`.
