# Twisting the inward core before rounding preserves two finite geometries, but their new material paths remain too short

The seven new objects below differ from the previous [twelve physical ambient deformations](2026-12-06-twelve-large-ambient-twists-and-vertical-quadrupoles-are-real-embedded-changes-but-their-lower-fans-exceed-the-curvature-budget.md). The height twist is applied to the **inward core**, and the exposed boundary is then rebuilt at distance \(R=.47\) using the new actual normals. In particular a normal fan is again an actual circular arc; it is not the image of an old physical circle under the twist.

Two amplitudes pass both new finite layouts and all six finite ordered-ball tests. They nevertheless cannot have the required common metric with the prescribed original terminal hard pose. An explicit short path on each **new initial surface** proves this last assertion. Neither statement is a complete solution of the topic.

## New core, ordinary parallel faces, and true circular fans

Use the smaller complete reference \(q=.8352,\ H=2.0048,\ a=.9416,\ R=.47,\ r_s=.47005\), with the raised floor \((.55,.50,.16)\). Set
\[
 b(t)=
 \begin{cases}256t^4(1-t)^4,&0<t<1,\\0,&\text{otherwise},\end{cases}
 \qquad
 \Phi_\alpha(x,y,z)=\bigl(\operatorname{Rot}_{\alpha b(z/1.20)}(x,y),z\bigr).
\]
This is a global \(C^3\) diffeomorphism with determinant one. Its inverse replaces \(\alpha\) by \(-\alpha\). The entire upper core is above the cutoff; its lowest boundary height is
\[
 H-q^2-R(1-q^2)/(1+q^2)>1.22>1.20.
\]
Thus the complete hard upper disk and the upper fan are unchanged.

The old floor is the radial graph \(z=f(\rho)\). The image of the full radial graph is preserved by \(\Phi_\alpha\), but its nonround domain and its boundary are changed. The vertical core wall becomes a genuinely different wall. At the small round inner edge the twist changes its angular parameter by a constant. Consequently the unchanged quarter has the same geometric interface after this angular relabelling; this calculation does not supply a complete \(C^2\) material sewing.

For each new core third jet \(C\), the driver differentiates its oriented unit normal through order two and forms the actual parallel field \(C+RN\). Its eigenvalues are checked against
\[
 \kappa_i^{\rm phys}=\frac{\kappa_i^{\rm core}}{1-R\kappa_i^{\rm core}}.
\]
Both endpoint normals of each fan come from these actual incident surfaces. The third derivative of its edge is retained when constructing all six position derivatives. The circular principal curvature is exactly \(-1/R\); the other one is the edge normal curvature divided by its normal-offset factor. Both fan angles must stay below \(\pi\), and every factor must be positive. A large formal parallel field after a focal crossing is explicitly rejected.

The new parent floor and wall third jets are computed once on new labels and retained. The unchanged original quarter image is restored from artifact 15986006914. No field from the twelve old physical-twist candidates is recomputed, and no old PDE or intrinsic fit is repeated.

## Actual finite results

Run **47650386621**, job **146084835267**, evaluates seven core twists. Its first layout has 21,742 points: 3,725 each on the upper fan, wall and lower fan, 5,811 on the floor, and the retained 4,756-point quarter image. The independent layout has 73,616 points, including 15,337 on each fan and wall and 22,849 on the new floor. Only candidates passing the first geometric gates enter that second layout.

| Core yaw amplitude \(\alpha\) | First-layout maximum \(|\kappa|\) | Actual obstruction or continuation |
|---:|---:|---|
| .2 | 2.127659574468099 | Passes all first and independent finite gates |
| .4 | 2.127659574468099 | Passes all first and independent finite gates |
| .6 | 2.578415370162249 | Positive wall curvature exceeds the budget |
| .8 | 5.355897514014897 | Positive wall curvature exceeds the budget |
| 1.2 | 1083.303530619551 | Wall normal-offset factor becomes negative |
| 1.6 | 233.917563818917 | Wall normal-offset factor becomes negative |
| 2.4 | 255.617718092590 | Wall and lower-fan normal-offset factors become negative |

The finite testing radius is .4651. At \(\alpha=.2,.4\), the independent maximum curvature is \(2.127659574468118\), below \(1/.4651\). The wall positive curvature is at most .721342 and 1.373157 respectively. Both actual lower fans retain maximum absolute curvature \(1/.47\); their positive principal curvature is at most 1.997269 on this layout. The independent ordinary offset-identity relative errors are below \(1.15\,10^{-12}\).

The three explicit outer junctions agree in position and both angular derivatives to \(1.22\,10^{-11}\). This is a check of the rebuilt geometric interfaces, not a full transverse \(C^2\) matching.

All six finite ordered-ball margins are nonnegative up to roundoff of \(5.56\,10^{-16}\). The lower comparison uses the same radial envelope of true lower meridian samples, so it includes the azimuthal envelope, but is still not a continuous meridian certificate. The maximum finite inside-ball diameter expression is 4.646172505992526 on the first layout and **4.646362418391712** on the independent layout. These expressions are not asserted to bound the complete unsampled initial diameter. The calculation has not proved the new continuous global tube.

Elapsed scientific-driver time, including archive restoration and output, is 113.690056487 seconds. No denser geometric certificate is needed for the conclusion below, which already rejects the two retained bodies as initial metrics for the original terminal pose.

## A true short material path on each new initial body

This argument changes the initial surface; it does not reuse its old metric by assumption.

Let
\[
 p=q-q^3/3,\quad n=\frac{2q}{1+q^2},\quad
 \rho_w=q-Rn-q^3/3.
\]
The old weak-axis core wall has constant radius \(\rho_w\). Its upper and lower heights are \(z_T\) and \(z_B=f(\rho_w)\). We have \(z_T>1.20\) and \(z_B>.60\). For the latter, the exact reflected-quarter plateau formula gives the stronger \(z_B>1.01\); the endpoint shifts are bounded by the same \(10^{-4}\) ramp allowances as in the original path proof.

At this axis the core boundary angular derivative is purely angular, and its height derivative in that direction vanishes. After the twist, the wall normal is still the radial unit vector at the rotated bearing. Hence its actual physical weak meridian is exactly
\[
 X_\alpha(z)=\bigl((\rho_w+R)e_{\pi/2+\theta(z)},z\bigr),
 \qquad \theta(z)=\alpha b(z/1.20).
\]
The cutoff profile is monotone between \(z_B\) and \(z_T\). Its total angular variation is \(|\theta(z_B)|\le|\alpha|\). The elementary inequality \(\sqrt{1+x^2}\le1+|x|\) gives
\[
 \operatorname{length}(X_\alpha)
 \le(z_T-z_B)+(\rho_w+R)|\alpha|.
\]

The upper fan is unchanged. The new lower fan at this axis is the rotation of the old normal-plane circular arc through angle \(\theta(z_B)\), so it has exactly the old length. Continue along the unchanged radial floor and reflected quarter at this bearing. This path is present in the new floor domain: the old simple core boundary surrounds the disk of radius \(\rho_w\), since
\[
 |((q+Rn)\cos u,(q-Rn)\sin u)+(-B\cos3u,B\sin3u)|
 \ge q-Rn-B=\rho_w,\quad B=q^3/3.
\]
A radius-dependent rotation preserves that contained disk. The remaining quarter is rotational. Finally follow the true fixed opening circle back to the original weak-axis hole mark; this costs at most \(a|\alpha|\).

The original true weak route has length below 1.614, as proved in the [material-path result](../results/R940-a-short-weak-meridian-excludes-the-prescribed-terminal-pose-on-both-complete-raised-enneper-reference-spheres.md). Therefore each new body has a path between the same hard upper and fixed lower labels of length
\[
 L_\alpha<1.614+(\rho_w+R+a)|\alpha|
             <1.614+1.6|\alpha|.
\]
For the two retained amplitudes this yields \(L_{.2}<1.934\) and \(L_{.4}<2.254\). The prescribed original terminal chord between these labels is
\[
 \sqrt{(a-p)^2+(H+q^2)^2}>2.719.
\]
A common squared metric within one part per million would compare the two lengths by less than 1.000002. Both inequalities are impossible. The argument also has ample strict room for sufficiently small fixed geometric sewing or smoothing that preserves the indicated hard labels and route.

Thus these two genuine finite geometries are useful evidence that **core-first rounding removes the former circular-fan failure**, but they still give the wrong initial material distances for that terminal motion. Repeating the old intrinsic fit or certifying their entire new tube would not remove this proven obstruction. A physically different upper trajectory or a different initial core that changes this path is needed.

## Reproducible inputs

- [Driver](../scripts/r940_twist_the_complete_smaller_inward_core_before_rebuilding_its_true_parallel_surface_and_both_circular_normal_fans.py): commit f9626ff8b77f9b790f2e904c45a63d5866c8a05d, blob 893cb5142ea26cb5f2d60ce9dbb93d0aac23ee04, SHA256 a9b5141009fb4172d81436793bf8c9716549c7e4ff0535131555762d6b935fbd.
- [New configuration](../computations/20261206-twist-the-actual-inward-core-before-rounding-seven-new-initial-bodies.json): commit 49ec9b20d36fb682ebec617532c662603d2ed2f3, blob cb2d907da58466212f471f3e7d8dccc18ee712bf.
- [Workflow](../../../.github/workflows/r940-seven-new-core-first-yaws-and-their-rebuilt-circular-normal-fans.yml): commit eaafb3a5a361ea95bd3b59f796728ff27465cc16; unique trigger 2f358225b6601a258776d4a82a3eb1e932f73bef.
- Artifact **15987574720**, **61,868,255 bytes**, SHA256 **49d0998474ff1f9a03961bdd808dd9644c8e0bbd8178e6ee6d2bed8bb73617bd**. It retains each new ordinary and fan field, the original new core third jets, all labels and normals, the two independent fields, configuration, and receipts.
