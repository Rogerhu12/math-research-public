# R1040. A necessary normal shape change at the true grip and the cost of holding both planar lips rigid

This uses the same fixed finite initial torus \(F_0\), the same true grip, and the same prescribed moving material nose \(q_t\) as R1034. It gives three statements about different classes of maps. First, merely changing the material coordinates on the R1034 guide image cannot make an exact isometry, for any of its positive phases. There is an explicit missing normal component already at the first nonzero transverse coefficient of the original nonround shoulder. Second, genuine embedded comparison surfaces can satisfy the exact full three-row metric on both whole curved shoulders, preserve the area form at every point on both complete caps, and preserve the full reach of the original surface up to radius .895. Third, fixing the two curved sides in rigid poses in that construction is itself too strong: two material tangent segments in each planar cap impose a quantitative obstruction even with relative error \(10^{-6}\), valid for *any* spatial rigid pose of the external side. The complete free-field computation 128 allows normal image changes at both lips and uses none of these rigid restrictions.

## 1. A true one-sided invariant at the marked circular subarc

Use \(R=1.55,\ r=.91,\ d=.265t,\ 0<t\le1,\ A=R^{-1}+r^{-1}\). The original central section contains the exact speed-one arc \(C_1(s)=c+r e^{-is/r}\) for \(|s|<.15\), with tangent \(-i e^{-is/r}\) and left plane normal \(n=e^{-is/r}\). The marked open grip has \(|s-.1325|<.008,\ |z|<z_0=3.10\). This arc and its slide by \(-d\) both stay in the same exact negative circular arc. In a neighborhood of its upper bank write \(x=z-z_0\ge0\). The reference shoulder is
\[
 F_0(s,z)=(C_{b(x)}(s),z),\qquad b=1-S(x/1.47),
 \qquad S(v)=10v^3-15v^4+6v^5 .
\]
Write \(V(s)=\partial_b C_b(s)|_{b=1}\), \(v_n(s)=n(s)\cdot V(s)\), and \(k=-1/r\). On any open subinterval away from the fixed finitely many Hermite knots, the intrinsic Gaussian curvature at the material point has the one-sided expansion
\[
 K(s,z_0+x)= -\frac{60 k}{1.47^3}\,v_n(s)\,x+O(x^2).              \tag{1}
\]
Indeed the reference tangents at the end are \(C_1',e_z\), the signed second angular entry tends to \(k\), and the mixed entry is \(O(x^2)\). The last entry is \(b''\,v_n+O(x^2)\); the term with \((b')^2\) is \(O(x^4)\). The metric determinant tends to one. This computation uses actual spatial derivatives of the one position. It does not differentiate a proposed unknown immersion three times.

For the actual finite definition
\[
 C_b=(1-b^9)C_0+b^9 C_1+\sum_{j=1}^{8}(b^j-b^9)I_j,\qquad
 C_0=-R e^{is/R},
\]
each \(I_j\) on the selected open cell is a Cartesian polynomial of degree at most five. Consequently
\[
 v_n(s)=9r+9R\cos(As)+\Re(P(s)e^{is/r})                           \tag{2}
\]
there, for some complex polynomial \(P\) of degree at most five, including the constant center contribution. In particular this uses the finite interpolation in the reference, not a Fourier surrogate. Different cells may have different polynomials.

In the whole open central section the world guide image is \(Q_{c,-d/r}\) of the initial cylindrical image. On an open shoulder collar next to this section, as an **unmarked set** the guide is the same one rigid image of the reference inner collar: the angular shift at each fixed height is a circle diffeomorphism. This is true also of the R1034 arclength correction on its end collar since its outside-frame yaw is constant there, and of the optional cutoff axial correction where that correction is identically zero at the seam for each fixed positive time.

Suppose a \(C^2\) embedding has this prescribed image near the marked end, agrees with the prescribed fixed open grip, and is isometric to \(g_0\). Pull its image back by \(Q^{-1}_{c,-d/r}\) and express it in the original marked coordinates on the smooth chart. The resulting local intrinsic isometry equals \((s,z)\mapsto(s-d,z)\) on the open grip. It has this same trace and differential on its upper boundary, by continuity from within. For fixed \(s\) in an open subinterval of the grip such that both \(s\) and \(s-d\) avoid knot boundaries, its image just above \(z_0\) is \((s-d+o(1),z_0+x+o(x))\). The local target neighborhood is the actual reference shoulder after the rigid pullback. Curvature is invariant under this local isometry at the positive heights. There is no low-regularity curvature differentiation issue here. In the interior of each of the selected cells the metrics are smooth. Alternatively, the equality of metrics gives the covariant second-derivative coordinate transformation from the two Christoffel symbols, which bootstraps the interior \(C^2\) coordinate isometry to smoothness. Taking the one-sided limit of \(K/x\) in (1) yields \(v_n(s)=v_n(s-d)\) on that subinterval.

Formula (2) precludes this. On an open common subinterval the difference contains
\(9R[\cos(As)-\cos(A(s-d))]\). All remaining nonconstant terms are of the form \(\Re(Q_5(s)e^{is/r})\). Applying the constant-coefficient operator \((\partial_s^2+r^{-2})^6\) kills them. Its multiplier at frequency \(A\) is nonzero, and \(0<Ad<.463<2\pi\). The angular interval has positive length at every such phase, so there is always an open subinterval avoiding the finitely many endpoints of both partitions. This is an exact obstruction to the fixed **image** class. It has no derivative-stability implication from a \(C^0\) bound on the first metric.

There is a physical correction exhibiting the missing normal term, not a relabeling. At any closed subarc strictly inside the grip, set the actual field equal to \(F_0(s,z)\) on a short fixed-width strip on both sides of each waist seam. Its difference from the prescribed guide on the outer side is
\[
 -10(x/1.47)^3\big[V(s)-R_{-d/r}V(s-d)\big]+O(x^4)               \tag{3}
\]
in the two horizontal coordinates. In particular its normal coefficient contains the noncancelling frequency in (2). All three metric entries there are exactly original. Its two jets at the seam coincide with the grip field because \(b'=b''=0\) there. For a local graft to the baseline choose smooth angular and transverse cutoffs equal to one on a smaller common subarc/strip. On the negative side the difference is zero on the whole angular support. On width \(\eta\) the difference and its derivatives through order two are respectively \(O(\eta^3),O(\eta^2),O(\eta)\), uniformly for the compact phase set, choosing one fixed support inside the common overlap of all the marked arcs. Cutoffs in the transverse variable cost at most the inverse first or second power of \(\eta\), and preserve the \(O(\eta)\) bound on the glued two-jet. The angular end regions can cross spline knots; the uniform \(C^2\) continuity of the explicit finite polynomial/circle pieces there suffices for convergence to zero as \(\eta\) shrinks, with the two transverse derivatives controlled by the explicit powers of \(b',b''\). Thus compact \(C^2\) stability preserves the embedded family for sufficiently small positive fixed width, with the actual three rows exact on the inner plateau of the graft and the unchanged paths at the nose. For the next construction the exact region extends through the *entire* two original curved shoulders, with a new whole cap map.

## 2. The same nose can be reached by an outer rotation with small translation

Write \(B=4.30,\ l=14.2,\ \epsilon_o=.024,\ z_e=8.20,\ Q=1.64\). In §3 below \(V\) denotes the common positive horizontal run and rise of the R1034 rounded corner, not the function \(V(s)\) in §1. The actual outer convex oval has support
\[
 H(n)=B+(l/2)(n_x+\sqrt{n_x^2+\epsilon_o^2 n_y^2}).
\]
The prescribed nose is \(q=(p(\sin\beta,-\cos\beta),0)\), where \(p\) is its unique support point and \(\beta=.265(1/R+1/r)\). Set \(\alpha=.265/r\). Its fixed physical orbit is
\[
 q_t=R_{-\beta t}q+a_*(t),\quad
 a_*=(c_x(1-\cos\alpha t),c_x\sin\alpha t),\quad -2.81<c_x<0.
\]
Rotations here are in the horizontal plane. Define \(\gamma(t)=\arg q_t-\arg q\) by the continuous lift, \(a_t=(|q_t|-|q|)\widehat{q_t}\), \(N_t p=R_\gamma p+a_t\) with height unchanged. This gives exactly \(N_tq=q_t\), including the original time-zero point and the prescribed path at all intermediate times.

Here are bounds that leave an actual planar annulus between the two material lips. At the chosen direction put \(s=\sin\beta,\ h=\cos\beta,\ m=(s^2+\epsilon_o^2h^2)^{1/2}\). Then
\[
 q_x=l/2+Bs+(l/2)s/m,\qquad -q_y=Bh+(l/2)\epsilon_o^2 h/m .
\]
In particular \(q_x>16.06,\ |q|>16.0,\ .22<-q_y/|q|<.243\). These follow, for example, using \(.445<s<.447,\ .894<h<.896,\ s/m>(1+(.024\cdot.896/.445)^2)^{-1/2}>.9988\). For \(\widehat v=R_{-\beta t}q/|q|\), the angle to \(+e_x\) has increasing magnitude, so \(0<-\widehat v_y<.65,\ \widehat v_x>.75\). Indeed \(.243\cos\beta+\sqrt{1-.243^2}\sin\beta<.65\). The concavity tangent inequality for the square root gives
\[
 |q_t|-|q|\le \widehat v\cdot a_*+ |a_*|^2/(2|q|)
 < 2.81[.65\sin\alpha-.75(1-\cos\alpha)]+.821^2/32<.46 .
\]
The displayed upper function increases up to \(\alpha<.292\). For the opposite sign \( |q_t|-|q|\ge \widehat v\cdot a_*\ge-2.81(1-\cos\alpha)>-.12\). Hence \(|a_t|<.46\) uniformly. The angular argument in \(N_t\) never encounters the origin.

For the **finite** rounded corner we need more than its nominal circular estimate. Let its intended velocity be \(W=Q(\cos\theta,\sin\theta)\) with the R1034 smooth ramp at both ends and \(\|\theta'\|\le\pi/1.9\). The derivative of this velocity is Lipschitz with constant
\[
 M\le Q\big[(\pi/1.9)^2+(\pi/1.9)1.5/.05\big]<86 .
\]
On a cell of length \(h\le1/128\) subtract the affine tangent approximation to \(W\) at the center. The residual is at most \(Mh^2/8\) throughout, with endpoint derivatives at most \(Mh/2\). The derivative Bernstein controls of R1034 §1 now show that the actual interpolated velocity differs from \(W\) by at most \(1.5Mh^2<.008\). In particular the positional error accumulated at knots against the intended integral is at most \(Mh^2/4\), since the positive quadrature integrates affine functions exactly. Between knots add \(.008 h\), giving a whole profile positional error less than .0014. The intended angle satisfies \(|\theta(v)-\pi v/2|\le \pi\cdot .05/(4\cdot.95)<.042\): the centered flat part differs by this bound, and in each switch the signed derivative crosses the linear slope once, with the primitive remaining between the two shifted linear envelopes (equivalently integrate the endpoint loss, of total width .025). More explicitly on the first switch \(\theta=(\pi/1.9)\cdot .05(w^3-w^4/2)\), so \(|\theta-\pi v/2|\le(\pi/1.9).025\) since \(0\le w-(w^3-w^4/2)\le1/2\) on \([0,1]\). Symmetry gives the other switch. Therefore
\[
 .973<V<1.116 .                                                     \tag{4}
\]
For instance the looser lower bound follows already from \(Q(2/\pi-.042)-.0014>.973\), and the upper bound from \(Q(2/\pi+.042)+.0014<1.116\). It follows that the moving horizontal outer lip, an inward parallel at distance \(V\), has support about the original origin at least \(B-V-.46>R+V\). The original fixed inner lip is the circle of radius \(R_i=R+V\). The separating gap is strictly positive for the whole phase interval.

## 3. Full metric on the curved pieces and area on both complete planar caps

Keep *all* the initial inner geometry unchanged, through both complete nonround transitions, both bowed cylinders and both inner rounded shoulders. Move both outside rounded shoulders and the external wall by \(N_t\). Apply the following same planar flow to the two complete flat annuli at heights \(\pm(z_e+V)\).

The velocity of the planar rigid motion is \(\dot N_t N_t^{-1}(x)=\dot\gamma Jx+b(t)\). It is \(J\nabla H_t\) for a real quadratic-affine function \(H_t\). Choose two fixed radii strictly between \(R_i\) and \(B-V-.46\). Multiply \(H_t\) by a smooth radial cutoff equal to zero inside the smaller radius and one outside the larger. Integrate its Hamiltonian vector field from the identity for \(0\le t\le1\). The flow is globally defined since the velocity is affine at infinity and smooth on the compact transition. Its determinant is exactly one by the divergence equation. It fixes an open collar of the inner circle. On a sufficiently small fixed collar of the initial outer lip, the physical path \(N_t\) stays beyond the larger radius, by the strict gap. Uniqueness of the ordinary differential equation makes the Hamiltonian flow identical to the actual \(N_t\) there throughout. In particular its image is the precise planar annulus between the fixed and moved lips, because it is a plane diffeomorphism with these two boundary actions. It does not require monotone normal rays for the moving material coordinate. The new surfaces agree through their full Cartesian jets at all joins by equality on open collars.

All three metric entries on every curved chart and those rigid open flat collars are exactly the original entries. In the two remaining planar regions the area two-form is exactly original, even with the nonorthogonal support coordinates of the reference flat faces, since it is pulled back by the area-preserving ambient planar flow. Thus \(\det g_t=\det g_0\) in all fourteen charts for every phase. The grip and \(q_t\) are exactly as before. The family is embedded and strongly \(C^2\)-continuous. At the same height as an inner bend, the moved outer parallel oval dominates the interior since \(B-.46-V>R+V\); at other heights the embedding/seam checks are as in R1034. The initial \(D_0<29.66\), the open grip diameter at least \(6.20\), and terminal whole-image held \(>6.09\) use the same fixed initial field and marked point. The actual distinct shapes can also be separated by the convex hull symmetry argument: in the \(N_t^{-1}\) frame the outer hull is fixed but the center of the inner waist in its midplane is \(-R_{-\gamma}a_t\), whereas all its hull symmetries can send the original center only to \((0,0)\) or \((l,0)\). At the last time \(|q_1|-|q|>0\). Indeed \(-\widehat v_y>.58\) there by the bounds on the nose, so \(\widehat v\cdot a_*\ge |c_x|[.58\sin\alpha-(1-\cos\alpha)]>0\). The magnitude of the displaced center is less than .46. This excludes every unmarked congruence at the terminal phase.

## 4. Whole two-sided reach on the new surface reduces to one true initial bound

Let \(r_*=.895\). We prove the global implication
\[
 \inf_{0\le t\le1}\operatorname{reach}(F_t(M))\ \ge\
              \min\{\operatorname{reach}(F_0(M)),r_*\}.             \tag{5}
\]
The quantity \(r_*\) exceeds \(.03D_0\). This is a transfer of the whole initial normal-tube condition, not a claim that the nonround initial transition has already passed that numerical threshold.

Parameterize the real corner by rise \(v_1\), run \(v_2\), and let \(|n_h|,|n_z|\) be its normal's absolute horizontal and vertical components. The actual unit tangent differs from \((\cos\theta,\sin\theta)\) by at most \(2(.008)/(Q-.008)<.00981\). The derivatives of
\[
 Q\int_0^v\sin\theta+r_*\cos\theta,\qquad
 Q\int_0^v\cos\theta-r_*\sin\theta
\]
are respectively \((Q-r_*\theta')\sin\theta\) and \((Q-r_*\theta')\cos\theta\). They are nonnegative since \(Q-r_*\pi/1.9>0\). Taking the endpoint in the first formula and the starting point in the second, then including the .0014 position and .00981 unit-tangent bounds, gives
\[
 v_2+r_*|n_h|<1.125,\qquad v_1-r_*|n_z|>-.011.                  \tag{6}
\]
For the first numerical bound the *intended* integral at one is at most \(1.64(2/\pi+.042)<1.113\), before adding .0014 and \(.895\cdot.00981\). The multiplicative normal radius is independent of the circumferential curvature because the normal direction of a meridian in each parallel convex oval lies precisely in its horizontal normal-vertical plane. The vertical wall has vertical normal component zero.

Use both signs and every push distance smaller than \(\rho=\min\{\mathrm{reach}(F_0),.895\}\). First compare nonplanar inner and outer fibers.

* The pushed outer vertical wall has horizontal radius at least \(B-.46-.895=2.945\). On the inner wall the pushes have horizontal radii at most \(1.90+.895\) in the center and nonround transitions, \(2.005+.895\) in the bow, and \(R+1.125\) in a bend. These are all smaller.
* The pushed outer bends have horizontal radius at least \(B-.46-1.125=2.715\), by their supporting normal direction before/after the translation, and have absolute height \(>8.20-.011=8.189\). The inner bends have radius \(<2.675\). The complete center and nonround transitions have absolute height at most \(4.57+.895\).
* On the bowed wall the normalized coordinate \(w\) runs from 0 at height magnitude 4.57 to 1 at 8.20. For \(w\le.75\) the pushed absolute height is at most \(4.57+3.63(.75)+.895=8.1875\). For \(w\ge.75\) the bow radius is at most \(R+.455\cdot64(.75)^3(.25)^3\), so its pushed radius is \(<2.638\). This covers the two competing close regions as well as opposite signs of height.

Thus no new collision can involve two nonplanar fibers from opposite groups. Within either one rigid group, original normal injectivity applies directly. It remains to account for *all* planar points, since the actual planar material parametrization has changed. Two flat-cap fibers are vertical, with upper and lower planes separated by more than \(2\rho\). If an inner curved fiber meets a flat fiber, the horizontal projection of the latter has radius at most 2.900 by the above bounds and belongs to the new planar annulus. Its radius is at least \(R_i\), and \(2.900<B-V\). Therefore the **same planar point** at the same height, with its same vertical normal line, belongs to the original planar face. This would be an original collision. If an outer curved fiber meets a planar one, apply \(N_t^{-1}\) to the point and the two fibers. Its horizontal radius is then at least \(B-\max(1.125,.895)>R_i\); it lies inside the original outer lip because the point before pullback was in the moved flat annulus. Again it corresponds to a true point of the original flat face. At a common seam the charts describe one material point, not two colliding fibers. This establishes complete two-sided normal injectivity on the open \(\rho\)-tube. Focal radii on the curved portions are those of the original rigid pieces and planar focal radii are infinite. Equivalently, for a compact embedded \(C^2\) surface any point at distance \(<\rho\) has a nearest point, and two such points would give precisely the excluded normal collision. This proves (5) without using a union of separate reach estimates for adjacent patches.

## 5. Two true tangent segments exclude every jointly rigid outside pose at positive metric tolerance

The positive comparison pays the curved pieces by choosing their poses. These poses cannot all be retained in an isometric completion on the two flat annuli, even if the whole interior of either annulus is allowed to leave its original plane. We prove a stronger statement allowing the outer body to choose *any* spatial Euclidean rigid motion.

On one initial planar cap choose its plane center as origin, with normal perpendicular to the plane. Suppose its entire inner marked circle of radius \(R_i=R+V>2.52\) remains fixed, and let \(q=r e\) be an arbitrary original mark of its outer lip. Thus \(R_i<r\le r_{\max}=18.5\). The latter follows from \(p(n)-Vn=c_{\rm ellipse}+p_{\rm centered\,ellipse}(n)+(B-V)n\). The two tangent points
\[
 p_\pm=(R_i^2/r)e \ \pm\ R_i\sqrt{1-R_i^2/r^2}\,e_\perp
\]
are actual fixed material labels. Each complete initial straight segment from \(p_\pm\) to \(q\) stays outside the inner open disk because it lies on the corresponding tangent line. It stays in the convex outer parallel oval because both endpoints belong to it. The topological annulus built by support interpolation fills this whole region, so these are literal material paths of length \(\sqrt{r^2-R_i^2}\).

Write \(q'=q+\Delta\) for the new point in physical **three-space**, with vertical component allowed. If the relative operator upper metric error is at most \(\varepsilon\), each path gives \(|q'-p_\pm|^2\le(1+\varepsilon)(r^2-R_i^2)\). Taking the stronger of the two signs yields
\[
 2(r-R_i^2/r)(e\cdot\Delta)+|\Delta|^2+
       2R_i\sqrt{1-R_i^2/r^2}\,|e_\perp\cdot\Delta|
       \le\varepsilon(r^2-R_i^2).
\]
Eliminating \(e\cdot\Delta\) gives the useful whole-rim inequality
\[
 |q'|^2-r^2\le\varepsilon r^2-
       \frac{R_i^2}{r^2-R_i^2}|\Delta|^2-
       \frac{2R_i r}{\sqrt{r^2-R_i^2}}|e_\perp\cdot\Delta| .       \tag{7}
\]
In the exact problem any nonzero displacement of an outer mark strictly reduces its distance to the original plane center. A tilt out of the plane is fully charged by \(|\Delta|^2\).

Suppose now all the outer lip marks share one rigid pose \(q'=Oq+a\), \(O\in O(3)\). This includes every tilted or translated outer wall. Relative to the chosen plane center, put \(b=\operatorname{proj}_{\rm plane}(O^\top a)\). The left side of (7) equals \(2b\cdot q+|a|^2\). The outer convex oval contains the closed disk of radius \(R_i\), so maximizing its support in direction \(b\) gives
\[
 2R_i|b|+|a|^2\le\varepsilon r_{\max}^2.
\]
At \(\varepsilon=0\) this forces \(a=0\), and (7) then forces every mark to stay fixed. At \(\varepsilon=10^{-6}\), \(|b|<.000068\). For each \(q\), dropping the last nonpositive term in (7) and using \(2b\cdot q+|a|^2\ge-2r_{\max}|b|\) gives
\[
 |\Delta|^2\le
  [10^{-6}r_{\max}^2+2r_{\max}(.000068)]
       \frac{r_{\max}^2-R_i^2}{R_i^2}<.41^2 .                     \tag{8}
\]
A convex combination transfers the .41 bound on this affine displacement to every point of the filled original outer lip. Applying it to \(\pm R_i n\) for any horizontal unit \(n\) also gives \(|(O-I)n|\le .41/R_i\).

Apply this argument at both independent cap heights. The same whole-outside rigid pose has its own \(a\) referred to each plane center; no identification of those two translations was used. For a reference normal \(n\), the two outer lip marks \((p(n)-Vn,\pm(z_e+V))\) move by less than .41. Their midpoint moves by at most .41 by affinity. The true external wall point \((p(n),0)\) differs from it by the vector \(Vn\), so it moves by at most
\[
 .41+V(.41/R_i)<.60.
\]
The actual prescribed nose (4) of R1034 moves by more than 6.09 even from the closest point of the whole initial image and hence from its own original point. This is a contradiction. It is not removed by a different three-dimensional outer pose, a different interior cap immersion, a thinner transition or a more permissive numerical solver. It specifically requires the whole inner lips to stay fixed and their whole outer lips/wall to share a rigid pose. The actual computation 128, whose only hard shape data are an open piece of the waist and one nose, releases these lips.

The new analytic restrictions thus have different scopes. The local curvature coefficient excludes reparametrization of a specified unmarked shoulder image exactly, with no derivative-free stability claim at \(10^{-6}\). The tangent-segment obstruction has an explicit positive-tolerance bound but assumes jointly rigid lips. The Hamiltonian flow supplies a full area-preserving, macroscopically visible closed comparison with a whole-field reach transfer and exact metric on every curved piece; its remaining planar shear must really be present by (7). To achieve the problem's full metric bound a field must change the actual curved geometry somewhere, and cannot use this locked pair of cap boundary conditions. The full original initial reach threshold and an all-three-row solution with released lips remain open. This result does not change Run128's source, domain, initialization or budgets.
