# R1128. The two known sleeve ends bound the Hausdorff motion even with a completely free upper cup, and a finite reorientation can be short on the whole intervening protector

Use the one marked initial sphere \(S_0=F_0(M)\) and \(g^{\rm pre}=F_0^*I\) of R1124–1125. Centers below are horizontal coordinates relative to the zero-phase rectangle center. The complete lower cup is still the moving \(D_\lambda\), \(1\le\lambda\le2\). The upper cup in the first theorem is *completely arbitrary*. Denote by \(A\) the true first R1119 exact sleeve through the first edge of the second positive reset of the upper protector, the entire flat wall, and the lower first negative component through the first edge of its first positive reset. It is enough to match the original marks on \(A\) to the stated accuracy; their derivatives need not be prescribed.

**Claim.** Suppose an embedding \(F\) has relative metric error at most \(10^{-6}\) on all material, equals \(D_\lambda\) on the original separated lower face, and satisfies \(\sup_A |F-F_0|\le .010\). Then \(d_H(F(M),S_0)<1.409 <.20D_0\), in the actual gripping world coordinates. This includes exact isometries. The initial reach used in the proof is already known. No bound on the reach or the curvature of the competing surface is needed. In particular a small nonrigid sleeve with the whole upper and lower ends subsequently solved, even to exactness, cannot furnish the desired held motion while its marked displacement remains within .010. This does not forbid a finite extension of that sleeve branch on which its actual trajectory leaves this neighborhood. We then change its physical trajectory explicitly and give a finite-angle mounting with a short connected spatial bridge on the same fixed metric.

## The original dimensions and comparison paths

Let \(m=\sqrt{1+10^{-6}}<1.000001\). Every original material path of length \(d\) has \(F\)-image length at most \(md\). Both directions of Hausdorff distance will be estimated separately. It is insufficient just to bound how far the *old* upper face is from the new upper anchor circle, since the new upper face can in principle swing outward.

Before the upper radial convexification the two original cores finish at heights of absolute value at least \(.38+2.75+.228=3.358\), including the exterior coating, and at most 3.3652. The old face in its input planar coordinates contains the rectangle \([-1,1]\times[-.70,.70]\). Indeed angular convolution changes its supports by \(<.0013\) and the net positive core padding is \(.022-.0072>.014\). It lies inside the rectangle padded by a disk of radius .024. The R1107 upper convexification moves every affected material mark by \(<.001\). The R1124 lower modification preserves the original horizontal coordinates. In particular, at the original face marks \((.99,.69)\) and \((-.99,-.69)\) on the opposite faces the lower initial height changes by at most \(.05[(.99-.89)+(.69-.45)]=.017\) toward the interior. Hence
\[
 D_0\ \ge\sqrt{(1.98-.001)^2+(1.38-.001)^2+(6.716-.018)^2}>7.10,
 \qquad D_0<7.384.                                                     \tag{1}
\]
The upper bound is R1124's whole initial one. The R1124 true signed normal product extends through .2222. Write \(r_*=.2222\).

Here are two elementary uses of that initial tube. Along a curve at distance \(d<r_*\) from \(S_0\), its nearest-point projection to \(S_0\) has speed at most \(r_*/(r_*-d)\) times its own speed. In real normal coordinates the two tangential singular factors are \(1-\ell k_i\), with \(|k_i|\le 1/r_*\), so this holds also across the regular \(C^2\) joins. Consequently points on \(S_0\) at chord length \(d<2r_*\) admit a path in their *actual* initial metric of length at most
\[
 J(d)=-2r_*\log(1-d/(2r_*)).
                                                                         \tag{2}
\]
Project the whole chord and use the pointwise bound by \(\min(v,d-v)\) for its distance to \(S_0\). This argument needs neither curvature bounds for \(F\) nor the false inference that a short spatial chord by itself is a material path. A raw pre-convexification path in the upper protector/cup is everywhere within .001 of \(S_0\). Its projection therefore has length at most \(r_*/(r_*-.001)\) times raw length. At the raw endpoint the projected point and the true marked upper reference point differ by at most .002, whose connector costs \(J(.002)<.00202\). At an unchanged start there is no such cost.

Let \(A_+\) be the last upper circle in \(A\), at \(.742<\alpha_3<.750\). Its axial height \(z_A\) is independent of angle and satisfies \(2.401< z_A<2.463\), by \(z_A=.38+2.75\alpha_3-.228\sin\theta_p,\ |\tan\theta_p|\le .225/2.75\). Its horizontal outline is the centered smoothed rectangle plus the actual disk of radius \(.25+e\). Here \(0\le e\le .0282\), as follows from the original exterior-parallel formula (or the nonnegativity proof for the R1105 quartic troughs); for the bounds below one only needs \(e\ge-.00077\), immediate from \(d\ge0,\ |\tan\theta_p|\le.225/2.75\). Its horizontal half-height is \(<.980\) from \(.70+.0013+.25+.0282\). The whole solid \(\Omega_0\) enclosed by \(S_0\) has half-width in \(y\) less than .982 on the entire original sphere, including the upper .001 modification. Thus
\[
    p\in\overline{\Omega_0}\quad\Longrightarrow\quad
                       {\rm dist}(p,S_0)<.982 .                       \tag{3}
\]
For a point inside, exit the solid in the nearer of the two \(y\) directions along its line, in the connected interval containing the point; the two exit distances have sum bounded by the overall width.

We shall use the genuinely enclosed comparison box
\[
 {\cal Q}=[-.998,.998]\times[-.698,.698]\times[-3,3]
                    \ \subset\Omega_0 .                               \tag{4}
\]
On this height range the raw wall and side sections contain the rectangle plus a disk of radius at least .245: use the support-error .0013, baseline radius .25 and slope cost \(<.00077\), with \(d\ge0\). The raw true lip starts at height \(>.38+2.75-.019>3.11\); the actual upper change is \(<.001\) and the lower change is confined to its far near-horizontal end. Hence the box lies a positive distance from each raw boundary throughout the fixed original terminal modifications. Tracking the bounded inside component along these small modifications preserves (4), or use directly its central interior point and the unchanged positive separation from the box's entire connected set. The same initial half-width in \(x\) is \(<1.282\).

From \(A_+\) to the upper true face rim at the same original horizontal normal mark the raw path length is bounded by
\[
  2.75(.258)\sqrt{1+(.225/2.75)^2}
     +.228(.225/2.75)
     +.007\pi/2+.0002+.228\pi/2 <1.102 .
\]
The first two terms integrate the true parallel meridian element from \(A_+\) to the proximal vertical lip edge, including the endpoint turning difference. The remaining terms are the full core convolution turn length plus its coating angle integral. Applying the upper projection estimate and the marked end connector gives a genuine path length \(<1.115\), also for any intermediate original point. On the upper face itself the physical radial map \(X\mapsto O+(X-O)/(1+\delta|X-O|)\) is contracting in the Euclidean metric (radial singular factor \((1+\delta|X-O|)^{-2}\), tangential factor \((1+\delta|X-O|)^{-1}\)). Thus a line segment of the raw convex planar face still supplies a true path no longer than that segment between its marked images.

On the lower side let \(A_-\) be the last circle of the lower first negative component, \(\alpha_1>.242\). From it to the lower old lip entrance at the same angular mark the unchanged material path costs
\[
          2.75(.758)\sqrt{1+(.225/2.75)^2}+.228(.225/2.75)<2.112.
\]
This portion of the lower reference really is unchanged in R1121/R1124. At fixed normal angle the raw lip inward horizontal spend and axial drop from the vertical entrance to its full face are each \(<.228+.0072=.2352\). The lower reference keeps the whole horizontal projection. Its inward height on the altered part lies between the raw height and the value \(P+Q\) from the original face plane, via a cutoff between zero and one. On the entire lip \(P+Q<.05[(1.281-.89)+(.982-.45)]<.047\), and is nonnegative; both bounds are within the stated axial range from the face. At the actual face rim \(P+Q\) is itself nonnegative and \(<.023\). Therefore the true lip entrance and that marked lower face rim have each spatial coordinate expenditure bounded in horizontal norm and axial difference by .2352, and chord \(<.333\). The same holds for each intermediate lip point relative to its own same-angle face rim: all their heights belong to the same interval of length .2352, even where the cutoff depends on \(r\) very rapidly. Equation (2) supplies a genuine connecting path of length \(<J(.334)<.623\) in the actual fixed \(g^{\rm pre}\). This estimate uses no unrecorded cutoff derivative. Consequently at every point of the straight-protector portion between \(A_-\) and the old lip entrance, the smaller of the two actual material routes to \(A_-\) and to the lower face rim is at most
\[
                      (2.112+.623)/2 <1.368 .
\]
For a point of the curved or altered lower lip the second route alone costs \(<.623\). On the entire lower original face the displacement of \(D_\lambda\) from \(D_1\) is \(<.008\), *throughout* \(1\le\lambda\le2\). The horizontal increments obey \(|X_\lambda'-1|<.00377,\ |Y_\lambda'-1|<.00094\), and vanish respectively up to .89 and .45 in absolute coordinate. The vertical change has opposite signs in its two terms, with magnitude at most \(\max(P,Q/2)<.007\) since \(|x|<1.024,\ |y|<.724\) and \(|P'|,|Q'|<.05\). These bounds include the marked face rim. Joining via a nearest of the two eligible true endpoints gives **each direction** of the lower-side Hausdorff estimate \(m(1.368)+.010<1.379\). For old-to-new use the original path and the endpoint's displacement; for new-to-old use its actual \(F\)-image and the same marked endpoint. No pointwise material displacement bound of twice this radius was substituted for the image distance.

## The upper cup without any pose, normal or proximity hypothesis

The old-to-new direction is short on the upper annulus and round by the previous \(1.115\) material path to \(A_+\). For an upper face mark the true old height differs from \(z_A\) by \(<.966\). Its raw planar position is inside the outline of \(A_+\), whose support exceeds each raw face support by \(>.22\) on the same actual normal circle. The face mark's horizontal change \(<.001\) preserves inclusion. The distance to this outline of any interior planar point is at most its half-width in \(y\), \(<.980\), by the line argument of (3). Therefore the old spatial point has distance to some *old* \(A_+\) point \(<\sqrt{.980^2+.966^2}\). The selected marked \(A_+\) point has moved by at most .010. This gives \(<1.388\) from the old upper face to the whole new image.

In the reverse direction, the place where a free upper face could matter, use true material paths. For points preceding the face use \(m(1.115)+.010\). Let \((x,y)\) be any *raw* upper face point corresponding under the upper radial map to the original material mark in question. Write \(d\) for its planar distance to the raw face boundary. If \(d\le .27\), the contracted planar segment, the rim route above, and the anchor displacement give \(m(1.115+.27)+.010<1.396\) from its new position to \(S_0\).

Suppose \(d>.27\). The raw outline is contained in \(|x|<1.024,\ |y|<.724\), hence the entire radius-.27 disk inclusion implies \(|x|<.754,\ |y|<.454\). Its vertical line meets the *raw face* at \((x,\pm b_f(x))\), where \(b_f\le.724\). The true face marks to these two rim points have actual path lengths at most \(b_f\mp y\). The two \(A_+\) marks reached via the same normals as those rim points have the form
\[
              a_\pm=(x+\delta_x,\ \pm b_A,\ z_A),\qquad
              |\delta_x|<.001,\quad .948<b_A<.980 .                 \tag{5}
\]
Here is why these are real material marks rather than two points chosen on a rectangular approximation. The \(x\)-coordinate lies well inside the original long horizontal edge. A normal on the raw upper face at this \(x\) must lie within .001 of the vertical edge normal: otherwise the support point at directions whose convolution only sees one corner has \(|x|\ge\cos(.001)\) before outward face padding; one whose convolution sees a vertical *side* near a horizontal normal also has \(|x|\ge\cos(.001)-.70\sin(.001)>.998\). Thus \(|n_x|\le.001,\ n_y\ge\cos(.001)\) at the upper crossing. Each true \(A_+\) point is the *same* convolved rectangular support point plus its scalar padding; the difference from the face marker equals a scalar \(<.29\) times \(n\). Reflection in \(y=0\) gives the common \(\delta_x\). The vertical component of the convolved support point near the upward normal is at least \(.70\cos(.001)-\sin(.001)>.69899\), since all exposed points before rotation have height .70 and horizontal coordinate in \([-1,1]\). Its additional \((.25+e)n_y\), \(e\ge-.00077\), gives \(b_A>.948\). This proves (5) including the possible edge-normal convolution region.

For \(q=F(\text{that upper face mark})\), the split true paths and .010 displacement give
\[
             |q-a_+|\le 1.855-y,\qquad |q-a_-|\le1.855+y .
\]
The estimates follow from \(m(1.115+.724\mp y)+.010\), uniformly for all signs of \(y\). Set \(p=(x+\delta_x,y,z_A)\), \(w=(1+y/b_A)/2\). Multiply the two squared bounds by \(w\) and \(1-w\). Since \(p=w a_++(1-w)a_-\), subtract the true variance \(b_A^2-y^2\). This gives
\[
          |q-p|^2\le 1.855^2-b_A^2+
                       2y^2[1-1.855/b_A]\le1.855^2-.948^2<1.596^2.
\]
The entire ball of radius .240 about \(p\) lies in the actual box (4), by \(|x+\delta_x|<.755,\ |y|<.454,\ 2.401<z_A<2.463\). Thus \(q\) is within \(1.596-.240=1.356\) of that box. If it lies outside \(\Omega_0\), the segment to its nearest box point crosses \(S_0\), giving the same bound on its distance. If it is inside, (3) gives the better bound .982. This bounds every new upper face point without placing the upper cup near an independently prescribed rigid pose or assuming it is convex after motion. Together with the covered lower, middle and upper marks these strict estimates give \(d_H<1.409\), proving the claim, including the \(10^{-6}\) neighborhood by physical lengths alone.

A small-phase full metric tolerance alone therefore cannot remedy the lack of visible motion on the previous near-base mounting. Conversely for any fixed reduced-input family in which the anchored sleeve stays .010-close on its full phase range the claimed obstruction holds on that whole range. We do not infer a bound on a large continuation of that sleeve when its marks do change by more than .010. The argument did not use an unbounded derivative of the metric or the closedness of a smoothing-operator range.

## A different continuous physical mounting on the same metric

The preceding statement calls for actually moving the extensive known sleeve. Here is a finite reorientation with an explicit two-dimensional short body connecting it to the original lower end. It keeps the complete angular and mixed metric entries on that active raw protector, including the original noncircular section; no choice of a distant free cup is being asked to create the stroke by itself.

Use physical vertical coordinate \(z\) increasing upwards. Take \([z_s,z_e]=[-2.90,-1.16]\) inside the unmodified lower protector, below \(A_-\) and above the changed lower lip. Choose a smooth increasing cutoff \(P_0\) on \([0,1]\), flat at both ends with \(P_0(1-x)=1-P_0(x)\) and \(0\le P_0'\le1.16\). One construction is the normalized integral of a smooth symmetric function between zero and one which equals one on \([.06,.94]\), positive inside and flat at the ends. Set \(\phi=t(.48)P_0((z-z_s)/(z_e-z_s))\), extended constantly below and above, \(0\le t\le1\). Write \(k=\partial_z\phi\ge0,\ U=(\sin\phi,0,\cos\phi),\ E=(\cos\phi,0,-\sin\phi)\). Define a bent axial curve by
\[
 \Gamma(z_s)=z_s e_z,\qquad
 \Gamma'=(1-1.29k)U,\qquad
 {\cal B}_t(X,Y,z)=\Gamma(z)+X E(z)+Y e_y .
\]
Thus below \(z_s\) the map is identity, above \(z_e\) one single proper rigid pose moves the whole assembly. It starts identically at \(t=0\). In the original enclosing horizontal strip \(|X|<1.282\)
\[
 \partial_z{\cal B}_t=[1-k(1.29+X)]U,\quad
       0.17<1-k(1.29+X)\le1,\qquad k\le .48(1.16)/1.74 .
                                                                         \tag{6}
\]
Consequently the differential never expands *any* ambient vector on the entire strip and it is nonsingular there. It is one-to-one there globally: for each fixed \(X\) the world vertical coordinate is strictly increasing from \(-\infty\) to \(+\infty\) with derivative \([1-k(1.29+X)]\cos\phi\); at fixed world height the world horizontal coordinate increases with \(X\) with derivative \(1/\cos\phi\) by the two-dimensional Jacobian. The \(y\) direction is unchanged.

On the actual bare lower moulding field write \(X,Y\) for the full two components of \(C_0(s)+e(u)n_0(s)\), using its own true arclength \(u\), whose \(z_u\) has the appropriate downward sign. Because \(F_s=H T_h\) is horizontal and \((X_u,Y_u)=e_u n_0\), its transported rows are exactly
\[
 g^{\cal B}_{ss}=H^2,\qquad g^{\cal B}_{su}=0,\qquad
 g^{\cal B}_{uu}=e_u^2+z_u^2[1-k(1.29+X)]^2\le1 .                    \tag{7}
\]
The whole connected protector bridge is pointwise short on the same baseline \(g^{\rm pre}\), not merely short for one chosen material chord. Its axial length is spent explicitly. The defect in the last row is real: at a station where \(P_0'\ge1\) and \(t=1\) take its rightmost normal mark, \(X>1.24\). Then the bracket in (7) is \(<1-(.48/1.74)(2.53)<.303\) and \(z_u^2\ge1/(1+(.225/2.75)^2)>.993\), giving \(1-g_{uu}^{\cal B}>.90\). This construction does not purport to absorb it into \(10^{-6}\).

At \(t=1\), using \(\sin a\ge a\sin(.48)/.48\) on this interval and \(\int_{z_s}^{z_e}P_0\,dz=.87\), the arriving horizontal center at \(z_e\) obeys
\[
   \Gamma_x(z_e)=\int_{z_s}^{z_e}\sin\phi\,dz
                      -1.29(1-\cos .48)
       \ge .87\sin(.48)-1.29(1-\cos .48)>.254 .
\]
The rightmost original \(A_+\) mark has \(X>1.248\) from the padded support at its rightmost midpoint and \(z_A>2.401\). Its new \(x\) is \(>.254+(2.401+1.16)\sin(.48)+1.248\cos(.48)>3.00\). The whole old surface has \(x<1.282\). Thus this actual sleeve point alone gives held distance \(>1.71>.20D_0\). It is a distance from the whole initial surface; this direction of the Hausdorff metric does not require an estimate on the free upper cup.

One can use the nonrigid upstream marked data itself in mounting (6), rather than forcing the positive sleeve to remain a rigid copy of its initial geometry. For example take the already existing R1119/R1125 upper ring, full wall and lower passage through \(A_-\) at its true small parameter \(\sigma t\), with fixed positive \(\sigma\) chosen so their unmounted spatial changes are \(<.002\) and their lower end has \(z>z_e\). This changes the physical phase trajectory used for the new attempt explicitly. Keep these actual fields and extend their small changes by smooth spatial cutoffs in collars of their previously solved sides, dying out strictly above the active mounting zone. At the lower side this is possible since the true \(A_-\) end height is \(>-.38-2.75(.25)-.019> -1.087\), with open space before \(z_e=-1.16\). At the upper end preserve the original smooth comparison outside another collar, or use its earlier actual small-parameter disk and unconstrained connection. Apply the single common proper pose above \(z_e\) to *all* of them. The resulting actual upstream field is exactly isometric on the previously determined sleeve, its physical \(A_+\) mark retains the strict whole-image stroke just proved, and its moved lower \(A_-\) position/frame are no longer within the excluded hard neighborhood. The supplied nonrigid angular data are those of one ring, not independently specified traces at the two wall rims. The middle protector on the active region of (6) remains precisely (7). On the lower disk retain \(D_{1+t}\), with its proven nonzero, whole-circle phase changes, its original open grip \(>1.99\), and the four exact angular sectors of R1125 if desired. These lie strictly below \(z_s\). Extend this lower terminal motion by the prior true spatial cutoff away from its paid regions, keeping the central active bridge unchanged. Subdivision or phase reparametrization does not change the once frozen \(F_0,g^{\rm pre}\). The smooth joins outside the paid regions are spatial joins, not metric certifications. Embeddedness of the base body under (6) follows from its ambient injectivity; choosing the already free small terminal changes in the earlier construction small in \(C^1\), and the upper \(\sigma\) small, its marked proper local seams and compact off-diagonal separation persist for the whole compact phase interval. Alternatively the two terminal neighborhoods may be intersected with transverse cuts on which their original open embeddings are stable, while the common mounting is rigid on those neighborhoods. The true endpoint \(D_{1+t}\) itself is embedded at every phase independently by its positive horizontal derivatives.

At this point no quantitative full normal radius of the finite mounting (6) has been established. Its finite strain, its relative endpoint constraints, and the cost of its near-base cap transitions cannot inherit a reach bound from an unmounted comparison by continuity at \(t=0\). In particular the positive resets traversed by its variable axis warrant checking their actual radial normal curvature after the factor in (6). The new mounting supplies a concrete finite stroke and nonexpanding two-dimensional middle bridge on the retained initial metric. The all-phase three-Gram, full normal tube and noncongruence of a completed refit are still open.
