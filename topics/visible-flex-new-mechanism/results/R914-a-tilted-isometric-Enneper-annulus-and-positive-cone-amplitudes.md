# R914. A tilted isometric Enneper annulus inside the positive-amplitude cone family

## 1. A second actual height saddle on a complete moving component

Keep the original hard Enneper disk, its exact extension to \(a=1/200\), the widened R910 right-hand cone, its entire R902 outgoing continuation with the prescribed enlarged radii, and the complete R910 stationary shell with its three held Cartesian marks. On the inner side of the short cone, replace the R910 transition by two genuine connectors separated by the following actual annulus. In a horizontal complex and vertical real coordinate use
\[
 E(r,\phi)=(r e^{i\phi}-(r^3/3)e^{-3i\phi},r^2\cos 2\phi),
 \quad R=1/32,\quad r_\pm=R\pm1/2048,\quad
 \lambda=(6/5)/(R+R^3),\quad H=4/25 .
\]
The physical annulus is \(F=H e_z+\lambda Q E(r,\phi)\). Here \(Q\) is rotation around \(e_y\) through \(2\arctan R\), with first row \((c,0,d)\), third row \((-d,0,c)\), \(c=(1-R^2)/(1+R^2),\ d=2R/(1+R^2)\). It has true radius function \(D_H=\lambda(r+r^3)\) in its own meridional arclength \(ds=\lambda(1+r^2)dr\). Its full width is \(\ell_H=\lambda[(r_+-r_-)+(r_+^3-r_-^3)/3]\in(.03749,.03751)\). Its Gaussian curvature is \(-4/[\lambda^2(1+r^2)^4]\).

The upward-oriented unit normal is \(Q(-2r\cos\phi,2r\sin\phi,1-r^2)/(1+r^2)\). It equals \(e_z\) precisely at the marked interior point \((R,0)\). Indeed stereographic projection of the preimage \(Q^T e_z=(-d,0,c)\) gives the unique parameter \(R\); the opposite vector has negative third coordinate and never occurs. The vertical coordinate has one genuine nondegenerate saddle on the open annulus, with Hessian determinant equal to the strictly negative Gaussian curvature in an orthonormal material frame. The central saddle of the hard disk also remains present. This supplies an actual critical point of negative index missing in the R910 proof. Individual connectors can require further extrema and saddles. This construction does not count unmeasured critical points on either connector.

The data at both new rims use \(m=\lambda(1+r^2)\). The six actual material traces are
\[
 F,\quad \lambda QE_r/m,\quad \lambda QE_\phi,\quad
 \lambda Q(E_{rr}/m^2-2\lambda rE_r/m^3),\quad
 \lambda QE_{r\phi}/m,\quad \lambda QE_{\phi\phi}.
\]
For a registered radial clock \(s(t)\), take \(F_t=m_t^*F_s,\ F_{tt}=(m_t^*)^2 F_{ss}+(m_t^*)'F_s,\ F_{t\phi}=m_t^* F_{s\phi}\), where \(m_t^*=ds/dt\). The coordinate form and its first derivatives are independent of the fixed physical tilt.

## 2. One complete material, three open connectors and the phase amplitudes

Use successively the core extension of width \(a\), an inner connector of length \(L_1=43/40\), the above annulus, a second connector of length \(L_2=13/20\), the R910 cone of width \(1/8\), and the R902 turn of length \(2/5\) followed by its entire unaltered exterior material collar. All radii beyond the left cone edge are the R910 widened radii. Both new connectors have the same target form \(ds^2+D(s)^2d\phi^2\). Fix their functions \(D\) independently of any solved shape by the quintic Bernstein interpolants for the two given triples \((D,U,A)=(D,D_s,D_{ss})\). For length \(L\), the ordered six controls are
\[
 D_l,\quad D_l+LU_l/5,\quad D_l+2LU_l/5+L^2A_l/20,\quad
 D_r-2LU_r/5+L^2A_r/20,\quad D_r-LU_r/5,\quad D_r .
\]
For the first connector use R910's original \((D_a,U_a,A_a)\) and the \(r_-\) annulus data; for the second use the \(r_+\) annulus data and \((D_*+3/32,-3/4,0)\) from the left cut of the actual cone. At the new rims \(U=(1+3r^2)/(1+r^2)\) and \(A=4r/[\lambda(1+r^2)^3]\). Each connector has all six controls \(>.73\). For the only possible restrictive control use \(D(r_-)>1.18,\ U(r_-)<1.003,\ A(r_-)>0\), giving \(D_r-2(43/40)U_r/5>.748\). All of the others follow directly from the indicated endpoint signs. These prescriptions make one positive, piecewise analytic, globally \(C^2\) marked radius. At the disk center use its regular Cartesian chart and at the outer collar use the original material. The full central arclength is \(a+L_1+\ell_H+L_2+1/8+2/5\). The five-cell positive R879 clock can be registered to this mass, keeping the same nonnegative endpoint controls and solving for the positive common coefficient.

At a material phase \(0\le\beta\le\pi/2\), use the original rotation of the moving world and inverse angular registration. If \(V_\gamma\) denotes the entire assembled moving world at log-slope \(\gamma\), use \(Q_\beta V_{\gamma(\beta)}(s,\phi-\beta)\). Fix genuinely positive amplitude controls
\[
 \gamma(\beta)=A\cos^2\beta+B\sin^2\beta,\qquad
 3/40\le A\le9/100,\qquad 11/100\le B\le1/8 .
\]
The amplitudes increase strictly in the open phase interval and stay in the full certified R884 domain. Both endpoints affect the instantaneous spatial field, with derivatives \(\cos^2\beta\,\partial_\gamma V\) and \(\sin^2\beta\,\partial_\gamma V\). For the time derivative include both the generator of \(Q_\beta\), the term \(-V_\phi\) and the term \((B-A)\sin(2\beta)V_\gamma'\). The inserted tilted annulus has no intrinsic dependence on \(\gamma\); the shape of its two neighboring shoulders changes to satisfy the moving cone boundary. Its saddle moves at the genuine rotated world position. The hard outer circle and its planar two-jet agree with the fixed annular cap for every phase. The reach requirement, the marked bottom and the fixed-body material are those of R910. Conjugating a world satisfying all Gram equations preserves them here because the target metric is independent of \(\phi\). A solution for a single value of \(\gamma\) gives no solution at distinct amplitudes without an actual family solving the remaining equations.

## 3. Full world bounds on the specified pieces

All of the following estimates are invariant under the common axial rotation and angular relabeling at every phase. Let \(r\in[r_-,r_+]\), \(X+iY=r e^{i\phi}-(r^3/3)e^{-3i\phi}\), and \(Z=r^2\cos2\phi\), before the physical scaling. On the entire tilted annulus,
\[
 |F_h-\lambda r e_r(\phi)|
 \le \lambda r_+^3/3+(1-c)\lambda(r_++r_+^3/3)+d\lambda r_+^2<.00520,
\]
\[
 |F_z-H|\le d\lambda(r_++r_+^3/3)+c\lambda r_+^2<.11462 .
\]
Thus \(1.174<|F_h|<1.223\) and \(.0453<F_z<.2747\). The entire true held disk and its extension have horizontal radius \(<.897\). The two pieces are separated by \(>.277>2(.12)\). The precise log cone has height at most \(Z_c+.769/8<-.2178\); its separation from this new whole annulus exceeds .263. The actual circular outgoing reference has height at most \(Z_c\), and all stationary points have height at most \(\operatorname{fl}(-.61)\). These vertical separations also exceed .24. Every one of these mixed tests therefore holds in both orders for either unit-normal sign, uniformly even for independent relative azimuths. The analytic outer circular reference supplies the stated separate geometry. At the strictly positive amplitudes the unknown outer connector still needs all its own ordered tests.

For self-pairs put \(p,q\) in the parameter annulus and \(h=q-p\). Horizontal projection before the rigid tilt gives \(|F(q)-F(p)|\ge\lambda(1-r_+^2)|h|\). In particular the spatial annulus is embedded. The exact Enneper normal-chord remainder used in R910 gives
\[
 |N(p)\cdot (F(q)-F(p))|
 \le\lambda\left(1+\frac{4r_+^2}{3}\right)|h|^2 .
\]
Since \(2(.12)(1+4r_+^2/3)<\lambda(1-r_+^2)^2\), both ordered signs hold strictly for distinct points. The other proved R910 pieces and the entire stationary shell keep their own respective exact estimates.

## 4. The actual meridional endpoint problems and the diameter of a complete solution

The two adjacent endpoints of each unknown meridian are the true, marked spatial points, not free angular nearest points. From the core to \(r_-\) their horizontal difference is at most \(\lambda r_--.75+.754^3/3+.00520<.579\). Their vertical difference is at most \(.2747+.754^2<.844\). Their combined chord is \(<1.025<L_1\). It has strictly positive outgoing radial projection since \(1.174>.897\). From \(r_+\) to the left cone seam the horizontal difference has norm at most
\[
 \max\{|\lambda r_+-1.198|,|\lambda r_+-1.213|\}
       +.00520+.104+.846/8<.236 .
\]
Its height difference has magnitude \(<.2747+.342-.537/[8\sqrt{1+.4^2}]<.555\). The chord is \(<.604<L_2\), and its vertical component is strictly negative. The outgoing cone-to-hard-rim meridians retain the entire strict R910 bound \(<.374<.4\). The arclength between that cut and the true hard rim includes the genuine final exterior collar. All true radial endpoints have unit velocity and prescribed acceleration normal to this velocity. R895 §§2–4 can be applied on each of the two new bridge intervals to obtain periodic, unit-speed meridians attaining their actual endpoint two-jets. In its angular framing use a smooth periodic perpendicular to the chord. On the first interval project \(e_\phi\) perpendicular to the unit chord; the positive radial component keeps this projection nonzero. On the second interval the chord has strictly negative vertical component, so the same projection is again nonzero. At either tilted rim, the annulus radial velocity has \(|F_s\cdot e_\phi|\le r_+^2+(1-c)(1+r_+^2)+2dr_+<.0070\). The original Enneper and cone velocities obey the R895 bounds away from \(\pm e_\phi\). These inequalities also keep both actual endpoint-to-frame tangent transitions regular. The previously used outer construction applies to its original endpoints. Along each edge the position and the radial derivative agree identically in \(\phi\); differentiation of those identities supplies both pure angular and mixed traces. The two remaining material Gram equations are still to be solved on each free shoulder.

The following global bounds assume the full moving relative Gram error is at most \(10^{-6}\). Each marked radial path then has spatial length at most \(c_0=1.000001\) times its material length. For any moving point between two known rims \(A(\phi),B(\phi)\) separated by material length \(\ell\), any fixed spatial \(P\) satisfies
\[
 |Y(s,\phi)-P|\le \big(|A(\phi)-P|+|B(\phi)-P|+c_0\ell\big)/2 .
\]
The norms of all four known boundary families from the origin are bounded by .897 for the core, 1.254 for the new ring, 1.466 for either cone cut and 1.456 for the stationary hard rim. For the cone use \(|X_h|\le1.213+.104+.846/8,\ |z|<.342\). Every new moving point therefore has norm \(<1.663\); here the outer meridian-to-rim length is \(<.410\), and one can use the right-cut norm \(<\sqrt{1.317^2+.342^2}<1.361\) on that outer interval. Hence active-to-active distances are \(<3.326\).

Every stationary point has horizontal radius \(<1.483\), \(|z|<1.824\), and total height range \(<1.214\). Its distance to the extended disk is \(<\sqrt{(1.483+.897)^2+(1.824+.754^2)^2}<3.376\); to the tilted ring it is \(<\sqrt{(1.483+1.223)^2+(1.824+.2747)^2}<3.425\); to the cone it is \(<\sqrt{(1.483+1.423)^2+(1.824-.217)^2}<3.322\). To the original hard rim the previous bound is \(<3.056\). Applying the two-rim estimate to each unresolved gap gives a total mixed diameter \(<3.94\); stationary-to-stationary is \(<3.21\). The diameter of the complete shell is consequently \(<3.94\), so \(.12>.03D_{\rm ref}\). The same argument for vertical height gives \(z>-.801\) on the first connector, \(z>-.475\) on the second and \(z>-.684\) outside the cone. The marked bottom lies below \(-1.81\); it clears every one of those moving points by more than one unit. The complete active-side vs stationary-side tests, the remaining mixed tests with both new connectors, embedding and global visible motion require the actual completed world. These conditions are independent of the height saddle and none is conferred by counting indices.

## 5. A conditional full-image Euclidean distinction from the changing cone

Suppose the two complete closed worlds at \(\beta=0,\pi/2\) really solve the exact fixed metric, are embedded, and include the specified short cones at full insertion. Their images cannot be related by any Euclidean motion, including a reflection. There is no need to assume that an isometry of unmarked images is told where the cone or either rim lies.

In the warped metric on the short cone the orthonormal frame \((\partial_s,D^{-1}\partial_\phi)\) rotates intrinsically by \(2\pi D_s\) along one positively oriented generator. Consequently the linear parallel-transport holonomy of the connected open flat annulus is the rotation by \(-2\pi D_s\) modulo \(2\pi\), of order four because \(D_s=-3/4\). This property distinguishes the annulus among the maximal connected open subsets on which the Gaussian curvature vanishes identically. The two polynomial connectors are nonaffine on every open subinterval: their endpoint slopes differ for both interpolants. Their parabolic circles add no open flat region. The two Enneper pieces have strictly negative curvature. The outgoing turn has a genuinely changing angle on every interior interval. On the deep exterior \(D_s=(1+W^2)^{-1/2}>.99\) by the actual R902/R910 outer slope bound. Any flat subannulus there has constant \(D_s\in(.99,1]\), which does not give order four. A flat component extending to the stationary upper planar patch through the outer circle can only have \(D_s=1\) there, so its linear holonomy is trivial.

The interior of the stationary shoulder meridian has strictly turning normal angle, with strictly positive rotational curvature off the limiting hard joins: by R906, \(d\ell/d\theta=S+c/\sqrt{\sin\theta}+b(\theta)>0\) for \(0<\theta<\pi\), and the azimuthal curvature has magnitude \(\sin\theta/r>0\). The open planar parts of the static cap, including a plane with holes from the three marks, have trivial linear parallel transport. A nonzero analytic radial mark graph has no flat open subregion in its support: its radial and tangential second derivatives have nonzero product except on isolated circles or at isolated points. Enlarging the planar domains by \(3/10\) retains these facts. Thus the asserted intrinsic order-four component is unique. Its closure has two boundary circles of unequal lengths. Any Euclidean congruence of the two complete images induces an intrinsic isometry and must identify the shorter one, of length \(2\pi D_*\), with the shorter one.

Its genuine horizontal oval has positive curvature \(k(\alpha)/D_*\), where \(k=|U|(1-v_0^2e^{2\gamma\cos2\alpha})^{-1/2}\). At positive \(\gamma\) its maximum occurs at \(\cos2\alpha=1\). The unique full-turn root obeys
\[
 \frac{d\log v_0}{d\gamma}=
 -\frac{\int v^2(1-v^2)^{-3/2}\cos2\alpha\,d\alpha}
         {\int v^2(1-v^2)^{-3/2}\,d\alpha}>-1 .
\]
The strict inequality follows from positive weights on an open set where \(\cos2\alpha<1\). Hence \(v_0e^\gamma\), and therefore the maximum curvature of this spatial boundary curve, strictly increase on the entire positive amplitude interval. The two prescribed endpoint values are separated by at least \(1/50\). Their shorter rims cannot be congruent. This proves the full-image assertion because every putative congruence had to identify these rims. For such a pair of actual compact images it also gives a strictly positive optimized Euclidean Hausdorff distance: a sequence of rigid fits with distances tending to zero has bounded translations and a convergent subsequence in its orthogonal factors, producing the forbidden congruence. This argument supplies no numerical fraction of the diameter, and takes no credit for a metric solution on the three unknown connectors.
