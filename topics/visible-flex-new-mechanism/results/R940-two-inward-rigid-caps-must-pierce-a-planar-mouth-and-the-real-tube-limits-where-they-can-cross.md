# Two inward rigid caps must pierce a planar mouth, and reach limits where they can cross

Let two marked closed embedded poses share a connected carrier \(U\) up to an improper rigid motion. Suppose only two of its mouths, \(i,j\), are closed by independent proper rigid disk caps \(C_i,C_j\) at the two endpoints. At each of these two planar Jordan rims the carrier approaches from the bounded projected side. Write \(P_i\) for its plane, \(\Gamma_i\) for the actual rim and \(B_i\) for the **open** bounded plane disk. The tangent plane of the surface agrees with \(P_i\) at the rim; an open planar collar suffices, and equality of smooth endpoint jets gives the tangent condition at a rigid switch. Undo the common carrier motion at the second endpoint. The new caps then have images \(H_iC_i,H_jC_j\), where \(H_i,H_j\) are the respective plane reflections.

At one of these two real poses, at least one of the selected caps must meet the interior of at least one of the selected planar disks. All other parts of the closed surface may move freely. If the two poses have reach at least \(r\), the following conditions already make such a crossing impossible, and exclude the closed endpoint pair. Let \(a_i\) be the inradius of \(B_i\) and \(H_r(s)=s^2/[2(s+r)]\). Require, for the two ordered pairs,
\[
   a_i<(1+\sqrt3)r,\qquad
   \operatorname{dist}(\Gamma_j,P_i)>H_r(a_i).                       \tag{1}
\]
Here the planar disks are geometric tests and need not themselves occur as material in either pose.

For the [three-mouth saddle junction](R940-a-thick-three-mouth-saddle-junction-has-eight-pi-of-negative-curvature-and-a-planar-section-tests-all-three-rigid-caps.md), at \(r=.65\) **two** such rigid caps are impossible even if the initial diameter is unrestricted. This is separate from the [single-cap initial diameter obstruction](R940-even-one-rigid-cap-on-the-three-mouth-saddle-junction-forces-an-oversized-closed-initial-diameter.md).

## Nesting would reverse while the two volumes stayed fixed

The mod-two winding of \(C_i+H_iC_i\) is one on all of the carrier interior, and hence on \(\Gamma_j\). This last rim is disjoint from both cap images by the two actual embeddings. Interchanging \(i,j\) gives the second such assertion. The two closed planar disks themselves are disjoint: as proved by taking the last point on the common line of the two planes, each entire disk lies in a strict open half-space of the other's plane. [Individual index and plane-separation proof](R940-even-one-rigid-cap-on-the-three-mouth-saddle-junction-forces-an-oversized-closed-initial-diameter.md)

Suppose no cap met either open planar disk at either pose. Then \(\Sigma_i=C_i\cup\overline B_i\) is an embedded topological sphere with bounded interior \(E_i\); the union can have a tangency along its rim. The same applies to \(j\). At the first pose these two spheres are disjoint, and at the second pose \(H_i\Sigma_i,H_j\Sigma_j\) are also disjoint. There are no separate cap-to-rim exceptions here: the two actual caps and their rims are disjoint at each pose.

Modulo two, \(\Sigma_i+H_i\Sigma_i=C_i+H_iC_i\) because the two plane disks cancel. The index on \(\Gamma_j\) therefore says that exactly one of \(E_i,H_iE_i\) contains that whole rim. The analogous assertion holds about \(\Gamma_i\) and \(E_j,H_jE_j\). For two disjoint embedded topological spheres, if one interior contains a foot of the other sphere then it contains that whole sphere and its bounded interior. This is the Jordan separation theorem and connectedness; no smoothness across the auxiliary planar disk is needed. In either pose the two interiors cannot both contain the other's rim. Across the two poses the two index statements require two containments, hence exactly one in each pose, in opposite directions. The strict volume order at the first pose would be reversed at the second, although each individual volume is preserved by the actual plane reflection. This contradiction proves the required piercing.

## How far inside a true mouth the cap must go

Now work in either of the original closed embeddings, with its genuine signed distance \(s_\Sigma\). Suppose a surface foot \(p\) lies in \(B_i\), and choose any nearest rim foot \(q\in\Gamma_i\). Put \(d=|p-q|\). The open segment from \(q\) to \(p\) lies in \(B_i\). At \(x=q+t(p-q)/d\), \(0\le t\le d\), the true two-sided normal at \(q\) is perpendicular to \(P_i\). Its two centers have signed distances \(\pm r\); the signed-distance function is 1-Lipschitz. Hence
\[
 |s_\Sigma(x)|\le\min\{\sqrt{r^2+t^2}-r,\ d-t\}
                    \le H_r(d).
\]
The second term uses the actual foot \(p\). The maximum of the minimum occurs where the two bounds agree, giving the displayed rational expression. It is strictly less than \(r\) when \(d<(1+\sqrt3)r\).

Under this strict inequality the whole segment has a continuous unique nearest-foot projection onto the actual closed surface. It starts at \(q\) and immediately enters the carrier side, since the nearest projection has tangential derivative the identity at \(q\), and the segment points along the inward planar conormal. It cannot meet \(\Gamma_i\) again: the projection of a point in \(P_i\) to a rim foot could only lie on the perpendicular normal of that foot, hence the point would itself be on \(\Gamma_i\). Thus \(p\) cannot belong to \(C_i\). In particular **a cap cannot pierce its own mouth at rim depth less than \((1+\sqrt3)r\)**.

If instead \(p\) belongs to the other cap \(C_j\), the projected path must meet \(\Gamma_j\) before reaching its interior. At this meeting its distance from the segment in \(P_i\) is at most \(H_r(d)\). In fact, that meeting point is the orthogonal projection of a point of the segment onto \(P_j\), since the surface normal at \(\Gamma_j\) is perpendicular to \(P_j\). Thus \(\operatorname{dist}(\Gamma_j,P_i)\le H_r(d)\), and the planar segment's projection onto \(P_j\) must hit its real rim. Condition (1) rules out both self-piercings and both orders of mutual piercing at either pose. The rims are common hard data after the initial alignment throughout this endpoint calculation.

Consequently, among any collection of inward rigid caps whose individual mouth inradii are all strictly less than \((1+\sqrt3)r\), **each unordered pair** requires one of its two caps to pierce the other's planar opening at one endpoint. Each pair must pass at least one of the two cross-mouth distance tests. A hypothetical design with many shallow and well-separated mouths cannot meet this requirement by adding a single unrelated moving surface elsewhere.

## The measured mouths

The three hard lips of the junction have axial station \(u\ge2.26\) and true transverse norm \(<1.7242\); hence \(a_i<1.7242\). For any other lip its minimum distance to \(P_i\) is at least
\[
             1.5(2.26)-(\sqrt3/2)(1.7242)>1.8967 .
\]
At the actual certified \(r=.65\), \((1+\sqrt3)r>1.7758\) and \(H_r(1.7242)<.62608\). These strict margins prove (1) on the real junction. More generally the same obstruction applies there for every \(r\ge.63111\): the first threshold exceeds \(1.7242\), and the second distance test still has more than one unit of slack. Changes to the unused part of the carrier or the other caps do not affect this exclusion if the two selected rims, the connected inward sides, and their endpoint placements are retained.
