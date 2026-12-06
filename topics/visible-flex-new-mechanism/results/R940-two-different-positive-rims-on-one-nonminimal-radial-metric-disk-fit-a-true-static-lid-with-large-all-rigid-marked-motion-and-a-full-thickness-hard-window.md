# Two positive-curvature rims on one nonminimal radial-metric disk fit a stationary lid with large marked motion

Take \(C=.40,\ d=.25,\ c_0=1\) in the [radial Gauss–Codazzi development](../scripts/r940_develop_a_radial_metric_disk_and_its_nonconstant_mean_curvature_second_harmonic_through_a_regular_positive_gaussian_curvature_circle.py). Two cuts past the first curvature sign change give hard component configurations with full continuous six-way cross rolling at radius one, an initial hard diameter below ten and an endpoint marked displacement greater than three after every rigid comparison. The target motion of the upper disk is exactly isometric on its complete original material domain. A later hard-point argument below proves that the stated initial and final placements cannot be joined by any such full common-metric motion. In particular the lower bound on marked displacement pays the required fraction if the complete initial diameter is at most ten.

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


## Changed static supports and two actual off-axis receiving annuli

Increase only the positive-\(y\) support distance of the static lower footprint to \(c_L=.56\) in the first configuration and .42 in the second. The opening and both upper disks retain the parameters in the first table. These two physical changes now give an unmarked endpoint diameter separation for any completion whose initial diameter is at most ten. They also allow explicit conical receiving annuli whose position forces longer initial material paths from every upper point to every lower point.

Let \(e=(0,\cos\theta,\sin\theta),\ f=(-1,0,0),\ g=(0,-\sin\theta,\cos\theta)\), \(C=he+yf+zg\) and \(U(u)=f\cos u+g\sin u\). On the strip \(|\sigma|\le.01\) use
\[
  Y=C+(b+\sigma\sin\gamma)U-\sigma\cos\gamma\,e,\quad
  N_Y=\cos\gamma\,U+\sin\gamma\,e .
\]

| Upper cut | \(c_L\) | \(\theta\) | \(h,y,z\) | \(b,\gamma\) |
|---|---:|---:|---|---|
| Shorter | .56 | \(22^\circ\) | \(5.59,\ .086,\ .459\) | \(1.09,\ .06\) |
| Full | .42 | \(32^\circ\) | \(5.486,\ .243,\ -.621\) | \(1.096,\ .0042\) |

Both full annuli satisfy \((b-.01|\sin\gamma|)^2>1+\sin^2\gamma\). Their ordinary two-sided same-piece rolling follows from the exact cone chord and normal identity in the [off-axis receiving collar proof](R940-four-off-axis-conical-receiving-collars-satisfy-the-whole-hard-ball-and-diameter-budgets-and-lengthen-all-cross-material-chords.md). The following directed bounds include the whole hard upper disk, the entire stationary lid and the finite-width indicated collar. The first upper/lower entry applies throughout the disk phase. The two receiving-annulus comparisons and the diameter upper bound concern the starting configuration.

| Directed bound | Shorter cut | Full cut |
|---|---:|---:|
| Six signed upper/lower tests, least margin at unit reach | >.067816 | >.048603 |
| Upper to receiving annulus, least of six signed margins | >.144473 | >.155597 |
| Static lid to receiving annulus, least of six signed margins | >.172414 | >.190606 |
| Upper/lower ordinary distance throughout the phase | >2.531870 | >2.493407 |
| Diameter of all three starting components and all their inward unit balls | <9.968873 | <9.972089 |
| Endpoint marked lower bound retained | >3.0734404 | >3.1146578 |

A lower signed point with offset \(j=0,\pm1\) is either on the flat bottom at height \(-2g_L-e_L-j\), or has horizontal radius at least \(a\) and height at most \(j\). The upper annulus gives the first radius directly. On each rounded rim \(w\ge r_s\sin\alpha\), hence \(h_{\rm support}+w+j\sin\alpha\ge\ell\). Also the loss of height is at least \(r_s(1-\cos\alpha)\) from the upper plane. These arguments include the short vertical and reflected lower portions. This gives an upper/lower comparison independent of the widened support. For the initial diameter, the exact maximum of the two distances of an upper center \(Z_h\) to \(0\) and \(c_Le_y\) retains the genuine azimuth in the enclosing lower capsule. The cap-to-collar tests use the minimum or maximum distance from the upper signed point to the actual signed circle, charging another .01 for its finite width. The outer cap-to-lid diameter is the controlling one in both cases. The smaller and larger computations tested 3,534,336 and 3,566,592 reflected material cells, with no unresolved signed tests. The lower cone calculation encloses the continuous circle in 1,024 directed angle intervals per case.

At the final time take the same actual pair on the negative and positive \(y\)-axes as before. For a completion with initial diameter at most ten its necessary radius \(r=D_0/10\) lies between .99 and one. The previous initial two-ball witnesses still belong to the enlarged hard set. Their earlier terminal lower bounds \(D_{\rm old}=9.92735,9.94863\) continue to hold at the required radius by nesting. The horizontal distance between the earlier inward-ball centers is at least \(b_0=3.96,3.985\) in the two cases, using the true upper axial radius, the lower support \(\ell+.035\), and \(|r\sin\alpha|\le1\). Enlarging the positive-\(y\) support increases this component by \(\Delta=.525,.385\) with no change in the vertical difference. Thus the new terminal diameter is at least
\[
 2r+\sqrt{(D_{\rm old}-2r)^2+2b_0\Delta+\Delta^2}.
\]
This expression is increasing in \(r\). Substitution of \(r=.99\) and squaring gives \(D_1>10.20155,10.14797\). Every completed pair with \(D_0\le10\) and the required reach consequently has \(\delta_E\ge(D_1-D_0)/2>.10077,.07398\) respectively. This uses a change in the actual endpoint diameters and is invariant under the entire rigid group.

### Every upper/lower material pair throughout the phase

Every point on the receiving strip lies beyond \(e\cdot x=h-.01\). If the middle circle separates the two hard pieces in a completion, every connecting material path crosses this plane. Let \(P_0\) be the initial upper point, \(P^*\) its reflection in that plane, and \(Q\) any actual lower material point. The initial intrinsic distance between those marks is at least \(|P^*-Q|\). The new verifier proves
\[
 \begin{array}{ll}
 |P^*-Q|^2-|P_t-Q|^2>.0005277 &\text{for the shorter cut},\\
 |P^*-Q|^2-|P_t-Q|^2>.00009124 &\text{for the full cut}
 \end{array}
\]
uniformly in \(P,Q,t\). For a fixed upper radius and \(u\), the initial and terminal local vectors use \(u\) and \(v=u+t\), with \(v\) reduced modulo \(\pi\) by the real half-turn symmetry. Expressing both physical vectors in the basis at \(u\) retains this dephasing exactly. The difference of squared distances is affine in \(Q\), so the entire lower component enters via the directional support of its enclosing capsule. Directed estimates for that support are valid for every lower material point and every phase.

Run 47657411198 stores eight reusable disk sectors. Each integer ball of scale \(10^{-7}\) encloses the actual unscaled position or normal on its entire radial cell at the central polar angle; \(P_{\max}\Delta u\) and \(B P_{\max}\Delta u\) give the additional world-coordinate charges. For positions expressed in a moving polar basis the verifier also pays the rotation of the horizontal position vector. Run 47657631230 uses all eight sectors on each of the changed lids and annuli. Run 47657807653 bounds the true phase comparison in \((P,u,v)\). Its shorter case visited 20,946 boxes and accepted 12,556 leaves; 4,061 leaves were wholly outside the admissible relation \(v=u+t\bmod\pi\). The full case visited 27,070 boxes and accepted 15,568 leaves, with 4,111 exterior leaves. Exact integer parameter volumes of 2,714,370,048 and 2,739,142,656 cells were accounted for, leaving zero open volume. These inequalities remove this specific short-path obstruction for a hypothetical sphere joined through the stated separator. They do not construct either joining annulus. [Certified coordinate source](../scripts/r940_save_the_validated_radial_disk_coordinates_and_local_normals_for_independent_one_sided_receiving_collar_and_full_phase_certificates.py) · [New complete signed checks](../scripts/r940_certify_two_widened_true_lids_and_two_complete_one_sided_receiving_annuli_against_each_entire_positive_exit_disk.py) · [Complete phase proof](../scripts/r940_enclose_every_continuous_material_phase_at_the_two_positive_exits_by_reflecting_beyond_the_off_axis_conical_throats_and_using_the_whole_lid_support.py)

## Complete-separator diameter

The forced return of the complete inward parallel past the exterior rolling balls gives initial diameter greater than 11.0040 and 10.9972 for the two proposed circle separators. This rules out closing either of these specific collars between the pieces within the diameter budget of ten. The hard components retain all pair comparisons and endpoint bounds derived above. [Whole-surface offset return proof](R940-a-separating-circle-with-two-lower-marks-forces-an-additional-diameter-cost-on-the-inward-and-outward-normal-parallels.md)

The [forced initial neck-point proof](R940-the-complete-static-lid-forces-a-free-surface-point-in-a-narrow-radial-window-and-two-short-intrinsic-chords-regardless-of-the-joining-annulus.md) uses only the hard material placements, the static lid and the required initial reach. It excludes a common one-ppm metric for every connecting annulus in this placement. The earlier single-piece and cross-piece ball inequalities remain valid.
