# R1027. The two complete cardinal caps meet the required diameter-scaled signed normal radius

Take the very same \(1/1536\) Run126 cap of R1023–R1026. For exact samples, both complete oriented caps have all ordered within-cap, opposite-cap, and cap-to-prescribed-middle normal-ball inequalities at \(r=.997\), strictly above \(.03D_0\) because \(D_0<33.20\). The same assertions hold for coefficient perturbed **real-arithmetic** splines under the explicit three-component uniform coefficient errors below. The hard part is simultaneous control of the normal change at the *same material point* through the shortened gap; a global \(O(h)\) estimate with a large unspecified constant is insufficient. No part of this result treats an arbitrary free-shoulder point as belonging to the caps.

Use \(h=1/1536,\ m=8\,2^{-16}, M=.401,\ z=Z-2,\ a=1+z\eta'\), and \(d=\mathbb E_\mu a\). R1023 defines the derivative law \(\mu\), the value law \(\rho\), and the exact single-position columns \(V,W\). R1024 gives the global three-entry metric bound; R1026 builds the .61-radius actual material neighborhoods even across the nonconvex material boundary. We retain its extension bounds \(-4.7<z<.70\) at any support touching the central gap, \(|z|<6.67\) elsewhere, \(d>.719\), and \(\|J^{\mathsf T}J-I\|<4\,10^{-7}\). On the actual disk a support touching that gap has \(-3.96<z<-.04\).

## Tightening the ideal reference levels to 1.03

On every nonflat physical lens, R940 bounds the true parallel \(T\) within \(1.2\,2^{-16}\) of the constant-azimuth parallel, and its spherical \(\partial_r n/\tau\) within \(.205\,2^{-16}\) of the constant-azimuth reference. The latter dot product in magnitude is \(\cos\delta=1/\sqrt{1.04}\). The physical angular speed is at most \(\cos\delta/1.04\) on the rise and fall, while the plateau speed is below \(5\,10^{-6}\). It follows that for the actual four modules, including the two signed reflections,
\[
        |T'|\le K=.926,\qquad |n'|<.95.
\]
On the two extended individual-pair charts with \(|z|\le12\) and \(|\eta'|\le m\), the exact physical principal magnitude is at most \(K(1+.201^2)/(1-12m)<.966\). Their true offset horizontal Jacobian at radius \(R=1.03\) has positive sign because \(1-R(.966)>0\) and \(|n_y|\ge\cos1.25\).

In R940 the longitudinal derivative of the projected signed offset, for \(|h_{\rm off}|\le1\), has baseline at least
\[
 [\cos(1.25)(1-1/\rho_c)+.2^2]/(1+.2^2),\qquad
 \rho_c=1.04/\cos\delta .
\]
The cited actual perturbation in \(n_X\) is \(<100\,2^{-16}\), and that of \(T\) is \(<1.2\,2^{-16}\). This leaves a lower bound \(>.05\). Moving each offset through a further .03 costs \(<.03(.95)/(1-12m)<.029\). Thus longitudinal projection is still increasing. At \(z=\pm12\) the additional possible transverse offset is \(1.03(.197)<.203\), and the previous bound for intrinsic transverse displacement relative to the middle is \(<.76+.003001\). The actual signed offsets of all cap points remain in the same R1019 slab \(-7.20<Z_{\rm world}-2-b'<2.35\): its upper side has \(2.05+.003001+.203<2.35\), and its lower side has \(-6.05-.755-.003001-.203>-7.20\). Projection therefore still covers the entire slab for each extended individual pair, and the two inner flat patches overlap by \(>.03\). The inserted bridges carry their true fixed horizontal plane. The same globally ordered signed levels and saturated distance coordinate as in R1019 now hold for all \(|h_{\rm off}|\le1.03\). This stronger margin belongs to the ideal reference, and will next be spent on the actual finite representation.

## Uniform vector Hessian through every cardinal cell

Retain the exact vector formulas and actual .61-neighborhood construction of R1026. Where there is no steep gap slope,
\[
 |F_{XX}|\le .926(1+6.67(6m))/(1-6.67m)^2<.933.
\]
For clarity both crossing cells at each gap boundary use the actual stop \(e=.001=1.536h\). Reorient the longitudinal coordinate to increase into the real lobe. On the positive cell the two positive triangular second-difference estimates use \(Q(h)/h^2<.067,\ [Q(2h)-2Q(h)]/h^2<.676\), giving \(|C''A|<.68K,\ |C'A|<.452Kh\) for the directrix after subtracting its affine part. The weak-\(\eta'\) transverse remainder obeys \(|C'H|<2mhK,\ |C''H|<4mK\). With \(|C''\eta|<.113/h,\ |C'\eta|<.057\), the negative-\(z\) coefficient in the bound on \(|F_{XX}|/K\) is
\[
 [ .68+4.7(4m)+4.7(.113)(.454)]/(1-4.7m)^2<.926;
\]
for positive \(z\) it is below .80, using \(d>.960\). On the negative cell \(C''A,C'A\) have bounds \(.067K,.034Kh\), and \(|C''\eta|<.723/h\). The factors for \(|F_{XX}|/K\) are below .20 and .19 for the two signs of \(z\), by the same .719 lower denominator in the positive case. Across all other clips or the start/end of an inserted bridge the small-\(\eta'\) bound applies on the entire stencil even if the second derivative changes substantially within it. The central planar stencils have zero physical Hessian.

The additional vector \(B=(CE)'-(C\eta)'V\) has \(|B|\le3hMK\). The exact rank-one leading matrix and the second matrix multiplying \(B/d\) give
\[
       \|D^2F\|\le(1+.201^2)(.933)+(1+2(.201))3hMK/.719<.973
\]
on the complete required neighborhoods, for the bilinear operator in material coordinates. None of these inequalities assumes uniform \(C^2\)-closeness to a different continuous derivative across the clocks.

## Same-material normal error below .00029

Write \(s\) for the finite foot and \(\sigma\) for the true ideal foot of the *same* \(X,Z\), and take the normal with the same continuous orientation. We detail all three possible kinds of stencil.

**No steep central slope.** On a stencil of width \(3h\), there exists a constant vector \(c\) of magnitude at most .463 with \(|T'(u)-c|<.465\). Indeed \(T'=k n\) with \(|k|<.926\); on a rise or fall its sign is fixed, including a stopped portion or a flat bridge. A support straddling the switch from the very slow positive return to the negative leg has no opposite rate larger than \(5\,10^{-6}\); the other rate transitions are separated by an actual plateau or entire bridge. The four signed reflected modules preserve the assertion. Choose \(c\) to be .463 times the signed normal at the center \(s\), choosing the dominant sign. The normal elsewhere in this stencil differs by at most \(.95(2h)\). Even including the small opposite leg, the resulting bound is \(<.465\). For an identically flat stencil take \(c=0\).

Since \(\mathbb E_\mu(\xi-s)=0\), \(\mathbb E_\mu|\xi-s|\le h/\sqrt3\) and \(|a-1|\le6.05m\), integration of \(T'-c\) gives
\[
 |V-T(s)|\le .465(1.002)h/\sqrt3
    +.463\,\frac{6.05m}{1-6.05m}h/\sqrt3 <.000176 .
\]
Also \(|\bar E-E(s)|\le m h/\sqrt3\), and \(|z(\bar\eta-\eta(s))|<2.9\,10^{-7}\) when the same value stencil is small-slope. In the oriented cross product use \(V\times W=V\times\bar E\) and \(T\times D=T\times E\), with \(|E|\le\sqrt{1+.201^2}<1.021\). The normalization costs at most \(3.5\,10^{-7}\) from the relative area bound. Shifting the exact normal to \(\sigma\) costs at most \((.95/.9992)(2.9\,10^{-7})\). This gives error \(<.000182\).

**Stencils crossing the steep central boundary.** The boundary knots are \(\pm.5\), and on the actual disks \(z\) is negative with \(|z|<3.96\). Write \(t\) for distance signed into the lobe, \(T_0\) for the flat tangent in this orientation, and take the right boundary first. Extend the flat-side value of \(\eta\) constantly into \(t>0\) as an auxiliary scalar \(\eta_*\). On the crossing stencil this is convex: its derivative rises from the negative central rate to zero with the actual stopped quintic, then stays zero. The actual active-side difference has slope magnitude at most \(m\).

On \(-h\le t\le0\), the R1026 one-active-node estimate gives \(|V-T_0|<.036Kh\). Jensen's inequality for \(\rho\), whose mean is \(s\), gives \(\bar\eta-\eta(s)>-2mh\) because the auxiliary constant continuation equals the true \(\eta\) at \(s\). Since \(z<0\), the ideal foot can move into the active side by at most \(3.96(2mh)/.9992<6.5\,10^{-7}\); if it moves farther into the central side its ideal normal stays fixed. On \(0\le t\le h\), first remove the constant derivative \(c\) under the unweighted centered law. This yields \(|\mathbb E_\mu T-T(s)|\le .465h/\sqrt3\). Only the active side contributes to \(T-T_0\), and \(|\mathbb E_\mu(T-T_0)|<.452Kh\) by the preceding positive secant estimate. Here \(1-3.96m<d<1+3.96(.057)\), so \(|1/d-1|<.185\). Normalizing the weights therefore adds at most \([.185+3.96m/(1-3.96m)](.452Kh)\). Together the two errors give \(|V-T(s)|<.000227\). In the value estimate the only central coefficient which differs from the constant continuation at the junction has weight at most \(1/6\), with deviation \(<.28Mh\). The changes in the active coefficients and the point itself add at most \(3mh\). Hence the exact normal shift from \(s\) to \(\sigma\) costs
\[
       (.95/.9992)(3.96)(.28Mh/6+3mh)<.000048 .
\]

On either crossing cell we use the cancellation
\[
 |\bar E-E(s)-(\bar\eta-\eta(s))T(s)|
       \le MK h^2/6 .
\]
It follows by integrating \(\eta'(q)(T(q)-T(s))\) on each value interval. In \(V\times\bar E\), the remaining slope difference contributes at most \(|V-T(s)|\,Mh/\sqrt3\). Put together, the cross product error at the positive cell, its normalization, and the shift to the true same-material foot are bounded by
\[
    1.021(.000227)+ MK h^2/6+(.000227)Mh/\sqrt3
        +3.5\,10^{-7}+.000048<.000281 .
\]
The negative cell gives less, using .036\(Kh\) and the \(6.5\,10^{-7}\) foot bound. At the left junction the change of coordinates \(s\mapsto-s,\ X\mapsto-X\) replaces \(\eta\) by \(-\eta(-s)\); the optional world shift and orthogonal reflections do not change any norm. The same derivative-increasing central side and the same bounds result. A stencil entirely within the central gap has an exact flat normal. If the ideal \(\sigma\) could leave the gap, it would have to travel through at least \(h\) from such a cell (allowing endpoints), whereas \(|\sigma-s|\le3.96Mh/(\sqrt3(.9992))<h\). The two preceding crossing-cell bounds already include endpoints. The clamps on the far wings are affine and the transition into a lens has small \(\eta'\). This accounts for all materials and all phases. In the global tests below we use \(\epsilon_n=.00029\) and the same-material \(\epsilon_P=4\,10^{-7}\) already established in R1026.

## Far and near center pairs at the stronger radius

If the finite chord exceeds .05, the corresponding ideal chord length \(l\) exceeds \(.05-8\,10^{-7}\). Let \(w=|n_P-n_Q|\). At \(r=.997,\ R=1.03\), the ideal squared clearance between opposite centers beyond \(4r^2\) has the interpolation margin
\[
       (1-r/R)l^2+r(R-r)w^2 .
\]
This follows by multiplying the ideal radius-\(R\) opposite-center inequality by \(r/R\). Both signs are included. In R1026's perturbation polynomial replace \(1.80,.81,.00320\) by \(2r,r^2,.00058\). Explicitly the maximum possible loss is
\[
 (2l+8\,10^{-7})8\,10^{-7}
      +2r[2(8\,10^{-7})+.00058l]+r^2[2(.00058)w+.00058^2].
\]
Completing the square in \(w\) costs less than .0000102. Since \(1-r/R>.0320,\ r(R-r)>.0328\), the remaining lower bound is strictly positive already at \(l=.05-8\,10^{-7}\) and increases thereafter. For an ordered tangent-ball test the loss is at most \((2l+8\,10^{-7})8\,10^{-7}+2r[8\,10^{-7}+.00029l]\), smaller than \((1-r/R)l^2\). Both far tests therefore hold.

For a finite chord at most .05, the ideal cap's unoffset horizontal graph on its convex slab and \(|n_y|\ge\cos1.25\) yield *material* distance
\(L\le3.18(.05+8\,10^{-7})<.16\).
The local graph proof of R1026 now works with the following explicit values, conservatively allowing also the coefficient bounds in the next section: \(\|D^2F\|\le.978,\ \|J^{\mathsf T}J-I\|<8\,10^{-7},\ |Dn(v)|<.978002|v|\). On the radius-.33 material disk about \(P\), the derivative of tangent-plane projection differs from its initial invertible derivative by at most \(.978(.33)\). It is injective there by integration on straight material lines. Its radial projected boundary has distance at least
\[
 \frac{.33(1-8\,10^{-7})-.978^2(.33)^3/6}{1.000002}>.32
\]
by the material velocity dot-product calculation of R1026. Thus the true graph contains the round projected disk of radius .32. The projection of \(Q-bn_Q,\ 0\le b\le .997\), stays within \((1.000002+.997(.978002))(.16)<.317\), and so does the complete joining segment to \(P+rn_P\). All material distances from a possible crossing in this chart to \(P,Q\) are at most \(.33+.16=.49\), with straight segments inside the actual extended disk. Their strict tangent-ball inequality follows from
\[
        1-8\,10^{-7}-.978^2(.49)^2/12>.997(.978).
\]
The negative center stays below the graph by this same inequality along its normal segment; the positive center is above. The joining segment crosses, and its two sublengths are each at least \(r\). This proves all near pairs including true endpoints of the nonconvex cap boundary. The two different caps have axial separation \(>6.50>4r\); each cap has axial separation \(>3.25\) from the prescribed middle, whose normal has zero axial component, leaving \(3.25-r>2r\) even for opposite centers.

## A quantitative coefficient tolerance

Assume the decoded coefficient errors of \(p_i,E_i,\eta_i\) are each at most \(\delta=3\,10^{-12}\) in their Euclidean norms, with the exact common uniform lattice. Model the resulting perturbed spline and its increasing foot in real arithmetic. On the actual .61 extensions and at the same spline foot, using \(d>.719,\ |z|<6.67\), the positive secant bound \(2/h\) on first derivatives gives \(|\Delta d|\le6.67(2/h)\delta\) and \(|\Delta V|<1.86\,10^{-7}\). Then \(|\Delta W|<.2011|\Delta V|+2\delta\). The full Gram changes by less than \(3.9\,10^{-7}\). For second derivatives, cubic second differences have absolute coefficient norm at most \(4/h^2\), and \(|C''\eta|\le2M/h\). In the identity for \(d^2F_{XX}\), its numerator changes by at most
\[
 (1+2(6.67))(4/h^2)\delta+
 6.67[2M/h+(4/h^2)\delta](1.86\,10^{-7}).
\]
Dividing by the perturbed \(d^2\) and allowing the remaining relative squared-denominator error in the .933 bound gives \(|\Delta F_{XX}|<.0039\). Further, \(|\Delta B|\le(4/h)\delta+(M+2\delta/h)(1.86\,10^{-7})<10^{-7}\); use \(|B|\le3hMK\) before dividing by the perturbed \(d\). Substituting in all three second-column identities, including \(|\Delta\bar\eta|\le\delta\), increases the Hessian by less than .0041. Thus the claimed .978 and \(8\,10^{-7}\) limits hold throughout the working extensions, including the negligible change \(<6.67\delta\) of the longitudinal material coordinate at fixed foot.

The position error bound used a strict value below \(3.6\,10^{-7}\) before rounding up to \(4\,10^{-7}\) in R1026. At the perturbed material foot the added coefficient and adjusted ideal-material displacement is below \(2(1+6.67)\delta\). The normal errors in the foregoing proof are below .000281 before rounding up to .00029; the first-column perturbations and normalization add less than \(10^{-6}\). Thus the stated \(\epsilon_P,\epsilon_n\) budgets persist. The small-\(X\) central bounds and the genuine material extensions have larger strict margins than these shifts. The near and far tests above therefore apply to this perturbed spline as well.

The exact-sample result applies directly to the mathematical 1536-cell cap. The numerical ODE tolerance supplies no certified bound of \(3\,10^{-12}\) on every decoded coefficient and supplies no independent interval enclosure for IEEE inverse and basis evaluation. The new entry returns the actual coefficient identities and marked six-jets. The free shoulders and all their pairs with other pieces still require the metric, curvature and thickness work on the real complete input.

Sources. R940 Git 1cebe66cd9bec5f55dc782fa488d734d35bb8272; R1019 Git aedd4d43695db80b5d57c6d0c889887af141be8c; R1023 Git 6f9a0239906327d02dc63ab8577bd120f6baa380; R1024 Git be9d85922d77ebb4e940aa55bbe3e31a8902c323; R1026 Git 3ceb76c14b14339556d9fefc1ccd36eb9bd30cb2. The substantive finite cap implementation has Git 62133c010deee39f66e16c8f1ac42b8c19e188f9.
