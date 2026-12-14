# One material clock rotates the entire U turn and both terminal caps at the same rate

**Proved.** The [level and material-flow script](../scripts/r940_balanced_horizontal_clock_on_a_thick_moving_U.js) specifies a continuous $C^2$ movie of closed embedded spheres with
$$
 D_0<9.694,\qquad \inf_t\operatorname{reach}>.9999,\qquad
 \delta_{\rm mat}>4.167>.429D_0,\qquad \delta_{\rm E}>2.419 .
$$
Both motions occur at the last pose. In world coordinates the *complete* instantaneous material metric derivative is the restriction of just
$$
                   \omega c_t(x,y)(dx\otimes dy+dy\otimes dx),
                 \qquad 0\le c_t\le1 .
$$
It vanishes on the whole genuinely rotating part of the bend and of both terminal caps, including both faces at all heights. Away from four arbitrarily short longitudinal transition intervals it is supported on the straight prismatic legs, whose Gauss curvature is zero. Every vertical chord between registered material points stays exactly the same vector in every pose. A single smooth map of the material carries positions through the joins. Material which has previously crossed a straight leg can carry its past metric change into a rotating piece.

This supplies a different transfer for the [travelling U](R940-a-travelling-U-with-a-wider-turn-preserves-area-curvature-and-the-metric-near-every-nonflat-point.md). There the low waist and high turn used different material assignments, with an initial vertical segment of length $.03$ acquiring a terminal chord above $2.48$. The present horizontal flow acts identically at all heights. It also differs from the [two crossings on the short U](R940-a-closed-thick-U-carries-both-complete-isometric-transverse-crossings-into-the-turn.md) in its initial dimensions, labels and end rotations. The planar shear on the present legs still requires a new deformation to obtain the full common metric.

## A fixed regular world level

Set $a=2.05,b=1,H=5.12,e=.04,W=.70,\eta=10^{-10}$. Let $h=H+(e-H)t$, $L_-=h,L_+=2H-h$, and put $\omega=-h'/a>0$. Define
$$
 Q(v)=\int_0^1(-v-\eta u)_+^2\,30u^2(1-u)^2\,du .
$$
This $C^4$ convex function vanishes on $v\ge0$. On $-\eta\le v\le0$ it is $\eta^2(s^5-s^6+2s^7/7)$, $s=-v/\eta$, and on $v\le-\eta$ it is $v^2+\eta v+2\eta^2/7$. In particular $0\le Q''\le2$. The same proof gives $C^\infty$ examples on replacing the beta density by a unit-mass smooth flat bump in $(0,1)$.

Write $j=\operatorname{sign}x$ on $y\ge0$. Use the following defining function in a neighborhood of the level:
$$
 \Psi_t=\alpha_t(x,y)+Q(W-|z|),\qquad
 \alpha_t=
 \begin{cases}
  (\sqrt{x^2+Q(y)}-a)^2,&y\le0,\\
  (x-ja)^2+Q(L_j-y),&y\ge0.
 \end{cases}
$$
Take the level $\Psi_t=1$. Near $y=0$ on its positive side both expressions have the same jets because $Q$ is flat through order four at zero, and $L_\pm\ge.04$. Near $z=0$ the vertical term vanishes. The two arms at $y\ge0$ are separated by $|x|\ge a-1=1.05$; neither the sign choice nor the square root is singular at a foot.

For comparison replace $Q(v)$ by $Q_0(v)=(-v)_+^2$. The unit level is the distance-one boundary about the product of the planar U spine and $[-W,W]$. The spine consists of the lower radius-$a$ semicircle and its two vertical rays cut off at $L_\pm$. Its reach is at least $a$: for $y<0$ a point within distance $a$ has the unique radial foot on the semicircle, and for $y\ge0$ a closest point within $a$ must be on its own side, where the straight segment and its terminal endpoint give a unique foot. The case $y=0$ follows directly from the same formulas. The product has the same lower bound by independent projection to the vertical interval. Thus the distance-one level has reach at least one (both signed normal layers of radii below one stay at core-distance strictly between zero and $2<a$). It is the usual embedded closed U sphere.

## Uniform tube for the specified smoothing

The functions $\sqrt{Q(v)}$ and $Q'(v)/2$ differ respectively from $(-v)_+$ and $\min(v,0)$ by at most $\eta$. The first comes from the triangle inequality in the probability $L^2$ norm, the second from the mean formula. Thus in the relevant tube $\sqrt{\Psi_t}$ and the core distance differ by at most $\sqrt2\eta$. On the bend this uses $|\sqrt{x^2+Q(y)}-\sqrt{x^2+Q_0(y)}|\le\eta$; on the end use the same estimate about $ja$. Every new foot differs by at most $\sqrt2\eta$ from its corresponding old foot $p^0$ along a normal ray of the old level. Conversely bracket $1$ for $\sqrt{\Psi_t}$ along each old normal at distances $\pm2\eta$. The normal derivatives along these short segments are positive by the following bound, so this correspondence gives a single global normal graph and the topology is unchanged.

At a new foot $\nabla\Psi_t/2$ differs from $\nabla\Psi_t^0/2$ by at most $4\eta$. In the bend the planar part is $(m-a)(x,Q'/2)/m$, $m=\sqrt{x^2+Q(y)}\ge1.05$, and both vectors being compared in the normalized factor differ by at most $2\eta/\min(m,m_0)$. On the other part the planar numerator difference is at most $\eta$. The vertical derivative half differs by at most $\eta$. The same estimate with an immaterial enlargement holds on the $2\eta$ starting normal segments. As $|\nabla\Psi_t^0|/2=\sqrt{\Psi_t^0}$, the new unit normal differs from the old unit normal at $p^0$ by less than $9\eta$ and $|\nabla\Psi_t|>2(1-6\eta)$.

For a pair of new feet of separation $d\ge.01$, the corresponding old normal chord at radius one now gives
$$
 2|N_p\cdot(q-p)|\le(d+2\sqrt2\eta)^2+4\sqrt2\eta+18\eta d
                                  <1.00001\,d^2 .
$$
For $d<.01$ the chord lies in the region $m>1.039>a/2$ whenever the bend formula applies, since $m$ is 1-Lipschitz; a chord entering from the other side starts with $|x|\ge1.05$. Throughout this region $-2I\le D^2\Psi_t\le2I$. Indeed $m$ is convex as the Hilbert norm of the nonnegative convex components $|x|,(-y-\eta u)_+$. Hence $m^2-2am+a^2$ has Hessian at most $2I$ in the horizontal block, from $D^2(m^2)=\operatorname{diag}(2,Q'')\le2I$. For its lower bound write its Hessian as $(1-a/m)D^2(m^2)+a\,d(m^2)^{\otimes2}/(2m^3)$; $m>a/2$ suffices. The end block and the vertical entry are each in $[0,2I]$. Taylor's inequality consequently gives $2|N_p\cdot(q-p)|\le d^2/(1-6\eta)$. The two-point reach criterion handles every pair, uniformly in time, with the announced strict margin.

## The registration across all pieces

The world velocity, independent of $z$, is
$$
 V_t=
 \begin{cases}
  (-\omega Q'(y)/2,\ \omega x,\ 0),&y\le0,\\
  (\omega Q'(L_j-y)/2,\ \omega x,\ 0),&y\ge0 .
 \end{cases}
$$
Use its flow from the initial surface. This field is $C^3$ on a common neighborhood of its moving material and divergence-free there. Direct differentiation gives $(\partial_t+V_t\cdot\nabla)\alpha_t=0$, using $L'_j=\omega ja$ on either arm. Thus the flow gives actual $C^2$-continuous embeddings onto the full regular levels. Solid volume is constant, and the areas of all horizontal solid sections are constant by the same planar flow. The levels also consist of one static rounded bend, two translated end templates, and straight prismatic sections whose lengths sum to $2H$. In particular full surface area and integrals of curvature functions of the two principal rates are constant by splitting into these pieces.

The symmetric derivative has only the displayed shear entry, with $c_t=1-Q''(v)/2$, $v=y$ on the bend and $v=L_j-y$ on an end. This spatial quadratic form pulled back to material is the exact derivative $\partial_t G_t$, including all crossing labels. For $v\le-\eta$ the field is an infinitesimal rotation about the corresponding vertical axis, with the end translations as above, and for $v\ge0$ it is $(0,\omega x,0)$. The intervening width is just $\eta$. The strips have area $O(\eta)$ uniformly as $\eta\downarrow0$: at each original seam the axial unit vector is tangent, and uniform $C^1$ convergence on fixed local graph charts bounds their areas by a constant times their axial widths. The full curvature bound consequently gives $\sup_t\int |K_t|\|\partial_tG_t\|_{G_t}\,dA_t=O(\eta)$. All vertical lines in a common $xy$-fiber receive exactly the same horizontal displacement.

The unrounded clock explains the same-direction rigid turns. At a level with horizontal offset width $d$ from the spine, the entire planar outline has constant perimeter. Its arclength labels advance by $-d(h-H)/a$ from the left outside junction. Indeed the two formulas for the angular advances on the outside and inside bend are respectively $(\tau-(h-H))/(a+d)$ and $(-\tau-(h-H))/(a-d)$, where $\tau=-d(h-H)/a$. Both equal $-(h-H)/a$; each terminal angle advances by $\tau/d$, also the same. Equivalently every part of the outline has zero tangential stretch rate: in a curved part the velocity is rigid and on a leg the unit tangent is vertical in the horizontal picture. At the moving left junction its signed speed along the arclength circle relative to that junction is $\omega d$. This verifies the clock even as material traverses a join.

## Diameter, motion and the remaining tensor defect

At initial time the longest planar core chord is $a+\sqrt{a^2+H^2}$, from a terminal to the opposite bend. This follows by maximizing first on the two line segments and then on the lower semicircle; the two terminals have separation $2a$ and cannot improve it. Combining with the two vertical endpoints and adding the two ball radii gives $2+\sqrt{(a+\sqrt{a^2+H^2})^2+4W^2}$. At the final time using just the longer terminal and the opposite bend gives the same expression with $H$ replaced by $2H-e$ as a lower bound. The normal graph comparison transfers the initial upper and final lower bounds to the smoothed levels.

On the ideal middle waist let $P=4H+2\pi(a+1)$ and use the material arclength fractions $.47,.04$ starting at the left outside junction. Both initial positions lie on the straight outside rails and therefore are exactly on the new initial object too. In the last ideal pose their material labels have advanced by $(H-e)/a$. With $s=.47P,\ v=.04P,\ R_o=a+1,\ S_o=2H+\pi R_o$, the initial pair is
$$
 (R_o,s-H-\pi R_o),\quad (-R_o,H-v),
$$
and the final pair is
$$
 (a+\cos A,\,2H-e+\sin A),\quad (-R_o\cos B,-R_o\sin B),
 \qquad A=s+\omega-S_o,\quad B=(v+\omega-e)/R_o .
$$
Both marks have $z=0$. Along their worldlines the smoothed and reference fields differ by at most $\omega\eta$. The ideal and new fields have spatial Lipschitz constant at most $\omega$ in a fixed neighborhood of each path; if the comparison segment crosses $y=0$ it uses the matching formulas, and it cannot touch the inter-arm cut at positive height. Gronwall gives terminal displacement error per mark at most $\eta(e^\omega-1)$. The script encloses the two chord lengths above by $6.112869$ initially and below by $14.448240$ finally, and checks the diameter bounds $9.694,14.532$. Its Taylor truncations on $|x|<3.142$ have error $<3.142^{42}/42!$, and bounded absolute term sum $<24$ gives roundoff $<10^{-11}$ for each trigonometric value. The directed slack in the program includes parameter arithmetic and the physical perturbations. Half the chord gain proves the marked bound even after arbitrary rigid matching. Half the diameter change gives the simultaneous unmarked bound.

For this fixed registration the remaining flat-leg shear is large. On the top crown of the straight right prism take $x=a$, initial $y=H/2$, and the top value of $z$ with $Q(W-z)=1$. A neighborhood stays on the straight prism throughout time. Its central tangent plane is horizontal and on the whole neighborhood $\Phi_t(x,y,z)=(x,y+\omega tx,z)$. The two end Gram matrices at that mark are $I$ and the unit-determinant Gram matrix of the planar shear of rate $\omega$. Any single comparator has relative error at least $\omega/\sqrt{4+\omega^2}>.77$. A physical repair must resolve the two flat-leg transfers, or change their registrations and the regions with which they join. In particular, retaining all the original material horizontal circles in parallel planes at every exact pose is subject to the [closed level rigidity theorem](R940-preserving-only-the-regular-horizontal-circles-as-parallel-planar-levels-forces-a-rigid-motion.md).