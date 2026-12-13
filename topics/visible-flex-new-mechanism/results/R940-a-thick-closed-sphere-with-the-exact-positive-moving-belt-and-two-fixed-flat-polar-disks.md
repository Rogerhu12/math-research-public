# A thick closed sphere with the exact positive moving belt and two fixed flat polar disks

The [positive angular band](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) has a closed extension through the entire original motion. Each sphere contains a fixed positive-width part of the original material band with its exact metric \(ds^2+R(s)^2d\theta^2\). It also contains two horizontal flat disks of radius \(.05\) at fixed world positions. The initial diameter is below \(3.026\), and the reach exceeds \(.303\) at all times. At the same time the marked displacement exceeds \(.324D_0\) and the unmarked Hausdorff separation modulo rigid motions is positive.

The extension can be convex. A separate choice makes a strictly negative-curvature open patch while preserving both smaller polar disks, the exact moving band and the numerical bounds. The metric on the material outside the band and the fixed polar pieces can vary with time.

## Supporting all the moving centers

Use the original normalized angular coordinate, the central oval \(P\) at height zero, its horizontal outward unit normal \(H\), its true exterior surface normal \(N=wH-ce_z\), \(c=p/Q\), \(w=(1-c^2)^{1/2}\). The parameters satisfy
\[
1.05894<R<1.05900,\qquad .06621<p<.06627.
\]
Both halves of the physical movie, up to a quarter-turn and time reversal, have angular speed \(Q=1+\tau(Q_*-1)\), \(0\le\tau\le1\). Write \(Y_i=P_i-rN_i\), initially for \(r=.303\). The exact support test for the plane through \(Y_i\) perpendicular to \(N_i\) is
\[
 N_i\cdot(P_i-P_j)>r(1-N_i\cdot N_j)\qquad(i\ne j).                         \tag{1}
\]

Let \(L\in(0,\pi]\) be the shorter angular separation, with orientation \(\sigma=\pm1\), and set \(\phi(v)=\int_0^{vL}Q(\theta_i+\sigma u)\,du\). This is increasing to at most \(\pi\), since \(Q\) is positive with integral \(\pi\) over every half-period. The two quantities in (1) are evaluated by
\[
 \begin{aligned}
 N_i\cdot(P_i-P_j)&=Rw_i L\int_0^1\sin\phi(v)\,dv,\\
 2(1-N_i\cdot N_j)&=w_iw_j[2\sin(\phi(1)/2)]^2+
 (c_i-c_j)^2\left[1+\left(\frac{c_i+c_j}{w_i+w_j}\right)^2\right].
 \end{aligned}
\]
Using both orientations tests both ordered center conditions. The starting point can be restricted to a quarter-period by the source symmetries.

The [standalone verifier](../scripts/r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js) starts with the actual piecewise \(1/Q_*\) profile at commit \(\texttt{387d6ed8e010}\). It includes the full parameter boxes for both axis rates, both holding lengths and \(R,p\). It covers the closed \((\theta_i,L,\tau)\) box for both choices of \(\sigma\). It first uses the planar rolling radius \(\rho=.324\), for which the horizontal support gap is at least \(\rho(1-\cos\phi(1))\). The remaining normals' latitude gap is \(1-c_ic_j-w_iw_j\). The second test bounds the displayed integral and the two squared differences after division by \(L^2\), with the continuous one-sided inequalities at \(L=0\). In particular, putting \(W=1/Q_*\), \(D=\tau+(1-\tau)W\), gives
\[
 \frac{|c_i-c_j|}{L}=\frac{p\tau}{D_iD_j}\frac{|W_i-W_j|}{L}.
\]
The quotient of \(W\) is bounded by the slopes of the actual intervals met, including both slopes at breaks. The code also offers the source curvature estimate \(|N_\theta|^2\le3.25\,R Qw\) as a third test.

For the integral, subdividing \(v\) gives a direct lower bound using decreasing sinc on \([0,\pi]\). A second lower bound uses trapezoidal weights at angular primitives. The integral of the absolute second derivative of \(\sin(\phi(v))/L\) is bounded by \({\rm Var}(Q)+\int Q^2<24\) on this half-period. The error at \(n\) equal subintervals is therefore at most \(24/(8n^2)\). The primitive encloses the actual \(Q_*\) between piecewise constant envelopes on \(32768\) intervals per quarter. Breakpoints are enlarged by \(.000020001\) and values of \(W\) by \(.00018\). These follow from the two source axis intervals and the high hold \((.35992,.35993)\), building the last segments backwards from the opposite endpoint. Error in each of the two positive prefix sums is below \(1.7\,10^{-9}\) by the binary64 summation bound for fewer than \(295000\) terms and total below \(47\). Each definite integral includes \(1.1\,10^{-8}\) of slack. Start and length displacements in each box use \(|\partial_{\theta_i}\phi|=\tau|Q_{*,j(v)}-Q_{*,i}|\) and \(\partial_L\phi=vQ_{j(v)}\). Sine is reflected to \([0,\pi/2]\) and evaluated through degree 21 with Taylor error below \(2\,10^{-17}\). Square roots are checked by their squared residual. The additional outward pads in the code cover arithmetic roundoff, including the at most 144 terms in a normalized sum.

| Whole certificate | Count |
|---|---:|
| Visited boxes | 265760 |
| Leaves using the plane support inequality | 11566 |
| Leaves using the angular integral | 133602 |
| Leaves using the third test | 0 |
| Unresolved leaves | 0 |
| Maximum subdivision depth | 20 |

To reproduce, run the linked script with Node. Its two optional arguments partition the 64 possible start sectors. All initial time and length intervals, both signs, all children of a subdivided box and common boundaries are included.

Pass to the actual analytic approximations of \(Q_*\) with the source's axis corrections. The profiles converge uniformly, have uniformly bounded first derivatives, and retain the positive shape-operator bound \(S<3.25I\). On compact sets off the diagonal (1) passes by uniform convergence and strict slack. For \(L\to0\), the lower limit of the numerator \(2N_i\cdot(P_i-P_j)/L^2\) at any converging starting point is \(RQw\), uniformly with the approximations. Cauchy–Schwarz and \(S^2\le3.25 S\) bound the upper limit of \(|N_i-N_j|^2/L^2\) by \(3.25 RQw\). Here \(RQw\) is uniformly positive, and \(.303\cdot3.25<1\). These arguments give one sufficiently fine analytic choice and then a common \(r_c>.303\), arbitrarily close to \(.303\), for which (1) holds throughout the movie.

The true band has \(K>0\), so \(Y=X-r_cN\) is a regular locally strictly convex patch with outward normal \(N\) on a neighborhood of the central curve. Its shape operator there is \(S(I-r_c S)^{-1}>0\). For nearby pairs this gives supporting tangent planes on uniformly small graphs by compactness. Pairs with separated angular parameters retain (1) as the band is narrowed. Consequently every center on a fixed thinner closed belt supports every other center of that belt by its own true outward normal, strictly for different points. The radial graphs used below can be taken on an open neighborhood of the finally retained belt.

## Two flat receivers and the diameter

Include in the core two horizontal disks of radius \(.06\) at heights \(-.01\) and \(.15\), centered on the vertical axis. To verify clearance at every center support, write \(h_P\) for the centered planar support function, and \(r_P=R/Q\) for its radius of curvature. Central symmetry gives
\[
 h_P(\beta)=\frac12\int_\beta^{\beta+\pi}|\sin(\eta-\beta)|r_P(\eta)\,d\eta.
\]
The density \(r_P-\rho\) lies between zero and \(m=1.059/.149-\rho\), and its integral on this interval is at least \(\pi(1.05894-\rho)\). Putting this mass at the two ends as closely as the density cap allows yields
\[
 h_P\ \ge\ \rho+m(1-\cos\gamma)>.42,\qquad
 \gamma=\frac{\pi(1.05894-\rho)}{2m}.
\]
For a point \(y\) in either polar disk the center support requires
\[
 H_i\cdot y_h<h_P(\psi_i)-r_c/w_i+(c_i/w_i)y_z .
\]
At \(.303\), even the worst case has \(.06+.303/w_{\min}+.01c_{\max}/w_{\min}<.404\). Both disk heights are strictly beyond the central range \(z=r_c c\). By compactness all gaps persist on a fixed positive-width part of the true belt.

Take the convex hull \(K\) of these two disks and the supported centers of the true belt. The belt centers are genuine boundary points, with a neighborhood of the inner belt on the smooth strictly convex part of \(\partial K\). Indeed each interior center is uniquely exposed and the normal charts of this regular positive patch cover open sets of directions. The polar disks are also in the boundary. Their convex hull already contains a fixed ball about the origin.

The vector \(P-\rho H\) lies on the planar centered eroded oval of perimeter \(2\pi(R-\rho)\). Its circumradius is at most one quarter of its perimeter, by joining opposite points along a half-perimeter arc. Thus at \(r=.303\)
\[
 |Y_h|\le\tfrac\pi2(1.059-.324)+.324-.303\sqrt{1-(.06627/.149)^2}
 <1.207155,\qquad
 \mathop{\rm span}Y_z\le .303(.06627/.149-.06621/3.26)<.128611 .
\]
Between two center feet the diameter after adding \(2r\) is below \(3.02374\). Distances to or between the two auxiliary disks are smaller, by the preceding bounds on heights and horizontal radii. Diameter is unchanged by taking a convex hull. Choosing \(r_c>.303\) sufficiently close and the belt sufficiently narrow leaves \(\operatorname{diam}(K)+2r_c<3.026\) uniformly.

## Smoothing and material registration

Let \(F\) be the positive degree-one gauge of \(K\). Average \(F(Ux)\) against a smooth conjugation-invariant approximate identity on \(SO(3)\). Divide by the scalar \(b\) satisfying \(\int U=bI\); \(b>0\) tends to one and this choice preserves linear gauges on the interiors of the two flat disk patches. The averaged gauge is smooth away from the origin, convex, close uniformly, and close in \(C^2\) on each compact part of the original regular belt. Keep the original gauge exactly around the smaller belt by an angular cutoff. Put its transition on the positive-curvature part, where the Hessian in directions transverse to the rays has a uniform positive lower bound on the compact transition set. The cutoff error is arbitrarily small in \(C^2\) there. Homogeneity gives the exact radial kernel and preserves convexity globally. This procedure works continuously in time by uniform smoothing on the compact time interval, with cutoffs transported along the smooth true belt. It keeps the two polar subdisks of radius \(.05\) fixed. For the level body \(\widetilde K\), the closed surface
\[
                         \partial(\widetilde K+r_c\overline B)
\]
contains the original material belt and the translated polar disks at their fixed physical heights. It has reach at least \(r_c\): throughout the inner and outer band of that radius, the nearest-point coordinates are the ordinary positive-distance parallels to the convex body \(\widetilde K\). The smoothing can be made small enough for the diameter bound above.

For explicit common material labels first use radial projection from the interior origin on the core boundaries. The true regular belt gives moving embeddings of a fixed compact subannulus into this parameter sphere. Extend their motion by the smooth isotopy extension on a slightly larger annulus, fixing the two polar subdisks, then pass to the physical offset by the core normal. A time approximation, if needed for the extension of the angular parameter isotopy, is unnecessary on the retained data: those embeddings come from the original analytic halves and polar planes. A time reparameterization can be flat at their join. The remaining spatial derivatives are continuous in time by the smoothing. On the plane faces one may equivalently use the original horizontal coordinates as labels.

The two opposite material marks of the true belt change their half-chord by more than \(.983\) between the endpoints. Consequently the marked displacement after every rigid registration exceeds \(.324D_0\) in an end interval, since \(.324\cdot3.026<.981\). A small smooth local change of the core's gauge, supported on an exposed strictly convex open patch between the finally retained belt and the compact transition boundary, can enforce a volume difference from the initial image at any chosen time in that interval. A one-sign variation there has nonzero volume derivative (also after the positive parallel). Localizing in time and space preserves the convexity, diameter, both disks and true belt. Different enclosed volumes give positive unmarked separation at this very same time.

One can instead furnish an additional saddle patch by a sufficiently small \(C^2\) graph modification on the flat polar face, away from a fixed smaller disk. For example use a cutoff times \(x^2-y^2\) in a small translated circle in the portion of the original \(.06\)-face left outside the protected \(.05\)-disk. The smoothing scale can be chosen to retain this second small flat patch in the first place. An arbitrarily small nonzero coefficient gives strictly negative curvature on an open set. The closed normal chart on any radius strictly between \(.303\) and \(r_c\) survives sufficiently small \(C^2\) perturbations on this compact movie, giving the claimed tube even on this nonconvex choice. These constructions do not determine the exterior material first fundamental form at different times.
