# R811. A reflection-closed torus with exact meridian and mixed metric entries

Fix the R803 actual guide and frozen initial torus, including the full initial metric, right grip, phases, two periods and arclength marking. On physical coordinates $x\bmod P$, $u=\cos v$, let $k=k_t(x)$ denote the actual signed guide curvature, $T$ its unit tangent, $n$ its planar outward normal and $a=.09$. All formulas here use actual physical positions; the differentials below do not divide by meridian curvature.

## 1. Scalar Hamilton–Jacobi equation on a closed interval

For a smooth real control $H(x,u)$ define $m=1-u^2$, $b=H_x$, $K=3uH-mH_u$ and $z_v=au+mK$. The vertical coordinate is $Z=\sin v\,[a+m H(x,u)]$. Let
$$
 Y(x,v)=\gamma_t(x)+X(x,u)n(x)+Z(x,v)e_Z,\qquad J=1+kX,\quad p=X_x .
$$
At a point with $J>0$ the longitudinal speed is $\lambda=|Y_x|=(J^2+p^2+m^3b^2)^{1/2}$. For the velocity in the $v$ direction perpendicular to $Y_x$, put $j=|Y_x\times Y_v|/\lambda$. In the orthonormal world basis $T,n,e_Z$ the two position derivatives are $(J,p,Z_x)$ and $(0,X_v,Z_v)$, where $Z_x=\sin v\,m b$ and $Z_v=z_v$. Consequently $j=a$ is precisely
$$
 (J^2+Z_x^2)X_v^2-2p Z_x z_v X_v+(J^2+p^2)z_v^2-a^2(J^2+p^2+Z_x^2)=0.
$$
Its discriminant divided by four is $(J^2+p^2+Z_x^2)[a^2(J^2+Z_x^2)-J^2 z_v^2]$. The second factor equals
$$ m\{J^2(a^2-2auK-m K^2)+a^2m^2b^2\}.$$
Choose the signed square root agreeing with the original radius-$a$ circle and write $X_v=-\sin v\,X_u$. The full real scalar evolution is
$$
 X_u=G(x,u,X,p):=
 \frac{-p b m z_v+\sqrt{J^2+p^2+m^3b^2}
 \sqrt{J^2(a^2-2auK-mK^2)+a^2m^2b^2}}
 {J^2+m^3b^2},\qquad X(x,0)=0.                                     \tag{1}
$$
This formula extends to both $u=\pm1$ without division by a square root vanishing at the two ends. The vanishing sine there is already in the actual angular derivative. If the second radical remains strictly positive and $J>0$, the formula guarantees $j=a$ also at both ends by continuity.

To make the material longitudinal and meridian directions perpendicular, solve the periodic-in-$x$ scalar ODE
$$
 x_u=V(x,u):=\frac{b m z_v-p G}{J^2+p^2+m^3b^2},\qquad x(s,0)=s.    \tag{2}
$$
Indeed $x_v=-Y_x\cdot Y_v/|Y_x|^2$. Thus $F(s,v)=Y(x(s,\cos v),v)$ pays $F_s\cdot F_v=0$ and $|F_v|=a$ everywhere, including both poles of the $u$ coordinate. Periodic coefficients and uniqueness give $x(s+P,u)=x(s,u)+P$; its $s$ derivative is $\exp(\int_0^u V_x(x(s,w),w)dw)>0$. In $v$ both legs use the same real graph and the same material diffeomorphism at the same $u$. The full transverse period closes identically; there is no free Euclidean holonomy to discard. The actual remaining normalized Gram eigenvalue error is exactly
$$
 \left|\frac{(J^2+p^2+m^3b^2)x_s^2}{[1+a\kappa_0(s)u]^2}-1\right|.  \tag{3}
$$
Equations (1) and (2) are global equalities, not a count of equations at the two heads.

## 2. Whole-domain existence of nonplanar trials

Take $H=\epsilon\sin^2t\,f(x)u$, where $f$ is a nonzero smooth bump supported in the positive arclength interval $(.50,.65)$, periodic with period $P$. The support is away from both heads and the left dent. At zero amplitude the solution of (1) is $X=au,p=0$ and the second radical is $a(1+k au)$. The base solution of (2) is $x=s$. We justify a common positive control size for the entire compact parameter set $0\le t\le\pi/2$, $-1\le u\le1$ and the whole physical period.

On the lift, the characteristic ODEs for (1) are
$$
 \dot z=-G_p,\quad \dot B=G-pG_p,\quad \dot p=G_x+G_Xp,
 \qquad z(0)=\xi,\ B(0)=p(0)=0 .
$$
The $x$ partial in the last equation holds $X,p$ fixed. Along the zero branch the solution is $(\xi,au,0)$, the radicands stay strictly positive and $\partial_\xi z=1$. Continuous dependence for the characteristic and its variational equations, forward and backward on this fixed finite interval, gives a common positive amplitude on which all remain in a compact regular neighborhood and $\partial_\xi z>1/2$. For the required spatial regularity one may confine the varying characteristics to a smooth subinterval, as follows. An initial station outside the closed support of $f$ has the constant-in-$x$ base characteristic exactly, since $G(x,u,au,0)=a$ and both $G_x,G_p$ vanish there. Choosing a slightly larger fixed interval still separated from the heads and the left dent and using continuity guarantees that every varying characteristic stays inside it; nonintersection also follows from the positive derivative. If a piecewise-polynomial break of the moving curvature lies in this chosen interval, the original R803 $W$ gives a $C^3$ turn radius and hence a $C^3$ $k_t$ throughout that positive right-hand part, with uniformly continuous derivatives through order three. This regularity suffices for two spatial derivatives of the characteristic and variation of $p$, since the latter equation uses one $x$ derivative of $G$. Bounds on the compact family are uniform in phase. Away from the active interval use the unchanged base solution directly, including the original dent. These arguments apply to a smooth bump with flat support endpoints.

For completeness the $X$ derivative recovered from characteristics is $p$: differentiating along the initial label shows $(B_\xi-p z_\xi)'=G_X(B_\xi-p z_\xi)$ with zero initial value. The periodic orientation-preserving footpoint map therefore recovers the single-valued (1) on the cylinder. The recovered $p$ has two spatial derivatives, sufficient for a $C^2$ solution of (2) and physical $F$. ODE parameter dependence (or the same variational equations) gives strong $C^2$ continuity in phase and convergence in $C^2$ uniformly as $\epsilon\to0$. At $u=0$ exactly $X=p=H=b=0$, $x=s$, so both full material circles $v=\pi/2,3\pi/2$ pay the longitudinal component as well.

The R803 right-grip interval and both entire head sections equal the original guide there, for all small enough positive amplitudes. Indeed (1) and then (2) are exactly their base fields off the slightly enlarged support. At phase zero the entire torus equals R803. The named finite macro stroke is inherited at the same two actual opposing head labels for the whole phase interval: fixed grip diameter $>.446$, held $>.465$, and $\delta_E>.219$ by the same diameter comparison. The $C^2$-small change of image for a uniform positive amplitude keeps the whole-phase actual principal curvatures below $1/.071$, the image inside signed distance $.005$ of the guide, and the actual guide-normal cosine above $.95$, by compactness and R803's $1/.09$ bound. There is degree one by homotopy from the base guide. The signed-offset comparison of R807 therefore gives reach at least $.071$ on this entire branch. No explicit numerical upper bound for the admissible amplitude from characteristics is asserted here; it is the longitudinal motion of the guide which is macroscopic and unchanged. A full solution of (3) will require independent geometry for its own physical field.

The meridians are genuinely spatial. At a fixed positive phase use $e=\epsilon\sin^2t$ and differentiate at zero. With $u=\cos v$, $Z_1=f(x)\sin^3v\,u$, the first variation of $j^2=a^2$ gives $X_{1,u}=-f u(4u^2-1)$; terms in $Y_x\cdot Y_v$ begin at second order in the squared speed. Hence
$$
 X_1=f(u^2/2-u^4),\quad
 (x_1)_u=\frac{a f'(s)u^2}{2(1+a k_t(s)u)^2},\qquad x_1(s,0)=0 .
$$
In the original plane normal to $T(s)$ the unperturbed section is an ordinary circle. Its first normal-to-that-plane variation is $y_1(u)=(1+a k_t(s)u)x_1(u)$, which satisfies
$$ y_1''(u)=a f'(s)u/(1+a k_t(s)u).$$
At any $s$ with $f'(s)\ne0$, this is not an affine function of $u$. More explicitly, the two points with $u=0$ have opposite heights $\pm a$ and have the same planar position $\gamma_t(s)$. A plane containing that meridian must be vertical; its horizontal projection must be a straight line. Three distinct $u$ in a fixed subinterval of $(0,1)$ have strictly nonzero second divided difference in $y_1$, whereas the original horizontal abscissa is $au$. Their signed horizontal triangle area therefore has nonzero first derivative at zero. For sufficiently small positive amplitude the actual area is nonzero. The coefficients and their derivatives vary continuously in the compact phase interval; if desired choose fixed such $s$ and three fixed positive $u$, giving a uniform lower bound for the coefficient of $e$ since $1+a k_t(s)u$ remains bounded above and below. The opposite-label midpoint is not constant either when $f(s)\ne0$: its projected component in the original outward normal has first variation $f(s)(u^2/2-u^4)$, since the longitudinal relocation has only $T$ component to first order. Choose $s$ with both $f,f'$ nonzero. This avoids both planar and arclength-antipodal repetitions.

This field is a nonlinear, periodic solution for two entire metric entries with nonplanar marked meridians; it has not solved (3). In particular all equations coincide with the bare guide at a far plateau away from the control, so its original finite longitudinal discrepancy is still present. To seek the actual whole metric, the control $H(x,u)$ and initial transverse and longitudinal traces may instead vary on the complete free surface while the ODE regularity, real two-sided characteristic domain, full physical Gram, and actual normal separation are charged. Neither a stopped characteristic nor a sampled small residual proves a globally smooth exact solution.

## 3. The material flow is exactly the Hamilton characteristic

Write $D=J^2+p^2+m^3b^2$, $E=J^2+m^3b^2$, and $L=J^2(a^2-2auK-mK^2)+a^2m^2b^2$. Differentiation at fixed $x,u,X$ gives
$$
 G_p=\frac{-bmz_v+p\sqrt{L/D}}{E},\qquad
 \frac{bmz_v-pG}{D}=\frac{bmz_v-p\sqrt{L/D}}{E}=-G_p.
$$
There is consequently no second ODE to solve or Eulerian inverse to interpolate. In material coordinates evolve $(x,B,p)$ by the three characteristic equations of section 2, with any regular initial longitudinal lift $x_*(s)$ and radial trace $B_*(s)$, at any fixed $u_*\in[-1,1]$. Their initial momentum is $p_*=B_*'/x_*'$. The real position is
$$
 F(s,v)=\gamma_t(x(s,u))+B(s,u)n_t(x(s,u))+
       \sin v\,[a+mH(x(s,u),u)]e_Z .
$$
As long as the true radicands are positive, $J>0$, and $x_s>0$, the material identity $B_s=p x_s$ propagates by the variational calculation above. The entire target metric now amounts to the one real equation
$$
  x_s\sqrt{D}=1+a\kappa_0(s)u.                                      \tag{4}
$$
Both signs have been fixed by immersion and orientation. In particular the other two Gram equations hold throughout the continuous evolution for nonzero initial data as well.

The initial traces cannot generally be frozen to the guide for the remaining equation. For example, suppose $u_*=0$, $x_*=s$, $B_*=0$ and $H(s,0)=0$ for every $s$. Then $p=b=V=0$ along that material circle, so $x_{su}=0$ there. Differentiating the left side of (4) at $u=0$ gives $k_t(s)\sqrt{a^2-H_u(s,0)^2}$; the required right derivative is $a\kappa_0(s)$. The R803 wide high-radius turn has $k_t<1=\kappa_0$ at positive phase in its interior (take its middle tangent angle $\pi/2$, where the dent vanishes; the matching material label at time zero is separated from the dent). Such a frozen trace is incompatible even with the first transverse derivative of the exact metric. This explains the need for free longitudinal, radial and vertical data on both $u=0$ circles.

## 4. Initial data compatible with the held patch and isolated witnesses

Start at $u_*=-1$ and release $x_-(s)$, $B_-(s)$, $H(x,u)$ on the free surface. Take $x_-$ an odd degree-one lift, $B_-$ and $H$ even in their longitudinal arguments about the two axis stations $0,P/2$. Planar reflection of the guide together with this choice gives the second half uniquely. It does not force antipodal symmetry of a marked meridian. Write $g_0=\cos(.10)$. Set $x_-(s)=s,B_-(s)=-a$ on $|s|\le .248$ and set $H=0$ only on $|x|\le.248$, $u\le-g_0$. The unique ordinary characteristic from such $s$ stays $(s,au,0)$ there. Its real surface equals the R803 grip for every material point of that patch, including its fixed boundary. The same initial labels have free meridians at larger $u$. Neither whole end section is required to remain circular. In particular the coordinates at $u=0$ are the unconstrained propagated radial and longitudinal traces, with independently variable vertical profile $H(\cdot,0)$.

The two outer witnesses each need only $B(h,1)=a$, $h=0,P/2$. At either axis station parity gives $p=b=0$, $x=h$ throughout. In this scalar equation $J$ cancels exactly. Thus
$$
 B(h,1)=B_-(h)+\int_{-1}^1
 \sqrt{a^2-2auK(h,u)-(1-u^2)K(h,u)^2}\,du.                        \tag{5}
$$
At the left station the freely chosen value of $B_-(P/2)$ can absorb the discrepancy of (5) with a smooth longitudinal interpolant which vanishes on the right grip. At the right station $B_-(0)=-a$ is prescribed by the grip. Add to $H$ a scalar multiple of a smooth one-sided angular function $h_1(u)$ with support at $u>-g_0$, times an even smooth spatial weight equal to one at $x=0$ and zero at $P/2$. The derivative of the integral at the guide in this direction equals
$$
 \int_{-1}^1 -u(3u h_1-m h_1')\,du=-\int_{-1}^1 h_1(u)\,du .
$$
For a nonnegative nonzero $h_1$ it stays nonzero for small deformations; the implicit function theorem preserves the exact right outer witness while the rest of each head remains variable. Equations (4) and (5) identify the true scalar shooting and metric costs when varying these traces. A quadrature or stage-dependent integration of (5) must report its residual in the actual physical witness.

The nonlinear family proved in section 2 pays two full Gram entries, the two real periods, the open grip, finite held displacement and a uniform full-surface reach. The existence theorem supplies a positive transverse amplitude, without an explicit numerical lower bound for that transverse departure. The finite macroscopic held displacement has an explicit lower bound independent of it. The open part is (4) for the very same frozen metric along the entire macroscopic motion. Numerical characteristic stages must use true position jets to charge errors in all three entries along with characteristic folding, two-sided radius, and their physical moving witnesses.
