# R1258. A closed moving curve with two turning material heights gives an exact saddle collar and a thick full-period torus with a single remaining metric coefficient

**Proved.** The material below has a genuinely closed angular coordinate. Two different material heights have their critical points at different stations of its central curve. Their exact height development extends across this entire curve on a fixed positive-width periodic saddle collar. A second construction on the same moving curve gives an explicit family of embedded closed tori. These tori have $D_0<1.94$, both signed normal tubes of radius $.225$, material displacement modulo the entire Euclidean group greater than $.49$, and positive Hausdorff shape displacement modulo that group. Two of the three coefficients of a single fixed positive metric agree identically on the whole torus. Formula (12) displays the remaining coefficient at every material point and time. The torus surrounds the collar's central curve. Its side does not contain the collar as an exact patch. The two constructions retain their own metric and curvature bounds.

## 1. Actual periodic input, including its angular clock

Use the following fixed real constants:
$$
 B=2^{-128},\qquad a=\sqrt{1-B^2},\qquad e=10^{-4},\qquad
 \rho=23/100 .
$$
No machine evaluation of a near-one difference is needed. Parameterize the circle of circumference $2\pi$ by its arclength $q$. Define $\theta$ by
$$
 q=\theta+(e/4)\sin4\theta,\qquad \lambda=dq/d\theta=1+e\cos4\theta .
$$
This is an oriented smooth diffeomorphism and commutes with shifts by $\pi/2$. At phases $0\le t\le\pi/2$ put
$$
 u=2\theta-t,\quad H=a\cos u,\quad V=\sqrt{\sin^2u+B^2\cos^2u},\quad
 k^{-1}=\frac{1}{2\pi}\int_0^{2\pi}\frac{dv}{\sqrt{\sin^2v+B^2\cos^2v}}.
$$
Define the horizontal heading and the three-component world tangent by
$$
 \alpha_t(\theta)=\frac{k}{2}\int_{\pi/2}^{\,2\theta-t}
           \frac{dv}{\sqrt{\sin^2v+B^2\cos^2v}},\qquad
 T_t(q)=\big(V\cos\alpha_t,V\sin\alpha_t,H\big).                  \tag{1}
$$
The heading increases by $\pi/2$ when $\theta$ increases by $\pi/2$. The horizontal derivative rotates through a right angle and the vertical derivative changes sign at each such shift. Integrating $T_t\,dq$ from $q=0$ gives a true closed space curve $\Gamma_t$. Indeed $\lambda$ is unchanged by the shifts, the four horizontal contributions sum to zero and opposite vertical contributions cancel. The initial choice of center only translates each curve. All positions, derivatives and periods are smooth in $q,t$, and $|T_t|=1$.

For later use, $k<.018$. On $0\le v\le1$, $V(v)\le\sqrt{v^2+B^2}$, so the quarter integral of $1/V$ exceeds $\operatorname{arsinh}(1/B)>\log(1/B)=128\log 2$. Thus $k<\pi/(256\log 2)<.018$. Write $E_\perp=(-\sin\alpha_t,\cos\alpha_t,0)$ and $N=T_t\times E_\perp=(-H\cos\alpha_t,-H\sin\alpha_t,V)$. The components of $T_t'$ in these two unit normal directions are
$$
 T_t'\cdot E_\perp=k/\lambda,\qquad
 T_t'\cdot N=-2a\sin u/(\lambda V).
$$
Prime here denotes $d/dq$. It follows that $|\Gamma_t''|<2.001$ even where $V=B$.

## 2. Actual periodic derivative data for both heights and their development

Let $W_0(q)$ be a primitive of $w(q)=a(\cos2\theta,\sin2\theta)$. Its period vanishes by the same clock symmetries. The vertical coordinate of $\Gamma_t$ equals $W_0\cdot n$ up to the chosen translational anchor, where $n=(\cos t,\sin t)$. On a material cylinder $(q,s)$ seek
$$
 g=ds^2+r(q,s)^2dq^2,\qquad W=(U,V_1),\qquad F_t^3=n\cdot W .
$$
The symbol $V_1$ names the second material height and is distinct from the speed $V$ in (1). Use the initial data
$$
 r=1,\quad r_s=-k/\lambda,\quad W=W_0,\quad W_s=0\qquad(s=0).   \tag{2}
$$
They are real analytic and periodic. Set
$$
 d=W_s,\quad v=W_q/r,\quad b=v_s,\quad
 c=v_q/r+(r_s/r)d,\quad J=I-dd^T-vv^T .
$$
In the orthonormal directions $\partial_s,r^{-1}\partial_q$ the three vector Hessian entries of $W$ are $W_{ss},b,c$. As in R1256 the whole phase interval of height determinants is precisely the matrix identity
$$
 \operatorname{sym}(W_{ss}c^T)-bb^T=KJ,\qquad K=-r_{ss}/r.        \tag{3}
$$
For the perpendicular vector $c_\perp=(-c_2,c_1)^T$, define
$$
 K=-\frac{(c_\perp^Tb)^2}{c_\perp^T J c_\perp},\quad
 D=bb^T+KJ,\quad
 W_{ss}=\frac{2Dc}{|c|^2}-\frac{c^TDc}{|c|^4}c,\quad r_{ss}=-rK. \tag{4}
$$
In the basis $c,c_\perp$ the first expression imposes the only missing diagonal component of $\operatorname{sym}(W_{ss}c^T)=D$. The formula for $W_{ss}$ supplies the other two. Initially $c=w'$, $|w'|=2a/\lambda$, $b=(k/\lambda)w$, and $J=I-ww^T$ has smallest eigenvalue $B^2>0$. Thus (4) is a genuine solved analytic second-order system. Its right side uses only spatial derivatives up to order two, mixed derivatives $W_{qs}$ and lower derivatives. Cauchy--Kowalevski applies in the actual $(q,s)$ chart even though $dW$ has rank one on the entire initial circle. Compactness, uniqueness on overlaps and periodic (2) give the same positive width on the full circle. Initially
$$
 K(q,0)=-\frac{k^2a^2}{\lambda^2 B^2}<0 .
$$
After one shrinking of the common width $J$ remains positive and the curvature stays negative. This width is not asserted to be numerically large.

The two components of $W_0$ have critical points where their respective sine or cosine vanishes in $w$. Their $s$ derivatives vanish too. The two sets of stations are disjoint. In fact (4) gives $W_{ss}=K c/|c|^2$ on the central curve: $c$ is perpendicular to $w$ and the $w$ diagonal of $bb^T+KJ$ vanishes. At a critical point of either component, its mixed Hessian entry vanishes, and its $qq$ and $ss$ Hessian entries have opposite signs. These are genuine nondegenerate saddle critical points of the functions on the surface. For $n$ varying through the entire phase interval the same argument supplies the extrema along the curve and the saddle critical points on the collar.

Here are the period and two-jet details of the actual developments. The positive horizontal metric is $g-d(n\cdot W)^2$. It is flat by (3). For example view $(g,F_t^3)$ as a graph of slope $dh$ over this horizontal metric, where $h=n\cdot W$. The graph Gauss equation, equivalently the rank-one metric curvature formula, is
$$
 K_{g-dh^2}=\frac{K_g(1-|dh|_g^2)-\det_g\nabla_g^2 h}{(1-|dh|_g^2)^2}.
$$
One verification is to use the Riemannian product of the horizontal metric and a vertical line; its ambient sectional curvature on the graph tangent is $(1-|dh|_g^2)K_{g-dh^2}$ and its normal second form is $\nabla_g^2h/\sqrt{1-|dh|_g^2}$. Along the central curve the proposed horizontal derivatives are $\Gamma_{t,q}^{\,h}=V(\cos\alpha_t,\sin\alpha_t)$ and $F^h_{t,s}=E_\perp^{\,h}$. They give the true horizontal metric there. For its $qq$ derivative in the transverse direction, $g_{qq,s}=2r_s=-2k/\lambda$, since $h_{qs}=\partial_q h_s=0$. This equals $2\,\Gamma_{t,q}^{\,h}\cdot(E_\perp^{\,h})_q=-2V\alpha_q$. The mixed coefficient is identically zero along the curve, and the tangential derivative of the $qq$ entry is that of $V^2$. These identities give precisely the two turning components of its Levi-Civita frame along $q$, including the normal component of the $qq$ covariant derivative. Consequently the developed horizontal frame and trace at $s=0$ coincide with (1) after one frame and position anchor. Alternatively the planar geodesic curvature of this trace times its speed is $-r_s/V=\alpha_q$. Its full turning is $2\pi$ and its horizontal position is periodic. The holonomy of the flat connection on the whole annulus is determined by this one generator; the developed coframe has zero period there as well. The anchored primitives give $F_t$, with all three true Cartesian position derivatives and all three second derivatives from one field. Compactness of phase, injectivity of the central curve proved below, and local invertibility of $(F_t,t)$ onto suitable coordinate projections provide a single smaller embedded collar for every $t$. No $C^2$ matching of this saddle collar to the torus side is asserted.

## 3. Uniform space-curve bounds from four semicircles

The following comparison is used only for estimates. In (1) replace $V$ by $|\sin u|$ and $H$ by $\cos u$. On $j\pi<u<(j+1)\pi$ put the constant horizontal heading $j\pi/2$, and integrate this limiting tangent against $d\theta$, with the same initial anchor as $\Gamma_t$. The limit has period $2\pi$ in $\theta$. It consists of four semicircles of radius $1/2$ over the four consecutive sides of a horizontal unit square, in the respective vertical planes of the sides, alternately above and below the square. This follows on each arc by integrating $(|\sin u|\,e_{j\pi/2},\cos u)\,du/2$, where $e_\alpha=(\cos\alpha,\sin\alpha)$. A change in $t$ changes the starting station; the geometric estimates below are uniform.

The actual and comparison positions at the same $\theta$ differ by less than $.026$ over the full circle for all phases. To verify this, $|V-|\sin u||\le B$ and $1-a\le B^2$. On $0<u<\pi$ the heading differs from its middle value by at most $(k/2)|\log\tan(u/2)|$, by integrating $1/V\le1/\sin u$ from the middle. The same bound holds after shifting by $j\pi$ with the corresponding middle heading. For tangent comparison use $|Ve^{i\alpha}-|\sin u|e^{ij\pi/2}|\le B+|\sin u|\,|\alpha-j\pi/2|$. The full integral of the weighted logarithm is $4\log2$: the quarter integral is $\int_0^1\operatorname{arctanh}x\,dx=\log2$ after $x=\cos u$. The change $u=2\theta-t$ gives the same full integral in $\theta$. The total position error is therefore at most
$$
 (1+e)\big[2\pi(B+B^2)+2k\log2\big]+2\pi e<.026.               \tag{5}
$$
This uses positions and tangent integrals, not differentiated convergence to the nonsmooth corners of the comparison.

The comparison diameter is $\sqrt2$. Two points on one arc are at distance at most 1. On opposite sides their perpendicular horizontal separation is 1 and their remaining two-coordinate difference has length at most 1, since both displacements in that plane lie on circles of radius $1/2$ about the same projected center. For points on consecutive arcs, let $u_1,u_2\in[0,\pi]$ be their respective increasing arc angles. Their squared distance is
$$
 1+\tfrac12(\cos u_1-\cos u_2+\sin u_1\sin u_2).               \tag{6}
$$
The maximum of the parentheses is at most 2: for $z=\cos u_2$, first maximize in $u_1$, giving $\sqrt{2-z^2}-z\le2$. Opposite vertices of the square attain the diameter. Moreover, if the smaller circular arclength gap in $\theta$ is at least $\pi/2$, the comparison chord is at least 1. On consecutive arcs this gap requires $u_2\ge u_1$ after choosing their cyclic order, so (6) is at least 1. On opposite sides the horizontal separation already gives 1. On one arc the only eligible pair is its endpoints. The $\pi/2$ and $\pi$ clock shifts commute with $q(\theta)$, so the same gap classification holds for actual pairs specified in $q$.

It follows that
$$
 \operatorname{diam}\Gamma_t<\sqrt2+.052<1.467,\qquad
 |\Gamma_t(q')-\Gamma_t(q)|>.948-10^{-5}\quad
       (\text{smaller }q\text{ gap}\ge\pi/2).                    \tag{7}
$$
Here the slightly weakened second constant is convenient. We next prove that all Euclidean normal disks of $\Gamma_t$ of radius $.455$ have a unique nearest foot, with full control also for gaps below $\pi/2$. We give the chord estimate to include nonlocal pairs.

Let $K_*=2.001$. For any subarc of arclength $\ell\le1.5$, put $\beta=K_*\ell/2<\pi/2$. A midpoint tangent projection bounds its chord length from below by $2\sin\beta/K_*$, since the tangent angle from the midpoint is at most $K_*$ times the arclength from it. The chord makes angle at most $\beta$ with the initial tangent $T_0$. Indeed for any unit $n_0\perp T_0$, the dot product of the tangent at $v$ with $n_0\cos\beta-T_0\sin\beta$ is at most $\sin(K_*v-\beta)$: the actual angle from $T_0$ is at most $K_*v$ and the sine is increasing on $[-\beta,\beta]$. Its integral from $0$ to $\ell$ is zero. Taking both choices of every normal proves the angle assertion. Thus for the chord $d_{\rm ch}$,
$$
 2|d_{\rm ch}\cdot n_0|\le K_*|d_{\rm ch}|^2 .                 \tag{8}
$$
For $1.5\le\ell\le\pi/2$, the midpoint projection still yields $2\sin(K_*\ell/2)/K_*>.98$; the tangent angle on each half is less than $\pi$. Longer gaps use (7). These inequalities prove injectivity of the curve and strictly separate every other curve point from the center of a sphere of radius at most $.455$ tangent at any foot and in any normal direction. Precisely, $|d_{\rm ch}-v|^2-|v|^2=|d_{\rm ch}|^2-2d_{\rm ch}\cdot v>0$ for $v\perp T_0$, $|v|\le.455$. A nearest point exists by compactness and its displacement is normal. Hence $\operatorname{reach}(\Gamma_t)\ge.455$ for every $t$.

## 4. Closed tori, their full normal tubes, and both quotient displacements

The two normal directions $E_\perp,N$ have spin $\omega=E_\perp'\cdot N=\alpha_q H$. Its circle integral vanishes: in the $\theta$ variable the integrand is $k a\cos(2\theta-t)/V$, which changes sign under $\theta\mapsto\theta+\pi/2$ while its denominator is unchanged. Set $\psi(q)=-\int_0^q\omega(v)\,dv$, rotate $(E_\perp,N)$ through $\psi$ to give $(E_1,E_2)$ with $E_1=E_\perp\cos\psi+N\sin\psi$. This is a full periodic Bishop frame, with $E_i'=-\kappa_i T_t$, where $\kappa_i=T_t'\cdot E_i$. The world position for the entire closed torus, with its own two true material circles, is
$$
 X_t(q,v)=\Gamma_t(q)+\rho Z_t(q,v),\qquad
 Z_t=E_1\cos v+E_2\sin v.                                        \tag{9}
$$
It is regular since $1-\rho|\Gamma_t''|>0$. Each point on this side has unique center-curve foot $\Gamma_t(q)$ by (8) and (7); $v$ then gives its actual unique normal direction. Thus (9) is an embedded torus bounding the solid radius-$\rho$ tube. Its outward normal is $Z_t$. At any $|\sigma|<.225$ the full parallel point is $\Gamma_t(q)+(\rho+\sigma)Z_t(q,v)$ with $0<\rho+\sigma<.455$. The entire product $(q,v,\sigma)$ is therefore injective by the same unique center-curve foot. Focal regularity follows from $|\Gamma_t''|<2.001$ and $.455\cdot2.001<1$. Any closest point of the closed torus has normal displacement. This proves both signs of its reach bound over all pairs and all phases. From (7),
$$
 D_0\le\operatorname{diam}\Gamma_0+2\rho<1.927<1.94,\qquad
 \operatorname{reach}(X_t)\ge.225>.1D_0 .                         \tag{10}
$$

For the material estimate take $q_j=j\pi/2$, $0\le j<4$; these are also the corresponding $\theta_j$. At $t=0$ the four horizontal center points form one orbit under a quarter-turn about a common center: successive horizontal displacements rotate through $\pi/2$. Their alternating sum vanishes. The initial vertical primitive at those four points is constant, as is seen by integrating $a\cos2\theta(1+e\cos4\theta)$. At $t=\pi/2$ its alternating component is evaluated by the primitive
$$
 a\left[-\frac{\cos2\theta}{2}
       +e\left(-\frac{\cos6\theta}{12}+\frac{\cos2\theta}{4}\right)\right].
$$
Thus the alternating average of the four terminal center points has vertical absolute value $a(1-e/3)/2$. Every translated or orthogonally transformed initial set of these four labels has zero alternating average, including orientation-reversing transformations. Each center itself is the average of the actual same two torus labels $(q_j,0),(q_j,\pi)$ at all phases. The supremum of the eight actual position errors consequently bounds the norm of the alternating center average for every rigid motion. In particular
$$
 \delta_{\rm mat}\ge a(1-e/3)/2>.49>.2D_0 .                      \tag{11}
$$

The small explicitly nonuniform clock has a separate role for actual image noncongruence. The bending energy of the center curve, computed in the fixed arclength $q$, is
$$
 \int |\Gamma_t''|^2\,dq=
 \int_0^{2\pi}\frac{k^2+4\Phi(2\theta-t)}{1+e\cos4\theta}\,d\theta,
 \qquad
 \Phi(z)=\frac{a^2\sin^2z}{1-a^2\cos^2z}.
$$
$\Phi(z)=1-(1-a^2)/(1-a^2\cos^2z)$ decreases strictly with $\cos^2z$. Therefore $\Phi(2\theta)-\Phi(2\theta-\pi/2)$ has sign $-\operatorname{sign}\cos4\theta$ away from its zeros. Under $\theta\mapsto\theta+\pi/4$ this difference and $\cos4\theta$ both change sign. In the difference between the two endpoint energies their product with the paired weight difference $-2e\cos4\theta/(1-e^2\cos^24\theta)$ is strictly positive off finitely many points. The energies differ. Congruence of two unmarked side tori in the full Euclidean group would preserve their bounded sides and their outward normals. The set of points $X-\rho N_{\rm out}$ recovered from the side is exactly its full center curve. Its Euclidean bending energy cannot change under such a congruence. Thus the two endpoint images are noncongruent. If the infimum of their Hausdorff distances modulo rigid motions were zero, translations of a minimizing sequence would be bounded by compactness of the two sets; a subsequence of translations and orthogonal parts would converge to an exact congruence. This proves $\delta_E>0$ without a common-exact-metric assumption for the tori.

## 5. The actual last equation

With $\kappa_v=\kappa_1\cos v+\kappa_2\sin v$ and $H_t^*=1-\rho\kappa_v$, differentiating (9) gives $X_q=H_t^* T_t$ and $X_v=\rho\,\partial_v Z_t$. Fix the positive reference metric of the initial torus once. The full relative metric error at an arbitrary point is exactly
$$
 \left\|g_0^{-1/2}(X_t^*e-g_0)g_0^{-1/2}\right\|_{\rm op}
 =\left|\frac{(H_t^*)^2}{(H_0^*)^2}-1\right| .                  \tag{12}
$$
Thus the $vv$ and $qv$ rows are exact, and $qq$ is the remaining equation. It is genuinely nonzero somewhere between the two endpoint fields. If it vanished everywhere then the positive factors $H_t^*$ would give the same $\kappa_1(q),\kappa_2(q)$ by their two Fourier coefficients, and hence identical center bending energies, contradicting §4.

One can write the actual first variation needed to leave the circular-section class. At a fixed phase write $Y=xT_t+y\,\partial_v Z_t+z Z_t$ with periodic material coefficients and $H=H_t^*$. The homogeneous $vv,qv$ equations and the remaining row are
$$
 z=-y_v,\qquad
 H^2(x/H)_v=-\rho y_q,\qquad
 \frac{\delta g_{qq}}{2H}=x_q-(\partial_v\kappa_v)y+\kappa_v y_v. \tag{13}
$$
Indeed $T_q=\kappa_v Z_t+(\partial_v\kappa_v)\partial_v Z_t$ and the two Bishop normal derivatives in $q$ are purely tangent. This gives (13) by differentiating the same world $Y$. Solving the second row for $x$ requires $\oint y_q/H^2\,dv=0$ for each $q$ and leaves a periodic function of $q$ as integration constant. If the center averages are also to be fixed to first order, $\oint x\,dv=0$ and $\oint y e^{iv}\,dv=0$, by integration by parts of $-y_v Z_t$. Equation (13) is the linear system at the actual finite field, not an inverse estimate or a solved nonlinear return. The two-height exact collar of §2 has its own potentially large second form at small $B$ and cannot be counted as an exact collar in (9). A complete isometric movie with the proved closed-torus geometry remains outstanding.
