# Four exact planar outlets and twenty-four independent rigid controls on the thick revised screw

**Proved.** On the [revised physical screw](R940-both-entire-endpoint-material-circles-of-the-revised-screw-band-pass-the-ordinary-and-opposite-ball-conditions.md) take the full pitch interval $[-.245,1.557]$. One can retain a fixed positive-width central strip, attach two short arms on each free edge and carry four terminal planar seats whose rigid motions can be adjusted independently in open sets in $SE(3)$. The whole connected surface has **one exact material metric**, is spatially $C^2$ and continuous in that topology, and passes both ordered opposite-center tests at $R=.87$. Its initial diameter is below $8.655$. The [two finite material witnesses](R940-the-central-material-curve-alone-certifies-both-motions-on-an-arbitrarily-narrow-open-screw-band.md) remain unchanged. The arms can be short. No lower bound of $1.20$ on their length, and no filling of the remaining boundary, is asserted.

## Why the intervening material is needed

There is no regular material arc of this screw on which the position and tangent plane are simultaneously rigid throughout the motion. In the static orthonormal frame for $d\rho^2+j^2d\xi^2$, $\xi=s+L(w)$, the two diagonal entries of the shape operator are even in $h$ and the off-diagonal entry is $h\omega/j^2$, up to a fixed sign. This follows from the [physical formulas](../scripts/r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js), including at a turning latitude by continuity. Indeed the signed height derivative and the maximizing frequency depend only on $h^2$. On a rigid arc with rigid tangent plane the unit normal and its derivative along the arc would be carried by the same rigid motions, choosing the continuous normal. Aligning the two frames at any two phases then gives identical shape-operator values on the material tangent vector to the arc. For opposite nonzero pitches of equal magnitude their difference is invertible. This excludes even a first-order direct join of a rigid open panel across such an arc.

## The two parabolic stations

Use $w_*=\pi,3\pi$ and the two edge signs $\epsilon=\pm1$. Fix a sufficiently small screw half-width $b>0$. Put $j_0=2.674$, $A=L(w_*)+\epsilon b$ and
$$
 x=\epsilon j_0(\xi-A),\qquad dy=-\epsilon\sqrt{K_m}\,dw,\qquad y(w_*)=0,
$$
where $K_m=(j_w)^2+z^2$ uses the prescribed transverse speed $z$ at zero pitch. The old domain near the edge satisfies $x\le -c y+O(y^2)$. The [rational trigonometric input](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js) gives
$$
 j_w=-1.109,\quad |z|=1.483(1-.117+.030),\quad j_{ww}=z_w=0,\quad
 L_w=.706,\quad c=j_0 L_w/\sqrt{K_m}\in(1.078,1.079).
$$
In particular $j_{yy}=0$ and $K_G=0$. In the orthonormal coordinate directions at the origin the shape has entries $q,m,m,m^2/q$. Write $T=h^2,\ M=1.557^2,\ J=j_0^2,\ u=j_w^2/K_m$ and $Y=\omega^2$. Then
$$
 q^2=((J-T)Y-Ju)/J^2,\qquad |m|=|h|\omega/J.
$$
The [certified maximum](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js) defining $Y$ is a pointwise supremum of convex functions of $T$. At $T=0$ it equals one. At $M$ the routine 'certifyCurrentMetric(input).analytic.extrema' on $h=1557/1000$ gives $1.26149<\omega<1.26150$. The trial point $w=0$ gives $Y\ge J/(J-T)$. Hence with $\alpha=.60/M$,
$$
 Y\le1+\alpha T,\qquad (J-T)Y\le J+(\alpha J-1)^2/(4\alpha).
$$
Thus $.289<|q|<.310$, $|m|<.276$, $|m/q|<.956$, and the nonzero principal curvature has magnitude $|q|+m^2/|q|<.58$. All four mouths have these bounds uniformly.

## Developing and flattening the four tongues

At each mouth continue the warping function on $y\ge0$ by $j_0+j_y(0)y$. Use the same screw parameters, point, and signed height branch at the seam. More explicitly the radius is $\sqrt{j^2-h^2}/\omega$, the primitive height derivative satisfies $\zeta_y^2=(1-r_y^2)/(1-h^2/j^2)$ and the primitive angular-clock derivative is $-h\zeta_y/j^2$. The nonzero $q$ bound keeps these roots regular on a common neighborhood. The material metric $dy^2+(j/j_0)^2dx^2$ is exact and flat on the new side. The first two jets of $j$ agree, hence all spatial two-jets agree. For comparisons the true screw and the affine continuation differ by $O(|y|^3)$ in position and $O(y^2)$ in first derivatives.

Develop this flat metric into the plane with the two coordinate directions at zero sent to the coordinate axes. Write $D=(1,1)/\sqrt2$ there. At the mouth its scalar product with the old unit edge tangent in the $(c,-1)$ direction is less than $.04$ in absolute value. The ruling of the developable is transverse to $y=0$ since $q\ne0$. Its material label $t$ is the $x$ coordinate of its intersection with $y=0$, so
$$
 t=x+(m/q)y+O((|x|+|y|)^2),\qquad \partial_D t>.02
$$
in a sufficiently small uniform developed chart. Here the kernel direction at the origin is $(-m/q,1)$. The ruling lines may be obtained by integrating the kernel. The normal is constant along each kernel curve, and differentiating the resulting normal field with respect to the transverse label shows that each curve has direction perpendicular to two fixed independent vectors $N(t),N'(t)$, hence is a straight line.

For small $d>0$ take a tongue consisting of the straight developed segments in direction $D$ starting at the developed seam $-d\le x\le0$, of length $d^{1/4}$. Use the [ruling rotation](R940-the-exact-moving-screw-strip-has-a-flat-outlet-and-six-independent-rigid-controls-with-strict-rolling.md) with a smooth cutoff rising from zero to one on $\sqrt d\le t\le 2\sqrt d$. In detail, write the unsteered chart as $C(t)+aV(t)$ on straight unit rulings. Solve $B'=B[f V]_\times,\ b_1'=-B[fV]_\times C$ with identity and zero before steering and $f=-\chi N'\cdot(V\times N)$. Both material derivatives of $B(C+aV)+b_1$ equal $B$ times their original values. The second form is multiplied by $1-\chi$. No point of the inlet is changed. The last half of the tongue is planar at all phases for sufficiently small $d$. The whole construction works on a slightly larger chart, without a uniform bound on third derivatives being needed.

Cut the old material at $0<y\le d$ back to $x\le -2d-.95y$, interpolating the edge bound back to its old value on $d\le y\le2d$. Keep the seam at $y=0$ where joined, and the old side $y<0$. These cuts miss the central half of the original strip. For $y>0$ the retained old edge satisfies $x\le-.95y$ locally, while the tongue satisfies $x\ge-d+.98y$ by its developed direction. Corners of the resulting boundary may be rounded from inside, leaving positive inlet and terminal widths. The attached side and the old side use one fixed material chart. These four changes are disjoint for fixed $b$ and small $d$.

## All pairs at the joint

All pairs away from the four distinct mouths retain the original strict margins by compactness and the [all-pitch rolling proof](R940-a-positive-width-material-arm-with-six-terminal-rigid-motion-controls-attaches-to-the-revised-screw.md#the-complete-original-rolling-test-has-returned). For any two feet $X_i,N_i$ the two residuals for opposite centers are
$$
 |\Delta X|^2-R^2|\Delta N|^2\ \pm 2R\,\Delta X\cdot(N_1+N_2).
$$
Their strict positivity away from coincidence gives the ordinary signs by the triangle inequality, and also injectivity.

Within a single shrinking tongue use a complete local chart of the same steered sheet. It is a graph over the initial tangent plane with gradient $o(1)$ and Hessian norm below $.60$, also on the intervening projected segments. Indeed on a developed disk of radius a fixed large multiple of $d^{1/4}$ the metric is Euclidean and the second derivative norm is bounded by the nonzero curvature. Its horizontal projection has derivative uniformly close to the identity and covers the smaller disk of interest. For a graph with this Hessian bound and projected chord $z_1$, the first difference of normals is at most $.60|z_1|$. The symmetric normal chord has absolute value at most $(.30+o(1))|z_1|^2$ by integrating the directional second derivative with weight $1-2s$ on $[0,1]$. Replacing unnormalized normals by unit normals costs $o(|z_1|^2)$, using the separate Taylor remainder at each end. Thus $1-(.60R)^2-.60R>0$ suffices. The same argument works in the unsteered chart combining the old $y<0$ and the affine $y\ge0$ extensions.

For an old foot paired with an unsteered new foot, this last chart already applies if $y_{\rm old}\le0$. For $y_{\rm old}>0$ replace the old point by its affine continuation. The material distance between the feet in the chart controls $y_{\rm old}$ from below up to a constant. Indeed for $y_{\rm old}\le d$ there is a horizontal gap of at least $d+.95y_{\rm old}$, and for $y_{\rm old}\ge d$ either $y_{\rm new}< y_{\rm old}/2$ or the horizontal gap exceeds $.43y_{\rm old}$. The resulting $O(y_{\rm old}^3)$ and $O(y_{\rm old}^2)$ changes to position and normal cost $o(|\Delta X|^2)$ in each residual.

It remains to check a steered point against an old foot converging to the mouth. Use a sequence $d\to0$ and extract a limiting phase. If $l$ is the length traversed on the developed ray to that point then $l\ge c_1\sqrt d$ with some $c_1>0$, by the uniform ruling chart. Normalize horizontal lengths by $\sigma=\max(l,|(x_{\rm old},y_{\rm old})|)$, heights by $\sigma^2$ and first derivatives of height by $\sigma$. In the tangent plane the limiting positions are $p$ and $vD$ with $p_x+c p_y\le0$, $v\ge0$, $\max(|p|,v)=1$. Hence
$$
 |p-vD|^2\ge .96(|p|^2+v^2).
$$
Indeed the positive part of $p\cdot D$ is at most $.04 |p|$ on this half-plane.

Choose the normal sign so that the old limiting second form is $\kappa P\otimes P$, $|P|=1$, $0<\kappa<.58$. Write $a=P\cdot p$ and $b_2=P\cdot vD$. The limiting old height and gradient are $\kappa a^2/2,\kappa aP$. On the new side the Hessian up to $o(1)$ is $\lambda\kappa P\otimes P$ for a multiplier in $[0,1]$, by the exact steering formula and convergence of all frames to the mouth. Integrating along the developed ray from its inlet, whose distance to the mouth is $o(\sigma)$, gives new height $\kappa b_2^2\int_0^1(1-s)\lambda(s)ds$ and gradient $\kappa b_2 nP$, with $n=\int_0^1\lambda(s)ds$. One may take a weak-star subsequence of the multipliers. In the developed coordinates the horizontal displacement on the segment has derivative $D+o(1)$, so the same formulas hold over the horizontal plane.

The squared normal term after division by $\sigma^2$ is at most $\kappa^2\max(a^2,(a-b_2)^2)\le\kappa^2|p-vD|^2/.96$. The absolute symmetric chord after division by $\sigma^2$ is
$$
 \kappa\left|a b_2(1-n)+b_2^2\int_0^1(2s-1)\lambda(s)\,ds\right|
 \le \kappa(|a b_2|+b_2^2/4)
 \le \kappa\frac{1+\sqrt{17}}8 (|p|^2+v^2).
$$
Consequently each normalized residual divided by $|p-vD|^2$ is at least
$$
 1-\frac{(.58R)^2+2(.58R)(1+\sqrt{17})/8}{.96}>.061.
$$
This rules out every violating sequence. The estimates apply simultaneously to all four mouths. Taking $d$ sufficiently small also preserves the strict initial diameter bound because all new feet tend to the old ones.

## Rigid terminal motions

In the planar last half of each tongue place a scaled copy of the [six smooth bending zones](R940-a-positive-width-material-arm-with-six-terminal-rigid-motion-controls-attaches-to-the-revised-screw.md#an-actual-six-parameter-terminal-frame). Scale the spacing and cut down the lateral width as necessary. The nonzero twist determinant for sharp hinges remains nonzero after scaling, which multiplies the three translation rows by a common positive factor. The cited analytic coefficient argument gives positive smooth zone widths and arbitrarily small base angles with full-rank terminal map. At fixed $d$ these changes may be arbitrarily small in $C^2$. The remote tests are strict on compact pairs away from the diagonal, and the changed local charts retain the graph estimate. The four terminal maps in their own moving base frames have independent controls. The inverse function theorem on each gives twenty-four independent terminal coordinates with continuous dependence on time, keeping the exact metric.

This result resolves the first-jet and fixed-metric cost of putting four short rigid seats on the revised screw. The free edges between the seats and the remote sides of a thick closing surface still have to be joined with the same metric.
