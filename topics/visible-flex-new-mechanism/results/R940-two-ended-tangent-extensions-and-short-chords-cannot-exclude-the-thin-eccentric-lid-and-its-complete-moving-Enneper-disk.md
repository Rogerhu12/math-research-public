# Two-ended tangent extensions and short chords on the moving Enneper disk and thin eccentric lid

For the [certified thin eccentric lid and moving Enneper disk](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md), take any two material points on the prescribed pieces, any two phases, either choice of phase in which to extend the endpoints, and any two tangent displacement vectors. For the full target radius \(r=.4997\), and in fact for every \(0<r\le .5\), the two-ended tangent-extension test below cannot contradict the existence of a closed isometric completion. The claim includes arbitrarily directed tangent steps and an endpoint turning-cost comparison at the second phase. The reduced calculation uses the actual hard pieces and their analytical extensions. The unknown bridge need not coincide with either extension. The common metric and thickness of a complete sphere remain open.

## Two-ended test

At the first phase let \(P_i\) be the two material points, \(D=P_1-P_0\), and take \(a_i\in T_{P_i}\Sigma\) of lengths \(\ell_i\). For a closed surface of reach at least \(r\), a unit-speed geodesic beginning in the direction of \(a_i\) has Euclidean acceleration at most \(1/r\). Its endpoint after length \(\ell_i\) differs from \(P_i+a_i\) by at most \(\ell_i^2/(2r)\). Thus define
\[
 U=|D+a_1-a_0|+\frac{\ell_0^2+\ell_1^2}{2r}.
\]
When \(U<2r\), joining the new endpoints by the short-chord distance inequality gives an upper bound for the distance of the *original material endpoints* in the first phase:
\[
 L=\ell_0+\ell_1+2r\arcsin\frac{U}{2r}.
\]
A common material metric transfers this upper bound to the second phase, where the original endpoint chord and tangent planes give lower bounds. If the two metrics merely approximate a common metric to relative Loewner error \(\epsilon\), the transferable upper bound is \(L\sqrt{(1+\epsilon)/(1-\epsilon)}\). The extended endpoints themselves need not correspond across phases. In the present test, no evaluation of the unknown completion is available beyond the two initial tangent planes and the stated acceleration bound.

## All cross-piece pairs

Orient \(D\) from the lower lid to the saddle and let \(w\) be the upward vertical unit vector. Write \(\Pi_i\) for the tangent-plane projection. Projecting the residual chord onto \(w\) and completing the square separately on both tangent planes gives, for every choice of steps,
\[
 U\ \ge\ w\cdot D-\frac r2\bigl(|\Pi_0w|^2+|\Pi_1w|^2\bigr).
\]
In fact the infimum of \(U\) over both steps is the maximum of the same expression over all \(|w|\le1\), by convex quadratic duality. Only its elementary lower-bound direction is needed here.

On the stationary top flat, \(z_0=0\) and \(\Pi_0w=0\). On its first quarter roll, let \(\gamma\) be the meridian turning angle. The actual roll has \(-z_0\ge r_s(1-\cos\gamma)\), \(|\Pi_0w|^2=1-\cos^2\gamma\) and \(r_s=.5002\ge r\). Consequently \(-z_0\ge r|\Pi_0w|^2/2\). This persists on the vertical side, second roll and lower flat since they already have \(-z_0\ge r_s\). Eccentricity of the horizontal support does not change this vertical estimate.

The upper pole height is \(H=2.15\), the entire actual prescribed disk has radius \(q=.8662\), and every phase has \(z_1\ge H-q^2=1.39969756\). Thus
\[
 U\ge H-q^2-r/2 \ge 1.14969756>2r .
\]
At \(r=.4997\) the lower bound is exactly \(1.14984756\). No cross-piece pair can enter the short-chord branch of this test. Both endpoint tangent vectors and their lengths have already been eliminated on the entire continuous domain.

## Extending both ends inside a larger common disk

The separate [sharp disk normal-strip theorem](R940-the-entire-Enneper-disk-keeps-the-sharp-focal-normal-strip-through-the-optimal-parameter-radius-square-root-two.md) proves the ordinary two-sided radius-\(1/2\) normal-ball inequalities for all pairs of the scale-one Enneper disk out to \(P=\sqrt2\). Each phase is an embedded realization on this larger disk. The normal-ball claim concerns its ordinary unit normals, which suffice in the interior argument below. All phases have the same metric \((1+p^2)^2|dz|^2\). Write
\[
 s(p)=p+p^3/3,\qquad C=s(P)-s(q).
\]
Every original upper point has intrinsic distance at least \(C\) from the larger disk boundary. Any two original points are joined within the disk through its pole by a path of length at most \(2s(q)\). Here \(s(q)<1.083\), \(C>1.274\), \(2s(q)<2.166\), and \(C>\max(2r,s(q))\).

Suppose both original points belong to the upper disk and \(U<2r\). Since \(\ell_i<2r\le1\), the two tangent geodesics can be extended for their full lengths in this particular larger disk. Its actual principal curvatures have magnitude at most two, so their actual endpoint chord \(d\) satisfies \(d\le U\). If \(L\ge2s(q)\), the pole path already gives a true path no longer than \(L\). If \(L<2s(q)\), the new endpoints have remaining distance to the larger boundary at least \(C_i=C-\ell_i>0\), and \(C_0+C_1>L-\ell_0-\ell_1\).

For \(0<d<2r\), the ordinary normal-ball inequalities imply at either end
\[
 \left|\Pi_i\frac{P_1-P_0}{d}\right|\ge \sqrt{1-\frac{d^2}{4r^2}} .
\]
Move each endpoint toward the other along the normalized projection of the chord onto its own tangent plane, at speed \(C_i/(C_0+C_1)\). As long as the two points are distinct, their separation has derivative at most \(-\sqrt{1-d^2/(4r^2)}\). The sum of the lengths traveled before collision is therefore at most \(2r\arcsin(d/(2r))\). Each traveler uses strictly less than its remaining boundary allowance. The flow extends until collision by compactness of the interior region it visits and the nonzero projection bound. The finite limiting positions agree in space and hence in material coordinates by injectivity of the larger disk. The same conclusion is immediate for \(d=0\). Joining the two resulting arcs and the two end geodesics supplies an actual path of length at most \(L\) in this common larger material disk.

The path transfers to every second phase in that same analytical disk. In particular the second-phase chord cannot exceed \(L\). This proof compares only the original labels in the two phases. It certifies the compatibility of the necessary test even when the closed candidate eventually uses a completely different geometric bridge.

To include endpoint tangent-plane turning losses at the second phase, take a shortest path there within the compact larger disk. Its length is at most \(\min(L,2s(q))<2C\); any curve visiting the larger rim would have length at least \(2C\). The minimizing path is therefore an interior geodesic with the prescribed endpoint tangent planes and Euclidean acceleration at most two. Every endpoint turning-cost bound valid under \(|\gamma''|\le1/r\) and derived from those endpoint positions and planes is satisfied by this actual path.

If both original points are on the lower piece, fill the original lower hole with its flat disk. The resulting unchanged convex rolled body has radius-\(r_s\) ordinary normal tube by its construction. It supplies the same witness shortest path at both phases. This completes the three types of original endpoint pairs. No numerical phase sweep, learned frame placement or new completion assumption occurs in the argument.
