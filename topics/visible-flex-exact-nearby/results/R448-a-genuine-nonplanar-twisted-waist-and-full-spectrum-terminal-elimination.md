# R448. A genuine nonplanar reflected-rotation waist and exact full-spectrum terminal elimination

For the fourfold branch of the visible-flex problem, this gives a second actual outer Cauchy target and an exact reduction for shooting a full lower bridge. Reflection through a horizontal plane is composed with rotation by \(\pi/4\). These results concern a finite annulus and boundary conditions on a prospective lower extension. A global cap-to-cap match is still needed.

## Explicit full Cauchy data

Use material arclength \(s\), material angle \(\theta\) of period \(2\pi\), and \(ds^2+w(s)^2d\theta^2\). Write \(U=F_s,\ V=F_\theta/w,\ N=U\times V\), \(u=w_s\), \(Q=w\,II(V,V),\ P=w\,II(U,V),\ S=w\,II(U,U)\), \(k=-ww_{ss}=w^2K\). At a stationary parallel, \(u=0\), the angular frame equations become \(U_\theta=PN,\ V_\theta=QN,\ N_\theta=-PU-QV\).

Take \(m=4,\ \mu=1/10,\ A=\sqrt{1-\mu^2},\ c=\cos(m\theta),\ d=\sin(m\theta)\), and choose a positive radius \(w\). At the waist put
\[
 V_z=-\mu d,\qquad U_z=A+\gamma c^2,\qquad
 D^2=\mu^2-2A\gamma-\gamma^2c^2,\quad N_z=-cD,\qquad
 Q={m\mu\over D},\quad P={2m\gamma d\over D}.
\]
These vertical components form a unit vector. Let \(d_h=\sqrt{1-V_z^2}\). The horizontal projection of \(V\) is \(d_h t\), where \(t\) is the horizontal unit tangent with initial value \(e_y\) and angular turning rate
\[
 \psi' = Q U_z/d_h^2 .
\]
With \(n\) the counterclockwise rotation of \(t\) by \(\pi/2\), set \(U_h=-U_z V_z t/d_h-N_z n/d_h\). Then \(U,V\) are orthonormal and \((U\times V)_z=N_z\). The vertical and azimuthal derivatives of \(V\) equal those of \(QN\), since \(V_{z,\theta}=QN_z\) and \((V\times QN)_z=QU_z\). Thus \(V_\theta=QN\). The identities \(U_\theta\cdot U=U_\theta\cdot V=0\), \(U_{z,\theta}=P N_z\) give \(U_\theta=PN\) on the dense set \(c\ne0\) and then everywhere.

There is a unique \(\gamma\in(-.085,-.06)\) with \(\int_0^{\pi/4}\psi'\,d\theta=\pi/4\). On this bracket \(A\in(.99498,.995)\), \(U_z>0\), and \(D>0\). At \(\gamma=-.085\), one has \(D^2>.01+.17(.99498)-.085^2\), so \(\psi'<.4(.995)/(.99\sqrt{.01+.17(.99498)-.085^2})<.971\). At \(\gamma=-.06\) one has \(\psi'>.4(.99498-.06)/\sqrt{.01+.12(.995)}>1.03\). Continuity gives a root. Its uniqueness follows pointwise from
\[
 \partial_\gamma\log\psi'= c^2/U_z+U_z/D^2>0 .
\]
In this entire bracket \( .94<Q<1.15,\quad .85<\psi'<1.17,\quad |P/Q|\le1.7\). For the lower bound on \(\psi'\), the displayed bounds give \(.94(.99498-.085)>.85\). The approximate root \(-.0710045503\) is used for numerical initialization only.

Integrate \(\Gamma_\theta=wV\). Its horizontal projection is closed, since \(d_h,\psi'\) have period \(\pi/4\) and the yaw advances by \(\pi/4\) in each such period. Center that projection on the rotation axis. It is regular and strictly convex, since \(\psi'>0\) and there is exactly one turn. Its height is \(h+w\mu\cos(m\theta)/m\). Let \(T\) rotate horizontally through \(\pi/4\) and send \(z\) to \(2h-z\), and write \(T_*\) for its linear part. Then
\[
 \Gamma(\theta+\pi/4)=T\Gamma(\theta),\quad V(\theta+\pi/4)=T_*V(\theta),
 \quad U(\theta+\pi/4)=-T_*U(\theta),\quad N(\theta+\pi/4)=T_*N(\theta).
\]
These equalities follow directly from the expressions for the three vertical components and the horizontal tangent. In particular \(Q\) is invariant and \(P\) changes sign. The limiting curve has a nonconstant height on one and the same embedded waist.

## Explicit two-sided finite shoulder

Set \(v=P/Q=(2\gamma/\mu)\sin(m\alpha)\). For each \(s,\theta\) determine the foot \(\alpha\) from \(\theta=\alpha-sv(\alpha)/w\). Whenever \(|s|\,2m|\gamma|/(w\mu)<1\) this equation defines a global degree-one circle diffeomorphism. Put
\[
 F(s,\theta)=\Gamma(\alpha)+s[U(\alpha)-v(\alpha)V(\alpha)],\qquad J=1-sv'(\alpha)/w .
\]
In \((s,\alpha)\) coordinates the tangential derivative is \(wJV\), as \(U_\alpha-vV_\alpha=0\). At fixed material \(\theta\), this gives \(F_s=U,\ F_\theta=wV\), with \(U,V\) evaluated at the foot. Consequently the exact metric is \(ds^2+w^2d\theta^2\) throughout. The complete shape traces in material coordinates are
\[
 Q(s,\theta)=Q(0,\alpha)/J,\qquad P(s,\theta)=v(\alpha)Q(s,\theta),\qquad S(s,\theta)=v(\alpha)^2Q(s,\theta).
\]
These formulae give \(F(-s,\theta+\pi/4)=T F(s,\theta)\) identically, including both derivatives through the seam. In particular a finite \(K=0\) part is available here on this new, genuinely stationary radial metric.

Take \(w=2.4,\ |s|\le .03w\). Then \(J\ge .796\), \(\sqrt{1+v^2}<1.973\), and the absolute principal curvature is below \((1+1.7^2)1.15/(.796\cdot2.4)<2.35\). This entire finite two-sided collar is embedded and satisfies the ordered two-point surface-normal ball inequality of radius \(.185\).

To prove both statements, take parameter points with chord shorter than \(.37\), including any hypothetically coincident pair. The horizontal chord joining their feet on \(\Gamma\) is at most \((.37/2.4+.06\sqrt{1+1.7^2})w<.273w\). The projected waist has radius of curvature \(w d_h/\psi'>.84w\). Take the intervening arc on which the tangent turns an angle \(\delta\in[0,\pi]\). Integration in tangent angle, followed by scalar projection onto its middle tangent, bounds its chord below by \(2(.84w)\sin(\delta/2)\). Thus \(\delta<.327\), and the foot-angle difference is less than \(.327/.85<.385\) on that lift. The true material-angle difference is less than \(.385+.06(1.7)<.488\), since \(|\theta-\alpha|\le .03(1.7)\) at both ends. A straight geodesic in the flat material strip joins them inside the annulus and has length \(\ell < 2.4\sqrt{.06^2+.488^2}<1.19\).

Along that geodesic the ambient unit tangent turns at rate less than \(2.35\), so its projection on the middle tangent is positive for \(2.35\ell<\pi\). Distinct parameter points have distinct images. For a nonzero chord, the short-geodesic lemma of R437 gives the ordered normal inequality of radius \(.185\), since \(2.35\ell<\pi\) and \(2.35(.185)<1\). Chords of length at least \(.37\) satisfy it directly. This proves the assertion for the collar itself, including its boundaries. Pair estimates between this collar and an eventual bridge are an additional requirement.

## Exact elimination of the reflected-rotation terminal rows

For a lower bridge of length \(l>0\) use \(s\in[0,l]\), \(w>0,\ u=w_s,\ k=-ww_{ss}\), and \(u(l)=0\). Let \(w_0=w(0)\), with actual full \(P_0,Q_0\) prescribed. Introduce an even fourfold material potential \(Z(0,\theta)=0\), \(Z_s=S\). Then the two Codazzi equations integrate to
\[
 P={w_0P_0+Z_\theta\over w},\qquad
 Q=Q_0+\int_0^s\left[{w_0(P_0)_\theta+Z_{\theta\theta}\over w^2}+{u\over w} Z_s\right]ds'.
\]
In conformal time \(ds=w\,d\tau\), one instead has \(Z_\tau=w S\). The remaining pointwise Gauss equation is \(Q Z_s-P^2=k\). If the entire initial second jet is prescribed, impose \(Z_s(0)=(k(0)+P_0^2)/Q_0\) where \(Q_0\ne0\).

Write \(n\) for harmonic index in \(\phi=4\theta\). Cosines represent \(Z,Q\) and sines represent \(P\). The terminal symmetry needed for reflected rotation is \(Q(l,\theta+\pi/4)=Q(l,\theta)\), \(P(l,\theta+\pi/4)=-P(l,\theta)\). For each even \(n\ge2\) fix \(Z_n(l)=-w_0(\partial_\theta^{-1}P_0)_n\). This makes *all* forbidden terminal sine components zero and leaves the constant \(Z\)-mode free. For each odd \(n\ge1\) integration by parts, using both \(u(l)=0\) and \(Z(0)=0\), gives
\[
 Q_n(l)=Q_{0,n}+w_0((P_0)_\theta)_n\int_0^l {ds\over w^2}
       -\int_0^l {(4n)^2-k-u^2\over w^2}\,Z_n(s)\,ds.
\]
Thus start with any trial obeying those even endpoint data. Add \(d_n\sigma(s)\) to every odd cosine, with \(\sigma=(s/l)^2(1-s/l)^2\), and take \(d_n\) to be the trial \(Q_n(l)\) divided by \(\int_0^l((4n)^2-k-u^2)\sigma/w^2\,ds\). All remaining forbidden terminal cosines then vanish. This correction leaves both endpoints of \(Z\) and their first derivatives unchanged. For example, \(16-k-u^2\ge c_0>0\) on the support ensures positive denominators for every odd \(n\). For smooth angular data the corrected series is smooth: the numerator is a linear combination of Fourier coefficients of smooth data, with at most a second angular derivative, and the denominator grows quadratically. One may also use compactly supported smooth \(\sigma\ge0\) wherever the same inequality holds. Only a genuine zero of the remaining full Gauss residual gives an isometric bridge.

For completeness suppose the lower annulus already exists as an immersion with its material \(2\pi\) period and fourfold Euclidean rotation. If \(Q(l)>0\), the two terminal symmetries and Gauss imply the even terminal symmetry of \(S\). The angular frame equations and uniqueness identify the shifted seam with a single orientation-reversing affine isometry, carrying \(F,V,-U,N\) to the respective shifted \(F,V,U,N\). Its square gives the lower quarter turn. In centered coordinates its horizontal part is rotation through \(\pi/4\) modulo \(\pi\), and the vertical part is reflection about a horizontal plane. The explicit waist constructed above fixes the \(\pi/4\) choice. For the reflected extension the first derivatives agree at \(s=l\). The second derivatives agree because \(F_{ss}=(S/w)N,\ F_{s\theta}=P N,\ F_{\theta\theta}=w QN\) there, and \(S,Q\) are invariant while \(P\) changes sign. This is a local \(C^2\) gluing statement for a genuine immersed periodic bridge. Embeddedness, diameter, global normal balls and visibility still require the complete actual surface.

Finally consider a single-mode height \(z=h(s)+f(s)\cos4\theta\) on a genuine fourfold immersion. If \(u(l)=0,\ f_s(l)=0\), then \((U_z)_\theta=0=P N_z\). If \(h_s(l)^2+16 f(l)^2/w(l)^2=1\) with \(f(l)\ne0\), then \(N_z^2=16 f(l)^2\cos^2(4\theta)/w(l)^2\), positive on a dense set. It follows that \(P=0\) on the full circle. Hence \(U_\theta=0\) and \(U\) is a single vector fixed by the ambient quarter turn. It is vertical, giving \(h_s(l)^2=1\) and a contradiction. The displayed nonplanar waist evades this degeneracy through the explicit \(\cos8\theta\) component of \(U_z\).

The elementary bounds, the sign change and the collar's normal-ball margin can be checked from the accompanying small integer script. All numbers beyond these strict boxes serve only as floating candidate diagnostics.

## Reproducible elementary bounds

The [integer observer](../notes/2026-12-06-e68bc6c3-amplitude-twisted-geometric-waist.mjs) verifies the stated rational brackets and strict collar margins. Its completed native run exited zero; it does not assert a solution of the remaining bridge Gauss equation. The source proof is [the explicit frame and collar construction](../notes/2026-12-06-e68bc6c3-amplitude-twisted-geometric-waist.md).
