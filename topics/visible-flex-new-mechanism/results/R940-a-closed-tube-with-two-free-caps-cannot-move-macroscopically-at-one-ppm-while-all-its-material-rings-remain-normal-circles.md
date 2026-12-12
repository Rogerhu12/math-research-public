# A full registered normal-circle tube with two free caps cannot move macroscopically at one ppm

Use the initial [travelling-twist sphere](R940-one-thick-moving-sphere-keeps-both-pointwise-principal-curvatures-and-all-small-pointed-intrinsic-and-embedded-ball-laws.md). Its initial diameter exceeds 2.54904478 by a certified pair of genuine spatial material points. Suppose an arbitrary other closed embedded section has reach at least \(D_0/10\) and both squared first forms are within \(10^{-6}\) of the same positive material metric. Impose the following single geometric restriction on its annular part. For every original full tube ring \(s=\mathrm{const}\), its marked image is a single circle normal to a regular moving spatial axis. Allow the whole axis, its bending planes and speed, the radius and the material angle around every ring to vary. Allow both end caps to be replaced with arbitrary regular caps.

Under these hypotheses one rigid alignment moves every registered tube point by less than **.002992** and every point of the two free caps by less than **.736992**. The required material displacement exceeds \(.30D_0>.76471\), so the complete class fails this requirement. This applies to any candidate with such a registered circular foliation, not only to a choice of the same two polar witnesses. Changing which material loops are physically circular leaves this hypothesis.

## Recovering a common frame without any prescribed end jet

The argument works for an old tube of constant radius \(r=.276\) on a unit-speed spatial curve of length \(4\le L\le4.4\), with \(|\kappa_0|\le1/.553\) and total absolute rotation of its old material normal frame \(\int|\tau_0|ds\le2.35\). The indicated sphere has these properties, with total absolute frame rotation \(2(.024+1.15)\). Assume the new axis and section coordinates have sufficient spatial regularity to differentiate meridians of fixed Bishop angle twice. Ordinary \(C^3\) regular axes and \(C^2\) radii and angle clocks suffice. The proof only considers two sections and uses no temporal derivative.

Write \(\alpha=\sqrt{(1-e)/(1+e)},\ \beta=1/\alpha,\ e=10^{-6}\). The new material metric lies between \(\alpha^2G_0\) and \(\beta^2G_0\). The image of each old angular curve winds once, and after fixing orientation its angular coordinate \(\varphi\) is increasing. Its circumference gives \(r\alpha\le r_1(s)\le r\beta\). Along the new axis write \(v=|C_1'|\) and \(\boldsymbol\kappa\) for its curvature per unit arclength. In a Bishop frame hold a normal-plane unit direction \(u\) and its opposite fixed. Put
\[
 V_\pm=v(1\mp r_1\boldsymbol\kappa\cdot u),\qquad
 S_\pm^2=V_\pm^2+(r_1')^2 .
\]
The longitudinal Schur complement, the minimum of \(G(\partial_s+c\partial_\theta,\partial_s+c\partial_\theta)\), is \(S^2\) at either foot. For the old material angle \(\theta\) of that foot its old counterpart is \(J_0^2=(1-r\boldsymbol\kappa_0\cdot u_0)^2\). Thus \(\alpha J_0\le S\le\beta J_0\). In particular \(m=\alpha(1-r/.553)\le S\le M=\beta(1+r/.553)\). We may use \(R=.25<D_0/10\).

Let \(\Delta r=r(\beta-\alpha)\). The mean value theorem gives one station with \(|r_1'|\le\Delta r/L\). At that station \(V\) cannot vanish at any angle by the lower bound \(m\), and \(V=v>0\) in a direction perpendicular to \(\boldsymbol\kappa\). Hence it is positive on the entire circle. Proceed in either direction up to a possible first zero at any station and angle. On this open positive branch set \(\chi_\pm=\arctan(r_1'/V_\pm)\). The meridian unit tangent is \(\cos\chi_\pm T+\sin\chi_\pm(\pm u)\). Projecting its derivative onto its actual surface normal and using reach gives
\[
 |\chi_\pm'\pm v\boldsymbol\kappa\cdot u|\le S_\pm/R.
\]
The mean \(\chi=(\chi_++\chi_-)/2\) satisfies \(|\chi'|\le M/R\). Since both angles have the same sign, \(m|\sin\chi|\le|r_1'|\le M|\sin\chi|\). At the initial mean-value station, \(|\chi|\le\chi_*=\arcsin(\Delta r/(Lm))\). To reach a larger \(|\chi|\), the last \((|\chi|-\chi_*)R/M\) of travel from that station has one sign and contributes at least \((mR/M)(\cos\chi_*-\cos|\chi|)\) to the radius change. Consequently
\[
 (r_1')^2\le U=2M^2\left(1-\cos\chi_*+\frac{M\Delta r}{mR}\right)
 <.000029701 .
\]
The estimate is uniform over all directions and contradicts a first zero, which would require \(|r_1'|\ge m\). In particular \(V\ge v_*=\sqrt{m^2-U}>.500874\) everywhere.

## The full angular support bounds speed, bending and frame rotation

Set \(J_+=1+r/.553\). Since \(S-V=(r_1')^2/(S+V)\), every material angle satisfies
\[
 |V-J_0|\le (\beta-1)J_+ +U/(m+v_*)=:b_0.
\]
The angular length bounds give \(|\varphi_\theta-1|\le d_\theta=\beta/\alpha-1\). On the circle, after subtracting the phase at angle zero, the difference from the identity angle has absolute value at most \(\pi d_\theta\), by integrating along the shorter of the two arcs. Express both curvature vectors in their respective material frames at angle zero. Put \(P=r_1v\boldsymbol\kappa\), \(P_0=r\boldsymbol\kappa_0\). The range of the true function \(v-P\cdot u\) gives \(|P|\le(M-v_*)/2\). For every \(\theta\) the preceding comparisons imply
\[
 |(v-1)-(P-P_0)\cdot(\cos\theta,\sin\theta)|
 \le b_0+\tfrac12(M-v_*)\pi d_\theta=:b .
\]
The supremum over the full circle is exactly \(|v-1|+|P-P_0|\). The directed bound is \(b<.000034283\).

In the old orthonormal longitudinal direction \((\partial_s-\tau_0\partial_\theta)/J_0\) and the unit angular direction \(\partial_\theta/r\), the mixed coefficient of the new metric has absolute value at most \((\beta^2-\alpha^2)/2\). Thus the twist \(\omega=\varphi_s(s,0)\) of the new zero-angle material frame obeys
\[
 |\omega-\tau_0|\le d_\theta|\tau_0|+
 \frac{(\beta^2-\alpha^2)J_+}{2r\alpha^2}.
\]
The vector difference of the two bending coefficients per material length has magnitude at most \(b/(r\alpha)+(\beta-1)/.553\). Align one full frame and center at one end by a single spatial isometry. Variation of constants for the two orthogonal frame equations bounds their operator-norm distance by the integral of these bending and twist errors, below .000607. Another integration bounds the center difference by \(L(b+.000607)<.002822\). Adding the radius, frame and angular discrepancies gives the stated .002992 on every ring.

## The two unconstrained caps

In the given initial cap, the central pole mark is within intrinsic distance .432 of every rim point. Its spatial distance from the rim center is at most .2706. Indeed the true meridional arc has length \(.2704\pi/2+.0002\) and the remaining flat radius is at most \(.276-.2704\). Denote the already aligned tube error by \(d_T\). Every point of the initial rim circle is within Euclidean distance \(.432\beta+d_T\) of the **new** pole mark. Averaging the squares around this exact initial circle bounds the distance of the new mark to its old rim center by \(\sqrt{(.432\beta+d_T)^2-r^2}\). The pole's displacement is therefore less than .606817.

Each remaining old cap label lies on a meridional path of length less than .432 from the rim to the pole, including the flat disk. If it is within .367 along this path from the rim, its displacement is at most \(d_T+(1+\beta)(.367)<.736992\). Otherwise it is within \(.432-.367\) of the pole. This gives displacement less than .736817 using the same path at the two times. These comparisons allow all new paths to pass through any part of the closed surface.

The initial diameter lower bound uses the positive pole and a point on the outer side of the opposite bend near material station .855. Both coordinates are enclosed from the actual initial spatial frame and its true integrated center, including the documented frame and position errors. [Directed constants and the actual diameter comparison](../scripts/r940_bound_every_registered_material_point_of_a_variable_radius_spatial_tube_with_two_completely_free_caps.js).
