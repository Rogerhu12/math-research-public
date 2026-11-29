# R857. A meridional flow tests the whole signed normal tube of the wide double-core torus

There is a single-point alternative to the unresolved intermediate-angle pair search of R854. It uses the actual two-dimensional surface and a signed offset variable. It also proves embedding from the map and its data, without assuming that the candidate is already embedded. Both large ruled cores automatically pass the additional scalar test for one explicit choice of flow. On the lips the complete shape operator and the scalar still have to be checked on the same frozen field.

## 1. Actual geometry avoiding the center and the vertical axis

Take \(H=.47,\ a_{\rm req}=.1422\), \(O=(b-H/2)e_z\), the actual R834 skew primitive, and R854's sign-preserving transverse turn on both lips. This includes its \(L=.82\) layout. The arguments below also apply with any such common \(L\le.90\), retaining the separately proved true diameter and macro bounds of the chosen model. In the latter range the focal ellipsoid's horizontal semiaxis is below .384. The true source-frame radial component on even the inner lip exceeds \(\cos(.60)-.384>.441\). Subtracting \(\pi m_P\) and then \(a_{\rm req}\) leaves positive world horizontal radius on every signed normal offset. A true surface normal is used only when the map is a regular immersion.

Fix a phase. For actual *world* longitude \(\tau\) use the unskewed central curve
\[
 C(\tau)=O+1.5u(\tau),\qquad h(R,\tau)=R\tan\beta(\tau).
\]
Its radius about \(O\) is exactly 1.5. R854's radial separation of the entire outer and inner lips places their points, respectively, above radius 1.867 and below 1.150 around \(O\). These two shell estimates use the single sign change of \(\cos\varphi\), monotone transverse \(Y\), \(Y(L)=Hp\), and \(|V|\le\tan(.35)\min(Y,Hp-Y)\); their proof works for \(L\le.90<1\) as well. The curve \(C\) lies on the complete unskewed cone graph \(Z=h(R,\tau)\), where \(Z\) denotes height relative to \(O\). That graph has horizontal Lipschitz norm below 1.30 by R854. The upper and lower cores lie within \(\pi m_P\) of the two graphs at vertical offsets \(\pm H/2\). Their distances from \(C\) are at least \(.235/\sqrt{2.69}-\pi m_P>.1432\). Consequently the entire signed tube of radius \(a_{\rm req}\) about the *parametrized* surface avoids \(C\) and the vertical axis, even before its injectivity is known.

Use coordinates on each fixed meridian plane
\[
 x=R-1.5\cos\beta(\tau),\qquad y=Z-R\tan\beta(\tau).
\]
Their common zero is \(C(\tau)\). To obtain a reference torus, follow the nonvanishing flow in that plane
\[
 {dx\over ds}=x,\qquad {dy\over ds}=\Lambda y,\qquad \Lambda>0 .
 \tag{1}
\]
For constant \(\Lambda\) its orbits are \((e^s x_0,e^{\Lambda s}y_0)\). The squared radius \(x^2+y^2\) increases strictly along every orbit off the central curve, tends to zero backwards and to infinity forwards in the full meridian plane. Thus every orbit meets \(x^2+y^2=1\) exactly once. Its point on that reference circle and its world longitude define \(\Pi_\Lambda\) to a two-torus. For any point with actual \(R>0\) the arc of flow to the reference stays at positive \(R\): both endpoints have \(x>-1.5\cos\beta(\tau)\), and \(x\) is monotone between them. The same conclusions hold for a smooth \(\Lambda(\tau,x,y)\) bounded above and bounded away from zero, extended with these bounds over the meridian planes. The strict radial derivative and smooth ODE dependence give a submersion. Its kernel is the world direction
\[
 X=x(e_r(\tau)+\tan\beta(\tau)e_z)+\Lambda y e_z .                       \tag{2}
\]
Thus the construction permits quantitative changes of reference direction near different shells with a *single* well-defined quotient map in ambient space. Choosing \(\Lambda\) differently on two material preimages of the same world point would not define such a map.

## 2. The degree is determined by the true four-piece architecture

The map \(\Pi_\Lambda\circ F\) has degree of absolute value one. To see this one may first remove the small common primitive continuously, and then shrink every lip's lateral coordinate \(V\) to zero. These are homotopies of maps into the complement of \(C\) and the vertical axis; they are not asserted to preserve metric or transverse length. The lower bound for the outer shell follows from its projection onto its own \(u\) and is independent of the lateral coordinate. The inner squared-radius bound persists when \(V\) is decreased, and the core and horizontal bounds from Section 1 persist throughout. Removing \(P\) first also avoids any need to identify source and world longitude when they initially differ.

On the resulting array every transverse circuit lies in its own positive meridian plane, so the first coordinate of \(\Pi_\Lambda\circ F\) is just the true director longitude, of winding one around the source angular circle. The upper and lower straight rulings are on opposite sides of the central point in the \(w=-\sin\beta\,e_r+\cos\beta\,e_z\) coordinate, at transverse separations \(Hp/2\) from it. At their ends the entire outer lip is on the positive along-\(u\) side of the central point, the entire inner lip on the negative side: the bounds are \(2-Hz+(H/2)z>1.867\) and at most \(1+(H/2)z<1.133\) measured relative to \(O\), whereas the center is at 1.5. Each connecting path is homotopic to its straight chord in the indicated open half-plane. The resulting parallelogram winds once about its center. The linear meridian coordinates \((x,y)\) preserve absolute winding, and normalization by the flow to the circle is a deformation retraction on that punctured plane. Consequently the transverse material cycle wraps once in the second torus coordinate. The determinant on the two generators has absolute value one, regardless of any winding in the angular generator's second coordinate.

For a globally oriented immersion choose the true normal \(n\) upward on the upper core. Put \(F_d=F+d n\). For every \(|d|\le a_{\rm req}\), \(\Pi_\Lambda\circ F_d\) has this same degree by the signed-offset homotopy and Section 1. No degree statement relies on calling \(F\) an embedded surface.

## 3. One complete signed-tube implication

Let \(0<a\le a_{\rm req}\). Suppose the map is a regular \(C^2\) immersion of the closed material torus, that its two principal curvatures satisfy \(|\kappa_i|<1/a\), and that
\[
 n(p)\cdot X(F(p)+d n(p))>0
 \qquad\text{for every }p,\ |d|\le a .                                   \tag{3}
\]
It suffices to use the open \(d\)-interval and take limits for a non-strict final reach bound. The differential of \(F_d\) on the surface equals \(dF\) composed with \(I-dS\) in the usual shape-operator convention. Thus it has full rank and the same oriented normal \(n(p)\); this only uses the given principal-curvature bounds. Equation (3) says that its tangent plane never contains the one-dimensional kernel of \(D\Pi_\Lambda\). Therefore \(\Pi_\Lambda\circ F_d\) is a local \(C^1\) diffeomorphism of a compact connected torus. It is a covering of degree of absolute value one, hence a diffeomorphism. In particular \(F\) and every \(F_d\) in the range are embeddings.

To compare different offsets as well, fix one point of the reference torus. At its corresponding unique material point on \(F_d\), write \(Y(d)\) for the actual world point. The inverse function theorem makes it \(C^1\) in \(d\). It lies on the same world flow line for every \(d\). The component of \(Y'(d)\) along \(n\) is exactly one since the change of material point contributes only a tangent to \(F_d\). Its flow parameter consequently increases at speed \(1/(n\cdot X)>0\). Distinct signed offsets on that flow line are distinct. Altogether \((p,d)\mapsto F(p)+d n(p)\) is injective on the open tube. Every point at distance below \(a\) has a nearest point of the compact image, and a shortest segment at such a point is surface-normal. Two different nearest points would violate this injectivity. This proves the full Euclidean reach bound \(\operatorname{reach}(F(M))\ge a\), including all distant contacts, intermediate angles and cross-seam pairs. For the models with \(D_0<4.74\), \(a=.1422\) suffices for the actual .03-diameter requirement.

## 4. Both cores pass automatically, and the exact lip scalar is explicit

The upper core normal has \(n_z>.60\); the lower has \(n_z<-.60\). For the unskewed cone this follows from \(N_z=(1+|\nabla h|^2)^{-1/2}>1/\sqrt{2.69}\). The actual normal is the oriented unit vector proportional to \(s\lambda N-d_{\rm skew}T\); the original \(d_{\rm skew}=10^{-7}\), \(s\ge1\), \(\lambda>.825\) preserve the displayed inequalities. At any true core point after any \(|d|\le.1422\), the sign of \(y\) is that of the original sheet and
\[
 |y|\ge .235-\sqrt{2.69}(.1422+\pi m_P)>.0017 .
\]
Indeed \(Z-h\) is globally \(\sqrt{2.69}\)-Lipschitz in three-space, and on either ideal core its value is exactly \(\pm.235\). The actual \(R\) at such offsets is between \(.825-.1422-\pi m_P\) and \(2+.1422+\pi m_P\), while \(1.5\cos\beta\in[1.2375,1.5]\). Hence \(|x|<.91\). The radial direction in (2) has norm \(\sec\beta<1.22\). The constant choice \(\Lambda=1200\) now gives
\[
 n\cdot X\ge 1200(.60)(.0017)-.91(1.22)>0
\]
on *both entire core offset slabs*. Their complete curvature bounds follow already from the R854 individual core reach of .159, including their true rim traces. Thus, for this choice of flow, the pointwise work left in (3) and the principal curvature test lies solely on the actual two nonrigid lips. This is a sufficient test, not an assertion about the fitted words of any experiment.

For a candidate lip point decompose its true normal as \(n_R e_r(\tau_0)+n_\phi e_\phi(\tau_0)+n_z e_z\) and write \((R,\tau_0,Z)\) for its original world coordinates relative to \(O\). At signed offset \(d\),
\[
 R_d=\sqrt{(R+d n_R)^2+(d n_\phi)^2},\quad
 \delta_d=\operatorname{atan2}(d n_\phi,R+d n_R),\quad \tau_d=\tau_0+\delta_d .
\]
Put \(x_d=R_d-1.5\cos\beta(\tau_d)\), \(y_d=Z+d n_z-R_d\tan\beta(\tau_d)\). The exact scalar is
\[
 A_d+\Lambda B_d=
 x_d\bigl[n_R\cos\delta_d+n_\phi\sin\delta_d+n_z\tan\beta(\tau_d)\bigr]
 +\Lambda\,y_d n_z .
\]
It uses the original R834 director at *the actual offset longitude*. Replacing it by the source meridian at \(p\) omits a finite term. The formula only requires one surface point and one bounded real offset; it can be enclosed over a whole offset interval. For another constant \(\Lambda\), each point with \(B_d>0\) imposes a lower bound \(\Lambda>-A_d/B_d\), each with \(B_d<0\) an upper bound, and at \(B_d=0\) one needs \(A_d>0\). A spatially variable choice must satisfy every inequality at that same world location and remain a smooth positive field as in Section 1.

For comparison (3) at \(\Lambda=1\) reduces to \(n\cdot(F_d-C(\tau_d))>0\), the straight-ray criterion in physical meridian coordinates. Neither this latter sign nor the stronger vertically weighted one has been proved on arbitrary lips. A sampled minimum, even with the exact R854 core inequalities and the correct degree, cannot establish the missing continuous lip principal-curvature and scalar enclosures. The metric and the two unverified Gram rows remain separate from this normal-tube argument.
