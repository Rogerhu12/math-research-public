# R1146. The actual displaced R1140 endcaps force more Gauss directions than the entire available central metric, with a positive fixed-reach separation

The initial metric here is the same marked R1134 metric used in R1137, R1140 and R1142. Throughout the macroscopic terminal range \(d\in(.995,1)\), no \(C^2\) isometric realization can have the actual R1140 marked endcaps. The same statement holds after the interior normal and material changes in R1142, which keep those caps. In fact only a left subarc of the two proximal cap circles and their indicated one-sided upper tangent data suffice. The central position is otherwise entirely free. The obstruction uses a two-dimensional set of supporting directions and the true intrinsic curvature budget; the cap-to-cap chord tests passed in R1134 and R1140 do not give this condition.

For any fixed positive lower bound on physical reach, the relative uniform Gram error of closed embeddings with these caps is bounded away from zero throughout this terminal range. The proof of that additional assertion is by compactness and yields no numerical threshold relative to \(10^{-6}\). The finite corrections in R1142 still give their stated gains from their specified preceding states. Preserving these cap boundary data and a uniform tube cannot drive the whole error to zero.

## 1. A material domain with no uncharged cap transition

Write \(z_b=3.13,\ z_c=3.094\) in the actual R1134 coordinates. Both cuts are fixed material labels. At \(|z|\le z_c\) the reference surface has position \(C(s)+e(z)n(s)+z e_3\) with \(C\) the full R1134 exterior oval. The true cap pre-bending transition starts only beyond \(3.095\). The full \(e\) is supported on \(|z|\le3.06\), \(|e''|<10^{-8}\). Neither of these assertions concerns the *unknown* terminal position. Set \(X(s)=C_x(s)\) and define the compact region
\[
 \mathcal D=\{|z|\le z_c,\ s\in{\mathbb R}/L{\mathbb Z}\}
  \ \cup\ \{z_c\le|z|\le z_b,\ X(s)\le .50\}.                      \tag{1}
\]
It has the entire genuine central angular period and both side flanks. On each of the added flanks the original unmarked rectangular-coordinate \(x\) is \(X(s)\). The cap bend given by the R1134 formula \(B_\sigma\) is the identity at \(x\le .58\), since the bending angle is zero there and its directrix has the original origin and tangent. Use the fixed spatial interpolation of the cap displacement to zero with an axial smooth cutoff, so it also vanishes there. More explicitly the interpolated Cartesian displacement is the original cap displacement at the local ((x,y,q)), multiplied by the cutoff in (|z|); one may use a smooth compact extension of that same cap formula in (q). This makes explicit the localization choice available in R1134 at the construction of the single initial embedding. It introduces no new term at any phase. Hence each added flank of (1) has the true flat product metric \(ds^2+dz^2\) through the whole original cap transition. Its two outer ends are the true proximal mouth circles of the curved cap lips. We do **not** treat the right portions of these transitions or the curved lips as intrinsically flat. Below their complete omission from (1) is paid by estimates on every artificial boundary point.

Here are the geometric bounds on the actual period used in the comparison. The original oval is the Minkowski average of rectangles, rotated through angles of magnitude \(<.0005\), plus a disk of radius .266. Its half-widths satisfy \(|X|<1.267,\ |Y|<.287\). It is strictly convex, symmetric in both coordinate axes. On the circular arc with outward horizontal unit normal \((-4/5,3/5)\), all the rotated rectangles expose their top-left corner. Each such rotated corner differs in its \(x\) coordinate from \(-1\) by \(<.000011\) and in \(y\) from \(+.020\) by \(<.000501\), by the elementary rotation matrix. Adding the disk at that normal therefore gives a definite material mark \(s_*\) with
\[
                     X_*<-1.20,\qquad Y_*>.17 .                       \tag{2}
\]
It lies strictly in the unchanged left cap sector. There are exactly two side marks \(s_+,s_-\) with \(X=.50\), one on each of the upper and lower horizontal half-ovals. A point of the closed right arc \(X\ge.50\) is within original arclength \(<1.054\) of at least one of them (a bound \(\le1.054\) also suffices). Along the arc from \(s_+\) to the rightmost point in the upper half, \(x\) increases and \(y\) decreases, by convexity and the two reflection symmetries. Any partial arclength there is at most the total variation of \(x\) plus that of \(y\), bounded by \((1.267-.50)+.287=1.054\). The lower half uses the other mark. All these angular lengths are evaluated on the exact \(e=0\) parallel at \(|z|=z_c\).

Let \(a^\pm(s)\) denote the actual terminal placements at the two material circles \(\pm z_b\), for \(X(s)\le.50\). Use signs \(+\) for the upper cap and \(-\) for the lower. For the terminal registration R1140 one has, simultaneously,
\[
 \begin{split}
 a^+(s)&=(X(s),Y(s)+T_c,z_b-B_c)+\xi^+(s),\\
 a^-(s)&=(X(s),Y(s),-z_b)+\xi^-(s),\\
 &|\xi^\pm(s)|<10^{-5},\qquad
 |\partial_z F(s,z_b)-e_3|<10^{-5}.                                 \tag{3}
 \end{split}
\]
The derivative is the upward material derivative, taken through the upper mouth from its genuine cap data. The caps themselves are not globally rigid. On the left subarc the raw physical cap in its own end frame is its unbent original surface, with upward material derivative \(e_3\) at the proximal circle. The re-registration in R1140 (5) has an ambient displacement extension with spatial derivative \(<10^{-8}d\) on the original cap and its matching collar (R1140 §3). That displacement vanishes on the corresponding face interior. Thus its position bound on this cap is \(<10^{-7}\) by integration, or by the same extended ambient Lipschitz estimate from a fixed face point within distance \(D_0<7.12\). Perturbed coordinates in \(X\le.50\) stay strictly below the onset \(x=.58\). Here the subsequent raw cap pre-bend is the identity in the local end frame, so the extension gives (3) also through its first derivatives. Equivalently use the small ambient bound on the whole cap map in that unchanged left sector. By \(C^1\) matching the derivative from the terminal side at the mouth equals the one from the cap. All R1142 operations have support a positive distance from these two caps. The proof works for any proposed cap data satisfying (3) with the displayed loose bounds, whether or not their remaining labels agree.

By the full moving-axis estimates of R1140 (3),
\[
       1.437<T_c<1.60,\qquad 0<B_c<.52                               \tag{4}
\]
throughout \(.995\le d\le1\). In particular the extra terminal height contraction, its two quiet speed compensations and the arclength lift at the cap are already included. Translating all world coordinates by a common constant makes no difference.

## 2. Every direction of a genuine box enters the free central surface

Consider every unit vector \(v=(v_x,v_y,v_z)\) with
\[
          -.82<v_x<-.80,\qquad -.060<v_z<-.050,\qquad
                         v_y=\sqrt{1-v_x^2-v_z^2}>0 .                 \tag{5}
\]
In particular \(.569<v_y<.60\). Let \(P=a^+(s_*)\). Compare the height \(v\cdot F\) to \(v\cdot P\) for an arbitrary \(C^2\) isometric immersion with the above terminal cap data. The argument does not assume a shape or normal field for the remaining surface.

* Against either upper anchor \(A=a^+(s_\pm)\), (2)–(3) give
\[
       v\cdot(P-A)>.80(1.70)-.60(.287-.17)-2\cdot10^{-5}>1.289 .
\]
One may use \(>1.28\) throughout. The comparison with the corresponding lower anchor has the additional favorable contribution \(v_y T_c+v_z(2z_b-B_c)>.569(1.437)-.060(6.26)>.44\), with the same two position allowances already included by direct use of (3).
* Every artificial vertical edge of (1), \(X=.50,\ z_c\le |z|\le z_b\), is joined to its appropriate anchor by an actual original straight flank segment of length \(\le .036\). Every artificial right arc of the two cuts \(|z|=z_c,\ X\ge.50\) is joined first along its original parallel to one endpoint of that cut arc and then along the flank to the same anchor. Its entire original connecting length is \(\le 1.054+.036=1.090\). For an isometric immersion its physical distance to the anchor is at most this original length. Its \(v\)-height is therefore strictly below \(v\cdot P\), uniformly, with \(>.19\) margin even at the upper cut. The possibilities at the four corners of the cuts are included. There is no use of a prefixed terminal position of either cut.
* At the entire remaining lower mouth \(a^-(s)\), \(X(s)\le.50\), the worst possible horizontal \(x\) advantage against \(P\) is \(<.82(.067)\). Hence
\[
 v\cdot(P-a^-(s))
    > -.82(.067)+.569(1.437+.17-.287)-.060(6.26)-2\cdot10^{-5}
    >.31 .
\]
* Finally suppose a maximum on \(\mathcal D\) were at an upper mouth mark \(X(s)<.50\). The curve decreasing \(z\) at this fixed true \(s\) stays in \(\mathcal D\) immediately. By (3) its inward directional derivative of \(v\cdot F\) is \(-v\cdot\partial_zF>.050-10^{-5}>0\). Thus this mark is not a maximum. At \(X=.50\) the earlier anchor comparison also applies.

The maximum exists on (1), and \(P\) belongs to it. The preceding strict inequalities rule out every boundary location, including the corner points. Therefore there is an interior stationary point for each \(v\) in (5). At that point the actual immersed tangent plane is perpendicular to \(v\). Thus the image of its material unit normal \(N\) or of \(-N\) on \(\mathcal D\) contains \(v\). This is a restricted height maximum; we do not infer that it must be the exterior normal of a global convex-hull point. The use of both signs explicitly pays this distinction.

## 3. The fixed measured curvature cannot supply these directions

On the middle part write \(dv_0=P_0dz,\ P_0=\sqrt{1+e_z^2},\ H=1+\kappa(s)e(z)\); the subscript here denotes the original arclength and is unrelated to the step function used to build the cap. The metric is \(dv_0^2+H^2ds^2\). The connection computation gives \(K_0=-H_{v_0v_0}/H\), including when \(H_s\ne0\) (the \(H_s\) terms cancel). Thus after multiplication by \(H\,ds\,dv_0\) and taking absolute values its full curvature budget is
\[
 \int_{\mathcal D}|K_0|dA_0
   =\int\kappa(s)ds\int_{-3.06}^{3.06}
               \frac{|e''(z)|}{(1+e'(z)^2)^{3/2}}dz
   <2\pi(6.12)10^{-8}<3.85\cdot10^{-7}.                               \tag{6}
\]
The \(s\)-integral is \(2\pi\) by the one full strictly convex oval. The middle straight belts outside the actual clock have zero integral. The added left flanks have identically zero \(K_0\), including through the distal interpolation and up to the real mouth. We have accounted for all parts of (1). An arbitrarily large Gaussian curvature on any excluded right transition or elsewhere on either true curved cap cannot serve as a stationary point *inside* this protected domain. The separate boundary length estimates are indispensable for this reason.

Project a normal to its first and third world components with \(\Pi(N)=(N_x,N_z)\). Its two-dimensional area Jacobian is at most the intrinsic area Jacobian of the sphere-valued normal map, equal to \(|K_0|\) at an isometric immersion. The planar box \((-.82,-.80)\times(-.060,-.050)\) has area \(.0002\). Section 2 shows it is contained in \((\Pi N)(\mathcal D)\cup(-\Pi N)(\mathcal D)\). Counting both possible signs and bounding image area by integrated absolute Jacobian would require
\[
             .0002\ \le\ 2\int_{\mathcal D}|K_0|\,dA_0
                       \ <\ 7.70\cdot10^{-7},                         \tag{7}
\]
a contradiction. For \(C^2\) immersions the normal is \(C^1\); the same inequality with a Lipschitz normal will be justified explicitly below. This proves the claimed exact obstruction with fixed material endpoints over the full macroscopic interval. In particular neither free three-dimensional positions in the middle nor a choice of terminal mark at the otherwise unobserved cuts can evade it.

## 4. Fixed positive reach gives a positive, presently nonnumerical metric separation

Fix any \(\rho>0\). There exists \(\delta_\rho>0\) such that these terminal cap data cannot be realized by a closed \(C^2\) embedding of reach at least \(\rho\) and whole relative Gram error \(<\delta_\rho\). The conclusion is uniform for \(d\in[.995,1]\) for the fixed R1140 cap family. In particular it applies at the prescribed positive reach threshold for this fixed initial diameter. The proof does not give the size of \(\delta_\rho\), and (7) alone does not show that it is larger than \(10^{-6}\).

Suppose to the contrary there are embeddings \(F_n:M\to{\mathbb R}^3\) of the fixed closed material sphere with reaches \(\ge\rho\), prescribed terminal caps at phases \(d_n\), and
\[
  (1-\epsilon_n)g_0\ \le\ F_n^*e_{\rm Eucl}\ \le\ (1+\epsilon_n)g_0,
                         \qquad \epsilon_n\downarrow0.                \tag{8}
\]
After a subsequence \(d_n\to d_\infty\in[.995,1]\). The cap anchors are uniformly bounded in the chosen world frame. The length inequalities in (8) make the \(F_n\) equicontinuous and bounded on all of \(M\), and their intrinsic distances \(d_n^{\rm int}\) converge uniformly to \(d_0\). Pass to a uniformly convergent subsequence \(F_n\to F\). One cannot infer that the material second derivatives of \(F_n\) are uniformly bounded just by differentiating (8).

Instead use a short *intrinsic minimizing geodesic* on the embedded \(F_n(M)\), of physical length \(\ell=d_n^{\rm int}(p,q)\), parametrized by its own arclength. It has ambient acceleration of magnitude at most \(1/\rho\). Indeed for a \(C^2\) embedded surface with reach \(\ge\rho\), the two open normal balls of radius \(a<\rho\) tangent at a point have no surface point inside; the inequality \(|N(p)\cdot(q-p)|\le|q-p|^2/(2a)\) gives the bound on every unit normal curvature by a second-order tangent expansion and then \(a\uparrow\rho\). Equivalently the normal projection remains regular short of this reach. The minimizing curve exists by compactness and length minimization. For clarity with \(C^2\) embeddings, its induced metric is \(C^1\). Parametrize a minimizer at constant speed: the first variation of the local energy makes its coordinate momenta \(g_{ij}\dot x^j\) absolutely continuous with derivative \(\partial_i g_{jk}\dot x^j\dot x^k/2\). Hence the coordinate velocities are continuous and then \(C^1\), and the classical geodesic equation and normal acceleration formula apply. The argument may be taken in successive local charts along the curve.

If \(\gamma\) is this unit-speed ambient curve, then
\(\gamma'(0)\cdot\gamma'(u)=1-\tfrac12|\gamma'(u)-\gamma'(0)|^2\ge1-u^2/(2\rho^2)\). Projection onto \(\gamma'(0)\) gives the lower chord bound \(\ell-\ell^3/(6\rho^2)\). Passing to the limit, for all sufficiently close pairs,
\[
 d_0(p,q)-\frac{d_0(p,q)^3}{6\rho^2}
           \ \le\ |F(p)-F(q)|\ \le\ d_0(p,q).                         \tag{9}
\]
This holds for the *one limit map*. In particular it is locally Lipschitz.

Consider a short unit-speed geodesic of the smooth reference metric in the central material charts, at the three parameters \(-h,0,h\), all in a normal neighborhood. The true end-to-end intrinsic distance is \(2h\). The parallelogram identity, upper half-chord bounds \(h\), and (9) give
\[
 |F(h)+F(-h)-2F(0)|^2
 \le 4h^2-\big(2h-(2h)^3/(6\rho^2)\big)^2
 \le \frac{16 h^4}{3\rho^2}.
\]
On compact coordinate subcharts the reference geodesic starting with any bounded vector differs from the coordinate straight segment with that initial velocity by \(O(h^2)\), by the bounded Christoffel symbols. Thus the limit has bounded second differences \(O(h^2)\) along all coordinate straight directions uniformly on such subcharts. Convolving inside a subchart preserves these inequalities on smaller subcharts. After taking the difference quotient limit in the smooth convolutions their pure second directional derivatives are uniformly bounded; polarization bounds all second derivatives there. The gradients of the convolutions are equibounded by the local Lipschitz bound. Compactness of their gradients or the limit \(W^{2,\infty}\) estimates give a \(C^{1,1}\) representative of \(F\), agreeing with its actual continuous values. This reasoning applies through the mouth using the genuine smooth cap extension of the reference, not merely on the open annulus. Dividing (9) by coordinate parameter distance in any direction now gives
\[
                              dF^*e_{\rm Eucl}=g_0
\]
pointwise. It suffices that \(F\) is an immersion here; global embeddedness of the limit is unnecessary to the restricted maximum proof.

For completeness the Gaussian curvature identity needed in (6)–(7) holds almost everywhere for this limit. In local coordinates with \(F_i=\partial_iF\), the normal \(N=F_1\times F_2/|F_1\times F_2|\) is Lipschitz and \(F_{ij}\in L^\infty\). Differentiating the now *exact* smooth metric gives \(F_{ij}\cdot F_l=\Gamma^m_{ij}(g_0)_{ml}\) almost everywhere. Write \(F_{ij}=\Gamma^m_{ij}F_m+b_{ij}N\), with symmetric bounded \(b\). In distributions use
\[
 0=\partial_i(F_{jk}\cdot F_l)-\partial_j(F_{ik}\cdot F_l)
                           -F_{jk}\cdot F_{il}+F_{ik}\cdot F_{jl}.
\]
This follows from commuting mixed derivatives on smooth mollifications of \(F\); their bounded second derivatives converge strongly in finite \(L^p_{\rm loc}\), so all displayed products pass to the limit. Substitution gives the ordinary Gauss identity \(b_{11}b_{22}-b_{12}^2=K_0\det g_0\) almost everywhere, since the tangential Christoffel and derivative terms are exactly those of the fixed metric. Also \(\partial_iN=-b_{ij}g_0^{jk}F_k\) almost everywhere. Consequently the absolute area Jacobian of \(N\) relative to \(dA_0\) is \(|K_0|\), and the planar projection \(\Pi N\) has no larger one.

Only the upper image-area inequality is needed. In a coordinate chart a Lipschitz map into \({\mathbb R}^2\) is differentiable almost everywhere. At a differentiability point, the image of a radius-\(h\) disk lies in the Minkowski sum of its differential ellipse and a disk of radius \(o(h)\). The area is at most \(\pi h^2(|\det Df|+o(1))\), by the parallel-area formula for this convex ellipse (or its elementary enclosing parallel strips); its perimeter is bounded by the Lipschitz constant times \(2\pi h\). This also holds for a collapsed ellipse. Choose arbitrarily small such disks where the central determinant is also approximated by its integral mean, take a disjoint Vitali covering to within null sets, and let the error bound tend to zero. Lipschitz maps send planar null sets to planar null sets by a square covering. Equivalently this is the upper inequality of the Euclidean area formula. It gives \(|f(E)|\le\int_E|\det Df|\) on measurable chart sets by the same argument at their density points or by decreasing open neighborhoods; patch with finitely many chart pieces of disjoint interiors. The piecewise smooth boundary of (1) has image area zero. Apply this to \(\Pi N\), paying both normal signs as in (7).

Uniform convergence of \(F_n\) on the prescribed complete cap regions gives \(F\) there equal to the actual prescribed cap position at \(d_\infty\). Since \(F\) is \(C^1\) through the mouth, its upper derivative agrees there from the open cap side. The strict positional and derivative bounds (3), the material length estimates and the restricted maximum proof in §2 all still hold. Thus (7) applies also to \(F\), contradicting (6). This proves the asserted positive separation. If an alternative initial interpolation in the optional R1134 transition had introduced a displacement even at (xle .50), exact flatness of those flanks would need a new estimate. The proof with such a fixed alternative still works whenever both flank anchor-route lengths are (<.20) and the added integral of (|K_0|) over the two left flanks is (<9.9\cdot10^{-5}): the upper cut bound would be (1.054+.20<1.28) and the doubled new budget in (7) would still be less than .0002. For any fixed smooth near-identity interpolation with uniform (C^2) displacement tending to zero as the initial cap parameter tends to zero, both strict bounds hold for sufficiently small positive parameter, by continuity of these lengths and curvature integrals on the fixed compact charts. This latter observation is a statement about selecting the initial reference, not a right to alter a previously frozen metric. No such second choice is needed for the axial localization above.

The same compactness proof permits uniform errors tending to zero in the *positions on the complete caps* along such a sequence. Mere convergence of a few isolated position marks would not imply inheritance of the one-sided mouth derivative.

The geometry previously proved for the nonisometric comparison families is unchanged. Those families obey the all-pair end-chord bounds, have the whole signed normal tube and macroscopic held-distance, and R1142 gives real local and finite whole-maximum improvements from its specified state. The new obstruction concerns their particular initial metric and macroscopic cap data, allowing the complete remaining position field to vary. It rules out an arbitrarily accurate fixed-reach continuation for those data. Its nonnumerical separation does not decide on which side of a prescribed positive tolerance \(10^{-6}\) the best finite realization lies. A different reference curvature budget or a different actual cap mouth trace changes the argument; a new preparation would have to pay its own full cap and wall geometry.
