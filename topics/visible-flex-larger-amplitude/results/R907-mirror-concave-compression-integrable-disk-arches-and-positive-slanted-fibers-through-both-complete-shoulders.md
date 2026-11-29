# R907. Two mirror concave arms, cylinders agreeing on both rigid ends, and a strictly convex three-dimensional shooting problem through every material shoulder

The datum below gives one fixed closed initial sphere. Its exact periodic flat middle, its two complete moving Euclidean cap disks, both rigid positive-curvature ends and both entire variable shoulders share the specified positions and two-jets. Every slanted transverse material curve through a shoulder has its exact original speed. This leaves the angular and mixed Gram entries to solve. There is a genuine spatial longitudinal component inside the slanted curves. A common longitudinal compression throughout the sheet would have the additional obstruction in R908.

The complete initial sphere, the reference field made from parallel sections, the prescribed middle and cap subsets, and the actual shot field are distinguished below. The full shot field has the physical held displacement estimate below, whether or not its other two Grams are small. Its own whole-surface curvature, embedding and signed normal pairs still require control.

## A true angular compression with all convex ends in single rigid motions

World coordinates are \((x,y,z)\), with axial direction \(e_y\). Use
\[
 \beta=1.22,\quad p=.12,\quad \gamma=1.16,\quad P=4.5,\quad
 B=.025,\quad Z=9.68,\quad R_e=1.16 .
\]
The symbol \(p\) here is an angle. Below \(p_r(u)\) is an axial radial-profile displacement. On a half long arm let \(X\ge0\) be the **original physical horizontal coordinate** measured from the center of the arm. In increasing order there are a straight central guard of horizontal width .012, an inner transition, a plateau of horizontal width \(P\), an outer transition and a straight end guard of width .012. The other half is its reflection. On the positive half the original tangent angle \(\theta_0\) goes from 0 to \(\beta\), the cap angle \(\psi\) from 0 to \(\gamma\) and back to 0. On the inner transition put \(\theta_0=p\psi/\gamma\). On the outer transition let \(\psi\) decrease and define
\[
 C=\frac{1-\cos^2\beta/\cos^2p}{\sin^2\gamma}>1,\qquad
 \cos\theta_0=\frac{\cos\beta}{\sqrt{1-C\sin^2\psi}} .
\]
On the plateau the two angles equal \(p,\gamma\). On the end guard they equal \(\beta,0\). Give the inner and outer transitions their increasing ideal longitudinal differentials
\[
             dX_* = d(\sin\theta_0)+|d\psi| .
\]
Their total width is exactly \(\sin\beta+2\gamma\). Smooth the two ends of each clock by taking real width \(w_*/(1-.001)\) and traversing ideal width \(w_*\) with the usual normalized softened linear clock. On a physical interval of unit width this clock has derivative \(S_5(\min(v,1-v)/.001)/(1-.001)\) with its argument clipped to \([0,1]\), and has values 0 and 1 at the two ends. Thus \(0\le dX_*/dX\le1\), with vanishing required derivatives at the endpoints. The added width over a half arm is less than .0033. The physical half width is \(X_e<7.79\). This definition is smooth across the constant pieces; the inverse from ideal width to angle is smooth within each transition since the absolute \(\psi\) differential occurs with positive coefficient.

Let \(\tau=S_5(t/.9)\), \(0\le t\le.9\). On the positive half define the moving tangent angle by \(\cos\theta_t=\cos\theta_0\cos(\tau\psi)\), \(0\le\theta_t\le\beta\); on the negative half use its odd reflection, also for \(\theta_0\). The cap bending angle has opposite signs on the two halves. At the inner zero the arccosine has the smooth one-sided factor \(\psi\) times a smooth function of \(\psi^2,\tau\), since \(p/\gamma>0\). On the outer transition \(\theta_t\) increases as \(\psi\) decreases: the logarithmic derivative of \(\cos\theta_t\) in increasing \(\psi\) is
\[
 C\sin\psi\cos\psi/(1-C\sin^2\psi)-\tau\tan(\tau\psi)\ge0 .
\]
There \(0\le d\theta_t\le d\theta_0\), by differentiating the cosine product in increasing \(X\). On the inner transition \(0\le d\theta_t\le d\theta_0+d\psi\), since both partial derivatives of the arccosine product are in \([0,1]\). The original arclength is \(ds=dX/\cos\theta_0\). Consequently \(|d\theta_t/ds|\le1\) and \(|d(\tau\psi)/dX|\le1\) throughout. This budgets the actual physical section and cap curvatures separately.

Integrate \((\cos\theta_t,\sin\theta_t)\,ds\) on the full upper arm, placing its endpoints at \(z=Z\). The lower arm is its reflection in \(z=0\) traversed in reverse. The total vertical integral is zero. Both arms therefore have exactly the same new end abscissas, unchanged terminal tangent directions, and both shortening amounts
\[
 \Delta(t)=2\int_0^{X_e}[1-\cos(\tau\psi(X))]\,dX .
\]
Keep the right end fixed and translate the left end by \(+\Delta e_x\). The horizontal component of every middle mark is one and the same increasing \(f_t(X)\), with \(f_t'=\cos(\tau\psi)\) and the specified right normalization. Extend \(f_t\) by its corresponding isometric translations outside the two guards. This includes all original horizontal labels on the cap disks.

Each rigid geometric end connects the two actual tangents of the arms by a pair of convex turns of angle \(\beta+\pi/2\) and a vertical segment. Use curvature at most \(1/R_e\), by the same softened constant-rate rotation as R897 with angle \(\beta+\pi/2\), radius \(R_e\) and endpoint softness \(10^{-5}\). Adjust the vertical segment between the two actual computed displacements to hit \(z=-Z\) exactly. Without softening each half end arc lies on the circle centered at \((X_e+R_e\sin\beta,Z-R_e\cos\beta)\) on the right upper side, with reflected centers elsewhere. Softening costs less than .0001 in either endpoint displacement or the position along a circular arc under its arclength comparison. The vertical segment has positive length. The source section is a simple closed curve with a common complete material arclength period at every time. Both arms are concave in the oriented section curvature convention of the original shoulder. Every positive-curvature end and an open guard on each side move by one rigid translation.

## Numeric bounds using the actual clocks

The terminal downward displacement from an end to the waist on the upper arm is \(J_1=\int\sin\theta_1\,ds\), where the subscript 1 here means \(\tau=1\). On the inner transition the unsoftened contribution is at most
\[
 p\sin\beta+(1-\cos\gamma)/\cos p-(\gamma/p)\log(\cos p)<.788 .
\]
Use \(ds=d\theta_0+\sec\theta_0\,d\psi\) and \(\sin\theta_1\le\sin\theta_0+\sin\psi\). On the outer transition use \(\sec\theta_0\le\cos\psi/\cos\beta\) to get at most \(\sin\beta(\beta-p)+\tan\beta\sin\gamma<3.539\). The plateau costs \(P\sqrt{\sec^2p-\cos^2\gamma}<4.162\). The added transition widths and end guard cost at most \(.0033/\cos\beta+.012\tan\beta<.043\). Thus \(J_1<8.54\), giving a half-gap \(Z-J_1>1.14\) simultaneously along both long graphs at all phases.

At the terminal phase the axial drop of the cap on the centerline of a half arm, defined below, obeys
\[
 G_{\max}\le P\sin\gamma+2(1-\cos\gamma)+\sin\gamma\sin\beta+.0033<6.20 .
\]
For a lower bound on the true shortening, let \(\theta_*=\arccos[\cos\beta/\sqrt{1-C\sin^2(.8\gamma)}]\). The plateau, both complete \(|d\psi|\) terms, and the outer \(\sin\theta_0\) variation while \(\psi\ge.8\gamma\) give
\[
 \Delta(.9)\ge2\{P(1-\cos\gamma)+2(\gamma-\sin\gamma)
             +(\sin\theta_*-\sin p)(1-\cos(.8\gamma))\}>6.92 .
\]

## Single closed initial metric and the reference tube

Take a real transverse arclength \(u\), \(U=8.24,\rho=1.02,e=10^{-6},\epsilon=.008\), \(L=U+\rho\pi/2+e,\ T=L+.006\). Let \(\alpha_\rho\) be the R897 softened quarter, equal to zero before its onset. Put
\[
 \alpha=\epsilon S_5(u/L)+(1-2\epsilon/\pi)\alpha_\rho(u-U),\quad
 d'=\sin\alpha,\quad p_r'=\cos\alpha,\quad d(0)=p_r(0)=0 .
\]
Continue horizontally into the planar lip, with \(\alpha=\pi/2\) beyond \(L\). Let \(\Gamma_0,j_0,\kappa_0\) be the original closed section, inward normal and signed curvature. The whole middle is \(\Gamma_0(s)+y e_y,\ |y|\le B\), the shoulders are \(\Gamma_0+d j_0+\sigma(B+p_r)e_y\), and the genuine original planar lip and disk on either side fill the bounded inward parallel at \(L\). Thus on the true shoulders \(g_0=(1-\kappa_0d)^2ds^2+du^2\). In the slanted coordinates used later its mixed entry is generally nonzero. The cap-plus-lip domain is denoted \(\Omega_L\). Write \(d_L=d(L),\ p_*=p_r(L)\). The shallow depth is bounded by \(U\epsilon\), and the second part differs in angle from its exact softened quarter by at most \(\epsilon\). Direct integration gives \(d(T)<1.107,\ 9.246<p_*<9.274\), including the softening cost \(3e\). Also \(\alpha'\le 1/1.02+1.875\epsilon/L<1\).

For every phase the parallel-section reference shoulder and its planar ends are obtained by replacing the section by \(\Gamma_t,j_t\). Its complete signed open radius-1 tube is embedded. Here are details of global injectivity. For depth \(-1<v\le d(T)\), the angular factor \(1-v\kappa_t\) is positive on the two concave arms by \(|\kappa_t|\le1\), and on the positive geometric ends by \(d(T)<1.16\). Each upper parallel is a graph in horizontal coordinate up to the vertical part of each geometric end; its derivative in depth at fixed horizontal coordinate has sign downward and magnitude \(1/\cos\theta\) away from the vertical endpoints. The whole long graph has \(z\ge Z-J_1-d(T)>0\); the two upper rounded end branches also lie strictly above the axis until reaching their vertical side segments, by \(Z>9.6\), \(R_e=1.16\). The lower graph is its reflection. At the vertical sides the parallel abscissas change strictly with signed depth. These give pairwise disjoint simple parallel curves, including at their true joins. The deepest parallel bounds a disk, which can be filled as the interval between the upper and lower graphs, with the two convex end chambers. This supplies ordinary disk charts without requiring the region to be star-shaped.

The radial signed normal coordinates have signed section depth \(d-h\cos\alpha\) and signed axial height \(B+p_r+h\sin\alpha\). For \(|h|<1\) the derivative along \(u\) is a positive multiple \(1+h\alpha'\) of \((\sin\alpha,\cos\alpha)\). At fixed depth the derivative of axial height with respect to \(h\) equals \(1/\sin\alpha>0\) in the curved part. The straight middle, vertical edges of the two sides and flat disk joins are their actual continuations. These formulas and the simple parallel curves give the whole physical reference tube, hence the initial reach and reference reach are at least 1. The reference generally has an angular Gram defect during the motion.

Let \(D_c\) be the original horizontal section diameter. The section is contained in the rectangle with half-widths \(X_e+R_e\sin\beta,\ Z-R_e\cos\beta\), dilated by a radius \(R_e+.0002\) disk. The two rigid ends satisfy it by the arc-center description; the long graphs have \(|x|\le X_e,\ |z|\le Z\). Thus \(D_c<28.1\). At each depth the real inner parallel or its bounded disk lies at planar distance at least \(d(u)\) from the original outer boundary, by the normal-coordinate injectivity. Consequently its support in any unit horizontal direction is at most the original support minus \(d(u)\). For two points of depths \(u,v\) their horizontal separation is at most \(D_c-d(u)-d(v)\), and their axial separation is at most \(2B+p_r(u)+p_r(v)\); a middle point uses zero displacement.

For the two support components \((-d,p_r)\), a shallow point is coordinatewise bounded by \((0,U)\). An outer quarter point is coordinatewise bounded by
\((-\,\rho+\rho\cos a+.014,\ U+\rho\sin a+.014)\) for some \(a\in[0,\pi/2]\), comparing with the unsoftened quarter and using its total angular error at most \(\epsilon\). The shallow endpoint is included at \(a=0\). The cap disk and lip use the same terminal bound. The triangle inequality for the two resulting radius-\(\rho\) vectors now gives
\[
 D_0\le \sqrt{(28.1-2\rho+.028)^2+[2(B+U)+.028]^2}+2\rho<33 .
\]
Therefore radius 1 exceeds the required \(.03D_0\). The fixed right rigid end contains an open set with diameter exceeding 18, so the prescribed grip has more than the required diameter.

## The two actual isometric disks and their whole signed balls with the middle

On the full planar material disk-plus-lip \((X,z)\in\Omega_L\), use the map
\[
     C_{\sigma,t}(X,z)=(f_t(X),\ \sigma[B+p_*-G_t(X)],\ z).
\]
On \(0\le X\le X_e\) put \(G_t(X)=\int_X^{X_e}\sin(\tau\psi(q))dq\); extend it evenly to the other half and by zero beyond the end guards. The zero-angle central guard makes this smooth across the reflection. The pair \((f_t',G_t')\) has unit norm, including at all endpoints. The exact true cap metric is \(dX^2+dz^2\), and the cap's absolute principal curvatures are 0 and \(|\tau\psi_X|\le1\). Both planes of original positive-curvature end regions are sent by precisely the same end translations as the middle. At the original rim whose section label is \(s\), its original horizontal coordinate is \(X_0=x_0(s)+d_L\sin\theta_0(s)\) on either reflected graph with increasing horizontal parameter. Its new value is \(f_t(X_0)\). The signed horizontal separation from the same angular middle mark is \(\int_{x_0(s)}^{X_0}\cos(\tau\psi(q))dq\). It is not obtained by adding the original horizontal offset to the moving middle point. The physical axial and vertical components are those written in \(C_{\sigma,t}\).

The whole middle is the periodic cylinder over the new arclength-parametrized curve, with exact original metric. Its signed normal tube in its infinite axial extension is embedded through all \(|h|<1\) by the section estimates. Each cap also extends to a full generalized cylinder, with long coordinate a graph of positive horizontal slope. Its signed parallels have longitudinal tangential factor \(1-h\kappa>0\) and remain graphs; varying \(h\) at fixed abscissa strictly orders their axial heights, by the reciprocal of the cap normal's axial component. Thus the full cylinder has signed distance \(h\) at each such offset. These extended embedded sheets separate space into two sides (for the middle use the infinite solid cylinder over the bounded Jordan region). The 1-Lipschitz property of signed distance proves both the tangent-ball and the opposite-signed radius-1 center inequalities within either prescribed sheet, including its restricted boundaries by continuity. The two caps have axial point separation at least \(2(B+p_*-G_{\max})>6\). All their cross-cap signed inequalities follow by the triangle inequality. An arbitrary cap point has axial separation from any middle point exceeding \(p_*-G_{\max}>3\). A middle normal has zero axial component, while a cap unit normal has axial component of magnitude at most 1. Hence any mixed pair of opposite signed centers has distance greater than 2. Comparing either tangent center to a surface point gives distance greater than 1 as well. These are complete prescribed-subset inequalities, without transferring them to the variable shoulders.

The reference closed guide and this prescribed subset are different outside the middle. In the next two sections the two true cap disks above themselves occur in the complete physical field.

## All four original marked shoulders admit the strictly positive three-dimensional slant

Work first at the upper long graph on the side of increasing \(y\); reflect in either axis for the other three charts. At a fixed original horizontal abscissa \(X\) denote the original upper central height by \(z_0(X)\) and its moving same-material height by \(z_t(X)\). The change \(A(X)=z_0(X)-z_t(X)\) is nonnegative. From the same outer end toward the waist the gain integrands in original section arclength are \(\sin|\theta_t|-\sin|\theta_0|\) and \(\sqrt{\sin^2\theta_t-\sin^2\theta_0}\) for \(A,G\), respectively. Thus \(0\le A(X)\le G_t(X)\) over both complete long graphs.

At fixed \(X\) on the original physical shoulder let \(z(X,u)\) be its upper height. The variation along a true inward parallel gives
\[
 z_u=-d'(u)/\cos\theta_0,\qquad z_X=\tan\theta_0,
\]
where the original angular foot is the one at this \(X,u\). Thus \(d_X=z_0(X)-z(X,L)>0\) and the original same-\(X\) endpoint chord has transverse components \(p_*,-d_X\). The actual new endpoint components are \(p_*-G_t(X),A(X)-d_X\) and its longitudinal component is zero. The squared change is
\[
 -G_t(2p_*-G_t)+A(A-2d_X)\le0 .
\]
This uses the same physical cap at every label and time. The strictly turning original projected radial curve has a uniform positive arc-minus-chord margin.

Here is an explicit margin sufficient to choose a real slant. On the first \(U\) original arclength units measured by \(du\), the unit tangent is within .024 in its vertical component of the positive axial direction since \(\tan(.008)/\cos\beta<.024\). In the terminal .45 units before \(L\) the original angle is greater than 1.10: its remaining turn is at most \(.45(1/\rho+1.875\epsilon/L)\). Thus the magnitude of the vertical component is at least \(\sin(1.10)>.89\). The squared difference between any early and late true unit tangents is greater than \((.89-.024)^2>.74\). Both true arclengths dominate \(du\). Their total arclength is bounded by \(p_*+d_L/\cos\beta<12.51\). The identity
\[
 l^2-|\mathcal D|^2=\int_{v<w}|T(v)-T(w)|^2\,dv\,dw
\]
in true arclength gives \(l-|\mathcal D|>8.24(.45)(.74)/(2\cdot12.51)>.109\). This margin also applies against the new same-\(X\) endpoint chords.

Set \(k(u)=(u/L)^3\) and \(h(0)=0,\ h'(u)=\delta\,p_r'(u)k(u)\), with \(\delta\) fixed so that \(h(L)=.001\). The signed original physical transverse paths are now \(X=X_b+h(u)\). This is a change of coordinates on the entire long-arm strip. Both \(h'\) and \(h''\) vanish at 0 and \(L\), using the softened terminal angle at \(L\); \(h'>0\) for \(0<u<L\). At either end of the angular arm take a cut strictly inside the .012 horizontal rigid guard, for example .006 from each outside end. The slant cannot exhaust that collar. For the complementary rigid chambers the whole actual end solution is its original field in the true rigid pose. The original positive end at any depth stays on the outside of the unshifted long-arm cut: the right rounded parallel starts at \(X_e+d\sin\beta\) and increases monotonically to its vertical end, and the left end is reflected. In each overlap both central and cap data move by the identical translation, including the endpoints of the slanted paths. Thus extra cuts here introduce no new boundary conditions.

On the full active interval \(H\ge1\), \(|\partial_X\sec\theta_0|\le\tan\beta/\cos^2\beta<24\) from \(|\kappa_0|\le1\). The difference between the two original arclengths of the slanted and constant-\(X\) paths is at most \(.001[\sec\beta+24d_L]<.030\), using the two identities for \(z_u,z_X\) above. Moving the cap endpoint to \(X_b+.001\) costs at most \(.001\sec\beta<.003\) in the true cap image, since the cap embedding is isometric and the original rim is a graph of slope \(\tan\theta_0\). The new three-dimensional endpoint vector \(D\) therefore satisfies \(|D|<l-.076\), with \(l\) now the *original slanted* arclength, for every \(X_b\), both arms, signs and phases. Its true longitudinal component is \(f_t(X_b+.001)-f_t(X_b)\ge.001\cos\gamma>0\).

## A strictly convex end map, full radial speed and both prescribed boundary two-jets

Use original slanted arclength \(v\in[0,l]\). Write its unit tangent as \(T_0=(\chi,b)\in\mathbb R\times\mathbb R^2\), so \(\chi>0\) in the open interval. The axial component of \(b/\chi\) is \(\sigma/(\delta k(u))\), strictly monotone on this open interval; in particular the two-vector \(b/\chi\) has no level set of positive length. For a parameter \(w=(\rho_s,a)\in\mathbb R\times\mathbb R^2\) consider the finite difference integral
\[
 \Phi_D(w)=\int_0^l
       \bigl(|w+(0,b/\chi)|-|(0,b/\chi)|\bigr)\,dv -D\cdot w .
\]
The two separate integrals may diverge; the integrand difference has magnitude at most \(|w|\). The function is convex. Along any sequence \(|w_j|\to\infty\), the difference divided by \(|w_j|\) tends to 1 at every interior point, even when directions vary. Dominated convergence gives \(\Phi_D(w_j)/|w_j|\ge l-|D|-o(1)>0\). A minimizer exists. Reflection of a negative \(\rho_s\) lowers the objective since \(D_x>0\); at \(\rho_s=0\) the right derivative equals \(-D_x\) by the absence of atoms and dominated convergence. Thus every minimizer has \(\rho_s>0\). Its Hessian is the integral of \((I-TT^\top)/|w+(0,b/\chi)|\) with \(T\) the normalized vector. A kernel would require all \(T(v)\) parallel to one fixed direction almost everywhere. Their positive longitudinal components would force \(b/\chi\) constant, impossible. Hence the Hessian is positive definite at every positive-\(\rho_s\) point, giving one minimizer and the actual three moment equations
\[
 T=\frac{(\rho_s\chi,b+\chi a)}
          {\sqrt{\rho_s^2\chi^2+|b+\chi a|^2}},\qquad
                         \int_0^l T\,dv=D .
\]
The longitudinal component is positive throughout the open fiber. At \(t=0\) or on the rigid overlaps \(w=(1,0,0)\) exactly since the original unit tangent already gives the requested displacement.

Integrate \(T\) from the *physical* prescribed central point. It reaches the *physical* cap point with no endpoint rotation or translation left to choose. Its original slanted metric component is exact at every material point. In the original \(u\)-parameter the integrand is \(T\,dv/du\), and the same formulas can equivalently normalize the original nonunit derivative. The apparent singularity of \(b/\chi\) disappears from this representation. The denominator is positive throughout the compact interval including endpoints where \(\chi=0,|b|=1\). The moment map and all needed material derivatives are continuous and smooth within each actual chart. The positive definite Hessian and the implicit function theorem give smooth dependence on \(X_b,t\), including one-sided at the time endpoints. The unique solutions agree on overlapping neighborhoods. Compactness gives uniform continuity of the full spatial two-jets and a positive lower bound on \(\rho_s\) for this fixed input, without assuming a numerical value for its size.

At either radial interface \(\chi\) and its \(u\)-derivative vanish. The unit tangent and its original-arclength derivative there are precisely the original ones. The radial-coordinate acceleration includes the original derivative of its speed and is therefore also the original one, including the generally nonzero \(z_{uu}\) at the fixed-\(X\) rim parameter. The middle transverse direction there is the signed \(e_y\) at the mouth and the cap generator is signed \(e_z\) at the rim; in the latter chart the cap has exactly the original \(z(X,u)\) coordinate while \(f_t(X),G_t(X)\) depend only on horizontal \(X\). Since the slant's first two derivatives vanish at both ends, these are the same prescribed Cartesian first and second transverse jets. Equality of the boundary value and of the transverse derivative as functions of the angular mark gives the tangential second and mixed jets by differentiation. The unchanged end translations on open overlaps supply both remaining angular closures. This constructs a single \(C^2\) map on the whole actual material sphere, continuously in spatial \(C^2\), with the stated exact transverse component. Regular immersion, the other two Gram components and the complete normal tube of this map are additional requirements.

## Held and congruence witnesses for the entire shot field

The leftmost point of the original closed horizontal section lies on the rigid left chamber. Its material point at \(y=0\) belongs to the initial full surface. At terminal phase the rigid chamber has translated right by precisely \(\Delta(.9)\); the right chamber stays fixed. Every middle and cap point lies between the two true longitudinal extremal supports. Each of the four complete active shoulder fibers has strictly positive longitudinal derivative and its endpoints belong to that same interval. The remaining shoulder parts have exactly the true rigid chamber poses. Thus the minimum terminal longitudinal coordinate over the *entire image* has increased by \(\Delta(.9)>6.92>.2D_0\). The directed distance from that initial leftmost point to the full terminal image is at least this displacement. The symmetric Hausdorff distance used in the problem contains this direction.

There is an open terminal cap region with normal at angle \(\gamma\) to the normal of an open flat rigid end-cap region. The original open planar pieces are the horizontal cap planes and the central straight-arm, guard, plateau or vertical end pieces. The arms' horizontal tangent directions on their open straight parts are \(0,\pm p,\pm\beta\), and the end side has direction \(\pi/2\). There are no extra planar open patches of rolling shoulder: where \(\kappa_0\ne0\) and \(\alpha'>0\) its interior has nonzero Gauss curvature, and where \(\kappa_0=0\) the genuine nonstraight meridian still has nonzero curvature. The angle \(\gamma=1.16\), reduced to the unoriented plane angle, is absent from all pairwise differences on that original finite list, including its axial cap normal. An isometry of ambient space cannot carry the original compact image to the terminal one. Even if one only knows immersion on the prescribed cap patches, each such open planar patch in an allegedly equal image would lie in an original embedded surface and hence give an original open planar patch. Compactness under Euclidean motions for bounded nonempty compact sets gives strictly positive \(\delta_E\).

## Remaining angular system, physical radius and numerical representation

The exact variational argument pays one actual slanted transverse Gram component on all four active shoulder regions. Its true \(g_{X_bu}\) and \(g_{X_bX_b}\) have to be solved jointly with the physical normal inequalities. The fiber moment equations leave variations of its tangent field orthogonal to the three integrated endpoint components. Further two-dimensional corrections must preserve or recheck the same Cartesian boundary two-jets. The radius-1 proof for the raw closed guide and the radius-1 result on the specified exact cap/middle union give no bound on the new fibers' principal curvatures, intersections or opposite normal pairs. A proof that *every* nontransverse material path between arbitrary prescribed-subset marks is nonexpanding in the original metric is also stronger than the marked fiber chord estimates above.

The numerical shooting primitive normalizes the original real Cartesian derivative, solves the three physical moments, interpolates its actual tangent with a shared derivative at interfaces, and integrates it. Its per-cell quintic integral correction has zero first and second derivatives as a *position* correction at interfaces, and exactly preserves each finite quadrature endpoint displacement. The returned finite position and its first and second radial derivatives are derivatives of this one corrected primitive. Its intermediate radial speed need not equal the originally normalized one. All three finite Gram errors, actual curvature and all signed normal comparisons must therefore be measured on that finite field at each fixed-input refinement. A solver return or whole-surface reach certificate is not part of this analytic statement.

## Subsequent exact-continuation obstruction

R914 uses a nonempty part of this specific original *constant* long plateau whose inward material rim projects into the outer bending interval of the prescribed cap. At positive phases a true cap ruling continues into the original flat shoulder sector and is incompatible with convergence to that sector's actual initial meridian. Thus an exact full continuation with these prescribed data cannot satisfy the required continuous initial condition. The present full-transverse construction, its two boundary jets, and its global held and subset ball bounds retain precisely the stated scope. Computation 111 preserves the four families and their entire planned three-level, sixty-report, eighty-four-mesh budget as prepared, without a run or numerical results. Its final finite shooting word integrates the original Gauss masses along nonconstant local \(b/\chi\) segments, so a single finite quadrature atom cannot introduce an artificial zero longitudinal minimizer. All its finite position derivatives and residuals still belong to its own integral-polynomial sphere.
