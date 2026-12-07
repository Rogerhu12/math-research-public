# A common-metric annulus of transverse width 4.36 and the diameter cost of continuing it

Use the changed, strictly convex planar waist from the [full static reference](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md). Its material arclength is $s$ modulo $P$, the minimum radius of curvature is $r_c=(1+.16(10/13)^5)^{-1}$, and its two strong axis points are $(\pm A,0,0)$ with $4.1382<A<4.1383$. Preserve the whole central cylinder $|\ell|\le1.08$. On either side put $v=|\ell|-1.08$ and prescribe
$$
d(v)=.12\min(v,.43),\qquad J''=d^2J,\qquad J(0)=1,\quad J'(0)=0.
$$
The two Cauchy developments together with the cylinder give a complete embedded periodic $C^2$ annulus of metric $d\ell^2+J^2ds^2$ through $v=1.10$ and reach at least $.944$. Its width in the $\ell$ coordinate is $4.36$. Translating $s$ in these actual immersions preserves this one metric. Its last portion costs more diameter than a closed completion with the required relative radius can afford. The results below identify this cost and leave shorter exits available.

## Uniform shape and the physical normal tube

In the prior [periodic characteristic construction](R940-the-wide-racetrack-strip-continues-through-two-half-unit-common-saddle-shoulders-with-an-entire-normal-tube.md), use the same inward normal $N$, longitudinal tangent $V$ and angular unit tangent $E$. For the two positive characteristic variables $R,S$, a sharper common upper envelope is
$$
Z(v)=\frac{300J(v)}{\sqrt{1-300^2J'(v)^2}}.
$$
It satisfies $Z'=(J'/J)Z(1+d^2Z^2)$ wherever its denominator is positive. The comparison at a joint maximum or minimum gives $r_c\le R,S\le Z$. The weighted first-angular-derivative bound in that construction persists because $d$ is nondecreasing and $Z$ stays finite. The two smooth pieces at $.43$ have the same $J,J',d$, hence the same Cauchy values and first and second spatial jets. The nonsingular first-order system for the two fundamental forms contains $d^2$ and allows this piecewise differentiable coefficient. The nonanalytic initial-circle approximation is the one already proved for the same true material data. The shape equations give $0<\lambda_+\le1/r_c$, $|\lambda_-|\le d^2 Z$, $|m|\le d$ and $n=-2d^2RS/(R+S)\le0$. Here $m,n$ are the mixed and longitudinal entries of the second fundamental form.

Write $M(v)=d(v)^2 Z(v)$, $A_1(v)=\int_0^v d(t)\,dt$, $\Theta(v)=\int_0^v M(t)\,dt$. Then $|V_v|\le M$, $|E_v|\le d$ and $|N_v|\le M+d$. The verified inequality $\Theta+A_1<\pi/2$ implies that $N$ makes an acute angle with its initial inward horizontal normal. Consequently the horizontal displacement of $X(s,v)$ has nonnegative component along the initial *outward* normal, since $X_{vv}=nN$ and $V(0)$ is vertical. Along the initial horizontal tangent $T_0$ its displacement has magnitude at most
$$
T(v)=\int_0^v(v-t)M(t)A_1(t)\,dt,
$$
because $|N\cdot T_0|=|N\cdot(T_0-E)|\le A_1$. Its deficiency in vertical travel is between zero and
$$
D_y(v)=\int_0^v(1-\cos\Theta(t))\,dt .
$$

Fix an exit $W$ and abbreviate $T=T(W),D_y=D_y(W),r=.944$. For two points with spatial chord below $2r$, they cannot lie on opposite shoulders, since their true vertical separation would be at least $2.16$. Central-cylinder points have zero horizontal drift and vertical deficiency. If $\Delta X_h$ is their true horizontal chord and $C$ their original waist chord, then $C\le|\Delta X_h|+2T$. Indeed adding arbitrary nonnegative multiples of the outward normals to the respective endpoints of a convex curve can only increase their separation, by the two supporting line inequalities. The remaining horizontal perturbations are two tangential vectors of norms at most $T$. The two same-side vertical deficiencies lie in $[0,D_y]$, so $|\Delta\ell|\le|\Delta y|+D_y$. With $a$ the shorter waist arclength, the planar radius $r_c$ gives
$$
a\le a_*:=2r_c\arcsin((r+T)/r_c),\qquad C\ge2r_c\sin(a/(2r_c)).
$$
The function $a^2-4r_c^2\sin^2(a/(2r_c))$ increases. The actual metric length of a straight interpolation in $(\ell,s)$ is therefore at most
$$
J(W)\sqrt{(2r+\sqrt{4T^2+D_y^2})^2+a_*^2-4(r+T)^2}.
$$
This is below $\pi r$ at all three exits. Extending the metric monotonically in $|\ell|$ past the endpoints and clamping back shows a minimizing geodesic may stay inside the annulus, including for endpoints at the boundary. Its ambient curvature is bounded by $1/r$ by the two principal-curvature inequalities. Schur comparison then gives the required short-chord bound for every pair. The same comparison at zero chord forces injectivity. The metric characterization gives the stated reach for the entire compact set including its two edges. [Boissonnat, Lieutier and Wintraecken](https://doi.org/10.1007/s41468-019-00029-8)

| $W$ | $Z$ below | $|\lambda_-|$ below | $T$ below | $D_y$ below | Intrinsic distance for chords $<1.888$ below |
|---|---:|---:|---:|---:|---:|
| 1.00 | 365.351 | .972767 | .003364 | .040859 | 2.743009 |
| 1.05 | 378.856 | 1.008725 | .004099 | .050495 | 2.758790 |
| 1.10 | 395.064 | 1.051881 | .004943 | .061671 | 2.777363 |

The inward positive principal curvature is everywhere below $1.043093$. At $W=1.10$, $\Theta<.707458$ and $A_1=.045666$. The certificate computes the regular series for $J$ at the initial ramp and its exact hyperbolic continuation, with outward-rounded monotone integral sums at spacing $.0001$. [Directed source](../scripts/r940_certify_the_complete_long_rotational_saddle_annulus_by_its_convex_section_and_true_normal_turn.py) · [Native run 47839347051, certificate step in job 146698582563](https://github.com/Rogerhu12/math-research-public/actions/runs/47839347051) · [Archive 16067433838, SHA-256 82648650f47a52f928aa20698a7b4c39107d18ee80a067d7791bd84dba476c11](https://github.com/Rogerhu12/math-research-public/actions/runs/47839347051/artifacts/16067433838)

## The strong axis supplies two compulsory interior balls

Suppose a closed embedded completion of the two specified shoulders has diameter $D_0$ and normal radius $r=D_0/10$. Its inward orientation at the waist is prescribed by thickness itself. If the inner balls on the strong axis pointed horizontally away from the origin, their total diameter would be at least $2(A+2r)$, giving $r\ge A/3>r_c$. The waist's local focal radius instead requires $r\le r_c$.

Along the positive strong axis the mirror symmetry of the Cauchy data gives $m=0$, $E=e_z$, and $N=(-\cos\beta,\sin\beta,0)$, $V=(\sin\beta,\cos\beta,0)$. The equation $\beta'=d^2/k\ge0$ yields $0\le\beta\le\Theta<.708$. Consider the planar unit covector $w$ pointing from zero toward $(A-r,1.08+W)$. Since $w_x/w_y>\tan(.708/2)$ for $r\le r_c$, $W\le1.10$, we have $w\cdot(\sin\beta,\cos\beta)\ge w_y$ throughout. The change in the inward offset $r(-\cos\beta,\sin\beta)$ from its initial value also has nonnegative $w$ projection. The center of the final strong-axis inner ball thus has norm at least $\sqrt{(A-r)^2+(1.08+W)^2}$. The opposite center at its negative is already part of the other specified shoulder. Every radius strictly smaller than the reach has these interior balls, and passing to the limit gives
$$
D_0\ge2\left[r+\sqrt{(A-r)^2+(1.08+W)^2}\right],
\qquad
W\le\sqrt{16r^2-(A-r)^2}-1.08 .
$$
No symmetry of the unknown filling is needed for this pair. If $D_0\le9.42$, then $r\le.942$ and $W<.91554$ using just $A>4.1382$. Even when the initial diameter is free, $r\le r_c$ gives $W<1.06384$. Thus the complete $W=1.10$ annulus has the certified absolute thickness while its two true axes rule out completing that whole annulus at the diameter-scaled thickness. A closure beginning before these lengths still has to meet its own metric, curvature and full diameter conditions.

## Reciprocal angular evolution

For resolving the physical Cauchy data numerically, let $p=1/k$, $q=m/k$, $C=q^2-d^2p^2$, $\alpha=J'/J$. Define $u(s,v)=\int_0^s Jk\,ds$, $L=u(P,v)/(2\pi)$, $x=u/L$. The strong symmetry plane has $m(0,v)=0$. With $\langle\cdot\rangle$ denoting the mean in $x$, integration of $(Jk)_v=m_s+J'n$ gives
$$
L'=\alpha L\langle C\rangle,\qquad
B=\alpha\int_0^x(C-\langle C\rangle)\,dx,\qquad x_v|_s=B+q/(Lp).
$$
The Gauss--Codazzi equations become conservation laws in the moving angle,
$$
p_v+(Bp+q/L)_x=\alpha(1-\langle C\rangle)p,\qquad
q_v+(Bq+d^2p/L)_x=-\alpha(1+\langle C\rangle)q.
$$
The physical material coordinate satisfies $s_x=Lp/J$. In particular its integral is exactly the original circumference, also as $d$ reaches zero. The angular frame and position satisfy $X_x=LpE$, $E_x=L(N-\alpha pV)$ and $V_x=L(\alpha pE+qN)$. A separate integration of the true material-ray equations for $X,E,V,N$ tests the full angular development. The first experiment at 32,768 uniform normal angles missed the circumference by $.04956$; that angular quadrature underresolves the transition to curvature $1/300$. The independent directed certificate above does not use these numerical Cauchy fields. [Reciprocal-coordinate source](../scripts/r940_resolve_the_entire_racetrack_cauchy_shoulder_in_normal_angle_coordinates_with_independent_material_rays.py)


At 131,072 concentrated reciprocal angles, independent fixed-material radial evolutions give position differences below $8.3\,10^{-11}$ at $v=.43$ and $2.7\,10^{-10}$ at $v=.80$. Independent derivatives $X_s$ differ from $JE$ by less than $1.5\,10^{-7}$ and $2.2\,10^{-7}$ respectively. The actual strong/weak mirror Cauchy data at $v=.43$, listed as horizontal radius, height, tangent angle from the vertical and signed planar curvature, are $(4.13828170,1.51000000,.00041481,.00289401)$ and $(1.03472361,1.50959915,.11100619,.44973361)$. At $v=.80$ they are $(4.13863327,1.87999981,.00148551,.00289342)$ and $(1.08930783,1.87551173,.16346394,.01527289)$. The two independent position checks remain small after a further $.02$ decline of $d$ to zero. The largest change in the spatial two-jets between 65,536 and 131,072 angles is $.00197$ after the short decline and $.01366$ after the long one. These finite-resolution observations do not supply an enclosure of the cone's limiting two-jets. [Archived fields from run 47842783764](https://github.com/Rogerhu12/math-research-public/actions/runs/47842783764/artifacts/16072900562)
