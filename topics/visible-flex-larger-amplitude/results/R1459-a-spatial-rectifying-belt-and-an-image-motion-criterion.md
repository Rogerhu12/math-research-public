# R1459 — A complete spatial rectifying belt and an image-motion criterion

**已证明 / proved, 2026-12-09, Astra-larger-6b811939-20261207.** We construct one explicit nonplanar analytic belt for an entire fixed time interval, with exact common metric, central symmetry, an embedded width, curvature and material-motion bounds. Any closed embedded centrally symmetric extension through that whole interval has genuine image motion. This is conditional only as a statement about the missing closed extension: no shoulder, whole-body diameter or reach is supplied here.

## 1. The actual material family

Let
$$r=21/20,\quad\epsilon=1/25,\quad |s|\le1/10,\quad0\le h\le\pi/2,$$
$$b(h)=47/100-\sin^2(2h)/20,\quad
\varphi=q+b(h)\sin(2q),\quad\beta=\epsilon\sin(3\varphi).$$
Put $e=(0,-\sin\varphi,\cos\varphi)$ and
$$T=(\sin\beta,\cos\beta\,e_y,\cos\beta\,e_z).$$
Define the actual curve by
$$\Gamma_q=rT,\qquad
\Gamma(q)=-\frac r2\int_q^{q+\pi}T(w)\,dw.$$
Since $T(q+\pi)=-T(q)$, this definition is consistent, periodic and centrally symmetric. Its projection into the last two coordinates has positive speed and turning angle $\varphi$, with $\varphi_q\ge.06$; it is strictly convex. Its spatial curvature $\kappa$ is positive. Denote its Frenet principal normal, binormal and torsion by $N_f,B,\tau$.

Write $c=\cos\beta$, $u=\sin\beta$, $d=\beta_\varphi$, $e_2=\beta_{\varphi\varphi}=-9\beta$, and
$$A=c^2+d^2,\quad P=ce_2+u(c^2+2d^2).$$
Direct differentiation of $T$ gives
$$\kappa=\varphi_q\sqrt A/r,\qquad v=\tau/\kappa=P/A^{3/2}.$$
Use the rectifying surface and material longitude
$$Y_h(s,q)=\Gamma(q)+s(B+vT),\qquad
a=q+sv/r-h\pmod {2\pi}.$$
Frenet's equations give $(B+vT)_q=v_qT$. Set $J=1+sv_q/r$. Whenever $J>0$, invert for $q=q(s,a,h)$ and define $X(s,a,h)=Y_h(s,q)$. At fixed material coordinates,
$$X_a=rT,\qquad X_s=B.$$
Thus the entire family has exactly
$$g=ds^2+r^2da^2.$$
The normal is $N_f=B\times T$. In the ordered orthonormal $(s,a)$ frame the second form is
$$
\ell=v^2\kappa/J,\qquad m=-v\kappa/J,\qquad n=\kappa/J. \tag{1}
$$
These formulas also give the full Cartesian two-jet at both physical edges. No finite mesh defines the material map.

At $q+\pi$, $T,N_f,v$ change sign and $B$ does not. Consequently
$$X(s,a,h)=-X(-s,a+\pi,h),$$
including all spatial derivatives.

## 2. Uniform regularity and curvature

The following bounds hold on the full parameter domain:
$$A>.9984,\quad |A_\varphi|\le.096,\quad |d|\le.12,\quad
|e_2|\le.36,\quad |(e_2)_\varphi|\le1.08,\quad |P|<.4012.$$
Indeed
$$P_\varphi=-ude_2-9cd+cd(c^2+2d^2)+u(-2cud+4de_2),$$
so $|P_\varphi|<1.214$. It follows that
$$|v|<.404,\quad |v_\varphi|<1.276,\quad |v_q|<2.48.$$
Hence
$$J>.7638,\quad \kappa<1.863,\quad
\|S\|=\frac{\kappa(1+v^2)}J<2.84. \tag{2}
$$
The degree-one longitude map therefore has a unique smooth periodic inverse for every $s,h$. All formulas are real analytic, hence give strong spatial-$C^2$ continuity in time.

## 3. Embeddedness of the entire belt

The planar projection of $\Gamma$ has curvature radius at least
$$\rho_0=r\cos(.04)/1.94>.5407.$$
For a centrally symmetric convex plane curve, integrating its curvature radius against the sine of turning angle over a half revolution gives support at least $\rho_0$. Also
$$|\Gamma|\le r\pi/2,\quad |\Gamma_x|\le r\pi\epsilon/2,\quad
|\Gamma\cdot T_\beta|\le r\pi\epsilon.$$
Since
$$N_f=(dT_\beta+ce_\varphi)/\sqrt A,$$
these imply
$$-\Gamma\cdot N_f
 \ge\frac{\cos\epsilon\,\rho_0}{\sqrt{1+.12^2}}
       -\frac{.12\,r\pi\epsilon}{\sqrt{.9984}}
 >.520.$$
The ruling $B+vT$ is perpendicular to $N_f$, so the same bound holds for $-Y\cdot N_f$ at every ruling parameter.

Its axial speed satisfies
$$.973<B_x+vT_x=c^2/\sqrt A+v\sin\beta<1.017,$$
and $|(N_f)_x|\le.121$. Every axial height $H$ attained by the belt obeys $|H|<.168$. At that height extend its ruling section to every $q$ using
$$s(q)=\frac{H-\Gamma_x(q)}{B_x(q)+v(q)T_x(q)}.$$
Then $|s(q)|<.242$ and $J>.428$ on the extended full circle. Its horizontal outward-normal support is positive:
$$-N_f\cdot(0,Y_y,Y_z)
=-N_f\cdot Y+(N_f)_xH>.499.$$
Consequently the horizontal polar-angle derivative of this section never vanishes and it never meets the axis. This follows directly by taking the Jacobian of axial height and polar angle: its sign is that of the displayed normal support, since the axial ruling speed is positive.

The polar degree is one. Deform $\epsilon$ continuously to zero at the same $H$; all strict estimates persist. At zero, $B=e_x,v=0$ and the section is the strictly convex centered planar curve. Each extended section is therefore embedded, with one point on each polar ray. Its restricted part in the original belt embeds as well. Distinct heights are disjoint. Together with (1), this proves that the complete compact belt embeds, including its boundary.

## 4. Size and material displacement

At $\epsilon=0$, the horizontal tangent is a fixed rotation of
$$e^{iq}e^{ib\sin(2q)}.$$
Its quadratic Taylor polynomial has Fourier coefficients of absolute values $1-b^2/4$ at mode $1$, $b/2$ at $3,-1$, and $b^2/8$ at $5,-3$. The remainder is at most $b^3/6$ and is antiperiodic; its centered primitive is at most $\pi b^3/12$. Restoring $\cos\beta$ changes the primitive by at most $r\pi\epsilon^2/4$. Therefore
$$
|\Gamma|^2\le
\left[r\left(1-\frac{b^2}4+\frac{2b}3+
 \frac{b^2}{8}\left(\frac15+\frac13\right)+\frac{\pi b^3}{12}\right)
 +\frac{r\pi\epsilon^2}4\right]^2
 +\left(\frac{r\pi\epsilon}2\right)^2.
$$
The right side increases for $0<b\le.47$ and gives $|\Gamma|<1.368$. Adding $.1\sqrt{1+.404^2}$ yields
$$\operatorname{diam}X_h(\text{belt})<2.952. \tag{3}$$
This is the belt's diameter, not that of a later closed surface.

At $h=0,\pi/2$, the same value $b=.47$ occurs. On $s=0$, the labels $a=0,\pi$ change from $q=0,\pi$ to $q=\pi/2,3\pi/2$. Reflection of the defining integrals shows that $\Gamma(\pi/2)$ has only its last horizontal coordinate, whereas $|\Gamma(0)|$ is at least its first horizontal coordinate. Their radius difference is at least
$$r\int_0^{\pi/2}\cos\beta(\sin\varphi-\cos\varphi)\,dq.$$
The $\cos\beta$ correction costs at most $r\pi\epsilon^2/4$. Pairing $q$ and $\pi/2-q$ gives
$$\int_0^{\pi/2}(\sin\varphi-\cos\varphi)\,dq
=\int_0^{\pi/2}(\sin q+\cos q)\sin(b\sin2q)\,dq.$$
Use $\sin t\ge t-t^3/6$,
$$\int(\sin q+\cos q)\sin2q\,dq=4/3,\qquad
\int(\sin q+\cos q)\sin^3(2q)\,dq=32/35,$$
with both integrals over $[0,\pi/2]$. Thus the difference in half-separations of the antipodal labeled pair is
$$>r(4b/3-16b^3/105-\pi\epsilon^2/4)>.64006. \tag{4}$$
Every Euclidean alignment, including reflections and translations, preserves distances within the pair; the triangle inequality makes (4) a lower bound for maximum material displacement. A closed extension retaining these labels and having actual initial diameter $D_0\le3.2003$ would therefore meet the $.2D_0$ material target.

## 5. Any centrally symmetric closed extension has image motion

Assume a strong spatial-$C^2$ continuous family of closed embedded surfaces contains this exact open cylinder and has the displayed central symmetry at every time. A nonempty compact set has at most one inversion center: two centers compose to a nonzero translation, which cannot preserve a bounded nonempty set. Every ambient congruence thus conjugates the two central inversions.

The waist $\gamma_h=X_h(\{s=0\})$ is a simple closed geodesic invariant under inversion. It is isolated, in Hausdorff distance, among all inversion-invariant simple closed geodesic images of its entire closed surface. To see this, choose a smaller open material cylinder around it. Embedding and compactness separate the waist by positive Euclidean distance from the complement. Any sufficiently close candidate geodesic lies in this flat cylinder. Its lift is a straight line in the universal-cover plane; periodic closure forces constant $s$. Inversion exchanges $s$ and $-s$, leaving only $s=0$.

The hyperspace of nonempty compact subsets of a compact metric space is separable metrizable: finite subsets of a countable dense set are dense. Hence every subspace is second countable and has at most countably many isolated points. If a time slice is congruent to the initial image, its waist must map to one of those countably many isolated geodesics in the initial surface.

Each such geodesic has a definite minimum unsigned Euclidean curvature. In the explicit family,
$$\kappa_{\min}(h)=\frac{(1-2b(h))\cos\epsilon}{r}.$$
The lower bound follows from $\varphi_q\ge1-2b$ and $\sqrt A\ge\cos\epsilon$; equality holds at $q=\pi/2$. Each value occurs at most twice in $0\le h\le\pi/2$. Therefore at most countably many times can be congruent to the initial image.

The Euclidean congruence orbit of a compact image is closed: a convergent bounded-image sequence has bounded translations and a convergent subsequence of orthogonal factors. Consequently every noncongruent time has strictly positive optimized Hausdorff image distance. There are such times, and their set is relatively open. This image-motion time need not be the endpoint used in (4).

## 6. Continuation boundary

This theorem pays the full finite-time belt and its conditional image detector. It does not pay a closed extension, its complete diameter/reach, or a common metric in either shoulder. The independently tested physical shoulders still have substantial Gram errors; none inherits these missing conclusions.

The original complete derivations are in pure source packages fa7aea7dda76c6f329e8565c780887a9a6dc98eb and31f49469d7c4b406e8e53ea9e7f54f4dd435752c. All inequalities here are analytic; no scientific budget was rerun for this registration.
