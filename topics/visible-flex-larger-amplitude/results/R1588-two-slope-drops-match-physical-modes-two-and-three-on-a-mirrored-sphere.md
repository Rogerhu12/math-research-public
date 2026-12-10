# Two conical slope changes produce simultaneous regular modes two and three on a smooth reflected sphere

There is a smooth rotational sphere with an open parabolic disk at each pole and a vertical circular waist, for which both angular modes $2$ and $3$ give nonrigid global infinitesimal isometries. The simultaneous matching is transverse in the second slope ratio and the length of the last straight meridian interval. A particular limiting geometry has first slope ratio $7/4$, second ratio $16/5$ and successive radius ratios $11/5$ and $38/33$. These parameters describe a reference for a smooth positive-width perturbation, including the bend to a vertical waist. No limiting corner is part of the resulting physical sphere.

## The matching calculation

Use the increasing-height half-meridian, written $r(s),z(s)$ in proper distance with $p=r_s,c=z_s$. On a graph let $w=dz/dr>0$. An infinitesimal displacement of mode $j\ge2$ in the cosine convention is
$$
 a(r)\cos(jq)e_r-(a(r)/j)\sin(jq)e_\theta+f(r)\cos(jq)e_z .
$$
The derivative of each material Gram entry vanishes precisely when
$$
 (w f_r)'=j^2 w'f/r,\qquad
 a=\frac{w(r f_r-j^2f)}{j^2-1}.
$$
In the regular Cartesian pair $(a,f)$ the same equations are $a_s=-[(j^2-1)p a+j^2c f]/r,\ f_s=-p a_s/c$. They are regular at the actual vertical tangent when $r,c>0$.

Start with any $\gamma>0$, a paraboloid $w=\gamma r$ through the first radius $r_1=1$, and the regular data $f_j=r^j$. On a cone $w$ is constant, so $f$ is affine in radius. Across a limiting change of slope the states $a,f$ stay continuous. Writing $\lambda=w_{\rm before}/w_{\rm after}$, the derivative transforms as
$$
 (r f_r)_{\rm after}=\lambda(r f_r)_{\rm before}+(1-\lambda)j^2 f.
$$
The first ratio is $7/4$; the cone immediately beyond $r_1$ thus has initial derivatives $\mu_2=1/2,\ \mu_3=-3/2$ and both heights one. At $r_2=11/5$ the two heights are $8/5,-4/5$. The two logarithmic derivatives $U_j=r_2 f_r/f$ there are $11/16,33/8$. After the second slope change they become
$$
 V_j=j^2+\lambda_2(U_j-j^2).
$$
For $\lambda_2=16/5$ both are $-33/5$. On a final straight cone reaching $r_3=r_2(1+t)$, the normalized terminal heights are $1+t V_j$. Both vanish at $t=5/33$.

The derivative of these two normalized rows in $(\lambda_2,t)$ has columns $t(U_j-j^2)$ and $-33/5$. The difference between the entries $U_2-4$ and $U_3-9$ is $25/16$. The two rows are independent. Multiplication by the corresponding nonzero entrance heights preserves the rank. Invertibility also shows that each zero-height exit vector has nonzero horizontal amplitude.

## Physical smoothing and the mirror

Replace each radial jump by an open positive-slope transition of width $2d_i$ centered on its specified radius. Near $r_1$ smooth a convex mixture between $\gamma r$ and $\gamma/\lambda_1$, constant in the mixture parameter on smaller end germs. At $r_2$ mix the two positive constant slopes. The final straight segment may start after the second transition; moving its endpoint by $O(d_2)$ gives the same limiting height map. Follow that segment by a smooth turn of positive meridian length $\ell$ from the final cone direction to $p=0,c=1$. Choose a smooth angle profile constant on short end neighborhoods, and integrate the actual meridian tangent. Append an open vertical cylinder and reflect across a horizontal circle in its interior.

On each thin interval in its rescaled coordinate the physical two-component linear ODE has coefficient norm $O(d_i)$ or $O(\ell)$. The same holds for its first derivatives with respect to the two matching parameters on a compact neighborhood of the displayed positive root. Indeed $w$ stays in a positive compact range, $r$ is bounded away from zero there, and the equations for $(a,f)$ do not contain the angle derivative. The transfer and its parameter derivative converge to the identity and zero, respectively. The fixed straight transfers and the moving endpoints also converge in $C^1$ to their limiting values. The transverse zero therefore persists for all sufficiently small fixed positive widths. This argument uses two genuine geometry parameters on the same axisymmetric physical meridian; a separate limit in each angular mode would not prove simultaneous matching.

The regular pole fields extend in Cartesian coordinates, since $f_j=r^j$ and $a_j=-\gamma rj f_j/(j+1)$. On the final cylinder $f_{j,s}=0$, so the zero height remains zero; $a_{j,s}=0$ there as well. Both full displacements extend smoothly by the material reflection. Nonzero normal harmonics on the parabolic pole distinguish them from ambient rigid velocities. The reference itself is a smooth embedded sphere. Its ordinary outward support about the mirror-axis center is $rc-zp>0$ when the waist height is set to zero, throughout each half by the displayed meridian signs. Compactness gives positive reference reach without a numerical ratio for the implicit small-width construction.

On an interior subannulus of the parabolic piece one may purify the other angular rows while keeping both specified rows and the polar height integral. The R1581 Wronskian moments are $1,r^2,r^4$, with each other $r^{2j-2}$ independent; the two geometry controls remain transverse under this small change. Thus the finite polar and mirror construction of [R1581](R1581-two-Hermite-modes-at-a-mirror-waist-and-a-fifth-order-closed-phase-movie.md) and the character argument of [R1584](R1584-arbitrary-phase-order-on-quantitatively-thick-closed-mirrored-spheres.md) apply on this particular reference. For $j=2,3$ the first phase-sensitive monomials in the residual two boundary rows have degree four. One obtains the corresponding small-amplitude fixed-metric fourth-order Gram estimate and genuine changing images by that construction. This does not give a macroscopic movie or a uniform tube fraction for this reference.

## A continuous thick region at finite width

The nearly uniform normal-curvature profile used in the final 48-word family has a rigorous reference region. In the notation of its source, take $\gamma=.6,d=.25$, turn length $b=.72R$ and
$$
 2\le\lambda_1\le2.02,\quad 3.20\le R\le3.21,\quad
 1.78\le\lambda_2\le1.81,\quad .275\le t\le.295 .
$$
All bounds in this paragraph are for the actual meridian integrals. The tabulated quadrature is used only for the numerical diagnostics below. The ramp $h(v)$ is the integral, normalized by $.91$, of a speed that equals one on $[.09,.91]$ and uses the quintic smoothstep on both end intervals of length $.09$. Thus $h(1-v)=1-h(v)$, $0\le h'\le1/.91$ and $h(v)=(v-.045)/.91$ on the middle interval. The central graph has slope $.6r$. Its first drop interpolates the normal component $\nu=w/\sqrt{1+w^2}$ from the parabolic value to that of $w_1=.6/\lambda_1$ using $h$ over $r\in[.75,1.25]$. Its second drop interpolates the constant components of $w_1,w_2=w_1/\lambda_2$ over $R\pm .25$. There are straight cones between and after the drops. The final bend starts at $r_T=R(1+t)+.25$, has normalized length coordinate $v\in[0,1]$ and tangent angle $\theta=\theta_0+(\pi/2-\theta_0)h(v)$, where $\theta_0=\arctan w_2$. Reflection at the horizontal equator gives a closed $C^2$ embedded sphere, with continuous curvature at the meridian seams. This finite-width family ends at the turn itself, with no extra cylinder length.

Here $4.33\le r_T<4.41$, $2.304\le b<2.312$, $.297<w_1\le .30$, $.163<w_2<.169$, and $\theta_0,\sin\theta_0>.16$. On the first drop the parabolic normal component is at most $.6$ and the terminal one exceeds $.284$. The meridional curvature $\nu_r$ is at most $.6$ and is bounded below by $-(.6-.284)/(.50\cdot .91)>-.695$. On the second drop its magnitude is below $(.30-.16)/(.50\cdot .91)<.31$. Everywhere on the graph $\nu/r\le .6$. On the turn the principal curvatures have magnitudes at most $(\pi/2-.16)/(.91\cdot2.304)<.674$ and $1/4.33$. The entire sphere therefore has maximum absolute curvature less than $.70$.

Set the equatorial height to zero and reflect. The graph has $|z|\le .75(1.25)+.30(4.41-1.25)+2.312<4.20$ and $r<4.41$. On the turn $\cos\theta\le1$ on the first half and $\cos\theta\le 1/\sqrt2$ on the second half. Hence $r<4.41+.854(2.312)<6.39$, $|z|<2.312$ and the whole initial diameter satisfies $D_0<2\sqrt{6.39^2+2.312^2}<13.60$.

The turn rises by $b\int_0^1\sin\theta(v)\,dv>1.45$. Indeed the sum of the sines at $v,1-v$ is bounded below by its endpoint value $1+\sin\theta_0>1.16$. On the central half $h\in[.225,.775]$. The mean of the paired angles has sine greater than $.76$ and their half-difference has cosine greater than $.9$, so the central paired sum exceeds $1.368$. The integral therefore exceeds $(1.16+1.368)/4$. On the graph the outward support is at least $r\nu+1.45(1-\nu^2)\ge1.45$, since $\nu\le .6r$. On the turn, if $\sin\theta\ge .32$ then the radial support alone exceeds $4.33(.32)>1.38$. Otherwise $v<.2$ by the explicit ramp. The remaining absolute height exceeds $1.45-.2(2.312)(.32)>1.30$, $\cos\theta>.94$, and the radial support is at least $4.33(.16)$. The entire outward support exceeds $1.38$. The signed normal-coordinate criterion of R1519 now gives
$$
 \operatorname{reach}\ge 1.36>.1D_0 .
$$
This estimate holds throughout the displayed parameter region, including the reported finite-width best word. Exact simultaneous mode matching at these widths requires a separate shooting argument.

## Finite widths on their own physical words

[Original models, full budgets and receipts](../notes/2026-12-10-r1588-positive-width-two-drop-spheres.md) include three separate families. The unconstrained broad-pole model completed 54 attempts and matched no two regular lines to its screening tolerance. The first 60 two-drop words matched six at their screening tolerance. Their least sampled reference curvature times initial two-radius was 64.84. A further 48 jointly varied the two slope ratios and the two radial placements, used a nearly constant derivative of $w/\sqrt{1+w^2}$ on the drops and a nearly uniform angular speed in the terminal turn. Twenty-eight words reached independent height testing. One has $\gamma=.6$, drop halfwidth $.25$, turn length $.72r_2$, sampled reference curvature times initial two-radius $7.65478$ and sampled minimum ordinary support divided by that two-radius $0.20017$. Independent terminal heights for the two unit-waist-normalized modes were $-6.79\,10^{-6},-1.10\,10^{-4}$. These finite widths have their own numerical evidence and are not identified by the small-width implicit existence proof.

For this same finite word the relative-phase physical trial with amplitudes $.03,.015$ returned a sampled operator Gram error $1.44191$ and sampled curvature times initial two-radius $81.7166$. The two finite endpoint polarizations and the continuous relative-phase motion have distinct metric errors, both recorded. The continuous bounds above concern the undeformed reference only. A finite common-metric continuation still needs its own curvature, signed tube and material bounds.
