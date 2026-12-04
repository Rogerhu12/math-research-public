# Turning back from the long waist forces a minimum remaining pole distance

Retain the marked [negative-curvature relief shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md) through any of its true cuts \(0<s_0\le .24\). Assume an exact completion has the same two vertical mirrors, the half-turn and waist reflection, and metric \(ds^2+p(s)^2du^2\) down each hemisphere to one regular pole on the central axis. Let \(L\) be the remaining meridian arclength from the cut. If the image has diameter \(D\) and reach at least \(D/10\), its remaining length satisfies
\[
                 L > 1.205.                                                \tag{1}
\]
The exact metric makes all meridians geodesics. For approximately isometric embeddings with the given reflection on material labels the argument below still applies to the fixed long mirror.

Let \(A\) be the initial support in the direction of the long horizontal waist axis. For the turning density of the cited shoulder,
\[
 A=.36R+.8192\,{\langle\cos\delta\,Q\rangle\over\mu},\quad
 R=2.56/\pi,\quad \mu\ge .21/\pi .
\]
Here \(\delta\in[0,\pi/2]\) is the angular distance to the transverse axis, \(Q_0\) is supported through .12 and \(\langle Q_0\rangle=\mu_0=.21/\pi\). The loss under replacing \(\cos\delta\) by 1 has the bound
\[
 \langle(1-\cos\delta)Q\rangle
 \le {(.12)^2\over2}\mu_0+
 { .14\over\pi}{\sqrt\pi\over4\,64^{3/2}}+.005\,{3\over8}
 <.00240 .
\]
The middle integral uses \(1-\cos\delta\le\delta^2/2\) and \(\cos^{128}\delta\le e^{-64\delta^2}\). The last term uses \(1-\cos\delta\le1\) with the exact quarter mean of \(\cos^4\delta\). With \(3.14<\pi<22/7\) this gives \(A>.36(2.56)(7/22)+.8192(1-.00240/[(.21)7/22])>1.082\). The shoulder proof gives nondecreasing support at each fixed horizontal normal azimuth. Along the retained long mirror, the rim radius \(A_1\) therefore satisfies \(A_1\ge A\); its unit tangent \(T\) toward the pole has nonnegative outward horizontal component there. Half-turn symmetry gives \(D\ge2A\).

For an exact isometry each unit-speed meridian is a geodesic. Its ordinary space curvature is at most \(B=5/A\), since reach bounds the shape operator by \(10/D\le B\). The inward axial projection \(w\) of its unit tangent starts nonpositive. On its unit tangent sphere the angle turned by arclength \(t\) is at most \(Bt\), hence \(w(t)\le\sin(Bt)\) up to \(Bt=\pi/2\) and \(w(t)\le1\) thereafter. The required inward displacement to the pole is \(A_1\). Already \(L\ge A_1\ge A>\pi/(2B)\), so integration gives
\[
 A_1 \le L-\frac{\pi/2-1}{B},\qquad
 L\ge A\left(1+\frac{\pi/2-1}{5}\right).
\]
Substitution proves (1), independently of pole height and of the varying sign of \(K\). More sharply, for a known outward initial horizontal component \(d\in[0,1)\) use \(\sin(Bt-\arcsin d)\) until \(Bt=\pi/2+\arcsin d\); if this time exceeds \(L\), integrate only to \(L\).

## A finite relative metric error on the same reflected material forces a gap

Suppose the sphere is a \(C^2\) immersion preserving the long vertical material reflection as an ambient plane reflection, the half-turn, the registered shoulder position and its tangent at the cut. Let \(g_I\le(1+\varepsilon)g\) as quadratic forms on the remaining hemisphere. No derivative of the metric discrepancy is required. Along the fixed long material meridian, \(X_s\) lies in the reflecting plane, while \(X_u\) is perpendicular to it by differentiation of the reflection identity. The regular meridian's arclength acceleration lies in that plane and is orthogonal to its tangent, hence is surface-normal. Its curvature is therefore at most \(5/A\) under the same reach requirement. Its actual arclength is at most \(\sqrt{1+\varepsilon}L\). The same displacement and initial tangent now imply
\[
  \sqrt{1+\varepsilon}L\ \ge L_*:=A\left(1+\frac{\pi/2-1}{5}\right).
\]
Given a directed lower bound \(L_{*,-}\) and upper bound \(L_+\) with \(L_{*,-}>L_+\), the entire reflected class has \(\varepsilon\ge (L_{*,-}/L_+)^2-1\). A free change of latitude labels that does not preserve the reflected meridian or a relaxation of the true first jet needs its own argument.

## A directed length read for the frozen Hopf profile

The [first whole Hopf fit](../notes/2026-12-04-47253973505-the-first-complete-Hopf-disk-registers-the-shoulder-but-folds-in-the-rim-correction.md) measured \(L=1.19508977\) for \(q(x)=a+bx\) inside \(x=c\) and an outer polynomial satisfying the three registered conditions, with \((a,b,c)=(.70,.46,.18)\) to the stored precision. The following rational upper enclosure checks both the unique exact interpolant for any terminal true \(R\le P<.823,\ 0\le v<.042,\ p_{ss}=.46^2P\), and the recorded floating-point polynomial as a function with fixed dyadic coefficients. This is a test on the specified profile. A new profile or a different registration requires its own evaluation.

Put \(y=\max(0,(x-c)/(1-c))\), \(q_1=1/P,\ d=(1+v)/(2P),\ K=-.46^2\), and
\[
 E=q_1-a-b,\quad D=(d-b)(1-c),\quad
 F=[(K/4+d^2)P-d](1-c)^2 .
\]
Then \(q=a+bx+Eh_0(y)+Dh_1(y)+Fh_2(y)\), where
\[
 h_0=y^5(21-35y+15y^2),\quad
 h_1=-y^5(1-y)(6-5y),\quad h_2=y^5(1-y)^2/2 .
\]
On \(0\le y\le1\), \(h_0\) increases from 0 to 1, \(h_1\le0,\ h_2\ge0\). Use exact rational lower bounds \(E_-,F_-\) and upper bound \(D_+\) over the permitted \(P,v\) and the saved terminal dyadics. For each bin \(r_-\le r\le r_+\), let \(l,h\) be the values of \(y\) corresponding to \(x=r_-^2,r_+^2\). A lower bound on \(q\) in that entire bin is
\[
 a+b r_-^2+E_-h_0(l)-(D_+)_+h^5(1-l)(6-5l)
       +\min(F_-,0)h^5(1-l)^2/2-\Delta .
\]
Here \(E_->0\), and \(\Delta\) is the sum of absolute differences between the three archived power coefficients and those of the rational interpolant for the exact stored \(P,v,p_{ss}\). This covers the stored array as well as the analytical formula. After checking each lower bound \(q_j>0\), sum upward-rounded \((r_+-r_-)/q_j\) to bound \(\int_0^1dr/q(r^2)\). The [rational length reader and shoulder restoration](../scripts/r938_enclose_the_original_short_polar_clock_and_restore_full_mirrored_cut_rows_of_the_same_shoulder.py) records both this upper bound and the independent necessary lower bound. A strict separation excludes the exact completion with this metric and gives the displayed finite gap in the reflected class. It does not bound other choices of \(q\), or transfer the tube of the shoulder to an arbitrary cap.
