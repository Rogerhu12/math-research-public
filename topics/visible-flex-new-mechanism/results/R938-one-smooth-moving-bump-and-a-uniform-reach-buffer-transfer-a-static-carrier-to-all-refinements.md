# One smooth transported bump changes the volume moment of an otherwise sliding closed surface

**Proved transfer from a static solution, including a common marking for a refining sequence.** The unmarked carrier must already have the required global metric and geometric control. The construction applies to the registered relieved hairpin at both the full-shoulder polar cut and the moving spindle cut. It uses a single smooth perturbation. The middle annulus on either input remains to be constructed.

## Exact time dependence and a fixed metric

Let \(g\) be a fixed metric on the material sphere and \(\rho_t\), \(0\le t\le T=\pi/2\), its smooth angular isometries, extended by ordinary rotations in regular Cartesian pole charts. Let \(X_j\) be embedded \(C^2\) static surfaces on this same material. An exact solution is included by taking one index. Suppose their unmarked images \(S_j\) are centrally symmetric about the origin. On a fixed open disk \(V\) and its entire sweep the maps have the *same* registered physical patch \(P\):
\[
 X_j(\rho_t x)=A_tP(x)\qquad (x\in V,\ 0\le t\le T),
\]
where \(A_0=1\) and the \(A_t\) are continuous ambient isometries. Take a compact smaller disk \(K\Subset V\). The patch here is smooth and its outward unit normal has the same registration for every carrier. Add one nonnegative smooth normal graph supported in \(\operatorname{int}K\), positive on a smaller disk. Denote the modified patch by \(P_*\). The marks and their physical amplitude are chosen once.

On \(V\) put \(Y_{j,t}=A_tP_*\), elsewhere put \(Y_{j,t}=X_j\circ\rho_t\). The formulas agree on an open collar. They define a strongly \(C^2\)-continuous family in \(t\). Define \(g_*=P_*^*e\) on \(V\), \(g_*=g\) outside the mark, assuming \(P^*e=g\) on the original patch. These coincide on the overlap. The final target is chosen *after* fixing the mark. It is independent of \(j,t\); it need not have a global circle action. If \(X_j^*e=g\), then \(Y_{j,t}^*e=g_*\) at all times. More generally,
\[
 \sup_{t,x}\|Y_{j,t}^*e-g_*\|_{g_*}
 \le \sup_x\|X_j^*e-g\|_g .
\]
On the mark the left error is zero. Off it this is pullback by an isometry of the unmarked \(g\). The construction uses actual shifted values in the pole and belt charts. It introduces no time discretization error in this identity. [Single-static transfer](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md)

## A volume moment distinguishes the two endpoint images

Write \(\Omega_j\) for the bounded component inside \(S_j\), of volume \(V_j>0\) and centroid zero. Assume the mark is small enough for the normal graph to add precisely the outward lump \(C\) of volume \(v>0\), with centroid \(c\) in the initial pose. The reach argument below permits this uniformly. The whole bounded region in phase \(t\) is \(\Omega_j\cup A_t C\) up to measure zero. For any such region define its central second moment \(J(\Omega)=\int_\Omega |x-\bar x_\Omega|^2\,dx\). The parallel-axis identity gives
\[
 J(\Omega_j\cup A_t C)=J(\Omega_j)+J(C)+\frac{vV_j}{v+V_j}|A_t c|^2 .
\]
Thus \(|A_Tc|^2\ne|c|^2\) forces noncongruence under every translation and orthogonal map, including reflections. A zero infimum of the registered Hausdorff distance between two compact unlabelled endpoint images would be attained: translations in a minimizing sequence are bounded and \(O(3)\) is compact. Hence \(\delta_{\rm E}>0\) for every \(j\). This argument requires neither individual identifiable curvature singularities nor uniform bounds on higher derivatives of the unknown exterior. The unmarked image alone is identical in every phase.

For the [relieved shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md), the circular waist sector has \(9<\varrho<9.94,\ |\theta-\theta_*|<.09\), physical radius \(a=(2.56/\pi)\varrho>7.32\) and horizontal center \(b\) on the short symmetry axis. The short-axis point is at distance at most \(1.114\) from the origin, so \(|b|>6.20\). The radial direction through that point is collinear with \(b\). On the swept sector the material quarter shift acts by an ambient rotation about \(b\) through \(\Delta=T/\varrho\). Choose a starting waist point so the midpoint turning direction of its sweep differs from \(\theta_*\) by \(+.001\) radians. It has strict room since \(.001+\pi/(4\varrho)<.089<.09\). The negative shoulder supplies a full open swept neighborhood. For this starting point \(x\),
\[
 \big||A_Tx|^2-|x|^2\big|=4a|b|\sin(\Delta/2)\sin(.001)>.014 .
\]
The bound follows from \(\sin(\pi/(4\cdot9.94))>.0788,\ \sin(.001)>.000999\). The function \(|A_Ty|^2-|y|^2\) is affine in \(y\). Choose the material support and the bump height small enough that its values have the same sign throughout the lump. Its mean is the value at \(c\), of that same strict sign. A fixed smooth cutoff in tangent-plane or material coordinates suffices. Choose the support away from the four equatorial axial witnesses; the two endpoint chord lengths still give \(\delta_{\rm mat}>.7518\).

When the absolute pole height is at least \(1.14\), the mark also leaves **the exact diameter** unchanged. In \(|s|<.005\) the true waist bound and unit meridian speed give \(|X|\le1.114+.005\). The moved patch and lump can be held strictly inside \(B(1.14)\) for every phase. For a centrally symmetric compact \(S_j\) the diameter is twice its maximum radius. An antipodal pair at that maximum lies outside all marks, since the poles already reach \(1.14\). Both points are retained while no marked point exceeds the old maximum radius. This uses central symmetry only for the unmarked surface.

## A common mark can retain the full normal tube at every level

Assume all unmarked static carriers have reach at least \(r_1>r>0\). Choose \(K\Subset V'\Subset V\). The intrinsic distance, in the fixed physical patch, from \(K\) to \(\partial V'\) is bounded below by some \(\delta>0\). Every path from a mark to a point outside the moving \(V'\) traverses this buffer before leaving it. The reach–distance theorem then gives the following uniform lower bound for the *unperturbed spatial* chord across that buffer:
\[
 c_0=2r_1\sin\big(\min(\delta,\pi r_1)/(2r_1)\big)>0 .
\]
For a chord shorter than \(2r_1\), apply the theorem's upper bound \(2r_1\arcsin(|D_0|/(2r_1))\) on intrinsic distance. Longer chords already satisfy the claim. [Boissonnat, Lieutier and Wintraecken, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

Let the maximum position change be \(\mu\) and the maximum change of outward unit normal be \(\eta\). These depend only on the one physical mark. For an ordered pair with \(|D_0|\ge c_0\), the new chord \(D\) satisfies \(|D|\ge(1-2\mu/c_0)|D_0|\). The original normal-ball inequality gives explicitly
\[
 \frac{2|N_{\rm new}\cdot D|}{|D|^2}
 \ \le\ \frac{1/r_1+2\eta/c_0+4\mu/c_0^2}{(1-2\mu/c_0)^2}.
\]
All far pairs therefore pass the radius \(r\) for one sufficiently small nonzero marking. When an affected pair is shorter than \(c_0\), both labels lie in the copy of \(V'\) where the whole marked geometry is the same up to a rigid motion at every level and time. On its compact closure take any one unmarked representative. Small \(C^2\) changes there preserve the radius \(r\) bound for all such pairs. Indeed a failing sequence either has distinct limits, when the original bound is at most \(1/r_1\), or coalescent limits, when the second-order Taylor formula bounds the limit by the original absolute normal curvature, also at most \(1/r_1\). The identical local patches give uniformity in \(j,t\). The positive normal graph can be chosen inside the original embedded normal tube, so the modified surfaces are embeddings and the added region used above is on their exterior. Unaffected pairs preserve their original bound. Federer's ordered-pair formula now gives reach at least \(r\) for the *whole* marked family. [Federer, Theorem 4.18](https://doi.org/10.1007/S0002-9947-1959-0110078-1)

This proves uniform marking stability without requiring compactness of the second derivatives on the unknown outer annuli. It still needs the uniform unmarked reach reserve \(r_1-r>0\) or a separately proved clearance on all affected pairs. In particular for diameter at most \(2.42\) the protected pieces have only local \(.25\) certificates; an entire carrier with a uniform reach reserve above \(.242\) would suffice. A closure using one approximate spatial shoulder array pays its difference from the exact target on that shoulder as well. Reusing the array forever does not make a nonzero error converge to zero.

For a numerical delivery, select a single unmarked \(g\), a single material parametrization, the fixed patch and the final \(g_*\). At each refinement save an evaluable whole static position, certify or estimate the static relative metric error, the entire unmarked tube and the mark's uniform budget. Use the same formula \(Y_{j,t}\) to produce several different material meshes and report the spatial derivative and interpolation errors, including at both poles and all joins. A mesh file is a sampling of this \(C^2\) map; its flat faces do not themselves carry the smooth normal-tube certificate. A finite error plateau or a weak limit with only \(C^{1,1}\) regularity still leaves a gap to an exact \(C^2\) realization.
