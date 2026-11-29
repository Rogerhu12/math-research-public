# R832. A periodic, negatively curved ruled annulus with exact finite isometric motion and an open fixed grip

This result gives one fixed radial material on an annulus, complete Euclidean closing, and a strongly continuous family of genuine isometric embeddings. Its moving spherical profiles have no small-amplitude restriction in the construction. An explicit profile reaches a strict macroscopic held displacement, and positive whole-image displacement in the grip-fixed frame, and a second quantitative range has reach greater than \(0.03D\). The narrow moving packet in the first example fails the latter requirement. The two boundary parallels are genuine space curves. The final section states what a closed extension still requires.

## 1. The ruled field and its Euclidean period

Let \(u(\psi)\) be a unit vector curve of period \(2\pi\), of constant speed \(|u'|=\lambda>0\). Write \(T=u'/\lambda,\ N=u\times T\). Take constants \(h,d\), \(d\ne0\), and set
\[
 P(\psi)=\int_0^\psi(h u+dN)\,d\xi,\qquad
 F(s,\psi)=P(\psi)+s u(\psi),\quad S\le s\le2S .
\]
The translation period is precisely \(\int_0^{2\pi}(hu+dN)\,d\psi\). The complete angular frame closes because \(u,T,N\) are periodic. Choosing the translation period to vanish therefore closes the actual parametrization and all its derivatives. Direct differentiation yields
\[
 g=ds^2+2h\,ds\,d\psi+(h^2+d^2+\lambda^2s^2)d\psi^2 .
 \tag{1}
\]
Every periodic curve with this same speed, these same constants and zero translation period gives the same three Gram rows. This is an ambient formula for the immersion and needs no frame integration or residual projection. The ruled strip is never locally flat. If \(W=(d^2+\lambda^2s^2)^{1/2}\) and \(q=T'\cdot N\), its signed unit normal is \((\lambda sN-dT)/W\) and its second fundamental coefficients are
\[
 L=0,\qquad M=-d\lambda/W,\qquad Q=Wq-dh\lambda/W .
\]
In particular
\[
 K=-d^2\lambda^2/W^4,\qquad 2{\cal H}=q/W+dh\lambda/W^3.                 \tag{2}
\]
These imply exact full Gauss and both Codazzi equations at every angle. As \(s>0\), \(K\) strictly increases with \(s\), independently of \(\psi\).

Equation (1) is one radial metric in ordinary angular coordinates. Put \(r=(h^2+d^2+\lambda^2s^2)^{1/2}\) and \(\phi=\psi+\int h/r^2\,ds\). Then
\[
 g=E(r)\,dr^2+r^2\,d\phi^2,\qquad
 E(r)=(r^2-h^2)/[\lambda^2(r^2-h^2-d^2)] .
 \tag{3}
\]
The coordinate change is independent of the family parameter. The arbitrary angular contribution to the second form has rank one because variation of \(q\) in the ruled chart changes only \(Q\). The straight material rulings leave both boundaries. R827's zero boundary values for a globally clamped rank-one Codazzi difference are absent here.

## 2. A finite family with exactly the same \(h,d,\lambda\)

Use the \(C^3\) packet \(b(v)=(1-v^2)_+^4\), where the positive part applies before exponentiation. Let \(\beta_0=\arcsin(1/4)\), \(p=\cos\beta_0=\sqrt{15}/4\), and \(M_*=\arcsin(4/5)-\beta_0\). In a longitude interval of length \(\pi\), place three separated latitude packets. Extend by period \(\pi\).
\[
 \beta(\tau,\alpha)=\beta_0+\epsilon\left[
 .010\,b((\tau-.14)/.04)+.015\,b((\tau-.32)/.08)
 +M_*\, b((\tau-c_\alpha)/.30)\right],
 \quad c_\alpha=.95+1.20\alpha,\quad 0\le\alpha\le1,\quad 0<\epsilon\le1 .
 \tag{4}
\]
All supports lie strictly between 0 and \(\pi\) at every \(\alpha\). Set
\[
 U=(\cos\beta\cos\tau,\cos\beta\sin\tau,\sin\beta),\quad
 \ell=|U_\tau|=(\cos^2\beta+\beta_\tau^2)^{1/2},\quad
 \lambda=(2\pi)^{-1}\int_0^{2\pi}\ell\,d\tau,\qquad
 \psi(\tau)=\lambda^{-1}\int_0^\tau\ell\,d\xi .
\]
Inverting the strictly increasing change gives \(u(\psi,\alpha)=U(\tau(\psi,\alpha),\alpha)\). All motion hereafter is at fixed material \((s,\psi)\). Fix \(\epsilon\) for one family. Each of the following three integrals is exactly independent of \(\alpha\):
\[
 \int\ell\,d\tau,\qquad
 \int u_z\,d\psi=\lambda^{-1}\int \sin\beta\,\ell\,d\tau,\qquad
 \int N_z\,d\psi=\lambda^{-1}\int\cos^2\beta\,d\tau .                  \tag{5}
\]
For the last identity, \(N=(U\times U_\tau)/\ell\). Each integrand is a longitude-independent function of \(\beta,\beta_\tau\). Its integral equals the constant background integral plus three separately translated packet increments per half-period. Every vector repeats after a horizontal half-turn when longitude increases by \(\pi\). The arclength advance is exactly \(\pi\) in \(\psi\), so the horizontal components of both vector integrals vanish. Choose once
\[
 d=10^{-4}S,\qquad h=-d\,\frac{\int N_z\,d\psi}{\int u_z\,d\psi}.
\]
The denominator is at least \(2\pi/4\), hence \(|h|\le4d\) and \(m_P:=|P'|=\sqrt{h^2+d^2}\le\sqrt{17}\,10^{-4}S\). All angular Euclidean periods now vanish with exactly the same \(h,d,\lambda\). The \(C^3\) translations in (4), positive-speed inverse, and the integral defining \(P\) give strong \(C^2\) continuity of \(F_\alpha\). After fixing \(\epsilon\) there is no metric change anywhere along the path.

## 3. A real open grip, global embedding and macroscopic displacement

A fixed interval of positive longitudes before .65 is untouched by the moving packet, and its entire integration path from 0 is unchanged. Its material interval in \(\psi\) is consequently fixed. Thus \((S,2S)\) times any such open subinterval is a true fixed open patch, with diameter at least \(S\) by letting two points approach the ends of a ruling. Since \(P(0)=P(2\pi)=0\), \(|P|\le\pi m_P\), and the initial material diameter satisfies
\[
 S\le D\le4S+2\pi m_P<4.00260S,\qquad \operatorname{diam}(H)>.2498D .
 \tag{6}
\]

Here is an embedding and reach criterion valid through the entire motion, including the two domain boundaries. Write \(v=s/S\), \(p_*=\inf\cos\beta>0\), \(\ell^*=\sup\ell\) and use the shorter material angle difference. Unit sphere points obey
\[
 |u_2-u_1|\ge (2p_*/\pi)\operatorname{dist}_{S^1}(\tau_2,\tau_1)
 \ge (2p_*\lambda/(\pi\ell^*))\operatorname{dist}_{S^1}(\psi_2,\psi_1).
\]
The first estimate follows from the horizontal polar coordinates. The second follows by applying the Lipschitz bound for the forward circle map to the shorter longitude arc. The identity \(|s_2u_2-s_1u_1|^2=(s_2-s_1)^2+s_1s_2|u_2-u_1|^2\) gives
\[
 |F_2-F_1|\ge m\sqrt{|\Delta v|^2+|\Delta\psi|^2},\qquad
 m=S\min(1,2p_*\lambda/(\pi\ell^*))-m_P .                              \tag{7}
\]
For all \(0<\epsilon\le1\), \(p_*\ge.6,\ \lambda\ge.6,\ \ell^*<20\): indeed \(|b'|\le8,\ M_*<.675\) and the supports are disjoint. Consequently \(m>.011S\). This proves global injectivity at every phase, in addition to the nonvanishing area in (1).

For the macroscopic example put \(\epsilon=1\). Take the material angle \(\psi_*\) of longitude .95 at \(\alpha=0\). Its spherical arclength from the old left edge .65 to the old peak is at most \(.30+M_*<.975\), from \(\ell\le1+|\beta'|\). At the final placement the interval from .65 to its new left edge 1.85 is entirely unmodified and has spherical length \(1.20p>1.16\). The initial material peak is therefore on the background latitude at the final placement. The \(z\)-components of the two unit directions differ by \(4/5-1/4=.55\). At \(s=2S\), even allowing both primitives to move their full distance,
\[
 |F_1(2S,\psi_*)-F_0(2S,\psi_*)|\ge1.10S-2\pi m_P>.274D.               \tag{8}
\]
An interior \(s\) sufficiently close to \(2S\) still gives a strict \(0.27D\) bound. This is a same-material comparison in the fixed-grip world frame.

The full-image displacement in the grip-fixed frame uses the distance from this old point to the entire new annulus. Its old unit direction has longitude .95 and latitude \(\beta_*=\arcsin(.8)\). Write \(\delta\in[0,\pi]\) for the shorter longitude separation of an arbitrary final director. If \(\delta\le.85\), both translates of the final large packet are absent, including across the \(2\pi\) seam: its closest support edge in longitude is 1.85, and the closest edge from the other copy is farther away. The final latitude is at most \(\beta_0+.015\). The angular separation is at least \(\beta_*-\beta_0-.015>.65\). If \(.85\le\delta\le\pi/2\), the distance from the old unit point to the entire plane of the final meridian through the origin is \(.6\sin\delta>.45\). If \(\delta\ge\pi/2\), the scalar product of the directions is at most \(.8^2=.64\). For two unit vectors with angular separation \(v\), the distance from the first to the positive ray along the second is \(\sin v\) when \(v\le\pi/2\), and 1 otherwise. Hence the old point \(2Su_*\) is more than \(.90S\) from every positive radial ray present in the new annulus. Uniformly allowing both \(P\)'s to move costs at most \(2\pi m_P\). The actual grip-fixed whole-image Hausdorff distance consequently obeys
\[
 d_H(F_0(M),F_1(M))\ \ge\operatorname{dist}(F_0(2S,\psi_*),F_1(M))
 >.90S-2\pi m_P>.224D .
\]
The stronger bound (8) concerns the chosen material label. The positive-ray argument independently pays the set distance after allowing every material radius and angle.

## 4. Distinct whole images, including reflection

Every Euclidean congruence between two embedded annuli must preserve \(K\), hence carries each parallel \(s\) to the identical \(s\) by (2). At any such \(s\) the material angle \(\psi\) is a constant-speed parametrization with the same speed \(r(s)\), so an induced circle map has the form \(\pm\psi+\psi_0\). On this parallel the open intervals on which mean curvature is locally constant are an intrinsic-to-the-image extrinsic marker, unchanged also when the entire unit normal changes sign. By (2) they are exactly the background gaps between the three packets.

Indeed the spherical geodesic curvature is \(q/\lambda\), constant on a latitude. Inside an individual support it is analytic. If it were constant on an open subinterval it would be constant throughout that support. Continuity at the edge fixes it to the background value. The unit spherical curve with this constant geodesic curvature is determined by its initial point and tangent through the Darboux frame ODE. Thus this whole support would continue the background latitude, contradicting (4). Isolated coincidences in the support do not create any locally constant interval.

The lengths of the three complementary packet components in spherical arclength are pairwise distinguishable throughout \(0<\epsilon\le1\). The first is at most \(.08+.02=.10\). The second is at least \(.16\cos(\beta_0+.015)>.15\) and at most \(.16+.03=.19\). The third is at least \(.60\cdot.60=.36\). The common factor \(1/\lambda\), or \(r/\lambda\) in space, preserves the distinctions. The circular ordering of the three distinct labels, repeated once per half turn, excludes orientation reversal of the angular circle onto itself while preserving the labels. This argument also covers ambient reflections inducing an angle-preserving map. The gap after the second packet and before the third has arclength \(p(c_\alpha-.30-.40)\), strictly increasing with \(\alpha\). No two different parameter values yield congruent full images. Compactness of the images and of \(O(3)\) now gives strictly positive Hausdorff distance modulo \(E(3)\) for any fixed distinct pair. Translations in a sequence of alignments with distance going to zero are bounded, hence admit a convergent subsequence.

## 5. Quantitative reach and the cap interface

Let \(U_2=\sup|u_{\psi\psi}|\), \(q_*=\sup|q|\), \(A_*=S\lambda\), and \(B_*=|h|\lambda+|d|q_*+2S U_2\). A uniform bound for the vector-valued directional Hessian of \(F(v,\psi)\) on unit parameter vectors is
\[
 M=\tfrac12(B_*+\sqrt{B_*^2+4A_*^2}).
\]
This follows using \(F_{vv}=0,\ |F_{v\psi}|=S\lambda,\ |F_{\psi\psi}|\le B_*\). Following the straight segment of the lifted parameter cylinder between a pair of points stays in its domain. For a unit proximal normal \(\nu\) at \(F(p)\), including one-sided boundary normals, its pairing with the initial tangent toward \(q\) is nonpositive. Taylor's formula and (7) give
\[
 \nu\cdot(F(q)-F(p))\le M |F(q)-F(p)|^2/(2m^2).
\]
If a point at distance smaller than \(m^2/M\) had two distinct nearest points, expanding the two equal squared distances would contradict this inequality. Therefore the Euclidean reach of the compact annulus, including its boundary, is at least \(m^2/M\). All constants are directly bounded from (4). In particular \(U_2\le\lambda^2\sup|U_{\tau\tau}|/(\inf\ell)^2,\ q_*\le U_2/\lambda\), by the orthogonal projection of \(U_{\tau\tau}\) perpendicular to \(U_\tau\). One may use
\[
 |U_{\tau\tau}|\le \sup\cos\beta+2\sup|\beta'|+\sup|\beta''|+\sup|\beta'|^2.
\]

For the explicit range \(0<\epsilon\le10^{-4}\), disjoint support and \(|b'|\le8,\ |b''|\le56\) give \(|\beta'|<.00181,\ |\beta''|<.0421,\ \inf\ell>.96817,\ \sup\ell<.96826\). Here the upper bound uses \(\ell^2\le p^2+.00181^2\). Thus \(U_2<1.015,\ q_*<1.05,\ m>.615S,\ B_*<2.031S,\ M<2.420S\). With (6) the reach exceeds \(.039D\) over this entire nonconstant exactly isometric family. This estimate does not prove a \(0.2D\) held displacement at these small amplitudes.

For the macroscopic packet of (8) there is a real curvature obstruction. At its peak \(\beta'=0,\ \beta''=-8M_*/.30^2\), and \(q/\lambda=(\beta''+\sin\beta\cos\beta)/\cos^2\beta\), of absolute value greater than 160. At \(s=1.1S\), \(W/(\lambda S)=\sqrt{1.1^2+(10^{-4}/\lambda)^2}<1.101\). The correction \(|dh\lambda/W^3|<10^{-5}/S\) using \(\lambda\ge.6\). By (2), some principal curvature has magnitude greater than \(72/S\). As \(D\ge S\), this example cannot have reach \(0.03D\). Broader spherical turns or different closure profiles must pay the actual principal curvatures as well as the global normal-ball condition.

At either \(s=s_j\) the complete world boundary is \(P+s_j u\), with velocity \(hu+dN+s_j\lambda T\), normal \((s_j\lambda N-dT)/W_j\), transverse derivative \(u\), and mixed derivative \(\lambda T\). Second boundary derivative is \(-s_j\lambda^2u+(h\lambda-dq)T+s_j\lambda q N\). A same-material extension needs these position, first and second jets with the transverse coordinate mapped consistently; the two boundary Gauss curvatures are the nonzero values from (2). In particular a flat rigid rim is incompatible with \(C^2\) matching at either boundary. Even an arbitrary rigid moving annular collar would have to carry its boundary curvature markers by a Euclidean motion, which fails for these moving profiles when a full neighboring strip is fixed rigidly. The two actual space curves and jets are input for nonrigid or ruled-to-transition collars. Closing them while preserving one material and the same finite motion, then establishing full-body reach, remains open.
