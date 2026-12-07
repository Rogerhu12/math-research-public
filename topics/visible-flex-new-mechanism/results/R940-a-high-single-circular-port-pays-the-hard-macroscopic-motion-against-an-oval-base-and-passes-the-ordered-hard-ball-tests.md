# One high circular actuator against a fixed oval base

Take the unit rolling radius as the design unit. The outer interface has radius \(b=371/100\) in the plane \(z=h=203/200\). The inner material disk has radius \(a=37/20\), center at height \(H=h+13/4\), and upward outward normal \(n=(180/181,0,19/181)\). Write \(S e_z=n\), taking \(S\) to be the rotation about the \(y\)-axis. At phase \(\gamma\) the upper rigid material is
\[
H e_z+R_\gamma S R_{-\gamma}(x,y,0),\quad x^2+y^2\le a^2 .
\]
The phase goes from zero to \(\pi-\eta\), \(\cos\eta=49/50\). The entire lower base is stationary. This uses one moving port. In the previous reflected double, high points and compulsory turns from the low lips imposed incompatible restrictions.

For definiteness take a centrally and horizontally reflection-symmetric convex core of half-height \(1/100\) whose flat top and bottom faces are ellipses of unequal semiaxes \(3.87,3.73\), with horizontal radius everywhere at most \(3.91\). One smooth choice is the sublevel
\[
(z/.01)^2+\psi((x/3.87)^2+(y/3.73)^2)\le1,
\quad
\psi(v)=\frac{\int_1^{v}(v-s)e^{-1/(s-1)}\,ds}
{\int_1^{v_*}(v_*-s)e^{-1/(s-1)}\,ds},\quad v_*=(3.91/3.87)^2
\]
on \(v>1\), with \(\psi=0\) to the left. Take its outer parallel body at distance \(201/200\). Retain the entire boundary except the open circle of radius \(b\) on its upper horizontal face. The exposed curved sides have positive horizontal radial normal component and start at horizontal radius at least \(3.73\). Both original planar ellipses and the circular top interface are exact.

## Displacement after every Euclidean alignment

At a proper world alignment of rotation angle \(\alpha\), the antipodal pairs on the stationary horizontal circle force maximum error at least \(2b\sin(\alpha/2)\). Indeed a circle plane always contains a unit vector perpendicular to the rotation axis. Translation disappears upon subtracting opposite marks. If \(\varphi\) is the true relative rotation at the high material disk, its corresponding lower bound is \(2a\sin(\max(0,\varphi-\alpha)/2)\) by the rotation-angle triangle inequality. Here
\[
C=\cos(\varphi/2)=1-(1-19/181)(1+\cos\eta)/2.
\]
Minimizing the maximum gives \(2ab\sqrt{1-C^2}/\sqrt{a^2+b^2+2abC}>3.1494\).

Every improper alignment is \(U J\), where \(U\) is proper and \(J\) reflects the third coordinate. The lower fixed horizontal circle still gives \(2b\sin(\alpha/2)\). Its center and the high disk center remain at vertical separation \(d=13/4+2h\), giving error at least \(d\cos(\alpha/2)\). Thus every improper alignment has error at least \(2bd/\sqrt{4b^2+d^2}>4.302\). The displacements are in the same physical units as the ball radius. These hard pieces already ensure the required material amplitude for any completion whose true initial diameter is at most ten.

If the rigid upper disk (including its flat collar) and the fixed bottom ellipse are identifiable maximal planar components, the angle between the normal of the former and the major-axis line of the latter is an unmarked invariant. Its absolute cosine changes from \(180/181\) to \((180/181)(49/50)\). This distinguishes the two complete images at the same material phase. A prospective free connector must preserve that identification; its image has not been inferred from the hard components alone.

## All hard normal balls and the initial diameter budget

For a sign \(\sigma=\pm1\) and \(x\in[-a,a]\), a signed unit normal center of the high disk has height \(H-sx+\sigma c\) and horizontal norm bounded by \(\sqrt{a^2+1-(sx-\sigma c)^2}\), where \(s=180/181,c=19/181\). Every opposite base center outside the bottom flat face has horizontal norm at least \(b\) and height at most \(h-\sigma\). The bottom flat face is tested directly at height \(-h+\sigma\). The sign tests use the full closed set of disk points and all rotations, since the bounds on the oval base hold for every azimuth. Each distinct hard component's opposite signed centers are at distance **greater than \(43/20\)**. Same-component reach follows from the convex parallel-body construction or flatness. Ordinary open balls are clear as a consequence of opposite-center separation.

The true unit interior balls required by all the hard pieces have union diameter **less than \(199/20=9.95\)**. For the base, all their centers lie within horizontal radius \(3.915\) and absolute height \(0.015\). The mixed comparison uses the full high negative-center formula against this bounding cylinder. The radius-one balls themselves contain every hard point. The upper bound measures the required interior balls; extra free material and its interior balls must still be included to bound the completed initial diameter.

## Continued tangent diagnostic

Any rotational annulus joining these circles in unit orthogonal radial coordinates requires meridian length at least \(\sqrt{(b-ac)^2+(13/4+as)^2}>6.186\). For an inner radial continuation of length \(v\) from the actual rigid lip followed in world space, and an outer inward radial continuation of length \(w\), the two true curves can depart from their tangent-line predictions by at most \((v^2+w^2)/2\) at unit rolling radius. The usual pursuit obstruction compares the **upper** estimate on their new chord to the intrinsic reach requirement, which never exceeds two. Here that upper estimate is uniformly **greater than \(21/10\)** for every pair of azimuths and \(0\le v,w\le2\). If either continuation length is greater than two its error term alone exceeds two. To check the bound one discards the outer angular restriction, uses the radial gap \(\max(0,b-w-(a+v)\sqrt{1-s^2x^2})\), and takes the vertical gap \(13/4-s(a+v)x\), with \(x\in[0,1]\); negative \(x\) only increases the vertical norm. Both terms are enclosed on complete boxes. This result says why this elementary test does not decide the connector. It is not a lower bound for the two endpoints' actual Euclidean separation and does not certify reach of an unconstructed shoulder.

## Receipt

The integer source is [the complete hard-port certificate](../scripts/r940_certify_the_high_single_tilted_circular_port_against_its_actual_oval_base_and_all_rigid_alignments.py), blob `4b5b4eb3ec5bb0b5c3822fbb4d96a13f34bb5816`. Native run `47814242896`, job `146612213847`, returned 20 actual hard boxes, 725 continuation boxes, and zero unresolved. At denominator 262144 the two directed displacement lower numerators are 825599 and 1127739. Artifact `16058010060`, 6756 bytes, SHA-256 `b702964d6502fd622bf7e554f9845c1c103b9845c1557b68f572c6fc75e94082`. Its leaf-table SHA-256 is `bc2a83e74da3a19ec1e9fc659f459b7aeec5e9167512a1bb84655f759e9ecd82`.

The free annulus still has to realize the common metric with the two genuine circular boundary jets, all signed rolling balls and the complete diameter bound.
