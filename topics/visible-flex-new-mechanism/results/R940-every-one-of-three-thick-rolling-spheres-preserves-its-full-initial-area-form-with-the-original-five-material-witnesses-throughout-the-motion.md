# Three closed rolling families preserve the complete initial area form

Take any of the three geometric families in [the five-witness calculation](R940-one-concave-quadratic-motion-constraint-and-one-diameter-halfspace-can-release-all-five-original-witness-positions-on-an-entire-deforming-sphere.md), after its true-area dilation. Write \(F_t\) for the spatial map, \(g_0=I_{F_0}\), and \(p_1,\ldots,p_5\) for the distinct original material labels used in the two terminal witnesses.

There are explicit, orientation-preserving material diffeomorphisms \(T_t\), continuous in the spatial \(C^2\) topology, with \(T_0=\mathrm{Id}\) and \(T_t(p_i)=p_i\) for every \(i,t\), such that
\[
   dA_{F_t\circ T_t}=dA_{g_0}
\]
at every material point and time. The complete spatial images remain the already certified rolling spheres. Their full tubular radii are at least one, their initial diameters are below ten, and both original rigid-motion-invariant displacement bounds hold at the same terminal time. In particular the two material eigenvalues of \(I_{F_t\circ T_t}\) relative to \(g_0\) are reciprocal at every point. This leaves their ratio, or equivalently the maximum principal stretch, to be controlled.

## A single area chart between the two real poles

Use the native angular parameter \(u\) around every cross section. Travel in the direction of a coordinate \(s\) from the bottom planar pole through the rolled shell, the top planar annulus, the oscillatory tail, flare, straight cylinder, elbow, second cylinder and curved nose to the other pole. Normalize the radial speed at regular seams to agree from both sides, for example using meridian arclength on the meridional pieces. On the eccentric planar annulus use true circles \(c(\rho)e_x+\rho e(u)\), \(e(u)=(\cos u,\sin u)\). Make \(c\) constant near both rims, with endpoint values zero and the exterior shell offset \(e\), and \(0\le c'<1\). This is possible since the directed calculations gave \(b-r_0>e\). One concrete choice takes a derivative proportional to a smooth cutoff which equals one outside two narrow rim neighborhoods, with total integral greater than \(e\), then normalizes its integral to \(e\). The circles then foliate precisely the annulus, with Jacobian \(\rho(1+c'\cos u)>0\). In neighborhoods of both rims they have exactly the original center and angle.

The initial positive coordinate density is
\[
       J_0(s,u)=p(s)+j(s)\cos u.
\]
On the elbow it is \(a(1-a\kappa(s)\cos u)\). On the eccentric plate use the expression above times the positive coordinate conversion. All other pieces have \(j=0\). If \(s\) increases in the opposite direction to \(\rho\), use the absolute sign in the density. The functions \(p,j\) are \(C^1\) at regular seams in the stated matching radial charts, even where a second derivative of the curvature ramp jumps. At the bottom and top poles they reduce to the genuine radial area densities. The time dilation multiplies the density by \(\lambda^2\), while the shortening introduces an additional factor \(1-(.96t/L)J'(v)\) only on the vertical cylinder. The yaw there is a translation of angle on a circular section and changes no area factor. Thus the current density also has only the mean and cosine components.

Set \(M=A_0/(2\pi)\) and \(W_t(s,u)=\int_{s_-}^{s}J_t(w,u)\,dw\). At the bottom \(W_t=0\), and at the top \(W_t=M+c_t\cos u\). Here \(c_t=\lambda(t)^2\int j(s)\,ds\). Positivity gives \(|c_t|<M\), uniformly on the compact time interval. Choose one smooth cutoff \(\chi\) on \([0,M]\), zero near the lower end and one near the upper end, with \(\sup |c_t\chi'|<1\). The strict inequality permits a derivative with integral one, constant on most of the interval and smoothly approaching zero at the two ends.

Define the following true coordinates on the material cylinder:
\[
 W_t(s,u)=V+c_t\chi(V)\cos u,\qquad
 U=u+c_t\chi'(V)\sin u .
\]
At fixed \(u\), the first right side is strictly increasing in \(V\). At fixed \(V\), the second is an orientation-preserving degree-one angle. Each equation has a unique inverse. Moreover,
\[
 dW_t\wedge du=(1+c_t\chi'(V)\cos u)dV\wedge du=dV\wedge dU .
\]
The coordinate map \(P_t=(V,U)\) therefore takes the full time-dependent area form to the same canonical rectangular cylinder. The integration in \(s\) is essential for regularity. Its angular derivatives are explicit and its second radial derivative requires only the first derivative of the true density. No second derivative of the elbow curvature is required. All regular seams have matching spatial two-jets.

Near the bottom \(U=u\), and \(V\) is the disk's radial area divided by \(2\pi\). Near the top \(U=u\), and \(M-V\) is the corresponding enclosed area measured from the curved pole. Use polar radius \(\sqrt{2V}\) or \(\sqrt{2(M-V)}\) in the canonical atlas. On the planar disk this is a constant multiple of the physical radius. At the true nose the meridian is an axial graph \(x=x_{\rm tip}+O(\rho^4)\), with the corresponding first and second derivative bounds, so the square root of twice the local radial area is a constant times \(\rho(1+O(\rho^6))\) with the corresponding derivatives. The radial transformations extend as regular \(C^2\) maps in Cartesian polar charts. This proves that \(P_t^{-1}P_0\) is a global \(C^2\) diffeomorphism. Its points are generally displaced in material coordinates.

## Preserving all five original material labels

In the canonical cylinder let \((V_i(t),U_i(t))=P_t(p_i)\). The five sites stay distinct and away from either pole. These paths are smooth in time since the time-dependent factors and the two scalar inverse equations are smooth at the sites. Choose smooth spatial cutoffs \(\eta_i\), identically one near site \(i\), with compact disjoint supports at each time and away from both poles. Such cutoffs can use a single positive radius smaller than a quarter of the minimum separation of the finitely many time-dependent sites, including their distances from the two ends. With the angular difference interpreted periodically define
\[
 H_t(V,U)=\sum_i \eta_i(t,V,U)
  \big[\dot V_i(t)\sin(U-U_i(t))-\dot U_i(t)(V-V_i(t))\big] .
\]
The vector field \((\partial_U H_t,-\partial_V H_t)\) is divergence free, is zero near both poles, and has exactly the two coordinates of the stipulated velocity at every site. Its flow \(K_t\) from time zero is an area-preserving cylinder diffeomorphism taking each \(P_0(p_i)\) to \(P_t(p_i)\). Consequently
\[
       T_t=P_t^{-1}K_tP_0
\]
has the asserted global regularity, area identity, and all five pointwise material matches, including at the same terminal time. The identity at time zero keeps the one original reference metric and diameter. This construction extends the explicit equal-total-area sphere to a pointwise determinant identity without prescribing any of the material tangent frames at the witnesses. The spectral and refinement requirements for a common full metric remain open.

## Numerical area registration and the remaining shape error

Run 47614341291, job 145970935839, evaluated the complete canonical area maps, their first material derivatives, and the five-site Hamiltonian flow on case 24. The two layouts had 4,160 and 12,584 points at each of three times. Every fixed witness recovered its intended physical position within \(8\times10^{-13}\). At times .1, .5, and 1 the held determinant deviations were below \(3.3\times10^{-14},4.9\times10^{-12},1.32\times10^{-10}\). Despite the two reciprocal eigenvalues, the held maximum full metric errors were respectively 118.8841, 271.1204, and 1066.2490. The particular numerical chart used a cumulative quintic taper which vanishes through multiple orders at the endpoints; the literal constant-neighborhood chart is the exact construction above.

A loop-index reuse in the first reporting script misidentified the material location of the peak. Run 47615239161, job 145973764062, read the stored actual eigenvalues directly and differentiated only the original small check sets and the real most strained point. The two true .1 peaks belong to the eccentric planar annulus, transferring into the plate or the outer roll. At .5 and 1 both peaks are on the curved terminal nose, near the upper angular witness. The independent held-tangent finite difference at these true peaks has relative discrepancy below \(7.7\times10^{-6}\). On the working layout a radial derivative discrepancy near .069 at \((s,u)=(8.2657859792,0)\) came from a .38172 error between the derivative of the interpolated angular density primitive and the independently evaluated physical density component. This identified the narrow eccentric translation transition as the source of the numerical differential discrepancy. The first run's tabulated determinants used the actual density rather than that approximate primitive derivative. The global theorem uses the true density integral. Script `r940_transport_the_actual_polar_sites_on_disjoint_angular_strips_while_retaining_exact_open_polar_charts_and_resolving_the_eccentric_rim_density.py` includes the true constant polar neighborhoods and 40 subintervals resolving each half-transition, and provides angular rather than circular supports for the five sites near a pole.

Artifact 15972328996, 7,356,234 bytes, SHA-256 `39a78bac92e2b2d0eda3bc0cdecccb7db5b28f3ea7488dba6304c55914b9ea15`, stores the full original and pulled-back tangent columns. The separate sparse audit is artifact 15972309081, 2,422 bytes, SHA-256 `b6821fd56db6030c1fc5f4bf0058ee42a350c67eeb79934a9a822010199ba5aa`. The exact obstruction to fixed-image refinement comes from [the actual limiting curvature distribution](R940-the-equal-area-rolling-spheres-have-a-detectable-intrinsic-curvature-change-and-two-broad-physical-shape-parameters-can-be-tested-against-it.md).
