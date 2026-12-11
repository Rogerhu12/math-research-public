# A macroscopic ellipse clock and a quadratic transfer that acts on every noncircular convex cylinder

**Status.** Proved. A quarter material slide on a true ellipse of semiaxes $5/2$ and $27/20$ forces full rigid-motion material discrepancy at least $1.15$. A thick closed geometric reference with real image change can retain the entire elliptical cylindrical belt, two smooth full-circumference regions with prescribed nonconstant rotational metric, and two marked polar receivers. The mixed second form at the far end of either prescribed region has a calculable nonzero quadratic term for every nonzero compact radial pulse. The crowns between these regions and the polar receivers still need to carry that same material circle symmetry on a quantitative closed surface.

## A closed physical reference with a strict margin

Let $E$ denote the filled horizontal ellipse, $\gamma$ its arclength parametrized boundary, and $q$ arclength divided by its mean radius $\rho_0=\mathrm{length}(\gamma)/(2\pi)$. Start with the vertical cylinder over $\gamma$ on $|z|\le .12$. At $q=0,\pi$ the two endpoints of the major axis are distance $5$ apart. At $q=\pi/2,3\pi/2$ they are distance $2.7$ apart by the quadrant symmetries. After the quarter material shift, even with an arbitrary subsequent ambient rigid motion, the maximum material displacement of this pair is at least $(5-2.7)/2=1.15$ by the triangle inequality.

For a geometric completion take the closed planar erosion $E\ominus B_{.61}$, its product with $[-1.02,1.02]$, and add the closed spatial ball of radius $.61$. The smooth ellipse has minimum curvature radius $b^2/a=.729>.61$. Its planar support minus $.61$ still has positive radius of curvature, so its outward parallel by $.61$ recovers the given ellipse exactly. This body has the true elliptical cylinder on $|z|<1.02$, and horizontal top and bottom regions each containing a disk of radius $b-.61=.74$. Its radius is at most $\sqrt{(2.5-.61)^2+1.02^2}+.61<2.76$. The planar erosion is inside the radius-$1.89$ disk because its sum with $B_{.61}$ lies in $E\subset B_{2.5}$.

The outer parallel of this convex product admits the same relative smoothing as R1781, fixing smaller open cylindrical and flat polar patches. For detail, smooth its convex distance function in a thin annulus about level $.61$ by a positive convolution. There $|\nabla d|=1$ and the gradients converge uniformly; the Hessian bounds of the convex distance are $0\le D^2d\le I/d$ in the weak sense. The nearby smooth level surfaces have principal curvatures between $0$ and $1/(.61-o(1))$. A relative cutoff in the already smooth protected collar causes an arbitrarily small $C^2$ error. The unsmoothed convex core contains a ball of radius $.74$ about the origin and every normal to its parallel has support at least $.74+.61$. Thus the resulting smooth closed reference and sufficiently small $C^2$ perturbations have support $>.58$ and absolute curvatures $<1/.58$. Radial projection of each normal parallel of signed distance $|d|<.58$ is a local diffeomorphism of a compact sphere of degree one. Each parallel meets each ray once and its radius increases strictly with $d$, since the derivative there is the reciprocal of the positive normal-ray cosine. This proves whole reach at least $.58$. The strict radius bound gives $D_0<5.52$ and $.2D_0<1.104$.

Keep round flat collars at radius $.24$ at opposite poles. Place four arbitrarily small spatial-$C^2$ features with distinct exponents $2+\alpha_i$, $0<\alpha_i<1$, at four affinely independent points inside the two protected disks. Smooth cutoffs leave the four distinct pointwise Hölder orders of the second fundamental form confined to the four centers. On the central annulus slide the material coordinate by $\alpha$ and rotate the resulting position about the vertical axis by $-\alpha$. Continue the annular angular coordinate as the ordinary spatial azimuth on the round collars, and fix the two receiver disks pointwise. This gives a strong spatial-$C^2$ movie. The whole geometry stays uniformly close in $C^2$ to the rotated smooth reference for sufficiently small features. A congruence between the two images must fix all four centers by their distinct orders and hence is the identity. The waist section in the plane $z=0$ is the actual ellipse, which turns through a quarter turn at the selected phase. Its quarter-turned image differs from its initial image. The comparison of the two opposite material marks is unaffected by the receiver size.

## Exact development through a compact pulse in the common metric

Take any strictly convex analytic closed planar curve parametrized by arclength $\ell=\rho_0q$. Use the outward convention $S=dN$. Denote the entries of the second form in the orthonormal meridian and angular frame by $a,b,c$, with $c_0(\ell)>0$ the initial curvature of the plane curve and $w=1/c_0$. For a fixed finite interval $[0,T]$ take a smooth real test function $p$ supported in $(0,T)$ and put
$$
\rho(s)=\rho_0(1+\varepsilon p(s)),\qquad
k=\rho'/\rho,\qquad K=-\rho''/\rho .
$$
The initial cylinder supplies $b(0)=0,c(0)=c_0$. As long as $c>0$, the Gauss and both Codazzi equations for $ds^2+\rho^2dq^2$ are precisely
$$
a=(K+b^2)/c,\qquad b_s=a_q/\rho-2kb,\qquad
c_s=b_q/\rho+k(a-c).
$$
These equations admit an actual solution through the whole prescribed finite interval for sufficiently small $|\varepsilon|$, analytic in the angular variable and smooth in $s$. To see the finite-interval qualification, set $\varepsilon=\delta^2$, $b=\delta B$, $c=c_0+D$. Then $a=\delta^2 A$ where $A=[-p''/(1+\delta^2p)+B^2]/(c_0+D)$. In the time variable $s/T$ the equations are
$$
B_{s/T}=T\delta A_q/\rho-2TkB,\qquad
D_{s/T}=T\delta B_q/\rho+Tk(\delta^2 A-c_0-D).
$$
On a sufficiently narrow complex $q$ strip, $c_0$ is bounded away from zero. On a fixed ball about zero in the periodic analytic sup norm the algebraic operations and their first derivatives are bounded, and one angular derivative costs at most the reciprocal of the loss of strip width by Cauchy's formula. Both the initial forcing and the Lipschitz bound on the vector field therefore have a factor $T|\delta|$ on this ball, with constants depending on the fixed function $p$, its first two derivatives and the strip. The abstract Cauchy–Kowalevski theorem in a decreasing strip scale, with real continuous time dependence, gives existence on $0\le s/T\le1$ by decreasing $|\delta|$. Equivalently apply the theorem after rescaling time by $T|\delta|$; its continuity hypothesis in time remains uniform in the estimates. The Picard approximants on a smaller strip are holomorphic in sufficiently small complex $\delta$, with uniform convergence. Uniqueness sends $(\delta,B,D)$ to $(-\delta,-B,D)$; thus the original $(b,c)$ have convergent expansions in $\varepsilon$. This argument does not give a fixed numerical lower bound on the admissible pulse amplitude. [L. Nirenberg, *An abstract form of the nonlinear Cauchy–Kowalewski theorem*, J. Differential Geometry 6 (1972)](https://doi.org/10.4310/jdg/1214430643).

Develop the orthonormal frames and positions from their true initial values by the meridian Gauss–Weingarten equations. The initial data are periodic, so uniqueness of that ordinary differential equation gives periodic positions and frames for every $s$. Gauss–Codazzi propagates their angular differential equations and gives exactly the stated metric, not an averaged one. On any fixed finite band the developed positions and all their first two spatial derivatives converge to the vertical cylinder as $\varepsilon\to0$. In the elliptical reference one may take, for example, $T=1/4$ beyond each end of the $|z|\le.12$ waist, continuing the solution a little farther through the flat exit. These regions lie strictly inside the protected reference cylinder. Interpolate the $C^2$-small positional difference to zero on slightly longer collars outside the protected regions. This yields the asserted closed geometric film with unchanged diameter, reach and displacement margins after taking the small parameters sufficiently small. The two transition crowns have not thereby acquired the common metric.

## Response of the true outgoing latitude

Write $b=\varepsilon b_1+\varepsilon^2 b_2+\cdots$ and $c=c_0+\varepsilon c_1+\cdots$. At first order direct integration gives
$$
a_1=-p''w,\qquad b_1=-p'w_\ell,\qquad c_1=-p(c_0+w_{\ell\ell}).
$$
At the exit these contributions vanish. At second order the Gauss equation gives
$$
a_2=-pp''w^2w_{\ell\ell}+(p')^2w w_\ell^2,
\qquad
(b_2)_s=(a_2)_\ell-p(a_1)_\ell-2p'b_1 .
$$
Integrate in $s$ and use $\int pp''=-\int(p')^2$. If $\theta$ is the tangent angle of the initial convex curve, $d\theta/d\ell=1/w$, whence $w^2w_{\ell\ell}+w w_\ell^2=w_{\theta\theta}$. The result is the complete angular identity
$$
 b(T,\ell)=\varepsilon^2\,\partial_\ell(w+w_{\theta\theta})
                \int_0^T(p')^2\,ds+O(\varepsilon^3).
$$
The remainder is uniform on a smaller analytic strip. A closed strictly convex curve obeys $\int_0^{2\pi} w(\theta)e^{i\theta}\,d\theta=0$. If the displayed coefficient vanishes identically, the equation $w+w_{\theta\theta}=\mathrm{constant}$ and closure force $w$ constant. Thus for a noncircle and every nonzero pulse the new mixed form is nonzero somewhere for all sufficiently small nonzero amplitudes. In particular a compact change of circumferential radius supplies a physical twisting input at the far rim even though the prescribed first form there has returned exactly to the initial product metric.

On the outgoing product region $z=b/c$ obeys $z_s=z z_\ell$. Starting with $z_*=z(T,\ell_0)$ its characteristic is $\ell=\ell_0-(s-T)z_*(\ell_0)$, and before its first crossing, $1/c(s,\ell)=(1/c(T,\ell_0))[1-(s-T)z_*'(\ell_0)]$. These formulas follow directly from the same two Codazzi equations at $k=K=0$. In particular $\partial_s(1/c)|_{T}=-w^2\partial_\ell b(T,\ell)+O(\varepsilon^3)$, since $c_s=b_\ell$ exactly there and $c(T)=c_0+O(\varepsilon^2)$. At a circle of curvature radius $w_0$, perturb its radius by an angular $m$-mode $d\cos(m\theta)$. To first order in $d$ the coefficient of $\varepsilon^2\int(p')^2$ in this outgoing derivative is $-m^2(m^2-1)d\cos(m\theta)$. This controls the initial change on the following flat piece, and does not assert convergence after many pulses or a closure at a pole.
