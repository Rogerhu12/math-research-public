# R1477. Rigidity of round-conformal changes of the actual material rays

In each state choose a spatially constant viewpoint \(o_i\in\mathbb R^3\). Write \(X_i=o_i+r_i\omega_i\), where \(r_i=|X_i-o_i|>0\) and \(\omega_i\in S^2\). Let \(\sigma\) be the unit round metric and \(\gamma_i=\omega_i^*\sigma\). The material first form of \(X_i\) is
\[
I_i=dr_i\otimes dr_i+r_i^2\gamma_i.
\]
Registration uses the actual position-vector directions at the same material points.

## Two closed endpoints

Let \(X_0,X_1\) be \(C^1\) immersions of a material two-sphere, with \(I_0=I_1\), for which the two ray maps are \(C^1\) diffeomorphisms onto \(S^2\). If \(\omega_1\circ\omega_0^{-1}\) is round-conformal, a single Euclidean isometry sends \(X_0(p)\) to \(X_1(p)\) for every \(p\). This includes orientation-reversing registration and distinct viewpoints.

Use \(n=\omega_0(p)\) as coordinate and translate both viewpoints to zero. Round-conformal automorphisms are Möbius maps up to complex conjugation. A reflection absorbs conjugation. Singular-value decomposition of a determinant-one complex Möbius matrix factors it into rotations and a positive diagonal matrix. Scalar unitary factors act trivially. Independent orthogonal changes of ambient frames therefore reduce the angular transition to a stereographic dilation. With \(n=(n_\perp,z)\), its round formula and scale are
\[
\Phi(n)=(n_\perp,B+Az)/v,\qquad v=A+Bz,\qquad
\Phi^*\sigma=v^{-2}\sigma,\qquad A=\cosh\eta,\quad B=\sinh\eta .
\]
In dimension two,
\(\det(a\otimes a-b\otimes b)=-(a_1b_2-a_2b_1)^2\).
The tensor \(dr_1\otimes dr_1-dr_0\otimes dr_0=(r_0^2-r_1^2/v^2)\sigma\) consequently vanishes. A nonzero scalar multiple of \(\sigma\) has positive determinant. Hence \(r_1=vr_0\) and the radial differential squares agree. For \(B=0\) the graphs now coincide; their common radial profile can be arbitrary.

For \(B\ne0\), \(dv\) never vanishes on the connected sphere minus its two axial poles. There \(dr_1=vdr_0+r_0dv\) and equality of the squares make both differentials nonzero. Thus \(dr_1=e\,dr_0\) with one constant sign \(e\). The positive sign gives \((v-1)r_0\) constant. The regular latitude \(v=1\) exists since \(A-|B|<1<A+|B|\), contradicting \(r_0>0\) away from that latitude. The negative sign gives \((v+1)r_0=c>0\), including at the poles by continuity. Using \(A^2-B^2=1\) yields
\[
r_1\Phi-r_0 n
=c\frac{B+(A-1)z}{1+A+Bz}\,e_z
=\frac{cB}{1+A}\,e_z .
\]
Undoing the frame changes gives zero marked endpoint displacement.

Writing \(d=cB/(1+A)\), the first image satisfies \(|X_0|+|X_0+d e_z|=c\). All directions occur and \(|d|<c\), giving the entire prolate spheroid with these foci. Conversely, with signed eccentricity \(e=d/c\), its focal radius is \(c(1-e^2)/(2(1+ez))\). Taking \(A=(1+e^2)/(1-e^2)\), \(B=2e/(1-e^2)\) gives exactly the angular registration above. These are the two focal viewpoints.

## Infinitesimal endpoint

Let \(X=o+r(n)n\) be a positive \(C^2\) radial graph over the complete round sphere. Let \(V\) be a \(C^1\) material velocity with vanishing first variation of every material scalar product. If its angular velocity \(W\) is a conformal Killing field on the round sphere, \(V\) is an ambient infinitesimal rigid motion. A nonzero boost forces constant \(r\), without assuming integrability.

At a fixed viewpoint write \(V=\dot r\,n+rW\). The conformal Killing fields are \(W=a\times n+b-(b\cdot n)n\), with constant \(a,b\), by differentiating rotations and Möbius boosts. Then \(\mathcal L_W\sigma/2=\phi\sigma\), \(\phi=-b\cdot n\). The first variation is
\[
(r\dot r+r^2\phi)\sigma+\operatorname{sym}(dr\otimes d\dot r)=0,
\]
where \(\operatorname{sym}\) is the average with the transpose. The symmetric product has determinant \(-(dr\wedge d\dot r)^2/4\) in coordinates. Hence \(\dot r=-r\phi\), and at each point either \(dr=0\) or \(d\dot r=0\). If \(b=0\), \(V=a\times(X-o)\). Otherwise on each connected band \(0<\pm\phi<|b|\) the alternatives \(dr=0\) and \(dr=-r\,d\phi/\phi\) are disjoint closed conditions, since \(d\phi\ne0\). The second throughout a band would make \(r\phi\) constant and hence zero by boundedness near the equator, a contradiction. Both bands therefore have constant \(r\), with the same value \(R\) by continuity. The velocity is \(a\times(X-o)+Rb\). Moving the viewpoint adds its instantaneous translation when the hypothesis is imposed on the relative angular field.

## A continuous family on a patch

Let \(M\) be a connected material two-manifold. Suppose \(X_h=o_h+r_h\omega_h\) are positive \(C^2\) immersions, with locally invertible angular maps, one fixed material metric, and \(h\) in a connected interval containing zero. Assume the maps and their first spatial derivatives vary continuously with \(h\), as do the spatially constant viewpoints. Suppose \(\gamma_h=v_h^{-2}\gamma_0\) on \(M\). Then for each \(h\), one Euclidean isometry relates the entire material patch to \(X_0\).

The determinant gives \(r_h=v_h r_0\) and equality of the radial differential squares. Near each regular point of \(r_0\), this gives \(r_h=e r_0+c\) with \(e=\pm1\) and \(c\) spatially constant. Put \(u=1/r_0\). In local round coordinates from \(\omega_0\), the transition is smooth conformal and \(v=e+cu\). The curvature-one transformation law gives \(v^2+v\Delta v-|dv|^2=1\), with the div-grad Laplacian for \(\gamma_0\). Thus \(c(eP+cQ)=0\), where
\[
P=2u+\Delta u,\qquad Q=u^2+u\Delta u-|du|^2 .
\]
If \(P=0\), then \(Q=-u^2-|du|^2<0\). Consequently \(c=0\) gives \(v=1\), while \(c\ne0\) requires \(Q\ne0\) and \(v=-e(u^2+|du|^2)/Q\). Positivity leaves at most one second value at that point. This finite set is independent of \(h\); continuity from \(v_0=1\) forces \(v_h=1\). On any open region of constant \(r_0\), \(dr_h=0\) and \(v_h\) is locally constant, so curvature one again gives \(v_h=1\). Continuity covers the remaining boundary points. Thus \(r_h=r_0\) and \(\gamma_h=\gamma_0\) everywhere. In exponential coordinates each local isometry agrees with the element of \(O(3)\) specified by its value and differential. Overlaps give one element on the connected patch, even for a noninjective initial ray map. Restoring the viewpoints finishes the proof.

For two isolated local endpoints the conclusion can fail. Take a stereographic disk near \(z=1\) where \(\Phi(z)=z^2\) is univalent, and let \(v\) be its reciprocal conformal length factor. Set \(\omega_0=n,\omega_1=\Phi(n),r_0=1/(1+v),r_1=v/(1+v)\). The two radial graphs are immersed and have equal material metrics since \(dr_1=-dr_0\). If congruent, after an orthogonal change the second position would equal \(r_0 n+d\) for constant \(d\). For \(d=0\) the ray transition is a round isometry. Otherwise the radius sum one puts the patch on the focal surface \(|X_0|+|X_0+d|=1\), with \(|d|<1\) since an open ray set cannot lie on a line segment. Its focal angular change is the Möbius dilation above, up to an orthogonal map. Neither a fractional linear nor a conjugate fractional linear map agrees with \(z^2\) on a disk. These noncongruent endpoints cannot be joined by the conformal-ray family above.

R1412, R1438 and sister R467 concern squared-radius uniformization, interpolation and intrinsic conformal registration respectively. The present exact result gives no quantitative approximate-isometry floor.

The hypotheses concern the actual Euclidean position rays. Intrinsic uniformization of an arbitrary metric does not establish them. No general closed-surface rigidity or ppm obstruction is claimed. Original complete proof records:65c8cde48eef029124a49bbc83ea431734ee3e89,49b9ced1522ea9c6850eb6d0fec55ae84d6e95e8,fbecc8dbcb378e29da95d5ab15329cc2269713f7;merged source711996c851c093c223505c664c93c5b87b69f37a.
