# R929. Broad spatial transitions on the matched Enneper material

## 1. Positions, both end jets and the entire projected disk

Use the exact R924 metric and its two open Enneper collars, each of width \(\epsilon=1/2048\). The physical interval between the two rim labels is \(L=47/40\). Its constant term, radial clock, original hard disk, tilted annulus, two remaining shoulders, positive two-amplitude cone and marked stationary body are retained. The following width measures a spatial transition in its initial curve parameter. It does not alter the open collar width or the prescribed metric.

For \(j=l,r\) select \(w_j>0\), \(\chi_j(x)=1-S_5((x-\epsilon)/w_j)\), \(a_j(x)=\int_0^x\chi_j\), \(\delta_j=\epsilon+w_j/2\). Extend the smoothstep by its constant endpoint values. Put
\[
 v={x-a_l(x)+a_r(L-x)-\delta_r\over L-\delta_l-\delta_r},\quad
 A=E_l(a_l(x),\phi),\quad B=E_r(-a_r(L-x),\phi),\quad
 Y=(1-v)A+vB+4b(\phi)v(1-v)e_z .
\]
The two physical Enneper formulas and their rotations, translations and scales are those of R917. For the analytic construction choose \(w_l=w_r=1/10\). The new default has transition width \(204.8\epsilon\) at each end. It agrees with both original positions on the complete open collars, as do its first and second derivatives in both variables. Its extensions \(a_j\) saturate at \(\delta<.05049\). The two changing speeds \(\chi_l(x),\chi_r(L-x)\) have disjoint supports. Thus \(v'\ge0\), and one of \((1-v)\chi_l,v\chi_r,v'\) is positive at each point.

For the left radius, \(r_0<.754\), \(r-r_0\le\delta/(1+.75^2)\), and hence \(r<.787\). For the right \(r_r\ge r_--\delta/\lambda>.0294\), \(1.128<j=\lambda r_r<1.181\). (Directly \(j\ge\lambda r_--\delta>1.128\).) The left projected norm is below \(r+r^3/3<.950\), the right below \(1.005j<1.188\). Write \(A_h=r e^{i\phi}-r^3 e^{-3i\phi}/3\). Relative to \(j e^{i\phi},ij e^{i\phi},e^{i\phi}\) the right horizontal position, angular derivative and unit radial derivative have errors \(<.005j,.008j,.009\), from the true tilt and \(r_r<.033\). The planar cross product of the chord with \(A_{h,\phi}\) is at least
\[
 (j-r-r^3/3)(r-r^3)-.005j(r+r^3)>.04 .
\]
Its cross product with \(B_{h,\phi}\) exceeds \(j(j-r-r^3/3)-.005j^2-.008j(j+.950+.005j)>.17\). For the radial derivatives the two same-side cross products are the strictly positive true polar Jacobians. The mixed ones are bounded below by \(j(1-r^2)/(1+r^2)-.008j>0\) and \(r-r^3-.009(r+r^3)>0\). The angular derivative of \(Y_h\) is the convex combination of the two angular derivatives. Its radial derivative combines the two unit radial derivatives and the chord with the nonnegative coefficients above. The full horizontal determinant stays positive. The degree difference of the two strictly separated, degree-one star boundary circles now gives exactly one preimage in the annulus and zero outside it, as in R924 §2. Joining its open collars to the two prescribed pieces gives an embedded disk up through the tilted annulus.

## 2. A common material clock and a uniform length root

For the true endpoint chord the horizontal norm is \(<.579\) (R914 §4). Put \(W=r_0^2-\lambda c r_-^2,\ V=\lambda d r_-\), with \(c,d\) the R917 tilt cosine and sine. The vertical difference from left to right is
\[
 .16+W-2W y^2-V y+(\lambda d r_-^3/3)\cos3\phi,\qquad y=\cos\phi .
\]
If the opposite horizontal tilt convention is used, the signs of both odd terms reverse together and the estimates are identical. The original physical formulas give \(.529<W<.534,\ |V|<.074,\ |\lambda d r_-^3/3|<.00003\). Completing the square bounds the upper end by \(.16+.534+.074^2/(8\cdot.529)+.00003<.696\). The lower end exceeds \(-.449\). Thus the actual chord has length \(<.906\).

Let \(\ell(b,\phi)=\int_0^L|Y_x|dx\) with constant \(b\) on that meridian. Integrating the two radial profile terms costs at most \(\delta_l+\delta_r\). Replacing the chord in the \(v'\) term by the true endpoint chord costs at most the same sum. With \(dv=v'dx\), the remaining integral is bounded by Cauchy–Schwarz and \(\int_0^1(4-8v)dv=0\). Hence
\[
 \ell(.10,\phi)\le 2(\delta_l+\delta_r)+\sqrt{.906^2+16(.10)^2/3}<1.14<L .
\]
At \(b=3\) the height at \(v=1/2\) is greater than \(3-.620\); the two hard endpoint heights are below .570 and .275. Its two vertical excursions already exceed \(L\). The strictly regular projected meridians give smooth dependence of the norm integral. This integral is convex in \(b\), so its root above .10 is unique with \(\ell_b\ge(L-1.14)/(3-.10)>.012\). This supplies one periodic positive function \(b(\phi)\) and the positive angularly dependent arclength coordinate \(\xi=\int_0^x|Y_x|du\). Both ends of the corresponding inverse are the identity throughout the whole true open collar, since total mass is exactly \(L\). Thus the resulting analytic bridge has meridional Gram equal to one everywhere and gives both exact end six-jets at every phase. The mixed and angular metric equations still have to be solved. The R917 conditional diameter \(<3.99\) retains its full continuous metric premise.

## 3. A normal-chord comparison throughout the departure collar

The supplementary R924 note identifies an ordered tangent ball violated by every full narrow insertion in its original coefficient box. Here the thirty physical shape terms are \(q_j [u(1-u)]^3 M(\phi)\), multiplied for the second radial mode by \(2u-1\), with \(u=\max(0,\min(1,(x-\epsilon)/(L-2\epsilon)))\), five real angular modes \(M\), three Cartesian directions and \(|q_j|\le.65\). They have zero two-jets at both open collars. These terms use physical departure distance directly even when \(v\) is still close to zero.

On every material meridian of the two-width-\(.10\) chart, take \(0\le x\le2\epsilon\). In this interval \(B\) is fixed. Differentiating \(S_5(z)=10z^3-15z^4+6z^5\), with \(0\le z\le\epsilon/.10\), gives
\[
 1-\chi_l<.0000012,\quad |\chi_l'|<.0072,\quad
 v'<.0000012,\quad |v''|<.0068,\quad 0\le v<2\cdot 10^{-10}.
\]
The final bound also follows from \(x-a_l(x)\le(5/2)(x-\epsilon)^4/w_l^3\). The true Enneper unit geodesic has \(|A_s|=1,\ |A_{ss}|<2\). Indeed the angular conformal radius is intrinsic and its largest absolute principal curvature is \(2/(1+r^2)^2\). Here \(|B-A|<.906+\delta_l+\delta_r<1.008\). For each normalized shape mode, direct differentiation for \(u\le .00042\), \(u'<.853\), gives first derivative \(<.00000046\), second derivative \(<.0019\); the factor \(2u-1\) adds at most \(2u'u^3\) and \(4u'\cdot3u^2u'\), respectively, already within these bounds. For every fixed \(0\le b\le3\), including any admitted finite length root, the full perturbed meridian hence satisfies
\[
 |Y_x|>.9999,\qquad
 |Y_{xx}|\le 2+.0072+2(.0000012)+.0068(1.008+12)+24(.0000012)^2+19.5(.0019)<2.14.
\]
This estimate uses just the requested angular meridian, with no bound on \(b_\phi\). For two points on it at distance \(h\le2\epsilon\) in the raw parameter, the true chord satisfies \(|\Delta|\ge h(.9999-1.07h)\). With either source order and either unit-normal sign, \(|N\cdot\Delta|\le1.07h^2\). Consequently at every regular point \(|\Delta|^2>2(.12)|N\cdot\Delta|\) for all such distinct pairs. This includes both orders of the former counterexample at \(\pi/2\), every angular label, every allowed coefficient and every phase. Cross-meridian comparisons and farther points participate in the full-shell tests.

For the analytic zero-control bridge, all points have height \(>-.620\): the left side has \(z\ge-r^2\), and the right continuation has \(z>.0453-.05049>-.0052\). All lower marked parts lie below \(-1.81\). For \(v\le.53\) the horizontal radius is below \(.950(1-v)+1.188v<1.077\), while the static upper annulus and curved shoulder start outside 1.319. For \(v\ge .53\) the height is above \(-.620(1-v)-.0052v>-.295\), while every static point has height at most the original binary value of \(-.61\). The entire marked static body clears this bridge by more than \(2(.12)\) at all relative angles, in both material orders and for both signs. The narrower R924 proof of clearance from the short cone and reference outer turn used different horizontal and height bounds; the broadened shapes require their own measurements there.

The numerical family additionally includes unequal widths, wider departures and a broader arrival. Each pair selects one spatial world on this same \(g\). Computational roots, density polynomials, both normal-chord orders, curvature, all registered grid Grams and the other two shoulders have their actual independent finite readings. The analytic unit-speed and global embedding statements in §§1–2 concern the stated default zero-control world. Neither those statements nor the meridian comparison proves global normalized reach, whole-time isometry or macroscopic unregistered separation.

## 4. The same-height contact, a longer genuine length root and independent end displacements

A second comparison reaches beyond the thin strip in §3. It excludes the fully inserted \((.10,.10)\) world with the thirty distributed modes and no extra departure pulse, at the original \(.03D\) requirement. Use the raw angle \(\pi/2\), \(q=Y(\epsilon,\pi/2)\) and \(s=x-\epsilon>0\). At \(x=.16\) one has \(a_l=\epsilon+.05\), \(v>.10\), \(A_z-q_z>-.05\) and \(B_z-A_z>.68\) by R917's two true axial endpoints (the right decreases in radius). At these angles three out of five real Fourier factors can be nonzero, so each Cartesian component of the shape displacement satisfies \(|V_j|\le3.9[u(1-u)]^3\). Throughout this interval \(u<.136,\ u<.852s,\ [u(1-u)]^2<.014\). Hence \(|V_j|<.0466s\) and \(|V_j|<.010\). For any \(b\ge0\), at \(x=.16\) the height exceeds \(q_z\). At departure the prescribed tangent points down. There is a second point with height exactly \(q_z\).

At every intervening \(x>\epsilon\), \((a_l-\epsilon)+v(L-2\delta)=s\). The axial horizontal velocity is \((1-r^2)/(1+r^2)\in(.22,.29)\). The difference \(B_y-A_y\) lies between .47 and .58, since the far point retreats by at most .05049 from its actual rim and the near point advances by at most \(.29(.05)\). Thus
\[
 \Delta y>(.22-.0466)s,\qquad
 \Delta y<.29(.05)+.103(.58)+.010<.085,\qquad
 |\Delta X|<.003\,v+.0466s<.30\,\Delta y .
\]
Here \(X\) denotes the horizontal Cartesian coordinate perpendicular to the two original \(yz\)-radii. On this meridian \(A_X=q_X=0,\ |B_X|\le \lambda d r_-^2<.003\). At the equal-height point, \(|\Delta|^2<1.09(.085)\Delta y\), whereas \(2\tau N_q\cdot\Delta\ge 2(171/3200)(.95)\Delta y\). This strict ordered-ball failure uses only the two actual spatial points. The six eventual independent end displacements below invalidate this bound whenever the departure components change. The far-end components alone vanish on this portion. The fully inserted zero-departure-pulse subfamily at these two fixed widths is skipped before any four-grid comparison. The original small-strip proof of §3 remains valid for its stated points.

The same material has an independently constructed unit-speed bridge with \(w_l=11/50,\ w_r=1/10\). Here \(r<.825,\ r_r>.0294,\ 1.128<j<1.181\). The bounds of §1 give \(r+r^3/3<1.013\), \(r-r^3>.26\). The two chord cross products still exceed \(.02\) and \(.09\) after the right errors, while the two mixed radial cross products are positive as before. Thus the projected bridge is again globally embedded. For every raw \(x,\phi\), the unarched chord \(B-A\) has horizontal length below .579, since \(j-r+r^3/3\) decreases in \(r<1\) and the rotation costs \(<.005j\). Its vertical length is \(<.811\) by the same square completion as §2 with \(.529< W_x=r^2-\lambda c r_r^2<.648\) and \(|V_x|<.074\). This time keep this actual chord in the \(v'\) integral. Hence \(\ell(0)<\delta_l+\delta_r+\sqrt{.579^2+.811^2}<1.159\), \(\ell(.004)<1.167\), and the two vertical excursions at \(b=3\) again exceed \(L\). The unique upward length root has derivative \(>(1.175-1.167)/3\). The identical open arclength argument yields both six-jets and unit meridional Gram on this second complete embedded analytic bridge.

For its full static comparisons, \(\rho_l<1.013,\ \rho_r<1.188,\ z_l>-.681,\ z_r>-.006\). If \(v\le.35\), then \(\rho<1.075\). If \(z\le-.37\) and \(v\ge.35\), positivity of the arch implies \(v<.462\) and \(z_l<-.565\). The exact Enneper identity \(\rho_l^2+4z_l^2/3=(r+r^3/3)^2\) then gives \(\rho_l<.778\), so the combined radius is \(<.969\). The alternative \(z>-.37\) clears every static point vertically at radius .12, since the original binary upper height is no greater than \(-.6099999999999999\); to retain strict rounding margin use \(z\ge-.3699\) for this alternative and \(z\le-.3699\) in the preceding estimate. With that threshold one still has \(z_l<-.565\), \(v<.462\) and the same bounds. All bottom partners are below \(-1.81\). These two ordered and two signed comparisons hold on the two genuine analytic profiles separately.

The numerical construction retains the thirty distributed terms and adds three independent Cartesian displacements at each end. On the first end put \(d=x-\epsilon,\ w=w_l\) and on the second put \(d=L-x-\epsilon,\ w=w_r\). Each direction is multiplied by
\[
 \tfrac12 S_7(d/w)[1-S_7((d-w)/.32)],\qquad
 S_7(t)=35t^4-84t^5+70t^6-20t^7 ,
\]
clipped to its constant endpoint values. Each width/initial-coefficient choice produces a distinct registered field with both full open ends fixed. The pulses can move the first part laterally or vertically while the second part has its own three independent components. For the \((.10,.10)\) early strip the far window vanishes. Since \(S_7'\le140t^3,\ |S_7''|\le420t^2\) at \(0\le t\le\epsilon/.1\), arbitrary departure coefficients of absolute value \(\le.65\) add less than .00010 to the speed variation and .58 to the second derivative bound in §3. Its same-meridian two-sided ball conclusion remains strict with \(|Y_x|>.9997,\ |Y_{xx}|<2.72\).

A separate wider departure \(w_l=.40,w_r=.10\) removes the preceding compulsory recrossing mechanism up to \(x=.16\), even with all thirty distributed coordinates, whenever the actual low-axis arch has \(0\le b\le1.60\) and the vertical departure pulse is nonpositive. In fact \(s=x-\epsilon\le.16-\epsilon\), \(y=s/.40<.399\) and
\[
 {x-a_l(x)\over s}=y^3(2.5-3y+y^2)<.094,\qquad
 {v\over s}<.102 .
\]
The first expression increases on this interval, directly by differentiating. The radial downward speed has magnitude \(2r/(1+r^2)>.95\), \(B_z-A_z<.9\), and the distributed vertical perturbation is below .0466s. Thus \(Y_z-q_z<[-.95(.906)+.102(.9+6.4)+.0466]s<0\) throughout. This is a genuine physical difference before any rate reparametrization; possible other ordered contacts and the finite root of this wider field have to be measured. No bound for this one axial path certifies the entire widened configuration.
