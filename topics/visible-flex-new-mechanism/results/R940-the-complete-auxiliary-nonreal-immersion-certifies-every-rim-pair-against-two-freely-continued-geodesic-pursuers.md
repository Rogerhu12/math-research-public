# A complete auxiliary immersion for two-ended geodesic tests on the donor rim

The complete comparison immersion below proves nonrejection of certain two-ended geodesic tests for the true nonreal disk. The earlier all-rim classification in run 47768498666 is withdrawn. Its position lookup used the 1,024-angle world index in a 256-angle intrinsic route array. The resulting path bounds need not be upper bounds. Every rim and disk product must therefore be classified again with the correct indices. The directed pointwise searches have independent actual inputs.

## Reduction to short travels

Write \(r\) for the proposed reach, \(p,q\) for initial physical sites, \(D=q-p\) and \(F\) for the chord between the same material points in another phase. A unit-speed geodesic starting along unit tangent \(T\) has Euclidean curvature at most \(1/r\). At time \(ra\), \(0\le a\le\pi/2\), its endpoint is in the ball of center \(p+r\sin(a)T\) and radius \(r(1-\cos a)\). For example, projection of its tangent on any unit direction makes an angle with that direction which changes at most \(s/r\). Integrating the upper support gives the ball formula; equivalently this is the standard tangent-ball enclosure used by the two-ended test. Taking the **largest** possible chord of the two endpoint balls gives
\[
 U=|D+r\sin(b)T_q-r\sin(a)T_p|+r(2-\cos a-\cos b).
\]
The target chord lower bound is \(2r\sin(\min(\pi/2,(F/r-a-b)_+/2))\). A common relative metric tolerance of one part per million can only reduce this target, by replacing \(F\) with the scaled terminal chord. For fixed tangent choices, \(a\ge\pi/4\) cannot improve a proposed violation: \(U\) changes at lower rate \(r(\sin a-\cos a)\ge0\), and the target is nonincreasing. The same holds for \(b\).

## Actual complete comparison geometry

Use the native radial equations with complex parameter \(\kappa=0.10+0.04i\). With \(w=(1-\kappa P^2)^{-1/2}\) on the continuous principal branch, the native construction has
\[
 P_{ss}=-KP,\quad
 b_s=2b(w-P_s)/P,\quad
 -K=|b|^2(\Re w/|w|)^2 .
\]
Beyond \(P=4\), \(P|w|=|P^{-2}-\kappa|^{-1/2}\) decreases. Indeed \(P^{-2}\le 1/16<\Re\kappa\). The ratio \((1-P^2\Re\kappa)/|1-P^2\kappa|\) decreases too, by direct differentiation with respect to \(P^2\). Thus \(\cos(\arg w)>0\) decreases. The product gives decreasing \(\Re w\), with \(\Re w(4)<1/2\). Since \(P_s\ge1\), differentiation gives \(d\log(P|b|)/d\log P=2\Re w/P_s-1<0\). Both \(\sqrt{-K}\) and the true harmonic bound for the absolute mean curvature, \(|\kappa|(P|b|)(P|w|)/2\), decrease. The verified bound \(B=1.00010042\) on the absolute principal curvatures therefore continues past the original disk. There is no finite positive \(P\) singularity. The equations give \(d(P_s^2)/dP=-2KP=O(P^{-1})\), so \(\int^\infty dP/P_s=\infty\). The continued metric is complete, simply connected and nonpositively curved, and its continued Gauss–Codazzi data give a genuine immersion. It need not be embedded. The original disk is geodesically convex since \(s\) is convex along a geodesic off the pole.

Let \(l\) be the original native intrinsic distance and \(h=r(a+b)\). Start the two actual comparison geodesics with the specified tangents on this complete immersion. Their endpoints have intrinsic distance \(l'\in[(l-h)_+,l+h]\). Projection of the connecting unit-speed geodesic onto its tangent at the midpoint gives world chord at least \(2\sin(Bl'/2)/B\) whenever \(l'\le2\pi/B\). If \(l\le\pi/B\) and \(h<l\), the minimum of this sine over the stated interval is attained at \(l-h\); here \(h\le\pi r/2\) and \(Br<1\). Finally \(F\le l\) by rotational invariance of the native metric. Comparison of the sine for radius \(B^{-1}\) with the saturated radius-\(r\) chord lower bound shows that these actual endpoints already satisfy the target. Their enclosing balls must do so as well. If \(h\ge l\), the target vanishes. In particular, the [certified native short-chord result](R940-the-entire-nonreal-donor-disk-separates-both-signed-balls-and-satisfies-the-full-phase-short-chord-test.md) covers all pairs with initial chord below \(2(0.82)\).

A second useful case covers longer pairs. If both initial sites are at intrinsic radial distance at least \(\pi r/4\) from the original boundary, both test walks remain on the original donor. Apply the known native short-chord inequality at radius \(0.82\) directly to their two endpoints. Triangle inequalities in the common native metric give endpoint intrinsic distance at least \(F-h\). The radius \(0.82\) bound is sufficient for every smaller \(r\).

## Directed far comparison

For a chosen unit vector \(v\), put \(\sigma_i=\sqrt{1-(v\cdot N_i)^2}\). For any \(\theta\in[0,\pi/2]\), write \(k=\cos\theta\). Concavity of the sine in the desired chord lower bound and projection onto \(v\) give the following sufficient nonrejection inequality:
\[
 v\cdot D\ \ge\
 2r(\sin\theta-\theta k)+Fk+
 r\sum_{i=p,q}\big(\sqrt{1+(\sigma_i-k)_+^2}-1\big).
\]
Indeed \(v\cdot T_i\le\sigma_i\), \(a\ge\sin a\), and maximizing \(\cos a+(\sigma_i-k)\sin a-1\) gives the displayed term. Cases with vanishing target already pass. All terms multiplying \(r\) on the right are nonnegative. Integer directions and outward upper bounds on their norms are used in every accepted support test. The other-phase chord is upper bounded over the whole rotation arc using directed position interpolation or a verified material route.

The original finite search at \(r=0.8133237\) found no rejecting pair. Its strongest tested deficit was −0.10032370784. Run 47768498666, job 146459090075, then read only the previously remaining directed product boxes. It reported zero out of 66,212 rim boxes and 3,182,634 other survivors after 10,821,248 final disk children. Neither reported covering statement is used, because the invalid path upper bounds also affected the earlier seeds. The analytic criteria above and the independent native short-chord proof continue to apply with genuine route bounds. Scientific time was 60.629099085 seconds. Artifact 16037323246, 4039577 bytes, SHA256 42ab3569b096afc8618b7d3dfb75bc0fc185ad23b5665a05b5ebcd89beea5611. [Registered continuation](../computations/registered-complete-auxiliary-nonreal-immersion-test-on-the-saved-unsolved-pursuit-boxes-20261207.json)
