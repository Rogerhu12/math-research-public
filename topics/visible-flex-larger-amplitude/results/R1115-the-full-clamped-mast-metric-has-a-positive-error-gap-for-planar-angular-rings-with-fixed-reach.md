# R1115. A uniform normal tube separates the full planar-ring class from the fixed clamped mast metric

Fix the complete phase-zero Run134 sphere, including its material registration. On the annulus \(a=1.02\le r\le b=4.65\) its position is \(F_0(r,q)=rS(r)e(q)\), \(e(q)=(\cos q,\sin q,0)\). The outer marked rim stays fixed. The inner marked rim and mast use the actual rotation \(Z_\alpha S(a)Z_{-\alpha}\), \(0\le\alpha\le\pi\), where \(Z\) is rotation about the vertical. Suppose that the stored finite quaternion polynomial is everywhere nonzero and the true inclination of \(S(a)e_z\) is neither zero nor \(\pi\). For every fixed positive reach \(\rho\) there is a **positive** lower bound on the maximum relative Gram error of closed embeddings with these poses whose complete material angular curves all lie in planes. These planes can vary freely with radius and phase. The bound also excludes a sequence whose maximum distances of the rings to their individually best planes and maximum relative Gram errors both tend to zero. Its size for the full three-error finite-input class has not been evaluated.

Two more precise conclusions distinguish where a numerical bound is available. For a family satisfying the angular and mixed equations exactly, the remaining radial error obeys an explicit bound involving the *same finite frame*. For the smooth R1067 reference its relative lower bound exceeds \(0.0026\). With only the angular equation exact, a periodic heat equation controls the support of any strictly convex interval of planar rings directly by the undifferentiated mixed error. None of these restrictions requires the input family to act by a single static phase shift. The Run134 Cartesian corrections can produce spatial angular curves. The statements below do not establish an obstruction for those unrestricted fields.

## The actual target and rigid boundary data

Write \(S^tS'v=\omega^0\times v\). The exact-real metric of the fixed Cartesian representation is
\[
 G^0_{qq}=r^2,\qquad G^0_{rq}=r^2\omega^0_z,\qquad
 G^0_{rr}=1+r^2(\omega^0_z)^2+
              r^2(\omega^0_x\sin q-\omega^0_y\cos q)^2.                 \tag{1}
\]
The last entry normally depends on longitude. The absolute coordinates and the angular phase of the two rim parametrizations are fixed, including their centers. \(S(b)=I\) for the prescribed outer frame. Equivalently the formulas below can use the fixed realized outer frame as the common terminal condition. The finite datum in (1) is the normalized quaternion Bernstein–Hermite frame, evaluated with its own derivative in the function native_jets. The initial active field of the world is exactly this native field regardless of the fitted word. In particular a small axial angular velocity between the finite nodes is retained in both entries of (1).

The complete Run134 parameters have Git d2a681ead30d4a26c40f815b6de24fe3a4b3e2d2. They prescribe 1025 frame knots and the same physical frame across the refinements. The donor, world and cap sources have Git b8102fd109cab50faa1e7a6537fc957ca1d1dc68, 954e64f7923ac69f1af4a80ec83d702c0e82a268 and 06affc2ede9496e1c0ad68adfbdbf4dce259fc50. In original public run 46332716721 the normal-reserve receipt at Git ecf6d8517bffc81a8aa11a016816d87a3292acd1, 99784 bytes, SHA-256 55851bd663383a8f5d63bce00eff5f7f32fb6d86a89daf7c8c0d324eec5d40ba, gives \(0.1995826952238873\) radians in /scientific_documents/frozen/0/record/measurements/true_inner_frame_tilt and in both subsequent frozen entries. This is the actual finite numerical observation. The integral estimate \(.151<\vartheta<.318\) of R1067 is for its smooth donor. No interval certificate for the full array of rounded finite coefficients is inferred from the observation.

## The moving plane and the undifferentiated mixed error

At one phase let each complete angular loop be planar. On any strictly convex interval orient the plane to make the curve positive. A fixed triple of noncollinear material positions determines the plane locally, and the oriented unit normals patch along the interval. Choose an in-plane origin \(O(r)\) with velocity normal to the moving plane and orthonormal basis with no in-plane rotation or in-plane velocity. Indeed, for one marked point \(P\) and unit normal \(n\) the choice \(O'=[n\cdot P'-n'\cdot(O-P)]n\) preserves membership in the plane. Transport the basis by the rotation vector \(n\times n'\). Write the planar coordinates of \(F-O\) in this frame as \(c(r,q)\). Their ordinary radial derivative is the in-plane projection of the physical velocity. When \(G_{qq}=r^2\), let \(T=c_q/r\), \(N\) be the outward planar unit normal, \(\kappa>0\) the curvature, and
\[
 c_r=mT+fN,\qquad m=G_{rq}/r,\qquad N_q=r\kappa T .
\]
Equality of the two mixed derivatives gives
\[
 1=T\cdot(c_r)_q=m_q+r\kappa f.                                     \tag{2}
\]
Use outward normal angle \(\beta\), and write \(h(r,\beta)=c\cdot N(\beta)\). The derivative in \(r\) at fixed \(\beta\) is \(f\); the material relabelling contributes zero in the normal direction. Also \(h+h_{\beta\beta}=1/\kappa\) and \(\partial_q=r\kappa\partial_\beta\) on scalar functions of this loop. Consequently
\[
 h_r=(h+h_{\beta\beta})/r-\partial_\beta m .
\]
Take \(O(a)\) at the true inner circle center. Set \(x=\log(r/a)\) and \(H=h/r\). Its whole-circle initial value is one. Subtracting the angular constant \(m_0(r)=r\omega_z^0(r)\) from \(m\) inside the derivative gives
\[
 H_x=H_{\beta\beta}-\partial_\beta(m-m_0),\qquad H(0,\beta)=1.       \tag{3}
\]
The heat kernel on the circle is the periodization of the line Gaussian. Integrating the absolute value of the derivative over a period gives an upper bound by the same integral on the line, \(1/\sqrt{\pi x}\). Duhamel's formula and integration by parts on the full circle yield
\[
 \|H(x)-1\|_\infty\le \int_0^x
  {\sup_\beta |m(ae^s,\beta)-m_0(ae^s)|\over\sqrt{\pi(x-s)}}\,ds
 \le 2\sqrt{x/\pi}\sup_{a\le y\le r,q}|(G_{rq}-G^0_{rq})/y|.        \tag{4}
\]
The last supremum may be taken in material longitude because the normal-angle map is a bijection on each strictly convex curve. This bound needs neither an angular derivative of the measured Gram error nor parallel section planes. It applies throughout a strictly convex interval starting at the circular rim. A small support error alone does not prove strict convexity beyond that interval.

## Two exact rows and a quantitative remaining defect

If \(G_{rq}=G^0_{rq}\) and \(G_{qq}=r^2\), (3) preserves the unit support. A \(C^2\) family starting with the circular rim keeps strict convexity on its entire radial interval: at a first endpoint the limiting regular circle of radius \(r>0\) still has strictly positive curvature, so the convex interval extends. The angular speed is \(r\), the angular period is \(2\pi\), and each loop is embedded. It follows that its marking is a single shift on the circle after fixing orientation. There are a center \(C(r)\) and a rotation \(A(r)\) such that
\[
 F(r,q)= C(r)+rA(r)e(q),\quad C'\parallel A e_z,\quad
 A^tA'v=\omega\times v,\quad \omega_z=\omega_z^0 .                 \tag{5}
\]
The center is the transported \(O\) of the support argument. Alternatively the first Fourier harmonics of the mixed entry in the representation (5) force both in-plane components of \(C'\) to vanish. The marked frame can be read continuously from positions at \(q=0,\pi/2,\pi\), so its orientation and the horizontal components of its velocity have no sign convention depending on phase.

Abbreviate \(d(q)=(\sin q,-\cos q)\), \(u=r(\omega_x^0,\omega_y^0)\), \(v=r(\omega_x,\omega_y)\) and \(c_*=C'\cdot Ae_z\). The radial error at each \(q\) is exactly
\[
 (c_*+v\cdot d(q))^2-(u\cdot d(q))^2 .                             \tag{6}
\]
Fix \(r\). Let \(\eta(r)\) bound the absolute value of (6) for every \(q\) and phase. The even part under \(q\mapsto q+\pi\) is \(c_*^2+d^t(vv^t-uu^t)d\) and stays in \([-\eta,\eta]\). Its oscillation over unit \(d\) equals the eigenvalue separation of \(vv^t-uu^t\), which in two dimensions is \(|V^2-U^2|\) for \(U=u_1+iu_2,\ V=v_1+iv_2\). Thus
\[
 |V-U|\,|V+U|\le 2\eta.                                               \tag{7}
\]
At zero phase \(V=U\). If \(|U|>\sqrt{2\eta}\), continuity of the actual \(C^1\) frame along the family rules out \(\operatorname{Re}(V\overline U)=0\), since both factors would then be at least \(|U|\). Therefore \(|V-U|\le |V+U|\) and \(|V-U|\le\sqrt{2\eta}\). If \(|U|\le\sqrt{2\eta}\), (7) implies \(|V|^2\le |U|^2+2\eta\le4\eta\), including \(U=0\). Together,
\[
 r|\omega-\omega^0|\le (2+\sqrt 2)\sqrt{\eta(r)}.                    \tag{8}
\]
This step uses continuity of the *marked* frame and its spatial derivative in phase, guaranteed by strong \(C^2\) continuity of the embeddings. It also handles a zero of the reference horizontal velocity.

If the relative metric operator error is at most \(\epsilon\), then \(\eta(r)=\epsilon(1+r^2|\omega^0(r)|^2)\) suffices. Both marked frames have the same outer value. The angular velocity of \(AS^t\), in spatial coordinates, has norm \(|\omega-\omega^0|\). Integrating rotation length, and evaluating the antipodal phase on the inner normal, gives
\[
 2\min(\vartheta,\pi-\vartheta)\ \le\
 (2+\sqrt2)\sqrt\epsilon\int_a^b {\sqrt{1+r^2|\omega^0|^2}\over r}\,dr,
 \qquad \vartheta=\angle(S(a)e_z,e_z).                              \tag{9}
\]
This formula acts directly on the native finite position if the integral and tilt belong to that same input. For the smooth R1067 donor, \(r|\omega^0|\le 2(.24)/(1-.24^2)<.510\), \(.151<\vartheta<.318\), and \(\log(4.65/1.02)<1.518\). Hence
\[
 \epsilon \ \ge\
 \left[{.302\over(2+\sqrt2)\sqrt{1+.510^2}\,1.518}\right]^2 > .0026 .
\]
No smooth-frame derivative bound has been transferred to the finite quaternion polynomial in reaching this numerical conclusion.

## Compactness at fixed reach with all three rows approximate

Let \(M\) be the complete compact fixed material sphere with its positive metric \(g^0\), of class at least \(C^1\); piecewise smoother formulas are allowed with matched regularity. Consider closed \(C^2\) embeddings \(F_j:M\to\mathbb R^3\) with a common point fixed, any one prescribed phase, reach at least \(\rho>0\), and
\((1-\epsilon_j)g^0\le F_j^*e\le (1+\epsilon_j)g^0\), \(\epsilon_j\to0\). The following argument establishes the regularity actually needed for (5). It does not bound the material second derivatives of the approximants merely from reach.

The derivative upper estimate gives a common Lipschitz bound in \(d_0\), the fixed material distance. After passage to a subsequence there is uniform convergence to \(F\), and \(|F(x)-F(y)|\le d_0(x,y)\). Write \(P,Q\) for two points of one image, \(L=|P-Q|<\rho\). For \(X=(1-s)P+sQ\) its distance \(d\) to the image is at most \(L/2\). The reach supplies a unique projection \(W\), and if \(d>0\), the ball centered at \(W+\rho(X-W)/d\) of radius \(\rho\) has both endpoints outside its open interior. This follows by passing to the limit from every smaller radius in the normal tube. Calling the center \(Z\), the usual variance identity gives
\[
 \rho^2\le(1-s)|P-Z|^2+s|Q-Z|^2
  =(\rho-d)^2+s(1-s)L^2 .
\]
Thus \(d\le d_*=\rho-\sqrt{\rho^2-L^2/4}\) everywhere on the segment. For two such segment points with projections \(W,V\), the two signed tangent-ball inequalities give
\[
 (X-Y)\cdot(W-V)\ge (1-d_*/\rho)|W-V|^2 .
\]
Indeed the absolute value of either signed normal component of the displacement between projected points is at most \(|W-V|^2/(2\rho)\). The segment projection is consequently Lipschitz with constant at most \((1-d_*/\rho)^{-1}\). Its image joins \(P,Q\) on the complete surface. If \(P=F_j(x)\), \(Q=F_j(y)\), comparison of the material metrics bounds the projected path length from below by \(\sqrt{1-\epsilon_j}\,d_0(x,y)\). We have proved
\[
 \sqrt{1-\epsilon_j}\, d_0(x,y)\le {L\over\sqrt{1-L^2/(4\rho^2)}}.    \tag{10}
\]
This holds for distant material points as well when the spatial chord is short. It proves injectivity of the uniform limit. Taking limits in (10) shows that for nearby points
\[
 d_0(x,y)-C d_0(x,y)^3/\rho^2\le |F(x)-F(y)|\le d_0(x,y) .           \tag{11}
\]

For completeness, (11) implies \(F\in C^{1,1}_{\rm loc}\) in material coordinates. On a short minimizing segment of material length \(2h\), the two distances from its midpoint image to its endpoint images are each at most \(h\). The endpoint chord is at least \(2h-O(h^3/\rho^2)\). The midpoint variance identity then bounds the distance of the midpoint image to the Euclidean chord midpoint by \(O(h^2/\rho)\). In a relatively compact coordinate chart with positive \(C^1\) metric, a minimizing segment between \(x-v,x+v\) of sufficiently small length stays in the chart, has coordinate speed bounded by its constant material speed times a chart constant, and satisfies the geodesic equation with bounded Christoffel symbols. These facts follow from the energy first variation for the minimizing segment, or by using the smooth subcharts where available. Integrating its bounded coordinate acceleration shows its midpoint differs from \(x\) by \(O(|v|^2)\). The limit is Lipschitz in this chart. Therefore \(|F(x+v)-2F(x)+F(x-v)|\le C_{\rm chart}|v|^2\) on smaller compact coordinate neighborhoods. Taking distributional limits of centered quotients against test functions bounds every second directional derivative in \(L^\infty\); polarization gives all mixed derivatives. The \(W^{2,\infty}\) representative is \(C^{1,1}\) and agrees with the continuous limit. Finally (11) along each coordinate direction gives \((DF)^t DF=g^0\) everywhere, by continuity and polarization. Both fixed marked boundary maps survive uniform convergence.

## Planar limiting rings at this regularity

For a fixed \(r\), the image under \(F\) of the complete material angle loop lies in a plane if this held for all the approximants. More generally it suffices that their maximum point distance from some plane on this loop tends to zero. For every quadruple the signed affine determinant then tends to zero, since the positions are uniformly bounded. The limiting regular embedded loop is not a line and three of its marked points determine its plane. This argument needs no compactness of the approximants' choices of plane normals. The limiting field \(F\), restricted to the annulus, is \(C^{1,1}\). The three-point construction supplies locally \(C^{1,1}\) plane data, and the transport of origin and basis used for (2) has the same local regularity.

It remains to justify use of the support equation without presuming strict convexity of this weaker limit. In a consistently oriented moving plane put \(T=c_q/r\), \(N=-JT\) for the outward convention, and \(f=c_r\cdot N\); these are continuous and locally Lipschitz. Since \(m=m_0(r)\) is independent of angle, (2) now holds almost everywhere as \(1=r\kappa f\), with signed planar curvature \(\kappa\) locally essentially bounded by \(C^{1,1}\) regularity. On any compact subchart this prevents the continuous function \(f\) from vanishing, by passage from the dense full-measure set. Also \(T_q=-r\kappa N\) almost everywhere. Replacing \(\kappa\) by \(1/(rf)\) gives a continuous right hand side. Integration of this equality in angle first on almost every radial slice and then by continuity on every slice makes \(T_q=-N/f\) a classical angular derivative throughout. The signed curvature is continuous and has constant sign; its orientation is positive at the circular rim. A regular embedded planar loop with everywhere positive curvature is strictly convex: its tangent angle increases, winds once by the turning-number theorem for simple closed curves, and its supporting normal angle parametrizes it once. This establishes the needed strict convexity on the whole compact band. Equations (2) and (3) can now be read classically in angle and almost everywhere radially. Equivalently integration by parts on each period gives \(r\widehat h_k'=(1-k^2)\widehat h_k\) in distributions. The coefficients are absolutely continuous, so the initial circular support still forces only the radius mode, with the transported center. We recover (5) for the limiting field and its continuous marked spatial derivative.

At exact radial equality put \(d\perp u\) in (6), both at \(d\) and \(-d\). This gives \(c_*=0\) including the case \(u=0\). Then \(vv^t=uu^t\), so the only allowed horizontal body velocities on that circle are \(v=u\) or \(v=-u\). Where \(u\) is zero, \(v\) is zero. On each connected component of \(\{r:|u(r)|>0\}\), continuity makes the sign constant. The marked frame solves \(A'=A[\omega]_\times\) with its fixed outer value, and \(C'=0\) with the fixed zero center. A choice of signs therefore fixes the whole field and the inner rim orientation at this phase.

For the stored finite frame the number of such sign components is finite without any assumption that the finite horizontal velocity stays nonzero at every interior point. On each of the finitely many knot intervals let \(Q\) be the polynomial quaternion before normalization. The angular velocity of the normalized frame has body vector \(2\operatorname{Im}(\overline Q\,Q')/|Q|^2\); the term from differentiating the norm is real. The two horizontal numerators are polynomials and the denominator is nonzero by the announced input hypothesis. Their common zero set on a closed interval is finite unless both are identically zero there, in which case the entire interval contributes zero velocity. Thus there are only finitely many possible inner orientations across **all** exact planar realizations of this fixed metric. In contrast, the actual inner normal path \(Z_\alpha S(a)e_z\) contains infinitely many distinct directions when \(0<\vartheta<\pi\). Pick one phase whose required normal is outside the finite set. If there were a sequence of whole families with uniformly positive reach and errors tending to zero, at that one phase the compactness argument would give an exact planar realization with that forbidden normal. The same contradiction holds when the uniform best-plane errors also tend to zero. No convergence in the time variable was needed. For the smooth Poisson input the horizontal field vanishes only at the two radial endpoints; the two exact signs produce \(S(a)\) or \(Z_\pi S(a)Z_{-\pi}\). A single phase \(\alpha=\pi/2\) already excludes both on their inner normals.

The positive lower bound in this last compactness argument depends on the original fixed metric, marked poses and \(\rho\); it does not furnish a numerical \(10^{-6}\) bound for three approximate Gram entries. The tube hypothesis concerns every ordered spatial pair on the full closed surface across the candidate sequence. No sampled normal chord or individual curvature output substitutes for it. Run134 and the other unrestricted searches may leave the planar-ring class, and their numerical returns retain their original stated scopes.
