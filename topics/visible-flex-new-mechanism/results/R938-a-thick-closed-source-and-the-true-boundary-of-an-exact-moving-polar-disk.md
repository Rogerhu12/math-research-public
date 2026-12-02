# R938. An explicit polar disk and the true closed source for a two-sided cap problem

**Proved.** There is a new connected closed initial sphere with reach at least $.235$ and diameter $2\le D<2.29$. It uses the physical anisotropic ring of [the Cauchy source](../scripts/r938_cauchy_from_an_actual_anisotropic_initial_metric.py) and a different physical deep cap. Its waist-normal geodesics reach the whole boundary of an exactly spherical material polar disk without a caustic. The actual material arrival times, endpoint labels and transverse directions are given below. The entire polar disk has a one-parameter family of noncongruent exact isometric embeddings, a disjoint signed normal tube of thickness $.235$, and nonzero normal curvature at its boundary. These give explicit data to match against the evolving outer collar.

This is one actual initial metric; it agrees with the preceding anisotropic metric on its waist and ring, but its deeper metric is different. The outer waist and the inner disk have not been matched on a full noncircular cap. The claimed reach for the initial closed sphere and the normal tube of the isolated moving disk do not establish reach or isometry of such a completion.

## The initial ring and the smooth rotational mantle

Use $h=.01,\ d_0=.0005,\ l=.47,\ B=.018,\ R=.235,\ m=1-R$, and $b(z)=B\sin^4(\pi z/l)$. On each side keep the waist cylinder and common straight collar to height $h+d_0$. The auxiliary ring's normal-angle support is
$$
H(\phi,z)=m+.35b(z)w(\phi),\qquad w=.02+.98\cos^{96}\phi.
$$
Use its outward $R$-parallel as the actual ring. Write $q=(1+H_z^2)^{-1/2}$, $\rho=H+H_{\phi\phi}$, $C=1-RH_{zz}q^3$ and
$$
P=\rho+Rq+Rq^3H_{z\phi}^2/C .
$$
Here $C$ is the derivative of the physical height $Z=z-RH_zq$ in $z$, and $P$ is the curvature radius at fixed $Z$. The [signed-support proof](R938-an-area-preserving-anisotropic-flare-with-a-global-normal-tube.md) applies: $\rho\ge m-.35B\cdot96>.16$ and the positive part of $H_{zz}$ is $<1.13<1/(2R)$. Use $T=R+a$ for every signed physical offset $|a|<R$. The resulting parallels fill one common height slab, are embedded and strictly nested in every horizontal section. The end circle has radius one and vertical transverse tangent; its meridional second derivative vanishes at both ends. The initial physical ring is contained in the ball of radius $\sqrt{1.0063^2+.4805^2}<1.12$.

Put $d=.55$ for the polar disk, $d_*=.551$ and $r_f=.24$. For the rotational mantle and polar disk take arclength $v$ increasing from the pole towards the equator. If $\beta$ is the tangent angle below the horizontal, the radial and downward derivatives are $\cos\beta,\sin\beta$. Before smoothing use $\beta(v)=v$ up through $d_*$, then the constant $d_*$ for length $S$, then derivative $1/r_f$ until $\beta=\pi/2$, then constant $\pi/2$. Extend $\beta(v)=v$ towards negative $v$. The ideal straight length that gives unit equatorial radius is
$$
S_*=(1-r_f)(1-\sin d_*)/\cos d_* \in(.41,.44).
$$
Make this prescription smooth as follows. Convolve $\beta$ in its arclength variable with an even nonnegative smooth integral-one mollifier supported on $[-\epsilon,\epsilon]$, $\epsilon=10^{-5}$, for example the normalization of $e^{-1/(1-(v/\epsilon)^2)}$ on that open interval. End at $v_e=d_*+S+r_f(\pi/2-d_*)+\epsilon$. In the straight plateau the extra length obtained by increasing $S$ is exactly its increment times $\cos d_*$ in the radial integral, since the two smoothed ramps translate independently. Convolution changes $\beta$ by at most $\epsilon/r_f$. The radial integral at $S_*$ changes by less than $(1+1.3/r_f)\epsilon<7\epsilon$, including the added end length. Consequently a unique $S$ within $9\epsilon$ of $S_*$ gives radius exactly one. The sphere is unchanged through $v=d$ and on an open collar beyond it. The smoothed meridional curvature stays in $[0,1/r_f]$ and is zero at the equator. Place the equator at height $h+d_0+l$ and reflect the construction on the lower side.

The ideal spherical piece lies on a unit sphere whose center is at height less than $.07$; the ideal pole height is less than $1.061$, by the sum $h+d_0+l+1-\cos d_*+S_*\sin d_*+r_f\cos d_*$. The intervening straight segment stays between its two endpoints in Euclidean norm. The ideal outer arc lies within distance $r_f$ of the meridian point $(1-r_f,.4805)$, hence has norm $<1.14$. All positions of the smoothed meridian differ from points of this ideal one by less than $40\epsilon$ after placing the equator: the angle error contributes at most $1.3\epsilon/r_f$ to the integrated unit velocity, the two endpoint-length changes contribute at most $10\epsilon$, and the same bounds cover vertical translation. Thus the closed initial sphere has $D<2.29$.

The meridional principal curvature does not exceed $1/r_f$. The circumferential radius of curvature is $p/\sin\beta$, where $p$ denotes the radius of the parallel. It is one on the spherical patch; beyond it $p>\sin(.55)>.52>r_f$. The deep cap reflected across its equator therefore bounds a convex rotational lens with both principal curvatures at most $1/r_f$. Its signed parallels for $|a|<R<r_f$ are embedded and nested. This can also be seen on the generating meridian: the offset tangent is multiplied by $1+a\kappa>0$ in the outward parallel convention, and the circular radius remains positive off the smooth pole. Equatorial heights do not change. These parallels join the ring parallels in their corresponding slab, and opposite caps are disjoint. The nearest-footpoint argument of the signed-support proof gives reach at least $R$. Since the waist endpoints already have distance two, $D\ge2$. The original oval belt amplitude witnesses would still apply if the whole noncircular motion were completed with the specified belt and reach.

## The real initial fan across the full ring

Write $n=(\cos\phi,\sin\phi,0)$, $T=n'$ and $D_1=q(H_z n+e_z)$. If the ray velocity is $\sin\alpha\,T+\cos\alpha\,D_1$, its initial conditions at the start of the ring are $\phi=u,z=0,\alpha=0$, with $u$ the waist arclength angle. In true physical ray arclength $r$ the exact system is
$$
\phi'=\frac{\sin\alpha-H_{z\phi}q\cos\alpha/C}{P},\qquad
z'=\frac{q\cos\alpha+Rq^3H_{z\phi}\phi'}{C},\qquad
\alpha'=-H_zq\phi' .
$$
The fixed-height tangent coefficient is $P\phi'+(H_{z\phi}/C)Z'$, and $Z'=q\cos\alpha$. Taking the covariant derivative of the displayed unit velocity gives the equation for $\alpha$, since $T'=-n\phi'$. On the auxiliary ring the second form in $(\phi,z)$ is diagonal with entries $-\rho q,H_{zz}q$, and the $R$-parallel area multiplier is $PC/\rho$. The physical Gaussian curvature is therefore
$$
K=-H_{zz}q^4/(PC).
$$
All these statements concern the actual offset positions.

For details of the uniform bounds, $\max |b'|=(3\sqrt3/4)B\pi/l<.157$ and $\max |w'|=.98\sqrt{96}(95/96)^{95/2}<5.9$. Thus $|H_z|<.056$, $|H_{z\phi}|<.34$, $C>.734$, $P>.394$. It follows that $|\phi'|\le2.54|\alpha|+1.18$ and $|\alpha'|\le .143|\alpha|+.067$. Up to arclength $.55$ or exit, Gronwall gives $|\alpha|<.039$, so $Z'>.997$. The far seam is reached at an actual label-dependent time $r_e$ satisfying $.47<r_e<.472$; strictness on the left follows since $H_z$ is nonzero on open height intervals. Also
$$
q\cos\alpha+Rq^3H_{z\phi}\phi'>.89 .
$$
The integral of **each** of the positive and negative parts of $.35b''$ over $[0,l]$ is $2(.35)\max|b'|<.111$. Changing variables in $K\,dr$ using the equation for $z'$ now gives $\int K_+dr,\int K_-dr<.111/(.394\cdot.89)<.317$.

Let $j$ denote the signed transverse Jacobi length of the waist-normal fan. Its initial conditions are $j=1,j'=0$, and $j''=-Kj$. Until any first zero, its Volterra equation bounds $\sup j\le1+.472(.317)\sup j$, so $\sup j<1.177$. It follows that $j>1-.472(.317)(1.177)>.823$ and $j'_e>-.374$. This rules out a ring caustic. Each constant-$Z$ slice meets the rays transversely, with an orientation-preserving local angular hit map. Its degree is one by continuously varying $Z$ from zero, so it is a global circle diffeomorphism.

## Through the mantle and up to the actual polar circle

Use mantle meridian arclength $s$ directed inward and its radius function $p(s)$. At the equator $p(0)=1$, $p'(0)=0$. The conserved Clairaut quantity is $c=\sin\alpha_e$, hence $|c|<.04$. The ray reaches all parallels down to $p_d=\sin d$ transversely. Its physical arclength and angular advance after the equator are respectively
$$
\int \frac{ds}{\sqrt{1-c^2/p^2}},\qquad
\int \frac{c\,ds}{p^2\sqrt{1-c^2/p^2}} .
$$
The normal component of the rotational Killing field along this geodesic is a positive Jacobi solution $j_1=\sqrt{p^2-c^2}$. At the equator $j_1(0)=\sqrt{1-c^2}$ and $j_1'(0)=0$. Reduction of order gives
$$
j=j_1\left[\frac{j_e}{j_1(0)}+j'_e j_1(0)\int\frac{ds}{p^2(1-c^2/p^2)^{3/2}}\right].
$$
For the ideal mantle the $\int ds/p^2$ contribution of the straight section is $(1/\sin d_*-1/p_{\rm join})/\cos d_*<.94$, where $p_{\rm join}=1-r_f(1-\sin d_*)>.88$. The outer turning section contributes at most $r_f(\pi/2-d_*)/.88^2<.32$, and the short remaining sphere contributes less than $.004$. For the smoothed mantle the change is less than $.02$: the integrand changes by at most $2(40\epsilon)/.52^3$ on common arclength, of length less than $.8$, and the end-length changes contribute at most $10\epsilon/.52^2$. Since $|c|<.04$ and $p\ge\sin d>.52$, the entire displayed integral is $<1.35$. The bracket is therefore greater than $.823-.374(1.35)>0$. Every mantle latitude has a degree-one transverse local circle diffeomorphism as its ray hit map. This proves that the source fan through the true polar boundary is globally single-sheeted.

## A noncongruent polar disk with the same full metric

Let $\eta\in[1/2,1]$. In spherical latitude and longitude $(v,\varphi)$ define
$$
Z_\eta(v)=\int_0^v\sqrt{1-\eta^2\sin^2 x}\,dx,\qquad
Y_\eta(v,\varphi)=(\eta\cos v\cos(\varphi/\eta),
                    \eta\cos v\sin(\varphi/\eta), Z_\eta(v)).
$$
The scalar products of the two displayed first derivatives give exactly $dv^2+\cos^2v\,d\varphi^2$. Restrict to the closed disk $\cos v\cos\varphi\ge\cos d$, in the longitude chart centered at zero. The true polar chart is
$$
v=\arcsin(\sin r\sin\theta),\qquad
\varphi=\operatorname{atan2}(\sin r\cos\theta,\cos r),\qquad 0\le r\le d.
$$
Write the resulting embedding as $P_\eta(r,\theta)$. Its exact metric is $dr^2+\sin^2r\,d\theta^2$, with a smooth center in the nonsingular $(v,\varphi)$ chart. The two principal curvature magnitudes are $Z_\eta'/(\eta\cos v)$ and $\eta\cos v/Z_\eta'$, both between $.42$ and $2.35$ on the disk. The marked center curvatures are $1/\eta,\eta$; for $\eta\ne1$ the image is not a piece of a Euclidean unit sphere. At the boundary one has $|n\cdot P_{\theta\theta}|\ge .42\sin^2 d>.114$.

Its signed normal offsets for $|a|<R$ have revolution radius $\eta\cos v+aZ_\eta'>.19$, height $Z_\eta(v)+a\eta\sin v$ of strictly positive $v$-derivative, and actual azimuth $\varphi/\eta$ with total span at most $2.2<2\pi$. At fixed height the derivative of that radius in $a$ is $1/Z_\eta'>0$. To compare two members at a common height, note the signed upper and lower height endpoints of the extended strip $|v|\le d$ vary monotonically in $a$; whenever two members attain that height, the intermediate members do also. Restricting the resulting injective normal parametrization to the polar disk preserves injectivity. This is the stated normal tube of the moving patch, not a global tube for any as-yet unconstructed complement.

## The position and derivative matching problem

From the ring IVP and mantle quadratures let $r_{\rm hit}(u)$ be the actual accumulated source arclength from the ring entrance, $\theta_{\rm hit}(u)$ the true spherical boundary label and $c(u)$ the Clairaut quantity. Use the rotational identification of the undeformed polar patch with the initial spatial cap. At a new shape time one may vary $\eta$, the intrinsic disk phase, and a single rigid placement. After these choices, the required spatial traces of the outer shot on the material boundary are
$$
X=P_\eta(d,\theta_{\rm hit}),\qquad
V=-\sqrt{1-c^2/p_d^2}\,\partial_rP_\eta(d,\theta_{\rm hit})
       +(c/p_d^2)\,\partial_\theta P_\eta(d,\theta_{\rm hit}),
\qquad r=r_{\rm hit}(u).
$$
The formula includes the actual oblique arrival. A constant arrival time or a purely radial incoming tangent would impose different material conditions. If smooth exact isometries on the two sides satisfy these position and unit-velocity traces with the same chart orientation, differentiation along the boundary gives the full first jets and the boundary-tangent second-form coefficients $II(T,T)$ and $II(T,N)$. Here $T,N$ are the same unit material tangent and conormal on both sides; using the opposite sign for the surface normal on both sides changes no conclusion. The Gauss equation determines the last coefficient from these and the common $K$, because $II(T,T)$ of the polar disk is bounded away from zero. The two-jets consequently agree and the gluing is $C^2$. Solving the stated nonlinear trace conditions, maintaining the whole closed reach, and obtaining the fixed-metric noncircular motion remain open.

## Conditional macroscopic budget for this new initial diameter

If a closed continuation actually solves the preceding boundary problem and retains the original marked oval belt, its material chord witnesses remain the same physical chords. With the inherited $1.188<c<1.195$, terminal half-axes $.24+c$ and $.24+.035c$, the circle-to-short-axis pair gives
$$
\delta_{\rm mat}\ge1-.24-.035(1.195)=.718175>.3(2.29).
$$
The terminal long-axis diameter and the initial diameter give, for every rigid registration of the entire images,
$$
\delta_E\ge(.24+c)-D/2>.24+1.188-1.145=.283.
$$
Thus these conditional bounds are $\delta_{\rm mat}/D>.3136$ and $\delta_E/D>.12358$ for the **new** initial diameter, while a maintained normal tube $.235$ would exceed $.1D<.229$. They do not assert that the required whole cap matching or its all-time normal tube has been constructed.


## A larger exact polar input range, down to eta=.36

The preceding disk formula and normal-tube argument extend to the fixed interval $.36\le\eta\le1$, without changing the source metric, the material disk, or its true boundary labels. This is a new choice of input for the unsolved matching problem; it is not a claim that the larger disk motions already match the outer waist.

Set $W(v)=\sqrt{1-\eta^2\sin^2v}$. On $|v|\le d=.55$, $W\ge\cos d>0$. The same direct differentiation gives $Y_\eta^*e=dv^2+\cos^2v\,d\varphi^2$ and full rank throughout the nonsingular longitude chart. The true disk has $|\varphi|\le d$; hence its spatial azimuth has total span
$$
2d/\eta\le1.1/.36<\pi .
$$
Height is strictly increasing in $v$, and the positive revolution radius with this single-valued azimuth gives an embedding. All derivatives depend smoothly on the fixed parameter interval.

The two principal curvature magnitudes obey
$$
\frac{W}{\eta\cos v}\le\frac1{.36\cos(.55)}<3.27,\qquad
.36\cos(.55)\le\frac{\eta\cos v}{W}\le1 .
$$
Thus both are positive, the lower bound is greater than $.30$, and no focal point occurs at signed distance $|a|<R=.235$.

For global injectivity of the actual signed normal map, its meridian radius and height are
$$
P(v,a)=\eta\cos v+aW(v),\qquad
Z(v,a)=\int_0^v W(x)\,dx+a\eta\sin v .
$$
They satisfy
$$
P>.36\cos(.55)-.235>.071,\qquad
Z_v=W+a\eta\cos v
 =W\left(1+a\frac{\eta\cos v}{W}\right)>0.
$$
At a fixed attainable height,
$$
\left.\frac{\partial P}{\partial a}\right|_Z
 =W-\frac{P_v\,\eta\sin v}{Z_v}
 =W+\frac{\eta^2\sin^2v}{W}=\frac1W>0.
$$
First extend over the full strip $|v|\le d$ with the same longitude interval. At height $Z_0$, the admissible signed offsets are the interval cut out by
$|Z_0|\le \int_0^dW(x)\,dx+a\eta\sin d$, intersected with $(-R,R)$.
Consequently two offsets attaining the same height can be compared through all intermediate offsets, and strict increase of $P$ makes them unequal unless the offsets are identical.
At a common offset, strict increase of $Z$ then fixes $v$; the azimuth interval of width less than $\pi$ fixes $\varphi$.
The signed normal map is globally injective and nonsingular on this strip, and remains so after restriction to the true material disk.

The boundary normal second form still has magnitude at least $.30\sin^2d>0$ on its angular tangent; hence the position/velocity matching implication for the two-jets is unchanged. The center has curvature pair $(\eta,1/\eta)$, so any $\eta\ne1$ gives a patch not congruent to the initial unit-sphere patch.

This is an injective signed normal tube of an isolated patch with boundary. It is not a nearest-point reach statement for an unconstructed closed complement. The uniform closed reach, full three-component metric matching, and all-time connection to the prescribed macroscopic waist remain to be proved or computed.
