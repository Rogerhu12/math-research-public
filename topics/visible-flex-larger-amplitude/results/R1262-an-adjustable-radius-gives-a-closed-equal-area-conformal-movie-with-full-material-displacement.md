# R1262. A physical radius adjustment produces a closed equal-area conformal movie with the full material displacement

**Proved.** A unique smooth tube radius between $.2298$ and $.2302$ gives the R1258 space curves the same marked conformal modulus at every phase. After a spatial rescaling and a global material registration, the entire induced metric is $\mu_t g_0$, where $g_0$ is the true initial tube metric and $\int(\mu_t-1)dA_0=0$. The initial diameter is $<1.927$, all reaches exceed $.224$, the material displacement modulo Euclidean motions exceeds $.49$, and the unmarked images have positive quotient displacement. Both independent traceless metric equations hold everywhere. The unresolved scalar equation is $\mu_t=1$ pointwise. Its uniform smallness or convergence to one is not established.

## 1. One marked period on the whole closed torus

Use the arclength $s$, phase $0\le t\le t_1=\pi/2$, $s=\theta+(e/4)\sin4\theta$, $u=\theta-t/2$, $e=10^{-4}$, $B=2^{-128}$, $a=\sqrt{1-B^2}$, center curve $\Gamma_t$ and common periodic Bishop directors $E_1,E_2$ of R1258–59. Center each curve by its arclength average. Set $r_0=.23$, $e_v=(\cos v,\sin v)$ and $Z=E_1\cos v+E_2\sin v$. The physical tube $X_{r,t}=\Gamma_t+rZ$ has metric and material symmetry
$$
 G_{r,t}=h^2ds^2+r^2dv^2,\quad h=1-r\gamma_t(s)\cdot e_v,\qquad G(s,v)=(s+\pi/2,-v).
$$
Both coordinates have period $2\pi$. The glide $G$ acts in the world by a horizontal quarter-turn and vertical sign reversal. It reverses the orientation of the material torus and is an isometry of this metric. In true arclength $|\gamma_t|<2.001$. Throughout, $g_0=G_{r_0,0}$.

With normalized coordinate average on the square define
$$
 C(r,t)=\min_{x=s+\text{periodic}}\left\langle (r/h)x_s^2+(h/r)x_v^2\right\rangle .       \tag{1}
$$
Normalize the solution $x=s+\chi$ by $\langle\chi\rangle=0$. The Euler equation is the zero-divergence equation for this strictly positive diagonal matrix. Its bilinear form is coercive on the mean-zero periodic functions by Poincaré's inequality. The solution is unique there, and periodic elliptic regularity and differentiation of this same invertible linear equation give smooth spatial and parameter dependence on the compact radius interval below.

Orient by $ds\wedge dv$. The Hodge star takes $ds$ to $(r/h)dv$ and $dv$ to $-(h/r)ds$. The Euler equation gives $d(*dx)=0$. Uniqueness gives $G^*dx=dx$ and orientation reversal gives $G^*(*dx)=-*dx$. The glide fixes the longitudinal homology generator, so $*dx$ has zero longitudinal period. Its other period $P$ satisfies $(2\pi)^2 C=\int dx\wedge *dx=2\pi P$ by removing the two exact periodic parts and integrating the cohomology representatives. Define $dy=*dx/C$ and normalize its real lift $y=v+\xi$ by $\langle\xi\rangle=0$. Its periods are $0,2\pi$.

The marked map $\Xi_{r,t}=(x,y)$ is a diffeomorphism to the square deck torus. In local isothermal coordinates $dx+i*dx$ is a holomorphic differential, nontrivial by its real period. A zero of order $m\ge1$ gives the vector metrically dual to $dx$ index $-m$ by its local holomorphic derivative. Such zeros are isolated and therefore finite on the compact torus. Their total index is the Euler characteristic zero. Thus there are no zeros. The map is a local diffeomorphism and is a covering of degree one by its periods and orientation. The metric is now a positive multiple of $dx^2+C^2dy^2$. The centered real lifts satisfy
$$
 x(s+\pi/2,-v)=x(s,v)+\pi/2,\qquad y(s+\pi/2,-v)=-y(s,v).               \tag{2}
$$
Their differentials have the stated symmetries, and averaging their periodic parts fixes both additive constants.

## 2. A nondegenerate physical change of modulus at all phases

On $.229\le r\le.231$ one has $.537<h<1.463$. The trial $x=s$ and the $v$ average of $1/(1-r\gamma_t\cdot e_v)$, namely $(1-r^2|\gamma_t|^2)^{-1/2}$, give $C<1.14r$. At each $v$, $\langle x_s\rangle_s=1$ gives $\langle x_s^2/h\rangle_s\ge1/\langle h\rangle_s$. Averaging in $v$ and using $\langle h\rangle=1$ shows $\langle r x_s^2/h\rangle\ge r$. Consequently $\langle x_v^2/r^2\rangle<.14/.537$. Differentiation of the minimum eliminates all derivatives of its minimizer by the Euler equation. Cauchy–Schwarz now gives
$$
 C_r=\langle x_s^2/h^2-x_v^2/r^2\rangle
 \ge1/\langle h^2\rangle-.14/.537>.64,                               \tag{3}
$$
since $\langle h^2\rangle=1+\tfrac12 r^2\langle|\gamma_t|^2\rangle_s\le1+(2.001\cdot.231)^2/2$. Both competing terms in the derivative are controlled.

Compare a given phase with zero in the common real coordinate $u=\theta(s)-t/2$. The winding class of lifts in (1) is unchanged by this conversion. The length factor multiplying $du$ is
$$
 H_t(u,v)=1+e\cos(4u+2t)-r\,{\bf K}(u)\cdot e_v,\qquad
 {\bf K}=(T_u\cdot E_1,T_u\cdot E_2),\quad |{\bf K}|<2.001 .
$$
The energy coefficients with respect to $du\,dv$ are $r/H_t,H_t/r$. Only the displayed clock depends on phase, $H_t>.537$, and $|H_t-H_0|\le.0002$. At fixed radius the ratio of either coefficient at the two phases, in either order, is $<1.00038$. The same bounds hold for their minimized energies. In particular
$$
 |C(r_0,t)-C(r_0,0)|<.00038(1.14)(.23)<.000101 .
$$
Since $.64(.0002)>.000101$, (3) and the intermediate value theorem give a unique $r(t)\in(.2298,.2302)$ making $C(r(t),t)=C(r_0,0)$. Uniqueness is on the stated radius interval. Smooth dependence follows from (3), and $r(0)=r_0$.

## 3. The material map and the remaining scalar

Write $\Xi_t=\Xi_{r(t),t}$ and choose a smooth longitudinal translation $b(t)$ with $b(0)=0$ and endpoint as in §4. Set
$$
 \Phi_t=\Xi_t^{-1}\circ\big((x,y)\mapsto(x+b(t),y)\big)\circ\Xi_0,\qquad
 F_t=\ell(t) X_{r(t),t}\circ\Phi_t,\qquad \ell(t)=\sqrt{r_0/r(t)} .       \tag{4}
$$
All maps have their two physical periods. Composition gives a smooth family with a smooth inverse material registration. By (2) this registration intertwines the original and current quarter glides. The common marked period proves that the full pullback is a positive multiple $\mu_t g_0$ of the initial metric. The physical tube area before scaling is $4\pi^2r$ by direct integration of $rh$. Consequently the same world positions give
$$
 F_t^*e=\mu_t g_0,\qquad \mu_0=1,\qquad \int(\mu_t-1)dA_0=0.              \tag{5}
$$
The mixed entry in the original Bishop coordinates is zero everywhere. The longitudinal ratio $g_{ss}/h_0^2$ and transverse ratio $g_{vv}/r_0^2$ equal the same scalar. The last integral in (5) uses the true initial area form.

Explicitly, the scale $L_t(x,y)$ of the tube metric in its own $\Xi_t$ coordinates is $1/|dx_t|^2_{G_{r(t),t}}$ at the corresponding point, since the rectangular flat form is $dx^2+C^2dy^2$. Therefore
$$
 \mu_t(\Xi_0^{-1}(x,y))=\frac{r_0}{r(t)}\frac{L_t(x+b(t),y)}{L_0(x,y)}.    \tag{6}
$$
The relative operator error at each point is precisely $|\mu_t-1|$.

## 4. Four actual material positions and both Euclidean quotients

Take the true terminal point $P_1=(s,v)=(0,\pi)$. The map $v\mapsto y_0(0,v)$ is onto the circle since its lift is $v+\xi_0(0,v)$. Choose one $P_0=(0,v_*)$ with $y_0(P_0)=y_{t_1}(P_1)$ modulo $2\pi$. Set $b(t_1)=x_{t_1}(P_1)-x_0(P_0)$ modulo its period, and interpolate smoothly from zero using any real lift. The four fixed material labels $G^jP_0$ now map at the endpoint to $G^jP_1$ by (2), for $0\le j<4$. Their identity is fixed throughout the movie.

For the world orthogonal glide symmetry $U$, $\tfrac14\sum_{j=0}^3(-1)^jU^jp=p_z e_z$. Initially at $s=0$ the centered height is zero: the primitive of $a\cos2\theta(1+e\cos4\theta)$ has the same value at all four consecutive quarter stations and their centered heights alternate. The horizontal tangent length at the initial station is $B$, so every unit normal to the center curve has vertical component of magnitude at most $B$. Thus the norm of the initial alternating mark average is at most $r_0 B$, independently of the selected $v_*$. At terminal $s=0$ the centered height is $-a(1-e/3)/2$ by integration of $a\sin2\theta(1+e\cos4\theta)$ as in R1258. Here $u=-\pi/4$ and $(E_1)_z=V\sin[-(k/2)\operatorname{arsinh}(a\sin2u/B)]>0$. The true terminal mark at $v=\pi$ adds a negative vertical offset. Its alternating average after scaling has norm at least $\ell(t_1)a(1-e/3)/2$. Uniformly $\ell>.9995$, so
$$
 \delta_{\rm mat}\ge \ell(t_1)a(1-e/3)/2-r_0B>.49.
$$
For every individual rigid alignment this follows by subtracting the two alternating averages. Each translation cancels and rotations and reflections preserve the initial norm.

At each phase R1258 proves unique center foot throughout the radius-$.455$ open normal tube of the center curve, with strict focal regularity. The radius-$r$ side has an injective regular signed normal product for $|\sigma|<\min(r,.455-r)$: its points are $\Gamma_t+(r+\sigma)Z$, with $0<r+\sigma<.455$. This also covers all different-section pairs. Scaling multiplies distances and normal radii. The reach in (4) is thus $>.9995\min(.2298,.455-.2302)>.224$ throughout. The initial image is unchanged with $D_0<1.927$.

If $r(t_1)\ne r_0$, the two scaled solid tubes have distinct inscribed-ball radii $r_0$ and $\sqrt{r_0r(t_1)}$. Indeed the distance from an interior point to the unscaled boundary is exactly $r-d$ where $d$ is its distance to the center curve. The 1-Lipschitz property of center distance gives the lower bound, and the true normal ray out to radius $r$ attains it, with any normal at a center point. If $r(t_1)=r_0$, the scale is one and the two unmarked endpoint tubes have different center bending integrals as proved in R1258, with their centers recovered as the maximal boundary-distance loci. In both cases there is no Euclidean congruence. The quotient Hausdorff distance of these two compact images is positive by compactness after bounding translations.

The local factor (6) remains a physical metric error. Common modulus and total area do not control this function pointwise. Separately constructed exact strips have not been joined to these surfaces; a further deformation of the physical field is required for full common-metric convergence.
