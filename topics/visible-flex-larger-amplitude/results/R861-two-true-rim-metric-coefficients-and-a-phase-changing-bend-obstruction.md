# R861. Two real initial-metric rim coefficients and a phase-changing obstruction on the wide packet

The three-arc R855 trace, with any one of its three positive yaws, cannot give exact isometry on even a one-sided collar of its true upper rim throughout the given macroscopic phase. This holds for arbitrary smooth positive densities of that trace, including the exponential and four-window realizations. The obstruction uses the true upper edge jet at the same material angle in two physical phases. Two separate edge coefficients of the true Gram tensor also give a constructive prescription for a new endpoint trace. An explicit conditional finite-tolerance consequence identifies which higher derivative would have to be bounded for that argument to settle the requested \(10^{-6}\).

## 1. True skew edge data and physical arclength

Write \(u=p e_r+z e_z,\ w=-z e_r+p e_z,\ p=\cos\beta,\ z=\sin\beta\), and \(e_\phi\) for the positive longitude unit vector. A prime with respect to \(\psi\) is a material derivative. The R834 director satisfies \(|u_\psi|=\lambda\) with the same constant \(\lambda>.825\) at every phase. In this note \(t=u_\psi/\lambda,\ N=u\times t\). With \(b'=\partial_\tau\beta\) and \(v=(p^2+(b')^2)^{1/2}\), these vectors are
\[
 t=(p e_\phi+b'w)/v,\qquad N=(p w-b'e_\phi)/v .
\]
The true skew primitive satisfies \(P_\psi=h u+dN,\ d=10^{-7}\), with \(h\) the same constant in the whole family. For either lip source radius \(a=2\) or \(1\), let \(e=+1\) or \(-1\) respectively, \(U=e u\), and \(A=P+a u+b e_z\). Every physical upper-to-lower lip begins at \(A\) with unit tangent \(U\). At the lower rim the inward coordinate \(L-l\) also has initial tangent \(U\) based at \(A-H e_z\). Both rims have
\[
 A_\psi=h u+a\lambda t+d N,\qquad U\cdot A_\psi=e h.                 \tag{1}
\]
Rigid translations have no effect on these equations.

On the first R855 arc the world tangent is \(U\cos\varphi+V\sin\varphi\) with \(V=-w\cos\theta+e_\phi\sin\theta\). The actual source clock on \(0\le s\le .38\) is
\(\varphi=(\pi/2)[1-(1-s/.38)^5(1+5s/.38)]\).
Consequently \(\varphi=k s^2+O(s^3)\), \(k=15\pi/(2(.38)^2)>0\). If \(dl/ds=\rho\) is a positive finite density with endpoint value \(\rho_0\), then
\[
 F=A+lU+Zl^3+O(l^4),\qquad Z={k\over3\rho_0^2} V.                 \tag{2}
\]
These are one-sided expansions on the actual lip. Smooth density and angle data on that side allow angular differentiation of the expansions. Only one angular derivative and finitely many one-sided radial derivatives are needed below. The bumps and the R855 trace have these derivatives at the particular material labels used here. All formulas concern the physical arclength coordinate; an identical fixed material clock on every phase transfers metric equality to this coordinate.

The mixed row is
\[
 F_l\cdot F_\psi=e h+3(Z\cdot A_\psi)l^2+O(l^3).
 \tag{3}
\]
The order-\(l\) term vanishes since \(U\cdot U_\psi=0\). Neither \(Z_\psi\) nor any interior control changes this coefficient. Its sign is the sign of
\[
 V\cdot A_\psi=
 {a\lambda(p\sin\theta-b'\cos\theta)-d(p\cos\theta+b'\sin\theta)\over v}.
 \tag{4}
\]

## 2. One true material label with opposite signs

Take the material point \(\psi_*=\psi_0(.71)\) of the initial phase, the subscript denoting the R834 inverse material-angle map. Its initial physical longitude lies at -.39 relative to the initial broad packet center 1.10. Write \(k_b=\pi/.78\), \(K\) for the nonnegative unit-mass smoothing kernel supported on \([-.02,.02]\), and \(M_b\) for the peak normalization of the convolved unit bump. At this point there is no cutoff contribution, \(M_b\le1\), and
\[
 b'={k_b\over4 M_b}\int K(v)\cos(k_b v)\,dv>.99.
\]
The last inequality follows from \(k_b>4,\ \cos(k_b .02)>.996\). Therefore (4) is strictly negative at the initial phase for every \(a\in\{1,2\}\) and \(.02\le\theta\le.12\). In particular \(p\sin\theta-b'\cos\theta<.12-.99(.992)<0\).

At the final phase the physical longitude of this **same** label is in the true constant background. To see this without identifying longitude and material angle, let \(p_b=\cos(.10)>.995\) and let
\[
 I(x)=\int_{-.80}^{x}\!\big[\sqrt{\cos^2\beta+(\partial_\tau\beta)^2}-p_b\big]\,d\tau .
\]
The two unchanged markers before the packet are common to both arclength primitives. The donor bound \(|\partial_\tau\beta|<1.01\) gives \(-.18<v-p_b<.43\) on this packet. After the two fixed markers and before the final packet's left edge 1.50, the candidate final longitude is therefore exactly \(.71+I(-.39)/p_b\), between .63 and .89. It is in the asserted interval beyond .24, so inversion of the strictly increasing arclength indeed gives this longitude. Here \(b'=0\), and (4) equals \(a\lambda\sin\theta-d\cos\theta>0\). The positive endpoint factors in (2) cannot reverse either sign. Thus the actual initial metric differs from the final metric on arbitrarily short true lip intervals at this material point. The result does not rely on an angular buffer being fixed, on a common value of \(\rho_0\), or on a finite angular expansion.

For a quantitative version with additional measured derivative bounds, put \(D_*=(Z_1\cdot A_{1,\psi})-(Z_0\cdot A_{0,\psi})>0\) here, and suppose a candidate has
\(\left|\partial_l^3[(g_1-g_0)_{l\psi}]\right|\le M_3\) on \(0\le l\le l_*\) at this label. For \(0<l\le\min(l_*,9D_*/M_3)\), with the natural interpretation at \(M_3=0\),
\[
 \|g_1-g_0\|_{g_0,\mathrm{op}}
 \ \ge\ {|(g_1-g_0)_{l\psi}|\over\sqrt{(g_0)_{\psi\psi}}}
 \ \ge\ {3D_* l^2\over2\sqrt{(g_0)_{\psi\psi}}}.                  \tag{5}
\]
The first step is the bilinear operator bound, using \((g_0)_{ll}=1\); the second is Taylor's theorem applied to (3). The allowed density words have no prescribed upper bound at the rim or uniform higher word derivative bound. Equations (3)–(5) alone do not settle the requested positive tolerance for these families.

## 3. The angular row pays a second independent edge condition

For a general candidate germ (2) with \(Z\perp U\), the squared angular speed is
\[
 |F_\psi|^2=|A_\psi+lU_\psi|^2+2l^3 A_\psi\cdot Z_\psi+O(l^4).
\]
The first polynomial is already common to all phases by the true ruled-core metric. Exact equality of both rows thus requires two fixed functions of the material angle:
\[
 Z\cdot A_\psi=J_1(\psi),\qquad Z\cdot A_{\psi\psi}=J_2(\psi).    \tag{6}
\]
Indeed \(J_1'-(Z\cdot A_{\psi\psi})=A_\psi\cdot Z_\psi\). Conversely (6) pays the \(l^2\) mixed coefficient and the \(l^3\) angular coefficient. It is not an assertion about higher orders.

Put \(S^2=(a\lambda)^2+d^2\) and choose the material rim frame
\[
 E=(a\lambda t+dN)/S,\qquad B=u\times E=(-d t+a\lambda N)/S .
\]
Write the signed spherical geodesic curvature of the actual director as \(\kappa\), so \(t_\psi=\lambda(-u+\kappa N),\ N_\psi=-\lambda\kappa t\). Direct differentiation gives
\[
 A_{\psi\psi}=-a\lambda^2 u+(h\lambda-d\lambda\kappa)t+a\lambda^2\kappa N,\quad
 E\cdot A_{\psi\psi}=a h\lambda^2/S,\quad
 B\cdot A_{\psi\psi}=\lambda(S^2\kappa-dh)/S.                     \tag{7}
\]
Thus \(Z\cdot E=J_1/S\) is fixed and \((S^2\kappa-dh)(Z\cdot B)\) is fixed at each label. At any label whose true phase orbit crosses \(S^2\kappa=dh\), the latter product must vanish. In every phase there for which the factor is nonzero the first bend-jet is tangent to the actual ruled core.

This additional restriction really occurs for the donor. At \(\psi_c=\psi_0(1.10)\) the initial crest has \(b'=0,\ b''=-(k_b^2/(4M_b))\int K(v)\cos(k_b v)\,dv<-3.98\) and hence \(\kappa=(b''+p z)/p^2<-3\). At the final phase the candidate longitude \(1.10+I(0)/p_b\) is between .95 and 1.45, still in constant background. Its \(\kappa=\tan(.10)>.10\). The donor bound \(|h|<1.01\,10^{-6}\) makes the threshold \(|dh/S^2|<2\,10^{-13}\). There is a crossing by continuity. Both strict inequalities persist on an open set of neighboring genuine material labels. This demonstrates the need to pay the angular row in addition to adjusting the sign in (4).

## 4. A compatible physical first bend direction

Taking \(Z=C(\psi)E\) with the same \(C(\psi)\) in every phase pays both equations (6) identically, irrespective of the sign of \(\kappa\) or passage through its zero. The actual feedback angle realizing \(E\) is smooth:
\[
 \delta=\arctan(b'/p)+\arctan(d/(a\lambda)),\qquad
 E=\cos\delta\,e_\phi+\sin\delta\,w,\qquad
 \eta_{\rm start}=\pi/2+\delta .
\]
The inward coordinate at the lower rim uses the opposite original tangent trace there, so the upper-to-lower trace should end with perpendicular direction \(-E\), with yaw \(-\pi/2+\delta\). A common positive physical endpoint density and a common quadratic polar clock produce the desired \(C\). This is an actual two-row boundary prescription through the displayed orders. On its own it supplies neither complete interior Gram rows nor a full reach bound. The old normal cubic rim marker can disappear when the corrected jet is tangent. Image identification for any changed input must use a genuine geometric marker of that input.
