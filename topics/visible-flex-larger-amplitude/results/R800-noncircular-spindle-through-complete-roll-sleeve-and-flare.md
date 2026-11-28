# R800. A nontrivial spindle-cap isometry through the complete roll, straight sleeve and flare

The initial metric in this statement is the actual R796 metric at phase zero. With one explicitly positive, very small range of spindle stretches, its prescribed left cap extends isometrically through the entire adjoining left roll, the full .30 straight sleeve, and the full .55 narrowing flare. The outgoing circle is the left mouth of the central prebent waist at axial material coordinate zero. All azimuths and all phases are included. A relative estimate permits \(1\le\Lambda\le1+2^{-51}\), with \(\lambda(t)=1+(\Lambda-1)\sin^2t\). The upper endpoint is two binary64 steps above one. This describes the mathematical formula; no floating-point solution or observable numerical displacement is asserted. The proof controls angular analyticity during the entire meridional evolution. The short local Cauchy width in R799, by itself, would give no such conclusion.

## Actual metric, coordinate orientation and prescribed cap

Retain the R799 constants \(a=.105,\ m=.001,\ R=.43,\ A=10,\ l=a\pi/2+m\), and its cap, frame and signed second-form conventions. On the roll take \(0\le y=l-b\le l\), starting at the outer edge of the .006 cap collar and moving toward the sleeve. Let
\[
 r=R-d(b),\quad H=p(b)+h(r),\quad
 h(r)=\sqrt{A^2-r^2}-\sqrt{A^2-R^2},\quad
 c(r)=r/\sqrt{A^2-r^2}.
\]
The angle \(\beta(b)\) runs from 0 at \(b=0\) to \(\pi/2\) at \(b=l\). Its rate \(k=\partial_b\beta\) lies in \([0,1/a]\). It equals \(1/a\) except on the two end intervals of length \(m\). Each end uses the actual clipped quintic \(S(z)=10z^3-15z^4+6z^5\) in the rate. As \(y\) increases, \(r_y=\sin\beta\) and \(H_y=-(\cos\beta+c\sin\beta)\). The complete radial loss \(d(l)\) is at most \(a\int_0^{\pi/2}\sin\beta\,d\beta+2m=a+2m\); the constant-rate interval gives the integral over a subinterval and \(\sin\beta\le1\) on the ends. Hence \(r_*=r(0)\ge .323\); the inequality is strict since the end bound is strict.

For \(y=l+\xi,\ 0\le\xi\le.85\), set \(H=-\xi\) in the same local frame. Here \(\xi\) is the actual axial coordinate measured from \(\mathrm{LEFT}=-.85\). The radius is \(R\) on \(0\le\xi\le.30\), and on \(.30\le\xi\le.85\) is
\[
 r=.43-.32S((\xi-.30)/.55).
\]
These formulas follow from the sources on the actual material pieces. In the R796 cylinder branch before the end of the .30 sleeve the initial stretch is one and \(h(R)=0\), so the left-head transformation leaves the cylinder unchanged in this frame. From the start of the flare R796 calls the R793 carrier. That carrier, at zero phase, calls the R791 spine, whose angle is constant for axial coordinate \(s\le0\), and uses the displayed R791 radius. At \(\xi=0\), the roll gives \(p(0)=h(R)=0,\ H_y=-1,\ r_y=0\); the second jets agree with the sleeve. The clipped quintic gives matching two jets at both ends of the flare. Thus the complete initial left part has the single material metric
\[
  g=r(y)^2d\theta^2+E(y)dy^2,\qquad E=r_y^2+H_y^2,\qquad
  0\le y\le Y=l+.85<1.02,\quad \theta\pmod{2\pi}.
\]
The recovered domain includes the actual closed disk and .006 collar on its other side. Head-frame placement at a phase uses the true rigid placement prescribed at the cap by R796. The original moving flare at that phase is free to differ from the continuation.

For the initial surface of revolution, orient the normal as
\(\nu=(-H_y\cos\theta,r_y,-H_y\sin\theta)/\sqrt E\). The second-form entries in order \((\theta,y)\) are
\[
  B={rH_y\over\sqrt E}<0,\qquad M_b=0,\qquad
  D_b={r_yH_{yy}-H_y r_{yy}\over\sqrt E}.
\]
Set \(Q=K\det g=BD_b\) and \(w=Q/B^2\). The data for the new \(L=\mathrm{II}_{\theta\theta}\) and \(M=\mathrm{II}_{\theta y}\) at \(y=0\) are exactly the R796 spindle disk data with its given meridional derivative, in the normal convention that gives \((B,0)\) at unit stretch. They are periodic in \(\theta\).

## Angular width spent by the entire meridian

On the roll differentiation gives
\[
 r_yH_{yy}-H_y r_{yy}=-(k+c'(r)\sin^3\beta),\qquad
 w={k+c'(r)\sin^3\beta\over r(\cos\beta+c(r)\sin\beta)}\ge0.
\]
In particular \(c>.0323,\ c'<.102\) and \(U=\cos\beta+c\sin\beta\ge.0323\). On the two soft pieces the total contribution to \(\int\sqrt{w}\,dy\) is at most \(2m\sqrt{(1/a+.102)/(.323\cdot.0323)}<.061\). On the middle constant-rate piece,
\[
 \int\sqrt w\,dy
 \le \sqrt{(1+.102a)a/.323}\int_0^{\pi/2}(\cos\beta)^{-1/2}\,d\beta
 <1.81 .
\]
For the final inequality \(\cos\beta\ge(2/\pi)(\pi/2-\beta)\) gives an integral at most \(\pi\). These estimates account for every part of the original roll, including every phase-independent clock transition.

On the straight sleeve \(w=0\). On the flare \(H_y=-1\) gives \(w=-r_{yy}/r\), of either sign. Write \(w_+=\max(w,0)\). Only the first half of the quintic transition has \(w>0\), and there \(r\ge.27\). With \(v=(\xi-.30)/.55\), Cauchy–Schwarz gives
\[
 \int_{\rm flare}\sqrt{w_+}\,dy
 \le \sqrt{.32/.27}\int_0^{1/2}\sqrt{S''(v)}\,dv
 \le \sqrt{(.32/.27)(1/2)(15/8)}<1.055 .
\]
Thus the total positive-curvature angular width charge is \(<2.94\). Its role comes from the Hermitian part of the actual Fourier evolution, as proved next. Negative-curvature pieces are retained in all equations.

## A nonlinear full-period estimate

Define
\[
 \mu=r_y/r,\quad \nu=rr_y/E,\quad \eta=E_y/(2E)-\mu,\quad
 a_1(y)=\sqrt{|w(y)|+.01^2}.
\]
The positive regularizing term here is only a choice of norm for the proof. The Gauss and Codazzi equations retain their exact \(Q\), its sign changes and all zero values. Write \(\ell=L-B,\ M=a_1 m_1,\ Z=(\ell,m_1)\). The actual equations are
\[
 N={Q+a_1^2m_1^2\over B+\ell},\quad
 Z_y=A_0 Z_\theta+A_1(Z)Z_\theta+
       \binom{\mu\ell+\nu(N-D_b)}{(\eta-a'_1/a_1)m_1},
 \qquad
 A_0=\begin{pmatrix}0&a_1\\-w/a_1&0\end{pmatrix}.
\]
Only the lower row of \(A_1\) is nonzero. Its two entries are
\[
 {1\over a_1}\left(w-{Q+a_1^2m_1^2\over(B+\ell)^2}\right),
 \qquad {2a_1m_1\over B+\ell}.
\]
These follow by subtracting the actual axisymmetric solution from
\(L_y=M_\theta+\mu L+\nu N,\ M_y=N_\theta+\eta M\).
There are no terms with meridional derivatives of unknown coefficients introduced by the perturbation. The derivative of the real normalization \(a_1\) can be used almost everywhere; it is Lipschitz and positive across the finitely many joins.

For an angularly periodic vector use the weighted Wiener norm
\[
 {\cal N}_\sigma(Z)=\sum_{j\in\mathbb Z} e^{\sigma|j|}|\widehat Z_j|_2,
 \qquad {\cal N}_{\sigma,1}=\sum_j |j|e^{\sigma|j|}|\widehat Z_j|_2 .
\]
Scalar multiplication obeys the convolution inequality with constant one; sums of the component norms bound products with a two-by-two matrix. For each Fourier frequency the largest eigenvalue of the Hermitian part of \(ij A_0\) is \(|j|\,|a_1+w/a_1|/2\). When \(w\ge0\) this is at most \(|j|(\sqrt w+.01)\). When \(w<0\) it is \(|j|.01^2/(2a_1)\). Thus the full linear derivative term costs at most \((\sqrt{w_+}+.01){\cal N}_{\sigma,1}\). This cancellation is used on the entire negative-curvature half of the flare.

Here are explicit conservative bounds for the other terms. Along the whole meridian \(r\ge.11,\ 1\le E<3,\ |B|>.009,\ |B|\le1,\ |w|<1000,\ .01\le a_1<32\). On the roll \(1\le E=1+2c\sin\beta\cos\beta+c^2\sin^2\beta\), \(U\ge.0323\), and \(r>.323\). On the sleeve and flare \(|r_y|<1.1,\ H_y=-1\). These facts give the stated lower bound for \(|B|\) in each piece. The bounds \(|\mu|<11,\ |\nu|<1,\ |\eta|<60\) follow by differentiation on the pieces. For clarity, on the flare \(|S'|\le15/8,\ |S''|\le15,\ |S'''|\le60\), giving \(|r_{yy}|<16,\ |r_{yyy}|<116\). On the roll \(|k'|<18000,\ |c''|<.002,\ |(rU)'|<5.6\). Consequently the derivative of the displayed quotient for \(w\) is bounded by \(3\cdot10^6\): its numerator is at most \(1/a+.102<9.63\), its derivative is at most 18004, and \(rU>.0104\). On the flare differentiating \(-r_{yy}/r\) gives the same coarse bound. Therefore \(|a'_1/a_1|\le 3\cdot10^6/(2\cdot.01^2)<2\cdot10^{10}\) almost everywhere.

If \({\cal N}={\cal N}_\sigma(Z)\le10^{-12}\), the reciprocal of \(B+\ell\) has scalar norm at most \(2/|B|<223\), by the geometric series. Also
\[
 N-D_b={a_1^2m_1^2-D_b\ell\over B+\ell}.
\]
Using \(|D_b|=|w B|\le 1000\), the norm of the entire lower-order vector is at most \(10^{11}{\cal N}\). For the derivative remainder the sum of the entry norms of \(A_1\) is at most \(10^9{\cal N}\). To see the latter directly, use \(\|(1+\ell/B)^{-2}-1\|\le6{\cal N}/|B|\), \(1/a_1\le100\), \(a_1^2<1024\) in the displayed lower row. The coefficient-linear bound holds for complex perturbations as well.

Take
\[
 \sigma(y)=3.4-\int_0^y(\sqrt{w_+}+.06)\,du .
\]
The preceding full-domain estimate gives \(\sigma(y)>.39\). The upper Dini derivative of the weighted norm obeys, on every piece while \({\cal N}\le10^{-12}\),
\[
 {\cal N}'\le
    (-.05+10^9{\cal N})\,{\cal N}_{\sigma,1}+10^{11}{\cal N}
 \le10^{11}{\cal N}.
\]
The same estimate holds for the Fourier projection onto \(|j|\le J\) of the complete nonlinear equations, for every \(J\); the projection has norm at most one and commutes with the diagonal angular weight. The proof is an estimate on the full periodic equations and uses all Fourier modes in the limit.

## Small, genuinely noncircular entrance data and propagation

The true deformed cap supplies very wide angular analytic data near \(\lambda=1\). On \(|\operatorname{Im}\theta|\le3.5,\ |\lambda-1|\le.01\), \(|\cos\theta|,|\sin\theta|<17\), \(|x|,|z|<7.31,\ |\sigma_c|>.68,\ |\sqrt{1-\lambda^2z^2/A^2}|>.65\), where \(\sigma_c^2=1-z^2/A^2\). Use the actual R799 expressions for the principal factors \(k_m,k_p\) and for the four derivatives of \(u,v\) at the rim. They require only these square roots and \(A^2-z^2\); evaluating an inverse trigonometric branch at complex angles is unnecessary. For example \(|k_m|,|k_p|<.25\), \(|u_\theta|<1.1,\ |v_\theta|<1.58,\ |u_y|<2.51,\ |v_y|<3.71\). Applying \(k_mA^2du^2+k_p A^2\sigma_c^2dv^2\) up to its fixed orientation shows \(|L|,|M|<300\) on that complex set. Each is holomorphic there with its real square-root choices, since the relevant arguments stay in disks about 1 of radius less than 1. Cauchy's parameter estimate on radius .005 bounds the difference from unit stretch by \(10^5|\lambda-1|\) for \(|\lambda-1|\le.004\). At unit stretch the data are precisely \(B,0\).

Complex angular contour displacement to \(\pm3.5i\) then gives Fourier coefficients of each unnormalized perturbation bounded by \(10^5|\lambda-1|e^{-3.5|j|}\). Since \(a_1\ge.01\) and \(\sum_j e^{-.1|j|}<21\), the vector entrance norm at width 3.4 is less than \(3\cdot10^8|\lambda-1|\). For every \(|\lambda-1|\le\exp(-10^{12})\),
\[
 3\cdot10^8|\lambda-1|\exp(10^{11}Y)<10^{-12}.
\]
Gronwall and continuity close the bootstrap for every Fourier projection on the entire \(0\le y\le Y\), including all joins. This protects \(L\) from zero and hence validates the exact unmodified Gauss relation throughout.

For existence in the full angular problem, take increasing finite projections. The common positive strip bounds imply uniform bounds for all angular derivatives on every smaller strip. The equations then give uniform meridional Lipschitz bounds there. Compactness and Fourier tails give a subsequential limit converging with all angular derivatives on smaller strips, and the integral equations pass to the limit across the joins because the coefficients are bounded and piecewise continuous. Uniqueness follows by the same difference estimate on a slightly narrower decreasing strip. The term \((A_1(Z)-A_1(\widetilde Z))\widetilde Z_\theta\) is lower order because \(\widetilde Z_\theta\) is bounded on a narrower strip. The main derivative estimate and its strict width margin persist there; a further fixed width reduction, for example .1, leaves a positive strip through the entire interval. This also shows uniqueness through the entire sequence of joins. Finite projections have holomorphic dependence on the small complex entrance parameter. Uniform local convergence by compactness and uniqueness therefore gives that dependence for the full solution in the interior of the stated parameter disk. The outer closed real amplitude bound follows by the same estimates; the strict exponential slack permits a slightly larger complex disk.

The real coefficient arrays solve the real Gauss–Codazzi system with the prescribed data. Gauss–Weingarten reconstruction from the actual cap position and frame on the universal covering strip gives an isometry throughout the meridian. The rim frame and position are already periodic. The reconstructed frame and position have the same period by uniqueness and compatibility exactly as in R799. The signed second forms, metric and its first derivatives have their correct continuous traces at the material joins; hence the recovered immersion is \(C^2\) there. The initial phase recovers the initial immersion. Strong spatial \(C^2\) dependence on phase follows from the analytic dependence of the two forms, the reconstructed frames and the prescribed rigid head placement. This gives outgoing position, both material tangents and all second derivatives on the complete waist-mouth circle. It does not prescribe what closed waist or opposite head can meet those data.

Uniform convergence to the initially embedded left piece in its rigid head frame as \(\lambda\to1\) also gives embeddings on the disk, roll, sleeve and flare together after a possible further common reduction of the nonzero amplitude range. The initial piece is embedded since the regular latitude circles have distinct axial coordinates throughout the patch, the cap closes as the given disk, and the interior is regular also in Cartesian cap coordinates. Compact \(C^1\) stability of regular embeddings with boundary proves the assertion. At nontrivial stretch the four actual R799 rim points remain noncoplanar, so this is a genuine deformation of the full left material region. Its displacement is very small in the head frame on the range certified here. The independent large rigid pose of that head may be applied at each phase. Neither fact supplies a closed, globally isometric moving sphere, a globally fixed grip, or a certified bound on the reach of such a sphere.

## Relative transport sharpens the allowed stretch to two binary64 steps

We now retain the signs of the lower-order terms and use the actual small entrance data, reducing the substantial loss in the preceding coarse amplitude estimate. Use
\[
 \delta=.22,\qquad a_2=\sqrt{|w|+\delta^2},\qquad
 u=L/B-1,\quad v=M/(a_2 B).
\]
The exact equations in these variables, with the same derivative matrix \(A_0\) as above using \(a_2\), are
\[
 \begin{split}
 u_y&=a_2v_\theta-2\nu w u+
                 \nu(w u^2+a_2^2 v^2)/(1+u),\\
 v_y&=-{w+a_2^2v^2\over a_2(1+u)^2}\,u_\theta
       +{2a_2v\over 1+u}v_\theta
       +\bigl(E_y/(2E)-2\mu-\nu w-a'_2/a_2\bigr)v .
 \end{split}
\]
In particular no factor \(1/B\) remains in their nonlinear derivative matrix. Let \(N\) temporarily denote the vector Wiener norm of \((u,v)\). While \(N\le.007\), the sum of the entry norms of the nonlinear part of the derivative matrix is at most \(5a_2N\). Indeed \(|w|/a_2\le a_2\), \(\|(1+u)^{-2}-1\|\le2.03N\), and \(\|(1+u)^{-1}\|\le1/.993\). The nondifferentiated nonlinear term costs at most \(2.02|\nu|a_2^2 N^2\). Choose the width
\[
 \sigma_2=3.4-\int_0^y(\sqrt{w_+}+.22+.04a_2)\,dt .
\]
On the negative-curvature half of the flare \(\int\sqrt{|w|}\le\sqrt{(.32/.11)(1/2)(15/8)}<1.652\) by the same integral argument as for its first half. Therefore \(\int a_2<2.94+1.652+.22(1.02)<4.82\), and \(\sigma_2>.04\). The Hermitian derivative estimate leaves a strict derivative margin, since \(5N\le.035\).

For the remaining linear terms, let \(V_-\) be the total decrease of \(\log a_2\), counting only its negative derivative. On the roll \(\mu,\nu,w\ge0\). Also \(\tfrac12\operatorname{Var}(\log E)<.07\) there: use \(E=1+c\sin(2\beta)+c^2\sin^2\beta\), \(E\ge1\), monotonicity of \(c\), \(c<.044\), and the variations 2 and 1 of the two sine factors. On the flare \(\nu w=-(\log E)_y/2\); \(E=1+r_y^2\) first increases and then decreases with \(\log E_{\max}<.79\). Thus the integral of the nonnegative part of the largest eigenvalue of the real diagonal lower-order matrix is at most
\[
 .07+.79+2\log(.43/.11)+V_- <3.59+V_- .
\]

We give the full variation bound. On the roll write \(d=r(\cos\beta+c\sin\beta)=rU\), \(f=c'\sin^3\beta\), so \(a_2^2=(k+f+\delta^2d)/d\) with \(\delta^2 d>.0005\). The sum of the negative contributions of \(k'\) after division by this numerator is at most \(\log(1+9.524/.0005)<9.86\), since the true rate makes a single descent from \(1/a\) to zero. Write \(f=c' t,\ t=\sin^3\beta\). The factor \(c'\) is nondecreasing and \(.1\le c'<.102\), so the decrease of \(f\) contributes at most \(1.02\log(1+.1/.0005)<5.42\). The numerator term \(\delta^2d\) together with the denominator costs at most the total variation of \(\log d\). This is less than 3.88: \(r\) increases by a ratio less than \(.43/.323\), \(U\) has endpoint values \(c_*,1\), and \((-U_y)_+/U\le ck\) because \(c_y\ge0,\ U\ge\cos\beta\). Hence \(\operatorname{Var}\log U\le\log(1/.0323)+2(.044)\pi/2\). Dividing the sum of the three bounds by two gives \(V_-<9.58\) on the roll. The sleeve has constant \(a_2\). On the flare \(a_2^2=(|r_{yy}|+\delta^2r)/r\), with \(\delta^2r\ge.0484(.11)\). The function \(|S''|\) has precisely two humps, each with one descent, as follows directly from \(S'''=60(1-6t+6t^2)\). Consequently the total negative variation of \(\log a_2\) here is bounded by
\[
 \frac12\bigl[2\log(1+6.12/(.0484\cdot.11))+\log(.43/.11)\bigr]<7.74 .
\]
This proves \(V_-<17.32\) on the full meridian.

Since \(B'/B=\mu+\nu w\), the full roll contributes exactly \(\log(A/r_*)<3.44\) to \(\int|\nu w|\); here \(B(0)=-r_*^2/A\) and \(B(l)=-R\). The flare contributes \(\log E_{\max}<.79\) and the sleeve zero. With \(|\nu|<1\) it follows that \(2.02(.007)\int|\nu|a_2^2<.062\). Under the indicated bootstrap the integrated upper growth exponent for \(N\) is therefore less than \(3.59+17.32+.062<21\).

For the sharper entrance norm, first observe \(r_*<.327\). The middle contribution to \(d(l)\) is at least \(a(\cos(.01)-\sin(.01))>.103\), since each omitted terminal angle is less than \(m/a<.01\). Put \(q=r_*/A,\ b_0=\sqrt{1-q^2}\), and \(T=q^2\sin^2\theta\). At width 3.4 one has \(\|T\|<.483\) because \(\|\sin^2\theta\|=(1+e^{6.8})/2\) and \(e^{6.8}<900\). The exact principal curvature ratio of the spindle to the sphere in the \(u\)-direction of the R799 disk coordinates is
\[
 j=\lambda\left(1-(\lambda^2-1)T/(1-T)\right)^{-1/2};
\]
the ratio in the other principal direction is \(1/j\). For \(\tau=\lambda-1,\ |\tau|\le10^{-12}\), the binomial series in the Wiener algebra and \(\|T/(1-T)\|\le.483/.517\) give \(\|j-1\|,\|1/j-1\|\le1.95|\tau|\). For example the perturbing argument has norm at most \(2.001(.483/.517)|\tau|\); the absolute power series beyond its constant term is bounded by .501 times this norm at the stated size. The prefactors \(\lambda,1/\lambda\) preserve the bound 1.95.

On the rim, substituting the exact four angular/radial derivatives from R799 into the two principal forms gives, with the above normal sign,
\[
 u={ (j-1)\cos^2\theta+(1/j-1)b_0^2\sin^2\theta\over1-T},
 \quad
 v={ (j-1/j)\sin\theta\cos\theta\over a_2(0)r_*(1-T)} .
\]
Here \(a_2(0)r_*\ge1\), because \(w(0)=A^2/[r_*^2(A^2-r_*^2)]\). The norms of \(\cos^2\theta,\sin^2\theta\) both equal \((1+e^{6.8})/2\), and \(\|\sin\theta\cos\theta\|=e^{6.8}/2\). Each component norm is less than \(3400|\tau|\); thus \(N(0)<6800|\tau|\). Throughout \(|\tau|\le2^{-51}\),
\[
 6800|\tau| e^{21}<.0041<.007.
\]
The bootstrap therefore closes for the full meridian at this larger amplitude. The Fourier compactness, uniqueness, complex parameter dependence and periodic frame reconstruction arguments already given apply on a narrower substrip of the remaining width \(>.04\). This bound improves the earlier \(\exp(-10^{12})\) while using the same target metric, material domain and cap data. It remains many orders below the macroscopic spindle stretch twelve. The .100 normal-ball stability statement below uses a possibly smaller nonzero interval.

## Both normal balls for every ordered pair in this full left region

A strict thickness margin holds on the reference restricted to this entire region, and persists for genuinely nonaxisymmetric exact continuations. We prove the pair inequality itself, including all angular and meridional cross pieces.

First take two points on the initial plane meridian from the cap center through the roll to the end of the straight sleeve. That whole arc turns in one direction through a total angle \(\pi/2\), starting with radial tangent at the cap center and ending with straight axial tangent. Indeed the initial cap is spherical, and the signed determinant \(r_y H_{yy}-H_y r_{yy}=-(k+c'\sin^3\beta)\) on the roll has the same curvature sign, with \(E\ge1\). Meridian curvature magnitude is at most \(1/a+.102<9.63\) everywhere here. To verify the two-sided normal-ball inequality on this convex arc, orient from either chosen center point toward its target, with angle change \(\alpha(s)\) measured into the bend. It is monotone with \(0\le\alpha\le\pi/2\) and \(0\le\alpha_s\le K_0=9.63\) in arclength. For inward normal \(n\) at the center \(P\), any distance \(s\) along the arc and \(0\le\rho\le1/K_0\),
\[
 (C(s)-P-\rho n)\cdot T(s)
 =\int_0^s\cos(\alpha(s)-\alpha(v))\,dv-\rho\sin\alpha(s)
 \ge (1/K_0-\rho)\sin\alpha(s).
\]
The cosine is nonnegative, so inserting \(\alpha_v/K_0\le1\) proves the inequality by integration. The squared distance to the center of the tangent ball is nondecreasing along the arc. The opposite normal gives the other inequality because \(n\cdot(C(s)-P)\ge0\). This accounts for both orderings and for straight subarcs.

On the straight sleeve together with the flare, the same meridian is the graph \((r(\xi),-\xi)\). The exact quintic maximum is \(\max|S''|=10\sqrt3/3\), obtained at the two roots of \(S'''\) in \([0,1]\). Thus \(\sup |r''|<6.12\) on this entire graph including the join. Taylor's integral formula bounds each signed normal chord by \(6.12|\xi_2-\xi_1|^2/(2\sqrt{1+r'(\xi_1)^2})\); its squared length is at least \(|\xi_2-\xi_1|^2\). For a remaining cross pair with one point in the cap or true roll and one in the flare, their axial coordinates differ by at least .30 because the entire straight sleeve lies between them. The ratio of twice the absolute normal projection to their squared separation is then at most \(2/.30\). These three cases pay every meridional pair at cost at most 9.63.

For general azimuths on a surface of revolution let \(r_i,H_i\) be the two meridian coordinates, and let the initial normal at the first point have signed radial component \(n_r\) and axial component \(n_H\). Put \(d_0=(r_2-r_1,H_2-H_1)\) and let \(\Delta\theta\) be the angular difference. The full squared chord is \(|d_0|^2+2r_1r_2(1-\cos\Delta\theta)\). Its signed normal projection is \((n_r,n_H)\cdot d_0-n_r r_2(1-\cos\Delta\theta)\). Everywhere outside the spherical disk/collar \(r_1\ge.11\) and \(|n_r|\le1\); on the spherical part \(|n_r|/r_1=1/A\). The bound extends over the cap center by continuity in its Cartesian chart. Combining the two summands proves on the complete reference patch
\[
 2|\nu(p)\cdot(F(q)-F(p))|\le9.63|F(q)-F(p)|^2
\]
for **every** ordered pair, with no adjacency or sampled restriction.

For a compact \(C^2\) embedded patch, this strict two-sided bound persists with constant 10 under sufficiently small \(C^2\) perturbations. To see this, pairs separated in material have a positive minimum spatial distance and the ratio varies uniformly. For coalescing points use regular local charts, including a boundary half-disk; Taylor's formula and the uniform positive smallest tangent singular value identify limit superior with the absolute normal curvature in the limiting tangent direction. Equivalently the pair ratio extends continuously to coincident points with a specified projective tangent direction. This applies at the internal piece joins since both jets agree there. Compactness gives the uniform perturbation assertion. Our exact cap and entire annular solutions converge in \(C^2\) to the reference after the common rigid placement as \(\lambda\to1\). On a possibly smaller, still strictly positive stretch interval, **all points of this full left patch avoid both open normal balls of radius .100 centered off every point of the same patch**. This exceeds \(.03(3.23)=.0969\). Pairs involving any material beyond the waist mouth, and the ordinary reach of any closed completion, require their own proof.

The target materials are `r796_spindle_cap_complete_lever.py` (Git `4e99c05604c5e4ea24d87ee1732f00318abb0ab0`), `r793_prebent_transfer_and_shared_heads.py` (Git `af5a2b411210df92112ee3e01e3e8874722876fc`), `r791_prebent_lever_waist_two_jets.py` (Git `c2bd713970b9fd4aee9c37f6ce39b3a67019d10a`), and `r767_negative_track_profile.py` (Git `b907e29524214c2ff6e952691225905b8de034b0`). R799 gives the complete spindle boundary data, the all-stretch short extension and the obstruction to preserving its separated world height. R800 uses the original metric and the true prescribed left-end data; it adds no numerical run, admitted point or global certificate.
