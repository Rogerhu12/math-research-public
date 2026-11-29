# R860. A full-circle spatial shoulder with two hard jets, and a diameter obstruction to a straight stationary wall

## 1. The failed shooting branch and the change of source

The R855 public computation stopped at its nineteenth-indexed material ray, at raw angle approximately $0.8233139368028423$, before it constructed the full control net. The 33 completed units and their 3.711745960999991 scientific seconds belong to that source. The missing key was the ray indexed by $[145,81,4,12,19]$. The actual source, natural endpoint, costs and all previously evaluated rays keep these identities. A change to the shoulder or the stationary body requires new geometry. The original dimensionless outer slope, its primitive, and their keyed samples at identical mother distances can be transported without evaluating the old slope again.

There is a related restriction on a curved meridian in a vertical plane. Write $e_\theta=(\cos\theta,\sin\theta)$, $n_\theta=(-\sin\theta,\cos\theta)$. Suppose its tangent remains in the semicircle $[\beta,\beta+\pi]$, reaches its minimum $\beta$, and has endpoint angles $\alpha,f$. If its signed curvature satisfies $|\theta'|\le 1/R$ in arclength, integrating $\sin(\theta-\beta)\ge0$ on the two parts gives
$$
 (\Delta+R(n_\alpha+n_f))\cdot n_\beta\ge 2R .
$$
Indeed $ds\ge R|d\theta|$ and each traverse covers the corresponding angle interval. This includes extra oscillations within the designated semicircle. For the old planar R855 endpoints at $s=\cos2\sigma=-1/4$, $\rho=\sqrt{3141}/64$, $z_0=-9/64$, $\rho\rho_T=1.3916015625-1.125/16$, and the initial tangent is proportional to $(\rho_T,-3/8)$. The old end radius is $1-1/(.22\cdot512)$, its height differs from $-.30$ by less than $2.1\,10^{-8}$, and its slope has magnitude below $10^{-10}$. Direct substitution gives $0<\Delta_x+.068(n_{\alpha x}+n_{fx})<.1322$ and $-.026<\Delta_z+.068(n_{\alpha z}+n_{fz})<0$. Hence the norm is below .135, whereas the necessary lower bound is .136. Moreover $\Delta\cdot(n_\alpha+n_f)<0$, so $|\Delta+R(n_\alpha+n_f)|^2-4R^2$ decreases with $R\ge0$. This additional obstruction concerns bounded-curvature meridians with the specified tangent sector in the old radial plane. Neither the observed shooting failure nor this inequality excludes a different space curve or a general surface by its principal curvatures.

## 2. A horizontal chart shared by the two ends

Use the physical Enneper disk $U(r,\sigma)=re^{i\sigma}-r^3e^{-3i\sigma}/3$, $Z=r^2\cos2\sigma$, $T=3/4$; retain the true outer slope and choose $R_b=1.05,\ Z_b=-.45,\ R_e=R_b(1-1/(.22\cdot512))$. The outer radial graph $Z=g_o(|u|)$ uses the identical dimensionless finite-shift primitive as R855 with the new similarity $R_b/.22$ and new height. The R857 Hermite-control estimate with this similarity gives $|g_o(R_e)-Z_b|<2.1\,10^{-8}$, $|g_o'(R_e)|<10^{-10}$, $|g_o''(R_e)|<10^{-8}$. Both source collars remain actual world surfaces.

Set $u_0=U(T,\sigma)$, $\xi=U_r(T,\sigma)/|U_r(T,\sigma)|$. The planar map and its positive end time are
$$
 u=u_0+\ell\xi,\qquad
 D=-u_0\cdot\xi+\sqrt{(u_0\cdot\xi)^2+R_e^2-|u_0|^2},
 \qquad 0\le\ell\le D .
$$
Here complex numbers stand for horizontal real vectors with the Euclidean dot product. Its signed Jacobian in $(\ell,\sigma)$ is
$$
 J=\det(\xi,u_{0,\sigma})+\ell\,(\arg\xi)',\quad
 \det(\xi,u_{0,\sigma})=\frac{T(1-T^4)}{|1-T^2e^{-4i\sigma}|}\ge .328125,
 \quad (\arg\xi)'\ge-.44 .
$$
The latter bound is the minimum real part of $(1+3a)/(1-a)$ on $|a|=9/16$. The angular difference between $u_0$ and $\xi$ is at most $\arcsin(9/16)+\arcsin(3/16)<.79$. Radius thus increases with slope at least $\cos(.79)>.703$; $D\le(R_e-39/64)/.703<.615$ and $J>.057$. The outer angular map has derivative $J/(R_e\,\partial_\ell |u|)>0$ and winds once by the homotopy along the rays. The inner rim is simple, as is the outer circle. The oriented degree of this local diffeomorphism is one between the two curves and zero outside, by their two boundary winding numbers. This gives a globally injective compact annulus and a smooth inverse, also locally across both edges.

The full Enneper projection has positive Jacobian on a neighborhood of this compact rim. Write its true height as $g_i(u)$. Let $g_{\ell},g_{\ell\ell}$ denote the gradient and Hessian of the appropriate physical graph along the straight horizontal line of direction $\xi$, at the current endpoint. Define
$$
 p_j=\frac{g_\ell}{\sqrt{1+g_\ell^2}},\qquad
 k_j=\frac{g_{\ell\ell}}{(1+g_\ell^2)^{3/2}}\qquad(j=i,o).
$$
The actual conformal disk gives $p_i=(2T/(1+T^2))\cos2\sigma=.96s$. Its normal has vertical component .28. The normal of a planar meridian within its own vertical plane has dot product of magnitude $.28\sqrt{1+g_\ell^2}$ with the surface normal. Therefore $|k_i|\le [2/(1+T^2)^2]/.28<2.93$. Equivalently the straight-line Hessian is $(2s-\nabla g_i\cdot U_{rr})/|U_r|^2$. At the other end $g_\ell=g_o' \partial_\ell|u|$ and $g_{\ell\ell}=g_o''(\partial_\ell|u|)^2+g_o'(1-(\partial_\ell|u|)^2)/R_e$; hence $|p_o|<10^{-10}$, $|k_o|<1.1\,10^{-8}$.

## 3. A unique real height root on every meridian

For the spatial graph in this vertical plane use $p=Z_\ell/\sqrt{1+Z_\ell^2}$. Its exact signed space-curve curvature is $p_\ell$. Choose $B=.0705,\ d=.08,\ \epsilon=.002$ and two fixed-in-the-root transition lengths
$$
 w_i=B(1+\sqrt{p_i^2+d^2}),\qquad w_o=B(1+10^{-9}).
$$
Their sum leaves a uniformly positive horizontal interval. Indeed $\rho=|u_0|=\sqrt{.890625^2-.421875s^2}\le .890625-a s^2$, $a=.421875/(2\cdot .890625)$. Completing the square in $y=\sqrt{.96^2s^2+d^2}$ gives
$$
 \rho+B\sqrt{.96^2s^2+d^2}\le .890625+
 \frac{B^2(.96)^2}{4a}+\frac{ad^2}{(.96)^2}.
$$
Since $D\ge R_e-\rho$, these rational bounds imply $D-w_i-w_o>.0024$. This calculation also identifies the margin spent by smoothing the width as a function of the true material angle.

Let $S(v)=10v^3-15v^4+6v^5$ on $[0,1]$, with constant extensions. Let $A(0)=0$. Its derivative is zero up to $\epsilon$, rises as $S((v-\epsilon)/\epsilon)/(1-2\epsilon)$ over the next $\epsilon$, stays constant $1/(1-2\epsilon)$ to $1-\epsilon$, and then falls as $S((1-v)/\epsilon)/(1-2\epsilon)$. Equal integrated area $1/2$ in each normalized ramp makes $A(1)=1$. Set $C(v)=v[1-S(v/\epsilon)]$ on $[0,1]$. Then $C(0)=0,C'(0)=1$, $|C'|\le2.875$; its support is disjoint from the interior of the support of $A'$.

On the inner band use $v=\ell/w_i$ and
$$
 p=p_i+(\lambda-p_i)A(v)+w_i k_i C(v).
$$
On the outer band use $v=(D-\ell)/w_o$ and
$$
 p=p_o+(\lambda-p_o)A(v)-w_o k_o C(v).
$$
On the remaining interval put $p=\lambda$. The formula has both required end values and derivatives and matches the constant middle to second order. For $-1<\lambda<1$ the transitions are convex combinations apart from the separate kick, whose magnitude is at most $.15\cdot2.93\epsilon<.0009$, only where $A=0$. Thus $|p|<1$. Every meridian has actual space curvature
$$
 |p_\ell|\le \max\{2.875\cdot2.93,\ [B(1-2\epsilon)]^{-1}\}<14.25<1/.068 .
$$
Let $h(p)=p/\sqrt{1-p^2}$. Define $Z=Z_0+\int_0^\ell h(p)\,dx$, using the continuous field at every physical point. The end equation
$$
 \int_0^D h(p)\,dx = g_o(R_e)-Z_0
$$
is strictly increasing in $\lambda$: its derivative is the sum of $\int (1-p^2)^{-3/2}A\,dx$ on the two bands and $(D-w_i-w_o)(1-\lambda^2)^{-3/2}$ in the middle. As $\lambda$ approaches either signed endpoint the latter interval makes the height tend to the corresponding infinity. Contributions of opposite sign are uniformly bounded because $p_i,p_o$ and both kicks stay separated from those endpoints. This proves existence, uniqueness and smooth periodic dependence of the root for every $\sigma$. On separated smooth pieces the usual differentiated integral gives its derivatives. Equivalently split at the fixed normalized knots before differentiating; this includes both moving widths and the true end height. The compact circle supplies a uniform positive distance of the actual roots from $\pm1$.

The radial speed in the chart is $\sqrt{1+h(p)^2}\ge1$. The two terminal heights, slopes and straight-line Hessians are the actual two physical graph traces. Differentiating the height and slope identities along the seam gives the mixed derivative and the remaining tangent second derivative. In the common $(\ell,\sigma)$ chart the shoulder and the two physical collars therefore agree through order two as surfaces. This conclusion by itself neither sets the material clock nor decides the second principal curvature.

## 4. Material labels and the complete shape operator

Use $x=\ell/D(v)$ and raw angular label $v$. At the inner material interface prescribe the original polar plane position $U(T+.60t,\phi)$ to order two; at the outer interface prescribe the actual radial collar $R(t)e^{i\phi}$ to the same order, with its true material speed. Pull these traces into $(x,v)$ by the smooth **planar inverse** from section 2. For example, if $A=[u_x,u_v]$, each first derivative solves $Aq_j=u^{\rm hard}_j$, and each second derivative solves
$$
 A q_{jk}=u^{\rm hard}_{jk}-u_{ab}q_j^a q_k^b .
$$
This retains the transverse component of $U_{rr}$. Equality of raw radial second derivatives without this change of coordinates would be false. Both end clocks have $x_t>0$, on the inner side by the choice of $\xi$, and on the outer side since the collar is transverse to its radius circle.

Here is one explicit extension for normalized $0\le t\le1$ with endpoint speeds rescaled to that interval. Write $b_j=x_t>0,\ c_j=x_{tt}/b_j$ at each end. Choose smooth disjoint cutoff functions $0\le\chi_i,\chi_o\le1$, with value one and derivative zero at their own endpoint and value strictly below one in the open interval. Put
$$
 x_t=\exp\{(1-\chi_i-\chi_o)\log b+
 \chi_i(\log b_i+c_i t)+\chi_o(\log b_o+c_o(t-1))\}.
$$
The positive $b(\phi)$ is the unique solution of $\int_0^1 x_tdt=1$, by strict monotonicity and the limits zero and infinity. For the angular map use $v=V(x,\phi)$. The endpoint lifts are $V_i(\phi)=\phi$ and $V_o(\phi)=(\arg u_e)^{-1}(\phi)$, with a consistent real lift. Interpolate them with a quintic cutoff flat to second order. Add the endpoint polynomials in signed distance $d_x=x-j$,
$V_{j,x}d_x+\tfrac12 V_{j,xx}d_x^2$, multiplied by cutoffs equal to one near the endpoint. The needed coefficients are $V_{j,x}=v_t/x_t$, $V_{j,xx}=(v_{tt}-V_{j,x}x_{tt})/x_t^2$. Choose both support widths so the supremum of the added angular derivative is below half the smaller positive endpoint angular derivative. The base interpolation is a convex combination of two positive circle derivatives. Then $x_t V_\phi|_x>0$ on the entire cylinder. This proves a genuine regular same-label $C^2$ seam with all six raw physical traces, including the hard material angular labels and clock speeds. These are parameters of the new source. The unaltered Enneper and outer disk images are recovered on their own sides, and their material traces are the ones just prescribed.

For a computed field $F=(u,Z)$ in either chart, use $G_{jk}=F_j\cdot F_k$, $b_{jk}=N\cdot F_{jk}$, $N=(F_1\times F_2)/|F_1\times F_2|$. The two real matrix conditions $\tau^{-1}G\pm b\succeq0$ are the full local curvature gate. The meridian bound in section 3 controls one space curve per angle and leaves this two-dimensional gate to be paid. Full designed lengths, both marked physical covectors for the change of angle, all three original Gram rows, all ordered normal-ball pairs and the actual Hausdorff distance and diameter of the whole shell remain in the qualification. No equality of all meridian lengths follows from positivity of their length. Numerical finite tensors obtained by sampling or quadrature have their own continuous representative and require independent transfer and seam errors.

## 5. A stationary closure eliminated by the full diameter and a tapered replacement

Keep $\tau=.068$. On the high axial ray $\sigma=0$, $P=(39/64,0,9/16)$, the initial unit tangent in its vertical plane is $(.28,.96)$. Its end drops by more than $4/3$ times the horizontal advance. The graph must therefore attain $\theta_*=-\arcsin(.8)$. Up to its first such point, the unit support vector $n=(.8,0,.6)$ has nonnegative dot product with the moving tangent (the graph has $-\pi/2<\theta<\pi/2$). With $|d\theta/ds|\le1/\tau$, integration through every intermediate angle gives
$$
 \max n\cdot F\ \ge\ n\cdot P+
 \tau\int_{\theta_*}^{\arcsin(.96)}(.8\cos\theta+.6\sin\theta)\,d\theta
 =.825+1.6\tau=.9338 .
$$
The stationary R855 **straight vertical** wall shifted to the new $R_b$ would contain, on the opposite side, the point with radius $1.051+q$, height $-.81+q$, $q=.070+.003\pi/2$. Its opposite support exceeds 1.3415. The same image would have diameter above 2.2753, in conflict with $D\le .068/.03$. This rules out the straight-wall version of the present bounded-space-curvature ray construction.

A different stationary input tapers inward. Put $a=.070,\ c=.0003,\ \theta_w=3\pi/4,\ r_0=1.051$. Measure turning angle downward from the outward horizontal. On $[0,\theta_w]$ and $[\theta_w,\pi]$ use
$$
 \frac{d s}{d\theta}=a+\frac{c}{\sqrt{\sin(\pi v)}},\qquad
 v=(\theta-\theta_{\rm left})/(\theta_{\rm right}-\theta_{\rm left}),
 \qquad (\rho_s,z_s)=(\cos\theta,-\sin\theta).
$$
Insert a straight wall at $\theta_w$. The two bend drops total $2a+e_z,\ 0\le e_z\le2\pi c$, because $\sin(\pi v)\ge2\min(v,1-v)$. Choose its length $L=(.36-2a-e_z)/\sin\theta_w>0$ to meet the same bottom $z=-.81$. Radius remains positive (every point is at radius at least $r_0-L-2\pi c> .73$); curvature tends to zero on approach to each open straight piece and flat disk. In arclength both joins have continuous tangents and curvature. Reflection across the axis gives a convex stationary body. Removing $a$ in the displayed radius of curvature defines its convex generating body; restoring $a$ gives its round parallel body, since at fixed normal its meridian is the generating meridian plus $a$ times the outward unit normal. Parallel radii on the circles of revolution also exceed $a$. This describes the full underlying stationary convex closure, before adding the registered bottom markers and replacing the upper disk by the moving material.

All points of this unmarked stationary body lie within distance $a+2\pi c$ of the convex hull of two horizontal disks of radii $r_0$ and $r_0-L/\sqrt2$, centered at heights $Z_b-a$ and $Z_b-a-L/\sqrt2$. This follows by integrating the two radius terms and the straight wall; the meridional error vector from the $c$ term has norm at most $2\pi c$. The hull is rotationally invariant. Its diameter is $2r_0$, since $0<L/\sqrt2<r_0$ and the cross-disk distance is at most $\sqrt{(2r_0-L/\sqrt2)^2+L^2/2}\le2r_0$. Allowing both endpoints of the marker deformation their full positional displacement $2.5\,10^{-5}$ gives
$$
 D_{\rm stationary}\ \le\ 2(1.051+.070+2\pi\cdot.0003+.000025)<2.246 .
$$
For an active point at actual cylindrical coordinates $(\rho,z)$ a mixed-pair upper bound is
$$
 a+2\pi c+.000025+
 \max_{j=0,1}\sqrt{(\rho+r_0-jL/\sqrt2)^2+
               (z-Z_b+a+jL/\sqrt2)^2}.
$$
It is valid for every azimuth and every phase. The cap/shoulder pairs, the active-active pairs, the mixed bound evaluated at every true active point, and both signs of the normal-ball inequalities still have to be checked. The taper removes the specific straight-wall witness; it does not prove a smooth closed shell of qualifying reach or an isometric flex. The registered three bottom markers remain in fixed world positions and retain their actual geometric identity tests.

### Every core–stationary ordered ball and its diameter contribution

Write $C=(57/64)^2$. For $s\le3/4$ on the actual Enneper disk, $z=s^2\cos(2\sigma)$ and
$$
 \rho^2+\tfrac43z^2=s^2(1+s^2/3)^2\le C .
$$
This remains true at all phases about the stationary axis. Every unit horizontal direction $e$ therefore gives $(e\cdot U-z)/\sqrt2\le\sqrt{7C/8}<.834$ on the core.

On the retained top annulus $\rho-z\ge1.05+.45$. On the two turns the contribution of the $a$ part to $\rho-z$ is $a(1+\sin\theta-\cos\theta)\ge0$, with the contributions from both partial integrals continuing the same primitive. The inclined straight wall contributes zero. The remaining arclength is at most $2\pi c$, so its projection on the unit vector $(e,-1)/\sqrt2$ in the stationary meridian is bounded in absolute value by $2\pi c$. At each such stationary point choose its own outward radial unit $e$. Its projection is at least $(1.05+.45)/\sqrt2-2\pi c>1.058$. The distance from this point to any rotated core point exceeds $.224$. The remaining bottom disk, including every displaced mark, has $z\le-.81+.000025$, while core height is at least $-9/16$. Its distance from the core exceeds $.2474$. Both lower distances exceed $2\tau=.136$. Thus all ordered core–stationary pairs obey both signed normal-ball inequalities for any choice of the two unit normals. The proof uses the new tapered profile.

There is also a direct diameter upper bound for these mixed pairs. For a hull disk of radius $R$ at height $-B$, completion of the square in $z$ gives
$$
 (\rho+R)^2+(z+B)^2\le
 (\sqrt C+R)^2+B^2+\frac{B^2}{1/3+4R/(3\sqrt C)} .
$$
Indeed $\rho\le\sqrt C-2z^2/(3\sqrt C)$ and $\rho^2\le C-4z^2/3$. The first hull disk uses $(R,B)=(1.051,.52)$. The second has $(R,B)=(1.051-u,.52+u)$ with $0\le u=L/\sqrt2\le .22$. At fixed $(\rho,z)$ its squared distance bound is a convex quadratic in $u$, so both true disk distances are bounded by testing $u=0,.22$ in the displayed bound. Adding $a+2\pi c+.000025$ after taking the square root gives an upper bound below $2.121$ for every core–stationary distance in every phase. The whole-stationary bound remains below $2.246$ and the core–core bound is at most $2\sqrt C$. The remaining diameter and signed-ball cases all involve the new moving shoulder or its deep collar.

## 6. Positive real continuation at arbitrarily small mother radii

The old binary64 finite-shift spline can have duplicate computed knots. The physical rim in R860 uses a specified positive continuation all the way from $R_e$ to $R_b$. Write $d=(R_b-R)/S$, $S=R_b/r_{\rm old}$, $\delta=1/512$, and read the three actual cut values $v,v_1,M$ from the original nine-scalar material record. Require $v>0$ and $M>0$, as well as the smallness gates in section 3. Here $M$ is the cut height integral, $v$ the geometric slope and $v_1$ its derivative with respect to mother distance $d$. The procedure refuses data that violate these hypotheses. Preserve the unshifted original slope as a real function
$$
 w(d)=d^5(256/d^2)^{H(d)}/32,\qquad 0<d\le\delta .
$$
All breakpoints in each leaf $[L/2,L]$ use the exact relative label $d/L$ and the original width $L/r_{\rm old}$. The constant $r_{\rm old}$ in this source is the binary64 literal for $.22$ read as a real rational. On each of the three original disjoint quintic ramps, $|H'|\le15r_{\rm old}/(8L^2)$, since the univariate quintic step has derivative at most $15/8$. Therefore
$$
 0<w(d)\le8d^3,\qquad |w'(d)|\le40d^2+15r_{\rm old}d\log(256/d^2).
$$
The first derivative extends continuously to zero at the rim. Both sides of adjacent leaves share the value and first derivative for the same $H=1/2$, $H'=0$.

Choose a dyadic $d_0\le\delta/16$ with $2(2d_0)^4<M/4$. Choose $h\le\delta/8$ with $h|v_1|<v/2$ and $h(v+h|v_1|)<M/4$. Let $S_5$ denote the monotone quintic step from zero to one, clamped outside its unit interval. Multiply $w$ by $\chi_d=1-S_5((d-d_0)/d_0)$ and denote the resulting full integral by $I_d$. Multiply $v+(d-\delta)v_1$ by $\chi_e=S_5((d-\delta+h)/h)$ on $[\delta-h,\delta]$, with zero extension to its left. Its integral is
$$
 I_e=h(v/2-hv_1/7).
$$
With $u=\max(0,(d-d_0)/(\delta-d_0))$, the new slope is
$$
 W(d)=\chi_dw(d)+\chi_e\{v+(d-\delta)v_1\}+A u^3(1-u)^2,\qquad
 A=\frac{60(M-I_d-I_e)}{\delta-d_0}>0 .
$$
Indeed $I_d\le2(2d_0)^4$, $I_e<M/4$ and the last basis has integral $(\delta-d_0)/60$. This gives the original real $w$ for every $d\le d_0$, strict positivity throughout the open collar, and the exact three cut conditions $\int_0^\delta W=M,\ W(\delta)=v,\ W'(\delta)=v_1$. The common world graph is
$$
 z(R)=Z_b-S\int_0^d W(s)\,ds,\qquad z_R=W(d),\qquad z_{RR}=-W'(d)/S.
$$
Its position and two radial derivatives at the seam are precisely those used in sections 2–4. At $R_b$ the zero slope and radial second derivative match the hard flat ring. The collar has identity distinct from the prior shifted binary spline. The original deeper evaluated samples retain their own scientific identities.

The accompanying directed consumer records $I_d$ as enclosures on the actual monotonicity subintervals, plus the entire omitted tail $[0,2L^4]$. For fixed $H\in[0,1]$, the source slope increases with $d$; for fixed $d$ it increases with $H$. Bounding the endpoints of each monotone $H$ interval therefore suffices in each finite radial quadrature cell. Dyadic upper and lower exponents use rational square-root intervals. The true normalization uses the exact $I_d$; its interval propagates to every predicted position and derivative, with both cut traces imposed as their proved identities. Refining the quadrature and exponent enclosures improves their accuracy without replacing this mathematical graph. The operator returns a conservative complete principal-curvature upper bound for this surface of revolution from $|W'|/S$ and $W/(R_b-S\delta)$. It does not substitute this one-region bound for curvature or ordered-ball tests on the entire moving and stationary shell.
