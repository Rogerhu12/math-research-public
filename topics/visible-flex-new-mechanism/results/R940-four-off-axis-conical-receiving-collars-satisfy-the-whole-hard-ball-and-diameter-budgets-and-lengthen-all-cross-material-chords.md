# Four off-axis conical receiving collars satisfy the hard rolling and diameter tests and price all cross-material chords

On the small \(q=.8352,\ H=2.0048\) Enneper reference, four actual open conical annuli fit the complete upper disk and lower lid at \(r=.4651\). They lie on one side of the two pieces. If a completed initial sphere connects those pieces through the central circle of such an annulus, its intrinsic distances between the upper disk and lower lid exceed all corresponding extrinsic chords in the entire prescribed association. Each of the four genuine radii also clears the separate curvature and separating-loop restriction \(a^2\ge r^2(1+\sin^2\gamma)\). The complete-separator diameter calculation below rules out filling these two sides within the proposed initial diameter.

## Initial surface and marked path comparison

Use orthonormal vectors \(e=(\cos22^\circ\cos36^\circ,\cos22^\circ\sin36^\circ,\sin22^\circ)\), \(f=(-\sin36^\circ,\cos36^\circ,0)\), \(g=e\times f\). Set \(c=2.678\), \(C=ce-.166 f+.601g\), \(\delta=.01\), and \(U(u)=f\cos u+g\sin u\). The literal open surface, including its boundary circles, is
\[
 Y(\sigma,u)=C+(a+\sigma\sin\gamma)U(u)-\sigma\cos\gamma\,e,\qquad
 N(u)=\cos\gamma\,U(u)+\sin\gamma\,e,\quad |\sigma|\le\delta .
\]
The arclength coordinate \(\sigma\) and the angle \(u\) give Gram matrix \({\rm diag}(1,(a+\sigma\sin\gamma)^2)\). Each surface is embedded. For two points \(Y,Y'\) the squared chord equals \((\sigma'-\sigma)^2+2a_\sigma a_{\sigma'}(1-\cos(u'-u))\), while \(|N(u)\cdot(Y'-Y)|=|\cos\gamma|a_{\sigma'}(1-\cos(u'-u))\). Thus \(a_\sigma\ge r|\cos\gamma|\) proves both ordered same-piece rolling inequalities directly, including the physical two-boundary strip.

If a material separator lies in \(e\cdot X\ge c'\), with material endpoints \(P,Q\) on opposite sides of the separator, then its intrinsic connecting distance satisfies
\[
 d(P,Q)^2\ \ge\ |P-Q|^2+4(c'-e\cdot P)_+(c'-e\cdot Q)_+ .
\]
If both projections are below \(c'\), every connecting material path crosses the plane and reflection of \(P\) in this plane gives the bound by the triangle inequality. If either is above the plane the additional term vanishes. For any desired chord \(b>|P-Q|\), it consequently suffices to choose
\[
 c'\ge\frac{e\cdot(P+Q)+\sqrt{(e\cdot(P-Q))^2+b^2-|P-Q|^2}}{2}.
\]
This test permits different initial and terminal poses. For the original two weakest axial marks against the corresponding opening points, the choice \(e=e_x\) gives the simpler sufficient threshold \(c'\ge q\sqrt H\). The full-disk test below uses a genuinely tilted plane.

Here \(c'=c-\delta\) works for the full annulus. Write \(P^*=P+2(c'-e\cdot P)e\) and \(P_t=U_{-t}F(e^{it}z)+H e_z\) using the pole-zero Enneper immersion \(F\). The difference \(|P^*-Q|^2-|P_t-Q|^2=(P^*-P_t)\cdot(P^*+P_t)-2(P^*-P_t)\cdot Q\) is affine in every static lower point \(Q\). Only the support of the whole lid is needed, at each actual upper radius, angle and phase \(0\le t\le\pi/2\).

For the true lid let \(g_L\) be the extent of a rounded quarter and \(r_s=.47005,\ \tau=.0001,\ \ell=.9426,\ d_0=.05,\ e_L=.0004\). The support-smoothed flat footprint lies in \(D_{\ell+.0001}+[0,d_0e_y]\). All its signed offsets with signed distance \(j r,\ j=0,\pm1\), are contained in
\[
  \big(D_{\ell+.0001}+[0,d_0e_y]\big)\times[-g_L-e_L,-g_L]
           + B_{r_s+jr+2\tau}.
\]
On the upper quarter of the true rolled rim, the signed meridian displacement from the circle with angle \(\theta\) has horizontal and vertical errors each at most \(\tau\). Indeed \(dl-r_s\,d\theta\ge0\) has total mass \(\tau\), and its integrals with the corresponding nonnegative sine and cosine factors bound the displacement errors from the start and from the end respectively. The reflected lower quarter and intervening vertical strip satisfy the same bound. The top annulus and bottom disk lie in the enclosure as well. Its support in direction \(v\) equals
\((\ell+.0001)|v_h|+(d_0v_y)_++\max(-g_Lv_z,-(g_L+e_L)v_z)+(r_s+jr+2\tau)|v|\).

Directed evaluation on the entire product of upper material radius, angle and time gives \(c'-e\cdot P>.76379,\ c'-\sup e\cdot Q>1.47254\) and
\[
              |P^*-Q|^2-|P_t-Q|^2>.00049070 .
\]
The adaptive verifier visited 6,391 boxes, accepted 3,196 leaves and covered exact normalized parameter volume one. Every lid point is included by its support bound in each box. This is a conditional initial-distance implication about any completion containing the separating annulus. The implication alone prescribes neither the intrinsic metric nor a completion.

## Signed rolling and diameter on the actual open collars

At \(\sigma=0\), each signed center circle lies in the plane through \(C+i r\sin\gamma\,e\), with radius \(a+i r\cos\gamma\). The minimum and maximum distances to a fixed signed hard point \(V\) use its axial coordinate and its radial distance from the circle axis. Replacing the latter distance \(b\) by \(b-(a+i r\cos\gamma)\) gives the minimum through the Pythagorean formula, and using the sum gives the maximum. Changing \(\sigma\) over the full strip moves each center by at most \(\delta\), with its normal unaltered. The verifier charges \(\delta\) to the relevant lower or upper bound. For the lower piece it uses the full convex enclosure above. For the upper piece it uses the actual \((p,u)\) position and unit normal over the complete disk. The six checks cover surface against either sphere, the reverse order, and both oppositely signed sphere centers. The diameter check includes all proposed inward balls of the strip against every inward hard ball. The original hard components inherit their own diameter \(<4.64964639\) from the existing whole-initial-body enclosure. The new collar against itself has diameter \(<4.6503936\) directly from its formula.

| \(a\) | \(\gamma\) | Margin \(a^2-r^2(1+\sin^2\gamma)\) at the center | Directed upper-disk leaves | Directed lower-lid leaves |
|---:|---:|---:|---:|---:|
| .60 | .65 | >.06445 | 93 | 27 |
| .63 | .55 | >.12148 | 99 | 38 |
| .59 | .45 | >.09085 | 116 | 46 |
| .62 | .72 | >.07402 | 96 | 26 |

Each of these eight covers has normalized area one and zero unresolved boxes. The orbital curvature test also holds at the smallest radius throughout each full \(|\sigma|\le.01\) strip. The maximum initial hard-plus-collar diameter is strictly below \(4.6503936\) for each choice. For \((a,\gamma)=(.55,.32)\) and \((.60,0)\), the enclosure leaves open boxes. The first exploratory \((.4721,.8)\) was separately certified against both hard pieces and all phase chords. The short equidistant loop on the decreasing side contracts inside an injectivity ball missing the two hard marks. This contradicts the separation class of the original ring, under the required reach alone. [Closed-surface shortening proof](R940-a-shortening-separating-collar-cannot-be-closed-between-two-distant-hard-pieces-under-the-required-normal-radius.md) The sample search that identified the plane used six initial poses and 47,158 material pairs. Only the original coaxial one was used for the full continuous certificate above.

Run 47655175539 supplies the complete original upper, lower and all-phase directed leaf covers. Run 47655446747 supplies the six changed radial settings and all their accepted or open leaves. Run 47654715625 supplies the finite search histories of the six initial poses. [One-sided source](../scripts/r940_certify_a_true_open_conical_side_collar_against_the_whole_initial_saddle_the_whole_static_lid_and_all_continuous_phase_chords.py) · [Changed radial settings](../scripts/r940_verify_larger_off_axis_receiving_circles_satisfying_the_minimum_radius_required_of_a_rotational_metric_orbit.py) · [Finite search](../scripts/r940_price_a_single_side_separating_circle_by_plane_reflection_and_test_its_two_complete_normal_center_circles_against_the_true_hard_caps.py)

## Complete-separator diameter

The four proposed circle separators force complete initial diameters greater than 4.8274, 4.7892, 4.7486 and 4.8525 in the table order. Thus none closes between the two indicated hard components within the proposed diameter budget 4.6503936. The directed tests above concern the hard pieces, the open collars, and the conditional intrinsic path lengths. [Whole-surface offset return proof](R940-a-separating-circle-with-two-lower-marks-forces-an-additional-diameter-cost-on-the-inward-and-outward-normal-parallels.md)

The [forced initial neck-point proof](R940-the-complete-static-lid-forces-a-free-surface-point-in-a-narrow-radial-window-and-two-short-intrinsic-chords-regardless-of-the-joining-annulus.md) uses only the hard material placements, the static lid and the required initial reach. It excludes a common one-ppm metric for every connecting annulus in this placement. The earlier single-piece and cross-piece ball inequalities remain valid.
