# A continuous thick torus motion preserves material area and both principal curvatures

There is a closed $C^\infty$ torus at every time of a $C^2$-continuous motion with initial diameter $66/7$, reach at least $0.95$, and, at the same terminal time, rigid-motion-quotiented material displacement greater than $0.3D_0$ and different unmarked image. In one fixed material chart both signed principal curvature functions and the area form agree identically at all times. The mixed coefficient of the metric still changes.

## The directed hypothesis on the actual macroscopic carrier

Use the [regular closed centerline family and its full reach proof](R940-a-regular-changing-curvature-spine-gives-a-thick-torus-through-every-time-with-directed-material-and-image-displacements.md). Its spatial arclength $s$ is common to every axis. Put $l(s)=\int_0^s\kappa_0(\sigma)d\sigma$ and denote its period by $C$. As a curve on the unit sphere its tangent $T_h(l)$ has speed $\rho_h=C_h/C$, independent of $l$. It is smooth on the compact rectangle in $h,l$ with $h\in[0,7/10]$. In addition to the positive lower speed already proved, the [interval integral and its initial derivative](../scripts/r940_certify_that_the_regular_tangent_indicatrix_is_shorter_than_the_initial_one_over_the_complete_macroscopic_window.py) certify $\rho_0=1$ and $\rho_h<1$ for every $0<h\le7/10$. The 44 certified terminal time boxes partition that interval, including an initial one-sided derivative and endpoint test. All other assertions here concern this specified family.

Write $(T,N,B)$ for the positively oriented spherical Frenet frame and $g$ for signed spherical geodesic curvature. Spatial derivatives in $l$ satisfy $T_l=\rho N$ and $B_l=-\rho g N$. The function $g$ cannot vanish identically at any time. A great-circle tangent would put the whole unnormalized waveform in a fixed linear plane. Its first horizontal harmonics first force both horizontal normal coefficients to vanish, and its vertical second harmonic is nonzero throughout this interval. Consequently $\int g^2 dl$ is bounded below uniformly in time.

## A whole-period correction with an exact scalar root

Fix $k=4j+2$, $n=2\pi k/C$. Define
\[
 f=\cos(nl)-g(l){\int g(v)\cos(nv)\,dv\over\int g(v)^2\,dv},\qquad
 \eta=d f/n,\qquad T_d=\cos\eta\,T+\sin\eta\,B .
\]
The quarter symmetry is the orientation-reversing orthogonal transformation $Q$ of the carrier. Its action reverses the signs of $g$ and of the $B$ frame relative to $Q$. The first-octant mirror reversing the parameter also reverses the signs required in $f$ and $B$ relative to the transformed tangent. Thus $T_d$ obeys the same quarter and mirror conditions as $T$; in particular its tangent at the diagonal material marks is horizontal. All functions are periodic. Smoothness and integration by parts imply that the projection coefficient in $f$ is $O(n^{-m})$ for every fixed $m$, uniformly in time.

The actual spherical speed is
\[
 v(d,l)=\sqrt{\rho^2(\cos\eta-g\sin\eta)^2+d^2(f_l/n)^2}.
\]
For all sufficiently large fixed $k$ it is uniformly positive on $0\le d\le2$. The total length $I_h(d)=\int_0^C v(d,l)dl$ has $I'_h(0)=-\rho\int gf\,dl/n=0$. It is uniformly strictly convex for these $d$. Indeed put $a=\rho(\cos\eta-g\sin\eta)$ and $b=f_l/n$. Differentiating the norm of $(a,db)$ gives
\[
 v_{dd}={b^2(a-da_d)^2\over v^3}-{a^2\over v}(f/n)^2 .
\]
Here $a-da_d=\rho(1+O(n^{-2}))$, $v$ is bounded above uniformly and $\int b^2dl\to C/2$. The integrated negative term is $O(n^{-2})$. Also $I_h(2)\ge2\int |b|dl\to4C/\pi>C$. Therefore there is exactly one $d=d_k(h)\in[0,2]$ with $I_h(d)=C$, with $d_k(0)=0$. The selected root is continuous in $h$, including the initial endpoint. This construction does not divide by a vanishing tangent derivative.

Reparametrize $T_d$ by its cumulative spherical length $A(l)=\int_0^lv(d,v')dv'$. Uniformly in $h,d,l$,
\[
 v(d,l)=\sqrt{\rho^2+d^2\sin^2(nl)}+O(n^{-1}).
\]
The displayed periodic leading function has an oscillatory primitive, after subtracting its period average, bounded by $O(n^{-1})$. At the selected root $A(C)=C$, so that average equals $1+O(n^{-1})$. Hence $\|A-\mathrm{id}\|_\infty=O(n^{-1})$ and the same holds for its inverse. The true unit spherical speed tangent $\widehat T_h(l)=T_d(A^{-1}(l))$ converges uniformly to $T_h(l)$, over all time. The integrated real axis has tangent $\widehat T_h(l(s))$ and curvature exactly $\kappa_0(s)$ at every point. The quarter rule closes its position and the mirrors fix its center. Its sup position error against the regular carrier is $O(n^{-1})$. For each sufficiently large fixed $k$, the resulting spatial curves and all their spatial derivatives depend continuously on $h$.

## Thick whole tubes and the material labels

The curvature radius of every corrected centerline is $1/\|\kappa_0\|_\infty>2.19$. Any double-critical pair on it has shorter arclength distance at least $\pi/\|\kappa_0\|_\infty$. This follows by closing either arc by its common normal chord; a self-intersection obeys the same bound by closing its arc at the repeated point. These arclength distances are identical on the original and corrected axes. If their position error is at most $e$, the old reach $1.95$ and the reach–arclength bound imply that the old chord for these labels is at least $3.90$. A shorter chord would force an arclength distance at most $1.95\pi$. Thus the corrected centerline reach is at least $\min(1/\|\kappa_0\|_\infty,1.95-e)$. This already exceeds $1+(66/7)/10$ for $e<1/140$.

The sharper assertion $\operatorname{reach}\ge1.95$ on the axis also follows for every sufficiently large $k$. Otherwise choose a sequence of violating double-critical or repeated pairs. Their positive arclength separation, the common time interval and the two compact material circles give a subsequential limit away from the diagonal. Uniform convergence of both position and unit tangent makes the limit a repeated or double-critical old pair with chord at most $3.90$. The original directed certificate strictly excluded all such pairs at all times. The unit normal circles therefore sweep an embedded closed surface with reach at least $0.95$. The initial axis and tube are exactly the original ones at each $k$.

Use the actual periodic Frenet material coordinates
\[
 X_h(s,u)=\widehat\Gamma_h(s)+\widehat N_h(s)\cos u+\widehat B_h(s)\sin u .
\]
The two symmetric center marks have terminal chord greater than $9.9278783488-O(n^{-1})$ and exact initial chord $4$. At each such foot $T$ is horizontal and perpendicular to the radial direction of that chord. At the opposite foot the entire Frenet frame is related by $Q^2$. The two full surface marks at the same fixed $u$ consequently have signed radial chord equal to the center chord plus a sinusoid in $u$ of amplitude at most two. Both center chords exceed two; the signed expression is also the actual chord length with consistent sign. Its terminal minus initial sinusoid has zero mean, giving a single fixed choice of $u$ whose chord gain is at least the center gain. Halving the gain exceeds $0.3D_0$ for sufficiently large $k$. The terminal image diameter is at least the terminal center chord plus two, also exceeding $D_0$ with strict margin.

Finally put $A=1-\kappa_0(s)\cos u>0$. The exact first form and outward-normal signed principal curvatures (with $\mathrm{II}=N_{\rm out}\cdot X_{ij}$) are
\[
 g_h=A^2ds^2+(du+\tau_h(s)ds)^2,\quad dA=A\,ds\,du,\quad
 k_1=-1,\quad k_2={\kappa_0(s)\cos u\over A}.
\]
The only remaining coefficient in these formulas is the real material torsion $\tau_h$. Keeping these nonconstant signed mean curvatures as an extra constraint would obstruct a continuous noncongruent exact common-metric family: the Lawson–Tribuzy theorem allows at most two congruence classes for a fixed smooth metric and a prescribed nonconstant mean curvature on a compact oriented surface. The problem permits mean curvature to change, and the [actual all-surface optimization](../notes/2026-12-08-six-accepted-physical-and-material-updates-reduce-the-full-relative-spectrum-on-the-regular-torus.md) frees all three world coordinates. [Lawson and Tribuzy, JDG 16 (1981), 179–183](https://doi.org/10.4310/jdg/1214436095).

## Finite parameters evaluated separately

The [finite-frequency physical calculation](../scripts/r940_preserve_the_entire_spine_curvature_by_regular_spherical_tangent_corrugations_and_recover_the_real_closed_tubes.py) evaluated $k=2,6,10,14,22,34,50$ on two independent spatial/time layouts, and saved the full physical two-jets. On the $1120/8192/57$ layout the observed $k=6$ root has terminal $d=0.4725700943$, marked lower bound $3.73382286$, diameter $12.68695339$, weakest remote-axis screen $1.98357707$, and total fixed-label pair-log peak $5.69808181$. The $k=10$ values of the last metric statistic and marked lower bound are $7.55316432$ and $3.09675236$. The analytic large-$k$ proof supplies no numerical cutoff for these particular integer frequencies; their sampled curvature, closure and geometric screens remain scoped to their actual grids. No fixed large frequency is asserted to reach one ppm in these round fibers.

Native run $47973335223$. Directed turning job $147164587023$, artifact $16129071809$, 1,006 bytes, SHA-256 `9b5373469f753c505e8b63459227de795e4fd8764c4cac38adf3ac34de498c30`. Physical job $147164587047$, artifact $16127634737$, 81,395,834 bytes, SHA-256 `62cc263c12d4e75104bfccac7e53893b35e0ae2e350b6e73a8b0dd272daf8f55`.
