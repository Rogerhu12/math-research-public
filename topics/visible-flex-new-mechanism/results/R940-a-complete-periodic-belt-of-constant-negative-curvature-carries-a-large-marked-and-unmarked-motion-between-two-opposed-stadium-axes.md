# A negatively curved belt with two complete moving boundaries

There is a smooth family of embedded compact annuli with exactly the same metric of constant Gaussian curvature \(-.0016\). Each annulus, including both boundary components, has reach at least \(.98\). Its initial diameter is below \(9.234164\), the four-point material rigid-quotient displacement is greater than \(2.91498864\), and the Hausdorff distance of the two **annulus images** modulo rigid motions exceeds \(.10429757\). Its transverse material width is \(.60\). These statements apply to the whole continuous family. A closure must still attach compatible surfaces to both full end circles and check their complete ambient geometry.

## One arclength clock on different strictly convex sections

For \(\tau\in[0,.95]\) take the positive planar curvature radius
\[
 R_\tau(\theta)=1+22[(1-\tau)\cos^{64}\theta+\tau\sin^{64}\theta].
\]
Parametrize the tangent by \(T=(\cos\theta,0,\sin\theta)\) and material arclength \(s=\int_0^\theta R_\tau\). Central symmetry closes the circle, the period \(L\) is independent of \(\tau\), and reflection symmetry places the four axis ends at the same quarter-arclength labels throughout. Each circle bounds a convex disk and has reach at least one. Indeed all its inner parallels of offset below one remain strictly convex regular circles with the same normal parameter, and the outer projection is unique by convexity. In normal-angle support coordinates the inward parallel of distance \(t<1\) has curvature radius \(R_\tau-t>0\). This also gives the usual planar unit rolling disks.

Set \(d=.04,\ W=.30,\ P(v)=\cosh(dv)\). On \(|v|\le W,\ s\in\mathbb R/L\mathbb Z\), prescribe
\[
 g=dv^2+P(v)^2ds^2.
\]
At \(v=0\) let \(X=\Gamma_\tau(s),\ X_v=e_y,\ N=T\times e_y\). In the orthonormal frame \((X_v,E=X_s/P)\) write the second form as \(\left(\begin{smallmatrix}n&m\\m&k\end{smallmatrix}\right)\). Initially \(k=1/R_\tau,\ m=0,\ n=-d^2R_\tau\). In particular the centered circle is a geodesic and the true second derivative along \(v\) points along \(nN\). An extruded flat cylinder would have different second data on this circle.

## Periodic characteristics with a uniform real interval of existence

The orthonormal Codazzi equations are
\[
 k_v=m_s/P+\alpha(n-k),\qquad
 m_v=n_s/P-2\alpha m,\qquad \alpha=P'/P,
 \qquad n=(m^2-d^2)/k .
\]
Put \(p=(m+d)/k=\tan A,\ q=(d-m)/k=\tan B\). Direct substitution gives
\[
 A_v+(q/P)A_s=\alpha q,\qquad B_v-(p/P)B_s=\alpha p.
\]
Both initial angles are \(\arctan(dR_\tau)\). These are diagonal strictly hyperbolic real equations. Local smooth existence and dependence on the smooth periodic data follow from the characteristic Cauchy theorem, or from [Kato's symmetric hyperbolic Cauchy theorem](https://doi.org/10.1007/BF00280740) on the real line with periodic continuation. The following estimates give the entire stated size.

For \(0\le v\le W\), \(0\le\alpha\le d^2W=.00048\). Along the two characteristics, positivity and a first-contact argument give
\[
 .04\le p,q\le \tan(\arctan(.92)+W(.00048)(.93))<.921<.93.
\]
To bound the initial derivatives let \(x=|\cos\theta|\) for \(1+22\cos^{64}\theta\), or \(x=|\sin\theta|\) for its quarter turn. For \(x\le15/16\), the absolute logarithmic derivative is at most \(1408(15/16)^{63}<26\); above that threshold it is at most \(64\sqrt{1-(15/16)^2}/(15/16)<26\). A convex mixture has the same logarithmic-derivative bound. Since \(ds=R_\tau d\theta\), \(|A_s|,|B_s|\le d\,26=1.04\) initially.

Writing \(M=\max(\|A_s\|_\infty,\|B_s\|_\infty)\), differentiation along the two true characteristic families gives the upper differential bound
\[
 D^+M\le(1+.93^2)(M+.00048)^2.
\]
Its denominator \(1-(1+.93^2)(1.04+.00048)W>.41788\). Boundaries in \(s\) are periodic. State and first spatial derivatives thus remain bounded on \([0,W]\) and the characteristic fields stay separated. Differentiating again gives linear characteristic equations for the highest derivatives with bounded lower-order terms; induction gives the smooth continuation criterion on this finite interval. Reflection in \(v\) interchanges \(A,B\), giving the other half and a smooth dependence on phase.

Recover \(m=d(p-q)/(p+q),\ k=2d/(p+q),\ n=-2dpq/(p+q)\). Integrate the actual orthonormal frame by
\[
 E_v=mN,\quad V_v=nN,\quad N_v=-mE-nV,\quad X_v=V .
\]
The Gauss equation and the two Codazzi equations are precisely flatness of the frame system. Initial tangential compatibility on the **whole** circle therefore gives \(X_s=PE\) throughout. The periodic initial frame and position return to their starting values, so the development is single valued after one material turn. Reflection across \(y=0\) gives the negative side, with the material \(v\) derivative reversed. The two principal curvatures are \(d\cot[(A+B)/2]\) and \(-d\tan[(A+B)/2]\); their magnitudes are at most one. Moreover \(|n|\le d(.93)\), whence direct integration of \(X_{vv}=nN\) gives
\[
 |X(s,v)-\Gamma_\tau(s)-v e_y|\le \eta=\tfrac12 d(.93)W^2=.001674 .
\]

## The normal radius, including the two edges

For two material labels write \(\Delta s\) for their shorter arclength difference on the reference circle. If \(\Delta s\ge\pi\), the unit-reach short-chord comparison on the plane curve yields \(|\Delta\Gamma|\ge2\). This is also the contrapositive of the [reach chord-arc inequality of Boissonnat, Lieutier and Wintraecken](https://doi.org/10.1007/s41468-019-00029-8). The true chord on the developed belt thus exceeds \(2-2\eta>1.96\).

For \(\Delta s\le\pi\), work first in the complete abstract metric \(dv^2+\cosh^2(dv)ds^2\) on the full cylinder. An intrinsic minimizing geodesic stays within \(-W\le v\le W\): an internal positive maximum or negative minimum beyond the endpoints is incompatible with \(v''=PP'(s')^2\). The radial exceptional case has affine \(v\). The straight path in the coordinate cover bounds the intrinsic distance by
\[
 L_0=\sqrt{(2W)^2+\pi^2\cosh^2(dW)}<3.198598
 <\pi+2\arccos(.98).
\]
The physical unit-speed geodesic has acceleration at most one. More explicitly, for an initial unit vector \(n_*\) with \(n_*\cdot T(0)\le0\), put \(f=(|\gamma-\gamma(0)-.98n_*|^2-.98^2)/2\). Then \(f(0)=0,\ f'(0)\ge0,\ f''+f\ge (1-.98^2)/2+(|\gamma-\gamma(0)-.98n_*|-1)^2/2>0\). The positive sine kernel gives the ball inequality through length \(\pi\). Beyond \(\pi\) and up to \(L_0\), projection on the mid-tangent gives chord at least \(2\sin(L/2)>1.96\), since tangent angle changes at speed at most one. The same mid-tangent comparison gives a strictly positive chord for all \(0<L\le L_0\), hence embedding.

At an edge any proximal normal may have an outward conormal component. If \(x\) is a nearest foot, its vector towards the test point has nonpositive inner product with every entering geodesic direction. The preceding proof covers that whole cone. The ball inequality at radius .98 then makes every nearest foot unique at smaller distance by shrinking its ball. This proves actual reach of the **compact set**, in addition to all surface-normal ball comparisons.

## Rigid-quotient prices and the boundary values

Let \(I=\int_0^{\pi/2}\cos^{65}\theta\,d\theta=64!!/65!!\). At \(\tau=0\) the positive horizontal/vertical half-widths are \(a=1+22I>4.40687063,\ b=1+22/65<1.33846154\). At phase \(\tau\) they mix linearly with their swapped values. The four actual centered axis labels have diagonal positive cross covariance. The root mean square error under any orthogonal matrix and translation is thus bounded below by \(\tau(a-b)\); identity attains this on all four labels. At \(.95\) this exceeds \(2.91498864\). Also \(D_0\le2\sqrt{a^2+b^2+W^2}+2\eta<9.234164\).

For a plane unit direction making angle \(\phi\), the support of the centered convex disk is \(\frac14\int R_\tau(\theta)|\cos(\theta-\phi)|\,d\theta\), by total variation of the projected circle. At the terminal phase this is bounded by \(1+U|\cos\phi|+V|\sin\phi|\), where \(U=.05(a-1)+.95(b-1),\ V=.95(a-1)+.05(b-1)\). Hence the complete terminal belt has diameter at most \(2\sqrt{(1+\sqrt{U^2+V^2})^2+W^2}+2\eta<8.605147\). The initial true pair already spans \(2a\). Diameter is two-Lipschitz for Hausdorff distance and is invariant under all Euclidean rigid motions, giving the unmarked lower bound above.

For the separate single-shape cap problem, a quarter-period **material shift of the initial belt alone** has four-point error exactly \(a-b>3.06840909\), by applying a quarter rotation to these same four axis labels before the covariance argument. Such a shift alone preserves the belt image. It is a different use of the input from the five genuinely different shapes in the present motion.

[Reproduction source](../scripts/r940_transport_two_opposed_stadium_axes_through_an_entire_isometric_constant_negative_curvature_belt_in_all_phases.py), source commit **99eb26b836a1e8e1acc2026953bf70de6a66d34d**, blob **bd8c05633dfba6d46899bd656c6bb3448e8f753a**. Run **47682881004**, job **146187741547**, artifact **16001113985**, 13,304,084 bytes, SHA-256 **306d54df947598e037a2ae819be3d1a894490bd321927aa0cdd75af4f5091a2c**. It records 2048 material points on each of nine radial sections of five true developed states, including positions, both tangent columns, three second derivatives, normals and principal curvatures. A separate 1024-point development and doubled time discretization differed by at most \(3.62\,10^{-12}\) in the terminal recorded states. The largest independent spatial-jet check was \(1.12\,10^{-11}\). Observed outer-circle height oscillations range from \(1.64\,10^{-6}\) to \(6.08\,10^{-6}\). The analytic existence, full-radius and diameter conclusions above use the differential and directed inequalities rather than extrapolating these sampled oscillations.

## An explicit closed spatial family preserving the whole negative-curvature belt

The same solutions on the same material \(s\)-circles extend to \(|v|\le.42\). In the two characteristic comparisons above replace \(W\) by \(.42\); \(\tan(\arctan(.92)+.42(d^2 .42)(.93))<.93\) and \(1-(1+.93^2)(1.04+d^2 .42).42>.18\). We use this extension only to construct an explicit transition to physical caps. The retained middle \(|v|\le.30\) is the exact common metric already proved.

Write \(R=.996,\ H=3.61,\ \epsilon=10^{-5}\). In the \(xz\)-plane let \(D_\tau=\Omega_\tau\ominus RB^2\), where \(\Omega_\tau\) is the convex disk of the initial-data circle at phase \(\tau\). Its positive curvature radius \(R_\tau(\theta)-R\) gives a smooth strictly convex boundary. Use the same transverse cylindrical cap principle as [the earlier nonplanar filling of a different ring](R940-a-complete-transverse-cylindrical-cap-lengthens-the-shortest-route-between-opposite-material-marks-and-carries-eight-true-common-metric-patches.md). Here the core is explicitly smoothed **before** adding the radius-\(R\) ball. Set
\[
 a=\mathrm{gauge}_{D_\tau}(x,z)^2,\qquad b=(x^2+y^2)/H^2,\qquad
 K=\{\max(a,b)\le1\},\qquad K_\epsilon=\{(a+b+\chi_\epsilon(a-b))/2\le1\}.
\]
Take \(\chi_\epsilon(x)=\int_{-1}^1 |x-\epsilon t|\,35(1-t^2)^3\,dt/32\). It is convex, even, at least \(|x|\), at most \(|x|+\epsilon\), and exactly \(|x|\) outside the transition. The defining maximum is nondecreasing in its two entries. Both sets are convex and
\[
 \sqrt{1-\epsilon}\,K\ \subset K_\epsilon\subset K.
\]
The only possible singular point of the planar squared gauge is at \((x,z)=0\), where \(b\) alone defines the boundary. On the transition, \(a,b>1-2\epsilon\) at level one. The radial derivative is \(2(w a+(1-w)b)>0\) with \(0\le w\le1\); on each pure branch it is two. This gives a \(C^4\) convex core with smooth phase dependence at the boundary. Its parallel surface \(S=\partial(K_\epsilon+RB^3)\) is a closed \(C^2\) sphere with reach at least \(R\), by the outward support planes and the inward radius-\(R\) rolling balls. Its boundary is parametrized by the radial foot and its actual outward normal. All phases use a common smooth sphere as material domain.

Since \(|x|\le A-R\) on every planar inner disk, \(((A-R)^2+1.11^2)/3.61^2<1-2\epsilon\). Thus on \(|y|<1.11\) the full core slice is exactly \(D_\tau\) and the parallel-body boundary is exactly \(\Gamma_\tau(s)+ye_y\). The opposite containment follows from projecting the entire core into \(D_\tau\). This leaves an open overlap for the following Cauchy-data insertion. The material identification on the cylindrical zone is by its original common arclength \(s\). It extends to both caps: use the planar inner foot angle \(\theta_\tau(s)\) in the core radial-ray parametrization, and continue this angular reparametrization by a smooth isotopy supported off the two cap poles. Near the overlap the cap ray parameter can be chosen as \(\arctan(y/H)\), independently of \(s\). At \(a=1\) the outward core foot is exactly the normal offset that returns to \(\Gamma_\tau\). This gives a fixed smooth material atlas including the two poles.

For \(y\ge0\), let \(j=y\) up to \(y=.30\). On \([.30,.66]\) change \(j'\) from \(1\) to \(-1\) by \(1-2(3z^2-2z^3)\), with normalized segment coordinate \(z\). Continue with \(j'=-1\) up to \(.82\), then \(j'=-1+3z^2-2z^3\) up to \(1.10\), then set \(j=0\). This is \(C^2\) and satisfies
\[
 0\le j\le .4125,\qquad |j'|\le1,\qquad |j''|\le25/3 .
\]
Use its odd extension to negative \(y\). Replace the cylindrical zone by
\[
 Y(s,y)=X(s,j(y))+(y-j(y))e_y .
\]
The formula agrees to every available spatial derivative on an open overlap with the exterior closed cap. The original four marks are preserved pointwise at every phase and the entire middle region is the exact negative-curvature annulus. The two exterior metrics in this closed **geometric** family have not been shown to be common.

For completeness put \(J=.42,\ e_0=\tfrac12 d(.93)J^2<.003282\). The change in position relative to \(S\) is everywhere at most \(e_0\). With \(V=X_v,\ E=X_s/P\), the angular column of \(dY\) differs from its original unit tangent by at most \((\cosh(dJ)-1)+dJ\). The other column differs from \(e_y\) by at most \(d(.93)J\). Thus lengths increase by at most \(1+\eta<1.025\) along every original curve. To control curvature let \(N_*\) be the actual unit normal of \(Y\). Relative to \((\partial_y,P^{-1}\partial_s)\), the diagonal Gram entries are \(1-j'(1-j')|V-e_y|^2\) and \(1\); the off-diagonal is \((1-j')E\cdot e_y\). Since \(E_v=mN\) and \(|N_v|\le D_*=\sqrt{d^2+d^2(.93)^2}\), one has \(|E\cdot e_y|\le dD_*J^2/2\). The smaller metric eigenvalue is therefore at least \(g_* =1-(d(.93)J)^2/4-dD_* J^2\).

The second-form entries in that frame have absolute upper bounds
\[
 d(.93)+(25/3)d(.93)J,\qquad d,\qquad
 1+(d^2J)\,2d(.93)J .
\]
Indeed \(Y_{yy}=j'^2 nN+j''(V-e_y)\), \(Y_{ys}/P=j'(\alpha E+mN)\) and \(Y_{ss}/P^2=kN-\alpha V\). The tangency identity \(N_*\cdot V=(1-j')N_*\cdot(V-e_y)\) gives the last bound. Row sums divided by \(g_*\) give \(|\kappa|<1.042\) throughout, while the untouched part has \(|\kappa|\le1/.996\).

If the new spatial chord is shorter than \(1.90\), the old chord is at most \(1.90+2e_0<2R\). The reference reach inequality gives an old intrinsic path whose new length is at most
\[
 (1+\eta)\,2R\arcsin\left(\frac{1.90+2e_0}{2R}\right)<\frac{\pi}{1.042}.
\]
Apply the short-geodesic sine-kernel proof above, with \(B=1.042\) and \(r=.95<1/B\), to a minimizing geodesic of the actual new induced metric on the compact material sphere. Its positive chord proves embedding even before assuming global injectivity. That same proof gives both signed normal ball inequalities. Longer chords clear both balls directly. The whole closed family has reach at least \(.95\).

Finally set \(b_\tau=(1-\tau)b_0+\tau A,\ b_0=1+22/65,\ A=1+22I\). The initial core \(K\) lies in \(\{x^2+y^2\le H^2,\ |z|\le b_0-R\}\). The terminal core contains the two opposite actual points \((0,\pm H,\pm(b_{.95}-R))\) before smoothing and their contracted copies after smoothing. The support radii of their radius-\(R\) balls and the geometric error \(e_0\) give
\[
 D_0\le 2R+2\sqrt{H^2+(b_0-R)^2}+2e_0<9.252,\qquad
 D_1\ge 2R+2\sqrt{1-\epsilon}\sqrt{H^2+(b_{.95}-R)^2}-2e_0>11.70 .
\]
The entire closed geometric family now has marked distance \(>2.91498864\) and unmarked distance \(>1.22\).

The weak opposite initial marks \((0,0,\pm b_0)\) also pass an independent intrinsic-distance test. At \(\tau=0\) convexity of the initial planar inner disk gives the diamond with vertices \((\pm(A-R),0)\) and \((0,\pm(b_0-R))\). Its \(|z|\le.004\) slab contains \(|x|\le3.35\). At those heights \(K+RB^3\) contains the entire horizontal disk of radius \(3.35+R\). The radial core contraction above puts the boundaries of the ideal and smoothed convex bodies within \(.0001\) by the support-function formula for Hausdorff distance. Every point of the new surface at \(z=0\) therefore has \(\sqrt{x^2+y^2}>3.35+R-e_0-.0001>4.342\). Any surface path between the weak marks must meet this plane, and has length at least \(2\sqrt{(3.35+R-e_0-.0001)^2+b_0^2}>9.08\). Their strong quarter-shift comparison chord \(2A<8.814\) lies below this true path lower bound. Other pairs, the prescribed cap metric and its fixed-metric refinement still require separate resolution.

### The horizontal projection of each exposed half

For \(0<v\le.42\), \(p,q\ge d\) gives \(-n\ge d^2\). Since \(V_y\ge1-(d(.93)J)^2/2\) and \(|E_y|\le dD_*J^2/2\), the equation \((N_y)_v=-mE_y-nV_y\) gives \(N_y>.00158v\). Thus the projected frame is regular for positive \(v\). Every horizontal projection of a full section is strictly convex: the signed turn of \(E_{xz}\) is given, up to its positive denominator, by \(P'N_y+PkV_y>0\). The tangent winding number is one by continuation from the base circle, since \(E_{xz}\ne0\). Moreover its outward support velocity at fixed planar normal direction is \(N_y/|E_{xz}|>0\). The sections strictly enclose each other. Consequently this whole half projects injectively to a plane annulus and is a graph there. Its near-vertical slope at the waist matters for a numerical graph-coordinate discretization.

[Explicit full-cap evaluator](../scripts/r940_close_the_existing_constant_negative_curvature_belts_with_a_smooth_transverse_cylindrical_cap_and_a_controlled_radial_return.py), source commit **6318308e473fc9724d81084624c9028d2806600d**, blob **99bd17067e22087e4f8b7acc05d6142d259e991e**. It restores the original nine radial sections of each real belt, evaluates their new returning material sections, and parametrizes the complete convex core by one strictly monotone scalar equation per ray. Separate rows concentrate on both sides of the actual smooth-maximum transition. The height bounds, curvature bounds and full reach are proved on the continuous domain above.
## Directed certificate and closed-surface data

[Run 47685198633](https://github.com/Rogerhu12/math-research-public/actions/runs/47685198633), job 146195035015, evaluated the bounds above with directed arithmetic and replayed the two full seams at five phases. On the continuous closed family the resulting estimates are
\[
D_0<9.250976825,quad D_1>11.710219721,quad
\delta_E>1.229621448,quad \delta_{\rm mat}>2.914988645,quad
\operatorname{reach}\ge .95 .
\]
The full principal-curvature bound is 1.040485532. The weak initial opposite pair has intrinsic distance greater than 9.088414321, and its strong comparison chord has length less than 8.813741279. The independent replay at each stored phase has 78 transition rows, 74 cap rows and 2048 angular samples. The worst seam mismatch was below \(1.41\,10^{-15}\). Artifact 16001359982 (125,183,617 bytes, SHA-256 `3a4e8cd17ec882207fdc09fd3293e44d8fa6a5857d3edc866bc9734b189b1608`) contains `closed-transverse-caps-0.npz` through `closed-transverse-caps-4.npz`. [Source](../scripts/r940_close_the_existing_constant_negative_curvature_belts_with_a_smooth_transverse_cylindrical_cap_and_a_controlled_radial_return.py) commit 6318308e473fc9724d81084624c9028d2806600d.

The common metric is certified on the whole central strip \(|v|\le .30\) at every time. The two visible, thick, geometrically closed caps can serve as initial shapes for the remaining global fixed-metric problem. A cap that retains the literal planar output and the normal-to-plane conormal through the return has an additional convex rigidity restriction when its reflected double has nonnegative curvature. Work on free disks starts at the two true negative-curvature rims.
