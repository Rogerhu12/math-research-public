# R855. Fixed spherical tangent traces and arbitrary positive residual densities pay the entire transverse curvature cost

The real Run83 outcomes distinguish a positive endpoint density from a successful curvature reservation: several returned fields reduced the reservation factor and had actual transverse curvature far above the target. Here the direction trace is fixed and the entire functional freedom moves into its positive residual density. Its full curvature allocation is independent of those words, so no shrinking factor is needed.

Use the genuine R834 cores, their actual primitive \(P\), and the R854 vertical separation \(H=.47\). Set the common physical lip length to \(L=.90\) and the transverse reservation radius to \(r=.17\). A sharper whole-image radius estimate, derived from the reserved turning itself, keeps \(D_0<4.73\) despite the longer lip. The whole-image displacement exceeds .9587, the fixed grip has diameter at least one, and every true lip transverse curvature is at most \(1/.17\), for **arbitrary finite smooth density words**. Full angular/mixed curvature, both unpaid Gram entries, embedding of a general word and global reach remain separate.

## 1. One fixed true tangent trace

At source angle \(\psi\) and phase \(t\), use the actual orthonormal frame
\((e u,-w,e_\phi)\), where \(e=1,a=2\) outside, \(e=-1,a=1\) inside,
\[
 u=p e_r+z e_z,\qquad w=-z e_r+p e_z,\qquad
 p=\cos\beta,\quad z=\sin\beta,\quad .10\le\beta\le .60.
\]
The exact upper-to-lower displacement in this frame is
\[
 d=(-eHz,Hp,0).
\]
Fix any \(\theta\in(0,.12]\). A separate family can use a different fixed \(\theta\); families do not share an initial metric.

On an auxiliary interval \(s\in[0,1]\) take exactly the three spherical arcs of R851:
\[
 T=(\cos\varphi,\sin\varphi\cos\eta,\sin\varphi\sin\eta).
\]
First \(\eta=\theta\) and \(\varphi\) increases from \(0\) to \(\pi/2\). Next \(\varphi=\pi/2\) and \(\eta\) decreases from \(\theta\) to \(-\theta\). Finally \(\eta=-\theta\) and \(\varphi\) increases from \(\pi/2\) to \(\pi\). Choose fixed monotone parameter clocks stopped to every order at the two internal joins, and with \(\varphi\sim c_0s^2\), \(\pi-\varphi\sim c_1(1-s)^2\) at the two true ends, \(c_0,c_1>0\). Thus \(T\) is a smooth auxiliary function, including the stopped spherical corners. On each arc \(|T_s|\) is respectively the nonnegative polar speed or the nonnegative middle yaw speed. The stops make \(|T_s|\) smooth at their junctions as well.

Its exact total spherical length and first moment are
\[
 \int_0^1|T_s|\,ds=\pi+2\theta,\qquad
 \int_0^1T|T_s|\,ds=(0,\,2(\cos\theta+\sin\theta),\,0).                \tag{1}
\]
Neither integral depends on any fitted density word. The trace includes the four affinely independent directions
\[
 V_1=(1,0,0),\quad V_2=(-1,0,0),\quad
 V_3=(0,\cos\theta,\sin\theta),\quad
 V_4=(0,\cos\theta,-\sin\theta).                                    \tag{2}
\]
Small fixed neighborhoods of these four parameter values have positive auxiliary length and retain directions arbitrarily close to them. Exact plateaus at the true endpoints are unnecessary; the quadratic endpoint turn is retained.

## 2. The full reservation leaves a uniformly feasible real chord

Reserve
\[
 p_{\min}=r|T_s|,\quad M=L-r(\pi+2\theta),\quad
 d'=d-(0,2r(\cos\theta+\sin\theta),0).
\]
For the entire stated parameter range,
\[
 .3249<M<.366,\qquad d'_y>.0094,\qquad d'_z=0 .                     \tag{3}
\]
For example \(p>.825\), and
\(\cos(.12)<.99281,\ \sin(.12)<.119713\) give
\(d'_y>.47(.825)-.34(1.112523)>.0094\).
The remaining two face inequalities have a substantial strict margin:
\[
\begin{aligned}
 M-|d'_x|-d'_y/\cos\theta
 &=L-(\pi-2)r-H(z+p)
   +2r(\tan\theta-\theta)-Hp(\sec\theta-1)\\
 &>.048 .                                                         \tag{4}
\end{aligned}
\]
Indeed \(z+p<1.391,\ \sec(.12)-1<.0073,\ \tan\theta-\theta\ge0\) and
\(\pi<22/7\) make the right side greater than
\(.90-.17(22/7-2)-.47(1.391)-.47(.0073)>.048\).

The convex hull of (2) is exactly
\[
 |x|+y/\cos\theta\le1,\qquad |v|\le y\tan\theta.
\]
Equations (3)–(4) put the true residual mean \(\mu=d'/M\) strictly in its interior for every source latitude, phase and either lip. For each fixed positive \(\theta\), compactness gives a positive distance from all four faces, uniform in \(\beta\) and \(e\). No endpoint target is clipped, and no part of \(r|T_s|\) is discarded.

## 3. Arbitrary positive base weights and a globally unique moment

Let \(W(s,\psi,t)\) be any finite smooth function, periodic in the true material angle, on the compact phase interval. Each lip may have its own such word. Put \(\sigma=e^W>0\) and
\[
 Z(c)=\int_0^1 \sigma(s)e^{c\cdot T(s)}\,ds,\qquad
 \Phi(c)=\log Z(c)-c\cdot\mu .
\]
The Hessian of \(\Phi\) is the covariance of \(T\) for the positive probability density
\(q_c=\sigma e^{c\cdot T}/Z\). It is positive definite because no nonzero linear functional is constant on all four directions (2), and these directions have neighborhoods of positive measure.

Here is also a direct coercivity argument for non-small words. Choose four fixed small neighborhoods so that in every unit direction \(n\), one whole neighborhood satisfies \(n\cdot(T-\mu)\ge\epsilon>0\). Their minimum length is \(m_0>0\). Equations (3)–(4) allow this choice uniformly in \(\beta,e\) for the fixed \(\theta\). Therefore
\[
 \Phi(c)\ge \epsilon|c|+\min W+\log m_0,\qquad
 \Phi(0)\le\max W .
\]
A minimizer exists, is unique, and obeys
\[
 |c|\le(\operatorname{osc}W-\log m_0)/\epsilon .
\]
At its mean \(\mu\), the same neighborhood gives a covariance lower bound
\(\epsilon^2m_0\exp(-\operatorname{osc}W-2|c|)\) in every unit direction. This is a genuine nondegeneracy bound; it need not be a practical floating-point conditioning estimate.

Define
\[
 p_c(s)=r|T_s(s)|+M q_c(s).                                        \tag{5}
\]
Then \(p_c>0\), \(\int p_c=L\), and \(\int T p_c=d\) **exactly**. The dependence on every finite smooth parameter is smooth by the nonsingular moment equation. A large word can make the dual problem ill-conditioned, but cannot destroy its real solution or consume the already paid transverse curvature budget.

The argument in fact applies to any positive smooth residual density with the three specified moments. The exponential formulation supplies one globally defined such density for each arbitrary base weight. A different explicit moment parametrization can be used as a separate input if it retains the exact positivity and moments.

## 4. The physical material, genuine joins and the curvature bound

Let \(l(s)=\int_0^s p_c\), and invert it at the same **physical** material coordinate \(l\in[0,L]\). With the true upper rim \(A=P+a u+b e_z\), define in world coordinates
\[
 F(l,\psi,t)=A+\int_0^{s(l,\psi,t)}T(v,\psi,t)p_c(v,\psi,t)\,dv .
\]
The frame in Section 1 is included in this integral. The endpoint is \(A-He_z\). Its true spatial derivatives satisfy
\[
 F_l=T,\qquad g_{ll}=1,\qquad
 |F_{ll}|={|T_s|\over p_c}\le {1\over r}={1\over.17}.                \tag{6}
\]
This inequality holds at every angle, phase and physical arclength, for every allowed base weight. Its reservation factor is identically one. It is an ambient curve-curvature bound, hence bounds the normal curvature in the transverse surface direction whenever the assembled map is immersed; it is not an upper bound for the full shape operator.

At each rim \(T=\pm e u,\ T_s=0\), so the real first and second transverse jets match the straight core ruling. The endpoint positions are the actual core curves for every angular label and phase. Differentiating these identities gives the full mixed and angular seam jets in the common material clock. The original R843 clock may be used with length \(L\), first derivative one and second derivative zero at either end.

At the true rims \(T_{ll}\) is a nonzero scalar times the corresponding vector
\(-w\cos\theta\pm e_\phi\sin\theta\). Its projection on the real core normal is nonzero: using R834's \(p>.825,\ |\beta'|<1.01,\lambda>.825,d=10^{-7}\), the leading absolute numerator is at least
\[
 a\lambda\,[p\cos\theta-|\beta'|\sin\theta]
       -d[|\beta'|\cos\theta+p\sin\theta] > .57 .
\]
The finite positive end density only changes its scalar factor. For sufficiently smooth words the field has no other loss of \(C^3\). Thus the four actual non-\(C^3\) rim curves remain available for the original unmarked all-\(E(3)\) distinction, conditional on actual embedding of the full field.

## 5. Reserved turning gives a stronger diameter than the endpoint ellipsoid

Write \(X,Y,V\) for the integrated components of the unit tangent in the frame \((e u,-w,e_\phi)\). Then
\[
 F=P+(a+eX)u-Yw+V e_\phi+b e_z,\quad
 X(L)=-eHz,\quad Y(L)=Hp,\quad V(L)=0 .
\]
One has \(0\le Y\le Hp\) and
\[
 |V|\le\min(Y,Hp-Y)\tan\theta,\qquad
 Y^2+V^2-HpY\le0,                                                   \tag{7}
\]
since \(\theta\le.12<\pi/4\). The first tangent component changes sign only once, with a possible zero plateau. Its total absolute integral satisfies the exact reserved-turn estimate
\[
 \int_0^1 |\cos\varphi|p_c\,ds
 \le r\int|\cos\varphi||T_s|\,ds+M
 =2r+M.                                                           \tag{8}
\]
The two outside spherical arcs each contribute one, and the middle arc contributes zero. Consequently the outer lip has
\[
 X_{\max}\le r+M/2-Hz/2,\qquad
 2+X+Hz/2\le C_\theta=2+r+M/2
 =2+L/2-\tfrac r2(\pi+2\theta-2)<2.353.                             \tag{9}
\]
Also \(X\ge-Hz\) outside. On the inner lip \(0\le X\le L\), so \(A=1-X\) is positive and no larger than one.

Center at \(O=(b-H/2)e_z\). Before adding \(P\), the squared norm of a lip point, with \(A=a+eX\), is
\[
 (A+Hz/2)^2+\bigl[Y^2+V^2-HpY\bigr]+H^2p^2/4 .
\]
Use (7)–(9); the inner bound \(A+Hz/2\le1+.235\sin(.60)\) is smaller. Both entire cores satisfy the same upper bound directly. Since \(|P|\le\pi m_P<.0000032\), every point of the whole image at every phase lies in a ball of radius
\[
 \sqrt{2.353^2+.235^2}+\pi m_P<2.365 .
\]
For instance \(2.353^2+.235^2=5.591834<2.3649^2\), leaving ample room for the actual primitive. Thus the actual full initial diameter satisfies
\[
 D_0<4.73.                                                        \tag{10}
\]
The longer length .90 has not been inserted into the previous .82 ellipsoid bound. The gain in (8) is what pays the new diameter.

## 6. Whole-image displacement, fixed grip and known normal pairs

The real endpoint ellipsoid is still useful for the horizontal coordinate. Its horizontal semiaxis is
\(\sqrt{.90^2-.47^2}/2<.384\). Therefore the source radial component
\(x=(a+eX)p+Yz\) is at least \(ap-.384>.441\). Equation (7), with
\(\tan(.12)<.121\), yields
\[
 {|V|\over x}\le{.235p\tan(.12)\over ap-.384}
 \le {.235(.825)(.121)\over .825-.384}<.054 .
\]
The true longitude deviation is less than .054, hence less than the .15 permitted by R849. The true vertical component \(h=(a+eX)z-Yp\) obeys
\(h\le xz/p\le\sqrt{x^2+V^2}\,z/p\), so the actual latitude is at most the source latitude. Both complete lips therefore satisfy the R849 envelope. The same unchanged old upper crest gives
\[
 \delta_{\rm hold}>.9587,\qquad
 \delta_{\rm hold}/D_0>.2026,\qquad
 \operatorname{diam}H_{\rm grip}/D_0>.2114 .                         \tag{11}
\]
The fixed open core grip has its original diameter at least one. These concern the entire final image with the genuine primitive, not a material-point displacement or a sparse cloud.

The two complete actual cores are unchanged from R854, so their disjoint union has reach greater than .1432. The half-turn sign property also preserves the full outer--inner separation proof: outside \(|F-O|>1.867\), while inside (7) and \(0<A\le1\) give \(|F-O|<1.150\). Every pair on the two entire lips is separated by more than .717. In particular these already exceed the user's true target radius, which is below \(.03(4.73)=.1419\). Normal pairs on an individual lip, nearby lip--core pairs and all local principal directions still require their own estimates.

There are actual nonplanar embedded baseline families in this class. Set \(W=0\) and let \(\theta\downarrow0\), using the scaled third moment observable \(T_3/\sin\theta\) as in R851. Its four limiting moment vertices are affinely independent; (3)–(4) retain strict limiting residual margins. Thus the positive density, dual root and physical inverse converge in the needed spatial \(C^2\) topology, uniformly in phase and source angle. The limiting plane meridian is a simple convex closed circuit: \(Y\) is strictly increasing through each lip, the outer along-\(u\) coordinate is at least \(2-Hz>1.73\), and the inner one is at most one. The two straight cores join its true ends. The positive source radius above .441 and the actual tiny primitive give the same distinct-meridian and immersion estimates as R851. Compact \(C^1\) stability therefore gives embedded closed tori for all sufficiently small fixed positive \(\theta\). Their complete meridian normal-chord radius tends to at least .17 by the convex-curve argument of R854. This establishes a genuine baseline and an existence neighborhood, not a numerical embedding certificate for a prescribed .02, .06 or .12 fit.

## 7. Exact physical variations for the new inverse problem

For a fixed family \(\theta\), the local-frame trace \(T(s)\), \(p_{\min}\) and \(M\) are fixed. Let angle brackets denote expectation with respect to \(q_c\), and let \(\mu=d'/M\). For a variation of the actual base word or source latitude,
\[
 \operatorname{Cov}_{q_c}(T)\,\dot c
 =\dot\mu-\langle(T-\mu)\dot W\rangle,\qquad
 \dot p_c=Mq_c\,[\dot W+T\cdot\dot c
                       -\langle\dot W+T\cdot\dot c\rangle].          \tag{12}
\]
The source-frame derivative and the true \(\dot d=(-eH\dot z,H\dot p,0)\) belong in world position variations. At a fixed physical \(l\),
\[
 \dot s=-\frac{\int_0^s\dot p_c(v)\,dv}{p_c(s)},\qquad
 \dot F=\dot A+\int_0^s(\dot T_{\rm world}p_c+T_{\rm world}\dot p_c)\,dv
                       +T_{\rm world}(s)p_c(s)\dot s .             \tag{13}
\]
No auxiliary parameter is silently kept fixed across phases. An adjoint must include these same terms. The actual initial Cartesian metric of this one field is the common target for every phase and each same-word refinement.

Equations (5)–(13) are statements about the continuous original model. Finite quadrature, numerical entropy convergence, interpolation of the inverse clock, and the derivative of the stored integrated positions retain separate errors. The original complete scientific budget must report them even though the real model has a globally unique root and the unconditional transverse bound (6). The two remaining Gram rows and whole-surface reach are the next substantive equations; this construction does not label them as completed.
