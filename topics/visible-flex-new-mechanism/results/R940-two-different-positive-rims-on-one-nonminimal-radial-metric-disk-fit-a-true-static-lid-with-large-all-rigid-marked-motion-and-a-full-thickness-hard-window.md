# Two positive-curvature rims on one nonminimal radial-metric disk fit a stationary lid with large marked motion

Take \(C=.40,\ d=.25,\ c_0=1\) in the [radial Gauss–Codazzi development](../scripts/r940_develop_a_radial_metric_disk_and_its_nonconstant_mean_curvature_second_harmonic_through_a_regular_positive_gaussian_curvature_circle.py). Two cuts past the first curvature sign change give hard component configurations with full continuous six-way cross rolling at radius one, an initial hard diameter below ten and an endpoint marked displacement greater than three after every rigid comparison. The target motion of the upper disk is exactly isometric on its complete original material domain. The separate task is to fill the annulus between the pieces with one metric and a complete moving tube. In particular the lower bound on marked displacement pays the required fraction if the complete initial diameter is at most ten.

For each row set \(\ell=a+.004,\ r_s=1.002,\ \tau=.0003,\ e_L=.001,\ c_L=.035,\ \delta=.0001\) for the opening, outer support radius, rolling-radius parameter, ramp, vertical strip, static support offset and support smoothing in the usual rounded lower lid. The lower top annulus is in \(z=0\). Let \(F,N\) be the developed upper disk with pole \(F(0)=0,\ N(0)=e_z\). Its actual starting map and upward normal are
\[
 X=(L F_x,L F_y,H-L F_z),\qquad \nu=(-N_x,-N_y,N_z).
\]
The physical movie on the disk is \(X_t(s,u)=U_{-t}X(s,u+t)\), \(0\le t\le\pi/2\). It leaves \(L^2(ds^2+P(s)^2du^2)\) exactly invariant. The lower material is fixed. The numbers below define the two physical cases independently.

| Upper cut \(s\) | Physical scale \(L\) | Pole height \(H\) | Opening \(a\) |
|---:|---:|---:|---:|
| 1.2402592404322312 | 2.5151701053012676 | 4.615744093951264 | 2.0060486146134133 |
| 1.25 | 2.5198036025709607 | 4.6029509614521595 | 2.006083777284908 |

| Certified quantity | Shorter cut | Full cut |
|---|---:|---:|
| Parameter blocks for the quadrant, with all reflections | 883,584 | 891,648 |
| Actual upper/lower six signed clearances at radius 1, minimum | >.0312530 | >.0119044 |
| Actual upper/lower ordinary separation for all phases | >2.495402 | >2.456708 |
| Upper bound for initial hard pieces and their inward unit balls | <9.956336 | <9.975922 |
| Lower bound for endpoint displacement after all \(O(3)\) maps and translations | >3.0734404 | >3.1146578 |
| Necessary reach \(D_0/10\) for a closed completion meeting the brief | >.9903097 | >.9924309 |
| Lower bound for terminal diameter at that necessary reach | >9.9273580 | >9.9486399 |
| Lower bound for terminal diameter if the closed terminal reach is at least 1 | >9.9371489 | >9.9563163 |

### Transport from the pole to the complete hard disk

Write \(Z=(dP/ds)^2,\ V=Z^{-1/2},\ w=(1-dP^2)^{-1/2}\). Use the directed scalar radial intervals of the [seven-disk enclosure](../scripts/r940_enclose_the_first_positive_curvature_exit_and_both_actual_principal_meridians_of_the_seven_variable_mean_disks.py). The unscaled shape operator is bounded by \(B=2.415662\) on the full disk. In the moving polar frame the \(P\)-derivative of the physical orthonormal frame has body angular velocity
\[
 \omega=(Vc\sin2u,\; Vwc\cos2u-VCw^3,\;0).
\]
At the pole the world frame equals \(U_u\). Both the upper geometry and its normals reflect in the two vertical coordinate planes. One quadrant therefore covers all signed horizontal radii and heights of the upper disk. The static estimates below hold in all horizontal bearings, including those changed by the extrinsic phase rotation.

Subintervals of the true variable \(P\) enclose \(Vc, VCw^3, Vwc,V\) throughout each step. The code freezes their ball midpoints and writes \(\omega_0\) for the resulting angular velocity. If the step is \(h\) and \(\eta\) bounds \(|\omega-\omega_0|\), a unit Cayley increment of rotation angle \(4\arctan(h|\omega_0|/4)\) incurs angular error at most \(h\eta+(h|\omega_0|)^3/48\). The first term is the integrated velocity difference for the bi-invariant rotation distance. The second follows from \(0\le x-\arctan x\le x^3/3\). At each left endpoint an angle error \(\alpha\) bounds the error of every unit frame column by \(\alpha\). The position update using \(hV_0\) times the computed first frame column then adds error at most \(h(|V-V_0|+V_{\max}(\alpha+h(|\omega_0|+\eta)))\). The true \((0,.001)\) pole block uses the regular scalar Volterra bounds before any division by \(P\). The last radial block extends beyond the required \(s\), with its entire width charged.

For an angular bin with half-width \(\Delta u\) and the same radial block, the physical position error is increased by \(L(hV_{\max}+P_{\max}\Delta u)\). The unit normal error increases by \(B(hV_{\max}+P_{\max}\Delta u)\). These bounds use the actual angular length element \(P\,du\). Maximum total positional and normal radii were .01183 and .00864 for the first cut, and .01197 and .00872 for the second. Each directed check retains the signed radius penalty appropriate to the involved normal. All sixteen angular subjobs finished with zero unresolved blocks.

### Static lid and complete signed tests

For the coaxial comparison lid the outer rim in any radial half-plane is the outward semicircle centered at \((\ell,-r_s)\), with a top annulus and bottom disk. A signed center offset by \(j=0,\pm1\) changes its radius to \(r_s+j\). Clipping to the outward half-plane is important when evaluating its distance. Actual ramp arclength in excess of \(r_s\,d\theta\) has mass \(\tau\) on a quarter. Its sine and cosine moments each contribute at most \(\tau\). The true eccentric planar support and its tangential derivative move the reference radial point by at most \(c_L+\delta\). Indeed the smoothed positive-part support differs from \(\max(0,c_L\sin u)\) by at most \(\delta\) and its derivative with respect to the argument is between zero and one. These comparisons bound the Hausdorff error of the full signed set from the ideal coaxial set by \(c_L+\delta+2\tau+e_L\). They include both planar faces. The verifier deducts this amount from all six directed separations.

For the diameter, each lower inward unit center is enclosed in
\[
 \big(D_{\ell+\delta+r_s-1+\tau}+[0,c_L e_y]\big)
    \times[-2(r_s+\tau)-e_L+1,-1].
\]
The known upper inward centers fit an axial sphere of radius less than four, and the two most widely separated lower centers have distance less than eight. Taking the support of the displayed enclosure against the upper centers bounds every cross-component inward-ball diameter as recorded. Since every hard surface point belongs to its inward unit ball, the same bound covers the physical hard sets. The diameter of any additional connecting surface still needs to be included.

### Four moving marks, the stationary lid and the terminal diameter

Let the two upper axis elevations relative to \(H\) be \(h_1>h_2\), their horizontal radii \(b_1,b_2>0\), \(A=h_1-h_2\), and \(b=\min(b_1,b_2)\). At the terminal time the four upper marks exchange elevations. For any orthogonal comparison put \(v=Q^Te_z,\ c=v_z\). The range of the four signed vertical discrepancies gives \(2E\ge A(1+c)+b\sqrt{1-c^2}\). Thus \(E\ge A\) whenever \(c\ge (A^2-b^2)/(A^2+b^2)\). On the remaining interval a high terminal mark and the true stationary outer ring at height \(-g_L\) give
\[
 2E\ge (H+g_L)(1-c)+h_1-c h_2+(\ell+g_L)\sqrt{1-c^2}.
\]
This is concave in \(c\). At the two bounding values its half exceeds \(A\) by at least .55185 for the first cut and .49012 for the second. Range comparisons eliminate translations and allow improper orthogonal alignments. The reader can recompute \(g_L\) from the true ramp moments. The full cut reuses the earlier directed meridian endpoints. The shorter cut integrates just those two meridians to its own real boundary.

An initial high upper mark and an opposing fixed point on the lower bottom disk give \(8r\ge|d-rv|\) for \(r=D_0/10\), with \(d\) their chord and \(v\) their normal difference. Solving that quadratic yields the necessary radii in the table. At the terminal time the high mark is on the negative \(y\)-axis. The static bottom disk supplies the point at \(y=\ell+c_L,\ z=-2g_L-e_L\). The two inward-ball centers and their radii yield both terminal diameter estimates in the table. At the recorded lower support width these numerical intervals by themselves do not separate the diameters of two completed ends.

The finite search compared 28 configurations from seven independent physical disk fields, two positive-curvature exits and both vertical reflections. Job 146101762206 in run 47655791574 returned the two positive configurations in artifact 15990500956, 9,507 bytes, SHA256 4e561eb462e1ce6cb5f7a86b8b7606a64b740c1f06ea1435e5deaca73fb4c825. The eight angular subjobs per case in run 47656313656 supplied the directed continuous hard covers. Run 47656599635, job 146104350243, supplied the two independent marked and terminal-diameter certificates in artifact 15990945684, 1,102 bytes, SHA256 c3cda150171219eec5494e240f80408c20dbd90340ec9ca558540b5b79f94da1. The same-disk two-sided internal tube and the construction of the remaining closed bridge are separate requirements. [Physical search](../scripts/r940_fit_a_true_static_rounded_lid_and_the_full_rotation_quotient_to_seven_new_radial_metric_disks_past_their_first_zero_of_gaussian_curvature.py) · [Full disk and lid verifier](../scripts/r940_certify_the_entire_two_physical_positive_rim_disks_against_their_static_lids_from_an_enclosed_radial_rotation_transport.py) · [Marked and endpoint verifier](../scripts/r940_certify_the_full_rigid_quotient_marked_motion_and_the_required_radius_of_two_new_positive_exit_disks_and_true_fixed_lids.py)
