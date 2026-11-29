# R834. A single thick, macroscopically moving isometric annulus

The ruled finite family of R832 admits one explicit broad angular packet for which the exact metric, global embedding, quantitative reach, fixed open grip, held displacement and reflection-allowed whole-image distinction hold simultaneously. The material is a compact annulus with two boundary components. The reach assertion concerns that entire annulus, including its boundary. A closed-surface result would also need an isometric extension at both boundaries.

## 1. One field with two fixed markers and a moving broad latitude

Use R832's \(F=P+s u,\ S\le s\le2S,\ P'=hu+dN,\ T=u_\psi/\lambda,\ N=u\times T\). The curve \(u\) is the spherical arclength reparametrization of \(U=(\cos\beta\cos\tau,\cos\beta\sin\tau,\sin\beta)\), with longitude period \(2\pi\), \(\psi=\int\ell\,d\tau/\lambda,\ \ell^2=\cos^2\beta+\beta'^2,\ \lambda=(2\pi)^{-1}\int\ell\,d\tau\). A prime on \(\beta\) here denotes longitude differentiation. The following prescription replaces the three latitude packets in R832. Repeat them every \(\pi\), writing the formula on \([0,\pi]\).

The reference is \(\beta_0=.10\) radians. Put a packet \(10^{-5}(1-((\tau-.055)/.025)^2)_+^4\) on \([.03,.08]\) and one \(2\cdot10^{-5}(1-((\tau-.18)/.06)^2)_+^4\) on \([.12,.24]\). Define an even nonnegative kernel \(J\) by normalizing \((1-(v/.02)^2)_+^4\) to unit integral. With \(w=.78\) let
\[
 b_0(v)=\begin{cases}(1+\cos(\pi v/w))/2,&|v|\le w,\\0,&|v|>w,\end{cases}
 \qquad m=(J*b_0)(0),\qquad b=(J*b_0)/m .
\]
The third packet is \(.50 b(\tau-c)\), \(c=1.10+1.20\alpha,\ 0\le\alpha\le1\). Its support has halfwidth .80 and stays disjoint from the markers and all their translates. Evenness and monotone decrease on the positive half-axis of both factors imply the maximum of their convolution is at zero. This also follows by expressing each factor as an integral of symmetric interval indicators. Thus \(.10\le\beta\le.60\), and the moving peak has latitude exactly .60. The fixed packets and \(J\) have the positive part before the fourth power. All fields have the strong \(C^2\) regularity needed below.

As in (5) of R832, the three integrals \(\int\ell,\int\sin\beta\,\ell,\int\cos^2\beta\) are independent of \(\alpha\) by disjoint translation. Half-turn equivariance annihilates the two horizontal components of \(\int u\) and \(\int N\). Fix
\[
 d=10^{-7}S,\qquad h=-d\,\int N_z\,d\psi/\int u_z\,d\psi,\qquad
 m_P=\sqrt{h^2+d^2}<1.01\cdot10^{-6}S.
\]
Indeed \(|h|\le d/\sin(.10)<10.02d\). Both displacement and frame close every full angular period. All \(\alpha\) have exactly metric (1) of R832 and the same radial form (3). Gaussian curvature is strictly negative. The range \(S\le s\le2S\) fixes \(S\le D\le4S+2\pi m_P<4.000007S\). A nonempty open subinterval preceding the first possible moving longitude is fixed, together with all rulings over it, giving \(\operatorname{diam}H>.24999D\).

For the held displacement, the original material angle of the moving peak at \(c=1.10\) is on the ordinary background at the final position. In fact
\[
 m\ge (1+\cos(\pi .02/.78))/2>.9983 .
\]
By symmetry, the \(L^2\) norm of the derivative of the moving latitude on the left half of its support satisfies
\[
 \int_{\rm left}|\beta'|^2\le {(.50)^2\pi^2\over 8w\,m^2}.
\]
This follows from \(\|J*b_0'\|_2\le\|b_0'\|_2\); squaring and integrating the elementary sine gives \(\int_{\mathbb R}|b_0'|^2=\pi^2/(4w)\). The half-packet spherical length is at most
\[
 \sqrt{.80^2+.80\, (.50)^2\pi^2/(8w m^2)}<.980
\]
by Cauchy–Schwarz. The final blank interval from the former left edge to its new left edge has length \(1.20\cos(.10)>1.19\). At the same material angle the two \(u_z\)'s therefore differ by \(\sin(.60)-\sin(.10)>.4648\). At \(s=2S\),
\[
 \delta_{\rm material}\ge 2S(\sin(.60)-\sin(.10))-2\pi m_P>.2323D .
\]
The strict inequality persists, with a slightly reduced bound, for neighboring interior material points.

For the grip-fixed Hausdorff test, allow an arbitrary final material point. The old world unit direction is at longitude 1.10 and latitude .60. If the shorter longitude difference \(\delta\) is at most .56, the final longitude lies between .54 and 1.66. The final broad peak is at 2.30, and its other copy is disjoint from this interval. The fixed markers are absent there. At that longitude \(|\tau-2.30|\ge.64\), and every contributing convolution argument has magnitude at least .62. Therefore
\[
 \beta_{\mathrm{new}}\le .10+
 { .50(1+\cos(\pi\cdot.62/.78))\over 2(.9983)}<.151 .
\]
The angular distance is at least \(.60-.151=.449\), and the old unit point is more than \(.433\) from the positive ray of the new direction. Here and below a nonpositive dot product gives distance 1 to that ray. For \(.56\le\delta\le\pi/2\), the distance to the entire new meridian plane through the origin is \(\cos(.60)\sin\delta>.437\). For \(\delta\ge\pi/2\), the dot product is at most \(\sin^2(.60)<.32\). Thus every final radius on every final ray costs at least \(2S(.433)\) from the old point \(2Su_*\). The two actual primitives have norms at most \(\pi m_P\), giving the grip-fixed complete-image bound
\[
 d_H(F_0(M),F_1(M))\ge \operatorname{dist}(F_0(2S,\psi_*),F_1(M))
 \ge .866S-2\pi m_P>.2164D. 
\]
This is a one-sided witness against the entire opposing annular image and is stronger than the required \(0.2D\). The .2323 bound above is specifically a marked-point displacement.

## 2. Signed spherical offsets pay every angular chord

For \(p=\cos\beta,\ z=\sin\beta,\ l=(p^2+\beta'^2)^{1/2}\), direct differentiation gives the signed geodesic curvature of the sphere curve, with orientation \(N=u\times T\), as
\[
 k_g={p\beta''+z p^2+2z\beta'^2\over(p^2+\beta'^2)^{3/2}} .
\]
The weak second derivative of \(b_0\) is bounded by \(\pi^2/(2w^2)\): its classical first derivative vanishes on both sides of either endpoint. Convolution preserves this bound. Likewise \(\|b'\|_\infty\le\pi/(2w m)\), \(\|b''\|_\infty\le\pi^2/(2w^2 m)\). The two small markers have \(|\beta'|\le .0032,\ |\beta''|<.897\) from \(|((1-v^2)_+^4)'|\le8,\ |((1-v^2)_+^4)''|\le56\). The three packets are disjoint. Uniformly
\[
 p\ge\cos(.60)>.825,\quad l<1.43,\quad .825<\lambda<1.43,\quad
 |\beta'|<1.01,\quad |\beta''|<4.07 .
\]
The term containing \(\beta''\) contributes at most \(4.07/\cos^2(.60)\). The other terms are bounded by \(\tan(.60)\max_{x\ge0}(1+2x)/(1+x)^{3/2}\), whose maximum occurs at \(x=1/2\). Thus \(|k_g|<6.75\).

The spherical signed offsets \(v(\psi,a)=\cos a\,u+\sin a\,N\) with \(|a|\le a_*=.14\) form a globally injective strip. Indeed
\[
 v_\psi=\lambda(\cos a-k_g\sin a)T,\qquad
 N_z=p^2/l,\qquad (v\times T)_z=\cos a\,N_z-\sin a\,u_z>0 .
\]
The first scalar is positive because \(6.75\tan(.14)<1\). The last inequality follows from \(p^2/l>.47\) and \(|u_z|<.565\). Each offset avoids the poles and has strictly increasing longitude. Its winding is one by the continuous homotopy to \(a=0\). In coordinates (longitude, height) the signed area Jacobian of \((\psi,a)\mapsto v\) is \(\lambda(\cos a-k_g\sin a)>0\), since \(T\times v_a=v\). Consequently at fixed world longitude the offset height increases strictly with \(a\). This proves injectivity between different offsets as well as along each.

Compactness gives nearest spherical points. If the angular distance from \(v(\psi,\pm a_*)\) to a different \(u(\xi)\) were at most \(a_*\) and no greater than the distance to \(u(\psi)\), choose a global nearest point. A strictly closer one, or a second equally near one, is the normal foot of a signed spherical segment of length at most \(a_*\), contradicting strip injectivity. Taking the dot product with the two extreme offsets gives the quantitative full-angular normal chord inequality
\[
 2|N(\psi)\cdot(u(\xi)-u(\psi))|
 \le \cot(a_*)\, |u(\xi)-u(\psi)|^2 .                                  \tag{1}
\]
This estimate includes all nonlocal pairs and every \(\alpha\).

## 3. From the sphere to the entire skew ruled annulus with boundary

First use the cone \(X(s,\psi)=s u(\psi)\), with boundary conormal \(-u\) at \(S\) and \(+u\) at \(2S\). For \(\Delta X=s'u'-su\), \(|\Delta X|^2=(s'-s)^2+ss'|\Delta u|^2\). Equation (1) bounds its pairing with \(N\) in absolute value by \(\cot(a_*)|\Delta X|^2/(2S)\). At the inner boundary, \(-u\cdot\Delta X\le s'|\Delta u|^2/2\le|\Delta X|^2/(2S)\). At the outer boundary \(u\cdot\Delta X\le0\). Any vector of length at most one in the outward normal cone therefore satisfies
\[
 2\nu_c\cdot\Delta X\le |\Delta X|^2/(S\sin a_*).                       \tag{2}
\]
This also proves directly that the closed annulus of the cone has reach at least \(S\sin a_*\).

For \(F=X+P\), use parameter coordinates \(s/S,\psi\) and one shorter angular lift; write their difference as \(\xi\). R832's angular chord estimate gives \(|\Delta X|\ge S C|\xi|\), where \(C=\min(1,2\inf(p)\lambda/(\pi\sup l))>.30\). Hence
\[
 |\Delta F|\ge(1-\zeta)|\Delta X|,\qquad \zeta=m_P/(SC)<.00000337 .
 \tag{3}
\]
This gives whole-field injectivity in all phases. The ensuing perturbation calculation keeps the boundary first derivative exact. Put \(W=(s^2\lambda^2+d^2)^{1/2},\ R=(W^2+h^2)^{1/2}\). The orthonormal angular tangent transverse to \(u\), the normal and the un-oriented radial boundary conormal are
\[
 v=(s\lambda T+dN)/W,\qquad n=(s\lambda N-dT)/W,\qquad w=(Wu-hv)/R .
\]
At the boundary take any normal-cone unit vector \(\nu=A n+B(\pm w)\) with \(B\ge0\), \(A^2+B^2=1\). In the interior put \(B=0\). Compare with \(\nu_c=A N+B(W/R)(\pm u)\). It belongs to the cone's outward normal cone and has length at most one. At the same parameter point,
\[
 \nu\,DF=\nu_c\,DX,\qquad |\nu-\nu_c|\le (|d|+|h|)/(S\lambda)=:\omega .
\]
Indeed the pairings against the angular derivatives both vanish; those against \(F_s=X_s=u\) are exactly equal. Also \(|n-N|\le |d|/(s\lambda)\) and \(|w-(W/R)u|=|h|/R\). Taylor's formula along the straight parameter segment gives
\[
 2\nu\cdot\Delta F\le
 \left[{1\over S\sin a_*}+{\omega H_X+H_P\over S^2C^2}\right]
 {|\Delta F|^2\over(1-\zeta)^2}.
 \tag{4}
\]
Here \(H_X,H_P\) bound the vector directional Hessians in the normalized coordinates. To see (4), expand the left side as \(2\nu_c\cdot\Delta X+2(\nu-\nu_c)\cdot(\Delta X-DX\,\xi)+2\nu\cdot(\Delta P-DP\,\xi)\), using the exact first-derivative identity. Apply (2), the second-order Taylor bounds and (3).

The unit spherical frame gives \(|u_{\psi\psi}|=\lambda^2\sqrt{1+k_g^2}<14.0\), \(|q|=\lambda|k_g|<9.66\). Thus \(H_X\le S\lambda+2S\sup|u_{\psi\psi}|<29.5S\) and \(H_P\le |h|\lambda+|d|\sup|q|<2.41\cdot10^{-6}S\). With \(\omega<1.337\cdot10^{-6}\), the added term in brackets in (4) is less than \(.00047/S\). The full factor is less than \(7.17/S\). If any point at distance \(t<S/7.17\) had two different nearest points, their squared distance equality would imply \(2\nu\cdot\Delta F=|\Delta F|^2/t\) at the first contact. This contradicts (4). Therefore
\[
 \operatorname{reach}(F_\alpha([S,2S]\times S^1))\ge S/7.17>.0348D
\]
uniformly, for this same macroscopic family.

## 4. Whole-image separation and the remaining interface

Use the parallel-curvature marker in R832, which follows from \(2{\cal H}=q/W+dh\lambda/W^3\) and the strict dependence of \(K\) on \(s\). The open intervals with locally constant parallel mean curvature are exactly the unmodified longitude gaps. For the two polynomial markers this is the real-analytic interior and latitude continuation argument of R832. For the broad convolution, each end wing and the central interval are individually analytic. On an end wing an open constant \(k_g\) would extend to the end of support and then force continuation of the background latitude by uniqueness of the spherical frame ODE. On the central interval the profile equals \((1+j\cos(\pi v/w))/(2m)\), \(j=\int J(\xi)\cos(\pi\xi/w)\,d\xi>.996\). At the peak the curvature has negative sign (the second derivative is less than \(-4\)); at \(v=.65\) both the second derivative and the latitude are positive. Analyticity rules out a constant-curvature open subinterval there as well.

The spherical lengths of the three supports lie in disjoint ranges: the first is at most \(.05002\), the second lies between \(.119\) and \(.12004\), and the third is at least \(1.60\cos(.60)>1.32\). Any congruence fixes \(s\), carries the three differently labeled components in cyclic order, and therefore preserves the angular orientation and the gap from the second fixed packet to the broad packet. Its length is \((c-.80-.24)\cos(.10)\), strictly increasing with \(\alpha\). No two different phases have congruent entire images under \(E(3)\), and their Hausdorff distance modulo \(E(3)\) is strictly positive by compactness. Together with (1) of R832 this proves zero strain relative to the actual initial three Gram rows and all four geometric bounds for a single genuine annulus.

At each of the two fixed \(s_j\), the actual position is \(P+s_j u\); in the material coordinates \((s,\psi)\) its five derivative jets are
\[
 F_s=u,\quad F_\psi=h u+dN+s_j\lambda T,\quad F_{ss}=0,\quad
 F_{s\psi}=\lambda T,\quad
 F_{\psi\psi}=-s_j\lambda^2u+(h\lambda-dq)T+s_j\lambda q N .
\]
Even the two separate space curves each change shape, independently of which adjacent material one proposes to attach. Their intrinsic geodesic curvature in (1) of R832 is constant around a fixed parallel; this follows from the \(\psi\)-independence of the metric and its Christoffel symbols. Their normal curvature in the surface is \((Wq-dh\lambda/W)/R^2\). The square of the ordinary space-curve curvature is the sum of the squares of those two curvatures. A continuous scalar function whose square is locally constant is itself locally constant. Consequently the intervals of locally constant ordinary curvature on either space curve are exactly the same three marked gaps above. Ordinary arclength along this parallel is \(R\,d\psi\). The label and gap argument applies even to the boundary curve alone. In particular an arbitrary rigid cap with one fixed boundary curve cannot follow this motion at the level of positions alone, even with boundary relabeling. The cap must itself accommodate a genuinely changing space curve.

All spherical offsets used above belong to the actual director and establish the actual annular reach. A closed construction must realize both moving boundary jets, control the added pieces and their normal contacts with this annulus at every phase, and recompute the diameter of the resulting closed body. No closed genus or sphere endpoint follows from this annular result.
