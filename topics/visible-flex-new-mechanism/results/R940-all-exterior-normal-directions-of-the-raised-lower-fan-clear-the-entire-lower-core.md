# The entire exterior normal fan of the raised floor clears the complete lower core

We use the actual raised radial floor and the eccentric thin lid at \(q=.865766,\ R=.4999,\ r=.4997,\ a=1.04,\ r_s=.5002,\ \tau=.0005\). Write \(S=R+r=.9996,\ T_0=r_s+R=1.0001\). For every material point on the lower edge of the upper curtain and every exterior unit normal in its complete spherical arc, the open radius-\(S\) ball centered at that normal offset misses the entire lower core. The proof includes the sectors where the planar outward normal of the curtain points partly *toward* the axis. It uses the original lower core including the real reflected neck. It supplies a geometric condition on this initial input, separate from the motion or a \(C^2\) smoothing of this input. [The floor, the curtain, and the two actual core bodies](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md)

## An outward and upward displacement of a single known ball

Let \(P(u)\) be the planar rim, \(t=|P(u)|\), \(e_\rho=P/t\), \(n_w\) its outward planar unit normal, and \(\nu=n_w\cdot e_\rho\). At the curtain foot the core edge has position \((P,f(t))\). The raised floor has sine slope \(y=f'/\sqrt{1+f'^2}\), while \(y_0\) and \(f_0\) denote the original unraised values. On its curved collar, parameterized by arclength \(l\) and tangent rotation \(\gamma\),
\[
t=a-w-R\sin\gamma,\qquad y_0=\sin\gamma,\qquad
f_0=2g-d_{\rm roll}+R\cos\gamma .
\]
Here \(w'=\cos\gamma,\ d_{\rm roll}'=\sin\gamma,\ 0\le\gamma'\le 1/r_s\). Outside two ramps of total length \(2\tau\), the turn has \(\gamma'=1/r_s\). Consequently
\[
 r_s\sin\gamma\le w\le r_s\sin\gamma+2\tau,\qquad
 g-d_{\rm roll}\ge r_s\cos\gamma,\qquad
 f_0\ge g+T_0\sqrt{1-y_0^2}.
\]
The two estimates for \(w\) follow by integrating \((1-r_s\gamma')\cos\gamma\). The height estimate follows by integrating \(\sin\gamma\) from \(l\) to the end of the quarter. The last inequality continues onto the top ray, where \(y_0=0,\ f_0=2g+R,\ g\ge r_s\). The raise has \(y\ge y_0,\ f\ge f_0\).

Put \(p_0=a-g-R\). A known radius-\(S\) meridian disk inside the original convex corridor is centered at \((p_0+S,g)\), the offset of its innermost vertical tangent. Its three-dimensional rotation about the center's radial ray also gives an empty ball above the complete lower core. Any center \((b,\zeta)\) with
\[
 b\ge p_0+S,\qquad \zeta\ge g
\]
still gives a ball missing the lower core. Indeed every point of the original three-dimensional ball has coordinate at least \(p_0>0\) along that ray. Translating the center radially outward and upward can only increase each point's true radius and height. The lower meridian \(f_l=2g-f_0\) is nonincreasing, and its continuation bounds the remaining exterior of the true lower core. Useful comparisons are \(a>p_0+S\) since \(g\ge r_s>r\), and
\[
 t+S y(t)\ge p_0+S.
\]
The latter is the previous floor estimate \(a-w+r\sin\gamma\ge a-g+r\), with the raise increasing \(y\).

## The normal arc

The two boundary normals of the edge are \(n_w\) and \(n_f=y e_\rho-\sqrt{1-y^2}\,e_z\). Their angle is \(\psi=\arccos(\nu y)\). On this actual rim the two normals are distinct and nonopposite. For angular distance \(0\le\theta\le\psi\) from the wall normal, let
\[
 c=\frac{\sqrt{1-y^2}}{\sqrt{1-\nu^2y^2}},\qquad
 d=\frac{y(1-\nu^2)}{\sqrt{1-\nu^2y^2}},\qquad
 N_z=-c\sin\theta,\qquad N_\rho=\nu\cos\theta+d\sin\theta .
\]
These are the vertical and **radial components** of the unit normal; its azimuthal component is retained when taking the radius of the center. For \(B=(P,f)+SN\) the exact coordinates satisfy
\[
 B_z=f-Sc\sin\theta,\qquad
 B_\rho^2=t^2+2St(\nu\cos\theta+d\sin\theta)+S^2(1-c^2\sin^2\theta).
\]

If \(\nu\ge0\), then \(0<\psi\le\pi/2\), so \(c\sin\theta\le\sqrt{1-y^2}\) and \(B_z\ge g\). The derivative of \(B_\rho^2\) divided by \(2S\cos\theta\) is
\[
 t d-t\nu\tan\theta-S c^2\sin\theta .
\]
It is nonincreasing. Hence the minimum radius on this arc occurs at an endpoint; when \(\psi=\pi/2\) use continuity at the final endpoint. The floor endpoint has radius \(t+Sy\ge p_0+S\). At the wall endpoint the known exterior \(S\)-disk misses the entire projected Jordan domain \(D\). The origin is in \(D\), and the whole boundary has radius at least \(m=q-2Rq/(1+q^2)-q^3/3>.1547\), by subtracting the third harmonic from the ellipse with minor semiaxis \(q-2Rq/(1+q^2)\). Thus \(D\) contains the centered open radius-\(m\) disk. The wall center has radius at least \(S+m>a\). Both endpoints therefore pass.

## Sectors with a negative radial component

On the actual rim, \(\nu<0\) implies
\[
 .87<t<1.21,\qquad |\nu|<.08. \tag{1}
\]
The exact polynomial test below verifies this over the entire circle. In these sectors
\[
 0\le y_0\le (a-t)_+/T_0<.17,\qquad
 y_0+.08\le y\le y_0+.16<.33.
\]
For the lower bound the actual raised sine slope adds \(.16 S_7((t-.55)/.6)\); its argument exceeds \(1/2\), and the clipped increasing step takes value \(1/2\) there. In particular \(y\sqrt{1-\nu^2}\ge y_0\), so \(c^2\le1-y_0^2\). This gives \(B_z\ge g\) throughout, including normals beyond the \(\pi/2\) angle.

Set \(X=\cos\theta\) and \(h=-\nu\). We have \(\sin\theta\ge 1-X^2\) throughout \([0,\pi]\), \(0\le d\le y,\ d\ge .99y,\ 1-c^2\ge d^2\). It follows that
\[
 B_\rho^2\ge (t+Sd)^2-2SthX+
                   (S^2 c^2-2St d)X^2 .
\]
The quadratic coefficient exceeds \(S^2(1-.33^2)-2S(1.21)(.33)>.09\). The upper estimate for \(w\) gives \(t+Sy_0\ge a-(r_s-r)-2\tau\ge1.038\); on the flat continuation \(t\ge a\) gives the same bound. Thus
\[
 t+Sd\ge1.038+S(.99\cdot .08-.01\cdot .17)>1.115,
 \qquad B_\rho^2\ge1.115^2-(1.21\cdot .08)^2/.09>a^2.
\]
This proves the required radial bound in the second case as well, and the displacement of the single meridian ball proves the assertion.

## Exact univariate certificate for (1)

Let \(v=\cos^2u,\ B=q^3/3,\ j=2Rq/(1+q^2),\ A=q+j+3B,\ F=q-j-B\). The actual planar rim and its derivative are
\[
 P=(\cos u(A-4Bv),\,\sin u(F+4Bv)),\quad
 P'=(\sin u(-A+12Bv),\,\cos u(F-8B+12Bv)).
\]
Three rational polynomials \(T=|P|^2,\ V=|P'|^2,\ O=P_xP'_y-P_yP'_x\) give \(\nu=O/\sqrt{TV}\); the original rim is regular and \(T>0\). On each exact dyadic cell in \([0,1]\) the verifier either establishes \(O\ge0\), or proves strict positivity of all three polynomials
\[
 T-.87^2,\quad 1.21^2-T,\quad .08^2TV-O^2.
\]
It converts their power coefficients to Bernstein coefficients using exact fractions, then uses midpoint de Casteljau subdivision. The output preserves the disjoint cells and rational lower control values in each test. [Verifier](../scripts/r940_certify_the_negative_radial_normal_sectors_and_all_exterior_lower_fan_balls_of_the_raised_core.py) · [Fixed parameters](../computations/r940-negative-radial-normal-sectors-of-the-complete-lower-fan-20261206.json)

The original push `15cb4c623bf7126f6bb80b8b1286e8b47c47f6e9` generated run **47635837489**, job **146038687135**. The verifier visited **27** dyadic cells, retained **14** leaves (eight proving nonnegative orientation and six establishing all three strict radial bounds), and certified exact total length **one**. No cell remained. The exact quadratic lower bound, linear radial support and final squared radius lower bound returned were respectively $5756668911/62500000000$, $1115469/1000000$ and $10252001/9000000$. Artifact **15981469885**, **2,820 bytes**, SHA256 `13a6284ec80d6375cddf3281568c532ac7c275b382328bdefb4181c49347246a`, contains the exact rational control bounds for all leaves. Source blob `1f4d371a4cccb8dd164fbe56a8780b306367a63f`; the source performs arithmetic over Python fractions.

This calculation used no old curvature-cover cell or physical point-pair read. It certifies all source angles of the lower fan against the lower solid only. The lower fan against the upper solid and the remaining upper fan are separate nonlocal requirements.

## The upper edge's complete normal fan also clears the lower core

On the upper core edge the wall normal has zero vertical component, while the Enneper face normal has positive vertical component. Every unit vector \(N\) of their shorter arc has \(N_z\ge0\). With \(q=.865766\) and \(v=\cos2u\), its radius-\(S\) ball center has
\[
 B_z=H+q^2v-R\frac{1-q^2}{1+q^2}+S N_z.
\]
If \(B_z\ge g+S\) the open ball misses the whole lower core by height. Otherwise \(v<-.77\), using \(g+S\le1.5008\) and the exact values of \(H,q,R\). The two coordinate reflections preserve the upper rim data and its two normal endpoints. They preserve the radial corridor used to bound the entire lower core as well. Thus the radius and height estimate can be proved with \(u\) in the first quadrant; it then applies to the actual eccentric lower solid in every quadrant. Then \(\sin u>.94,\ \cos^2u<.115\) and
\[
 P_y\ge(q-j)\sin u-B>.13,\qquad
 (N_{\rm hard})_y=\frac{2q\sin u}{1+q^2}>.92 .
\]
The formulas in the preceding section give \(-P'_x=\sin u(A-12B\cos^2u)>1.59\) and \(|P'_y|<.54\). In particular \((n_w)_y=-P'_x/|P'|>.92\). Every unit normal in the intervening arc is a positive convex combination of these endpoints renormalized to unit length. The normalization can only increase its positive \(y\)-component, so \(N_y>.92\) and \(B_\rho\ge B_y>.13+.9996(.92)>1.04\). The center height satisfies \(B_z\ge H-q^2-R(1-q^2)/(1+q^2)>1.32>g\). Thus this center is another outward and upward translate of \((p_0+S,g)\). Both complete exterior fans of the upper body now clear the entire lower core. Their tests against the upper body require separate all-edge inequalities.
