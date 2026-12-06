# A hard geodesic fixes the forward shooting direction at finite metric tolerance and tightens both stadium-cap diameter tests

Let $W,H,P$ be three material points, in that order on a minimizing geodesic of a reference closed surface. Write $a=d_0(W,H)$ and $U=d_0(H,P)$. Assume the first segment remains an exact unit-speed geodesic of length $a$ on the new complete surface, with terminal forward unit vector $T$. Suppose both induced metrics lie between $(1-\epsilon)g$ and $(1+\epsilon)g$ for the same metric $g$. Set $\xi=\sqrt{(1-\epsilon)/(1+\epsilon)}$. All their intrinsic distances then compare by factors $\xi$ and $1/\xi$.

Assume the new embedded $C^2$ surface has reach at least $r$, and $a<\pi r$. The short hard segment is globally minimizing. The Gauss equation gives $K\ge -1/r^2$, since the two principal curvatures each have absolute value at most $1/r$. A minimizing geodesic from $H$ to $P$ has length $b\in[\xi U,U/\xi]$ and the third side has length $c=d(W,P)\ge\xi(a+U)$. Call $\delta$ the angle at $H$ between $T$ and the initial velocity of this minimizing geodesic.

Hyperbolic angle comparison and the cosine rule in curvature $-1/r^2$ give
$$
 \sin^2(\delta/2)\le
 \frac{\cosh((a+b)/r)-\cosh(c/r)}
 {2\sinh(a/r)\sinh(b/r)} .
$$
Indeed the angle between the backward hard tangent and the chosen geodesic is at least its hyperbolic comparison angle, and the actual angle is $\pi-\delta$. A collinear equality is included by continuity. This is a distance argument. It uses no derivative estimate on the metric error. A compact embedded surface of reach $\rho$ has injectivity radius at least $\pi\rho$; this also follows by the curvature upper bound and the fact that every closed unit-speed geodesic has length at least $2\pi\rho$ by total curvature. One can use any independently established minimizing reference triple and hard subsegment. For $C^2$ embeddings the curvature comparison follows as a length-space limit of $C^2$-convergent smooth approximations with $K\ge-1/r^2-o(1)$; lengths converge uniformly and the tangent cone is the ordinary tangent plane. The hard subarcs lie on known smooth patches up to their last point. Approximation may first retain a slightly shorter open hard arc, then take its endpoint to $H$. For the reflected reference meridians the local smoothing can retain both vertical reflection planes until the end of the product collar. [Aamari et al., Proposition A.1 and Proposition 2.3](https://doi.org/10.1214/19-EJS1551) · [Lang and Schroeder, hinge and angle comparison](https://arxiv.org/abs/1207.3668).

Along any such minimizing geodesic the spatial unit tangent rotates by at most $l/r$ over arclength $l$. Integration yields
$$
 |P-H-U T|\le4r[1-\cos(b/(2r))]+2b\sin(\delta/2)+|b-U|
 \quad (b<\pi r).
$$
A sharper direction-dependent price applies when $\angle(T,e)\le\alpha-\delta$ for a known world direction $e$ and $\alpha+b/r<\pi/2$. Writing $\Pi_e$ for orthogonal projection onto $e^\perp$,
$$
 |\Pi_e(P-H)|\le r[\cos\alpha-\cos(\alpha+b/r)],\qquad
 r[\sin(\alpha+b/r)-\sin\alpha]\le e\cdot(P-H)\le b .
$$

## Four true meridians on the stronger stadium

Take the original $.18$ reference with its real controlled return and the one-sided cut above $y=1.34$. On each of the four axial material stations $s=0,L/4,L/2,3L/4$ the reference meridian through $y=0,.30,1.34$ is a geodesic, since it is locally fixed by one of the two vertical reflections. The asymmetric cap begins with a product collar; its distant cut does not disturb these meridians. Their combined length is at most $.30+1.175<\pi\cdot.955$, hence is minimizing in the entire original closed reference. At phase $.95$ the hard planar-waist solution with the indicated material shift $\eta=.32$ still preserves the radial geodesics through $.30$. There is no symmetry assumption on the new unknown return above them. The two opposite $s=0,L/2$ marks have initial common return length $U\le1.175$. For the two opposite $s=L/4,3L/4$ marks it is $U\le1.04023$. In either case $U\ge1.04$, since the reference hard meridian of length $.30$ starts at height zero and the receiver has height $1.34$. The lower diameter certificate requires $r\ge.946345$ in the new completed surface. The hard-boundary normal curvature $|II(\partial_v,\partial_v)|<.795$ keeps $T$ within $.2385$ radians of the vertical, by integrating from the vertical waist tangent. Only this last direction estimate uses the **specified** planar hard input.

The initially short pair of hard endpoints at $y=.30$ has terminal separation greater than $8.332$, while the initially long pair has separation less than $3.139$. Each opposite pair has equal terminal height by the true half-turn of the hard band, even with the constant material shift. These are the bare hard-endpoint estimates used in the original two-diameter test. The physical label initially short is $s=0,L/2$. The semi-axes at the initial cap rim are $b=1+22/65$ and $A=1+22\prod_{j=1}^{32}(2j)/(2j+1)$.

Use $r=.946345$, $a=.30$ and $\epsilon=10^{-6}$. With $\xi_*=.999998999999<\xi$, the mean-value theorem bounds the numerator of the angle inequality by
$$
 \big[(a+1.175/\xi_*)-\xi_*(a+1.175)\big]\,
 \sinh((a+1.175/\xi_*)/r)/r.
$$
Bound the denominator from below at $b=\xi_*\cdot1.04$. The result is smaller than $\sin^2(.003)$, so $\delta<.006$. Set $\alpha=.2445$. The transverse displacement of each first-pair endpoint is less than $.838163$ and that of each second-pair endpoint less than $.705139$. The terminal heights of the second pair can differ by at most $.347266$: with equal reference length $U$, subtract the forward projection lower bound at $b=\xi_*U$ from the upper bound $U/\xi_*$; the resulting function increases with $U$. For the *same cap realization in the same placement* its terminal rim chords therefore obey
$$
 D_z>6.65567,\qquad D_x<4.563 .
$$
The first inequality follows by projecting onto the line of the first hard pair. Its direction is horizontal. For the second pair combine the horizontal bound $3.139+2(.705139)$ and the vertical bound in quadrature. Both bounds apply under finite metric tolerance to any closing return and receiving cap retaining these material points, even if that free region loses every reflection.

There is also a reciprocal direction test when a candidate supplies an isometric copy of the entire upper cap. Its initial vertical ruler continues **a further $.10$** into the receiver. Indeed the stadium core has $|x|\le A-.996<3.411$, $|z|\le b-.996<.343$. Through $y=1.44$ the second cylinder gauge is below $.991$, and the oblique gauge is below $.77$, leaving strict space outside both smoothing intervals. The full collar is unchanged there. Applying the same comparison from this end with $a=.10$ gives an angle less than $.0082$ between the connector's terminal tangent and the known cap ruler directed into the cap. A rigid placement of a computed cap may be tested against the forward and backward directions at all four marks together.

[Exact rational Taylor calculation for both cap chords](../scripts/r940_check_the_two_simultaneous_stadium_cap_chord_prices_by_rational_hinge_comparison.js) · [Upper cap whose intrinsic metric is held fixed](R940-a-one-sided-cut-breaks-the-intrinsic-stadium-cap-half-turn-without-sacrificing-the-whole-normal-tube.md) · [Initial-diameter certificate](R940-the-stronger-stadium-reference-has-an-entire-initial-diameter-between-9.4634552-and-9.4634604.md).

## Every initial cap-normal ray crosses the true hard rim once

The four-reflection calculation has a counterpart covering the entire receiving circle, with a different material foot on each hard meridian. Use the actual phase-zero closed reference. Set $v=j(y)$ on its controlled return,
$$
 Z(y,s)=X(j(y),s)+(y-j(y))e_y .
$$
On the hyperbolic band let $e_v=X_v$, $e_s=X_s/P$ and $N=e_v\times e_s$. The earlier directed characteristic bounds give $|II(e_v,e_v)|<.795$ on the employed $0\le v\le.453$ and $e_v(0)=e_y$. The true controlled clock has $0\le j<.453$, $|j'|\le1$, $|jj'|\le.34$. To see the last two bounds directly, $q=j^2$ begins at $W^2$ with $q'=2W=.60$; its two ramps of length $.04$ have $|q''|\le2$. On the central interval $q'$ decreases from $.60$ to $-.60$. The ramp reflection makes $q$ symmetric about its maximum. On the increasing half $(q'^2-4q)'=2q'(q''-2)\le0$, starting at zero, which gives $|j'|\le1$ there and by symmetry on the other half. The final linear segment and the explicit polynomial tail have $|j'|\le1$ as well.

The angle between $e_v$ and the fixed vertical is at most $.795j$. The unnormalized return normal is $Z_y\times e_s$. Its vertical component has size $|j'N\cdot e_y|$. Its length is at least $e_v\cdot Z_y=j'+(1-j')e_v\cdot e_y\ge1-(.795\cdot.453)^2$. Consequently
$$
  |N_{\rm ret}\cdot e_y|
 \le\frac{.795\cdot.34}{1-(.795\cdot.453)^2}<.311 .
$$
The whole true shape operator on this return has norm below $1.047$. The vertical acceleration of **every** unit geodesic remaining in it therefore has absolute value below $.326$.

Start the inward unit geodesic at any point of $y=1.34$ with velocity $-e_y$. These initial conditions are exact because the upper disk has the actual vertical product collar. Until the first exit, its physical height is at most $1.34-l+.326\,l^2/2$, and its physical vertical velocity at most $-1+.326l$. At $l=1.36$ the height upper bound is less than $.282$. Every point of the lower boundary has true world height at least $\int_0^{.30}\cos(.795v)\,dv>.297$. For completeness the same argument applies to the **interior** of the closed return: at each $y$, its height is $y-j+\int_0^j e_v\cdot e_y\,dv\ge y-.795^2 j^3/6$. When $y\ge.34$ this exceeds $.330$; for $.30\le y\le.34$ use $j\le y\le.34$ to obtain a lower bound greater than $.295$. A ray cannot stay inside until $l=1.36$. Strictly decreasing physical height excludes a return to the upper boundary, so its first exit is through $y=.30$, at length $U(s)<1.36$ and with vertical velocity less than $-.556$. The unit tangent $e_s$ of that boundary has vertical component below $\sin(.795\cdot.30)<.239$. Thus every crossing is transverse, with inward coordinate speed $-dv/dl>.317$. It also has $U(s)\ge1.04$ by the vertical endpoint separation.

There are no focal points of the top rim before any of those crossings. Vary the initial point by true boundary arclength. The perpendicular scalar Jacobi field starts at $J(0)=1$, $J'(0)=0$ because the rim is geodesic. Since $K\le1/.955^2$, Sturm comparison gives $J(l)\ge\cos(l/.955)>.14$ through $l=1.36$. At a transverse exit the derivative of its lifted hard arclength coordinate $s_h$ has absolute value $J/(P|dv/dl|)>0$; this follows by taking the two-dimensional area with the unit ray velocity and including the derivative of exit time. The exit map is homotopic in the compact annulus, by the segments of those very rays, to the original once-traversed top circle. In consistent material orientations its degree is $+1$. It is consequently a one-to-one, onto, orientation-preserving circle map. All ODEs here are on the regular piecewise smooth physical charts with their actual $C^2$ matching. The original segments remain minimizing by the injectivity-radius bound. The argument establishes the foot correspondence without assuming that $s$ is constant along the free return.

From each exit continue inward on the original genuine hard metric for $a=.15$. While $0\le v\le.30$ the geodesic satisfies $v''=d\tanh(dv)(1-v'^2)<.01$, $d=.18$. Its strictly inward speed remains negative over this extra length, and the unit-speed bound $|v'|\le1$ prevents reaching the waist. Under an exact embedding of the hard metric this registered extra segment is itself available at every phase. Thus the finite-tolerance hinge inequality applies around the *entire* rim, using the new hard map at $s_h(s)$ and the original registered ray velocity there. The reciprocal top segment remains $a=.10$ in any isometric realization of the retained cap. The computable directions and receiver positions apply to a general unknown material annulus.

[Original field and controlled clock](../scripts/r940_build_two_stronger_entire_negative_curvature_belts_and_their_controlled_return_closed_spheres.py) · [Previously certified shape-operator bounds](../scripts/r940_certify_the_eighteen_hundredths_stadium_return_curvature_by_two_initial_characteristic_angles.js) · [Independent two-resolution geodesic and actual-terminal evaluation](../scripts/r940_shoot_all_initial_stadium_cap_normal_geodesics_and_price_the_actual_terminal_hard_tangents.py).

## The original foot map at two numerical resolutions

All 1,024 upper labels were traced to the material level $v=.30$. The original return was read from its 3,072-angle physical two-jet field. The terminal hard position, normal and forward tangent were evaluated with the actual $\tau=.95$ field and its material shift $.32$. The measured lengths range from $1.0400229019$ to $1.0512393378$, and the largest change of lifted material coordinate was $.00152237$. The absolute inward coordinate speed at exit exceeded $.99998973$ and the foot derivative ranged from $.99902184$ to $1.00183770$. The two resolutions differ by less than $5.84\cdot10^{-11}$ in the foot coordinate and $1.012\cdot10^{-10}$ in length. These are numerical results on the saved reference. The preceding argument independently gives continuous injectivity and transversality.

The archive contains the initial foot, ray length, outgoing material velocity, the terminal hard positions and both frames for every label. It includes the forward and reciprocal near-isometric hinge angles, whose measured maxima are $.006017$ and $.007072$ radians, respectively. [Full run and original inputs](https://github.com/Rogerhu12/math-research-public/actions/runs/47706224136) · [Foot fields, SHA-256 `ab8eca674647861e1eba5e100b0598dac30532304b409dc72adc43a53517e0e1`](https://github.com/Rogerhu12/math-research-public/actions/runs/47706224136/artifacts/16011193323).
