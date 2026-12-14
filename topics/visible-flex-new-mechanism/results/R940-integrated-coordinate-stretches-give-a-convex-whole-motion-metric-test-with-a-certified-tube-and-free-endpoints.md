# Nonlinear coordinate changes with a convex whole-motion metric test

**Proved.** On the [certified 40-span motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time), vary each world coordinate by an increasing odd function of that coordinate and of time. There is an explicit class with both endpoint shapes free in which every motion has initial diameter below $2.986640$, reach above $.2986845$ at every time and, at one common time, material displacement above $.30008D_0$ and positive image displacement. At fixed relative metric tolerance, finding a motion in this class and a single comparison metric is a convex feasibility problem. The coefficients of the actual length squares depend affinely on the physical controls at every material point, clock and tangent direction.

## Actual positions, tube and marks

Write $X_t$ for the certified position, with $|X_t|<2$, initial diameter below $2.98646$ and reach at least $R=.298749$. Set $m=.000120$ and $\nu=10^{-6}$. On the first temporal half choose, independently for world axes $a=1,2,3$ and spatial indices $j=0,1$, functions $b_{aj}(t)$ with values in $[-120,120]$. Choose them continuous and piecewise quadratic on the half-link partition. Bounding each real Bernstein control by $120$ suffices. At the middle require the two horizontal controls to agree in value for each $j$, and extend to the second half by the original exchange of horizontal axes and time reversal. No initial control needs to vanish. For $|u|\le2$ let
$$
 k_a(t,u)=1+\nu\big[(1-u^2/4)b_{a0}(t)+(u^2/4)b_{a1}(t)\big],\qquad
 H_{t,a}(x)=\int_0^{x_a}\sqrt{k_a(t,u)}\,du .
$$
Use the actual position $Y_t=H_t(X_t)$. Each coordinate map is regular on the bounded interval containing the surface and its chord hull. The motion is continuous in spatial $C^2$ and preserves the three mirrors. The squared singular values of $DH_t$ lie in $[1-m,1+m]$. Also $|\partial_u k_a|\le2m$, so $\|D^2H_t\|\le m/\sqrt{1-m}$. The three diagonal Hessian entries act in different world components. The straight-line chord between images is bounded below by $\sqrt{1-m}$ times the old chord, by coordinatewise monotonicity. At a foot $x$ the normal is proportional to $DH_t(x)^{-\top}N(x)$. Taylor's formula on the chord and the original two-sided normal chord bound give
$$
 \operatorname{reach}(Y_t)\ge
 \frac{R(1-m)}{\sqrt{1+m}+Rm/\sqrt{1-m}}
 >.2986845 > .1\sqrt{1+m}\,(2.98646).
$$
This also proves embeddedness. The diameter bound follows from the upper Lipschitz constant $\sqrt{1+m}$.

All points move from their old positions by at most $d=2(1-\sqrt{1-m})<.000120004$. Use the original first two large axial half-chords $X_0,X_1$ and short initial half-chord $Y_0$ from the [interval evaluation](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#separate-endpoint-and-marked-pair-estimates). The final marked axial half-chord exceeds its value at the previous vertex by at least $X_0-X_1-2d>.000552$. Every value in the last half-micro-unit interval below the new endpoint occurs. The half-chord gains over the same initially short material pair there exceed
$$
 X_0-Y_0-2d-.0000005>.30008\sqrt{1+m}\,(2.98646).
$$
Each such axial radius is a critical value on its own image by mirror symmetry. The initial radial function has a set of critical values of measure zero by Sard's theorem. Select a value outside that set. Both inversion centers are uniquely zero, so a rigid congruence at that time would preserve the radial critical values. This proves the two displacement assertions at the same clock.

## The simultaneous convex problem

Fix a putative relative error $0\le e<1$ and put $q=(1+e)/(1-e)$. Denote $G_t=Y_t^*e_{\rm Eucl}$. For a material tangent vector $v$ there is the exact identity
$$
 G_t(v,v)=\sum_{a=1}^3 k_a(t,X_{t,a})\,\big(dX_{t,a}(v)\big)^2 .
$$
The world integral defining the position does not have to be approximated to evaluate this metric. Seek the physical coefficient vector $b$ together with a symmetric form $L(p)$ at each material point such that
$$
 G_t(p)\preceq L(p)\preceq q G_t(p)\qquad\text{for all }p,t .
$$
The intended static comparison is $h=L/(1+e)$. Every displayed inequality is linear in $b,L$ for fixed $q$. Positive definiteness of $L$ follows from the first inequality.

In a fixed tangent plane take any signed collection of observed unit material directions with their actual observation times. Give them nonnegative weights $\lambda_i$ summing to one. If their signed rank-one sum vanishes, then every feasible $b$ must satisfy
$$
 \sum_{i\in +}\lambda_i G_{t_i}(v_i,v_i)
 \le q\sum_{i\in -}\lambda_i G_{t_i}(v_i,v_i).
$$
Conversely these tests with at most four observations per collection imply local feasibility. Add the two matrix constraints at one fixed time to bound any feasible center in the three-dimensional space of symmetric forms. Infeasibility of the complete system is then detected by a finite subsystem by compactness. Finite linear separation gives a positive normalized balance as above. An extreme balance has at most four nonzero weights since normalization and the three entries of the signed matrix give four linear equalities. Equivalently one may first bound the center by finitely many directional inequalities at the fixed time. The directions along a basis and its sum and difference already bound all three entries.

Consequently all tests, across the sphere and the entire clock, cut affine half-spaces in the *same* finite vector $b$. If this system is infeasible in a prescribed compact convex control set of affine dimension $d$, then it is already infeasible on at most $d+1$ tests. Indeed compactness gives a finite subfamily and Helly's theorem applies in the affine hull, with each test intersected with the control set. If the system is feasible, a common smooth $h$ exists at every strictly larger relative tolerance. At each point take a feasible local center and scale it by a factor strictly between $1$ and the ratio of the enlarged $q$ to the old $q$. A smooth local extension of that form remains strictly feasible on a neighborhood for all times by compactness. A finite partition of unity preserves both strict inequalities. This last enlargement allows boundary cases of the closed convex tests.

On each temporal half-link the true $X_t$ and $dX_t$ are cubic polynomials or lower. The factors $X_{t,a}^2$, $(dX_{t,a}(v))^2$ and $b_{aj}$ thus have degrees at most $6,6,2$. The physical Gram polynomial has degree at most $14$ and admits ordinary de Casteljau time tests. The [solver for the nonlinear coordinate maps](../scripts/r940_change_each_world_coordinate_by_its_integrated_squared_slope_on_the_actual_whole_macro_motion.py) implements the Bernstein products, recovers actual continuous clock and tangent contacts on spatial samples, and uses their signed balances as cuts on all world-coordinate controls. The simpler [constant-in-space derivative controls](../scripts/r940_solve_the_whole_time_world_axis_metric_program_on_actual_cubic_positions_with_full_tangent_tests.py) use degree eight. Neither a sample optimum nor the existence of the convex formulation certifies that this family attains one ppm.

The method also permits other prescribed spatial profiles that are even in the coordinate. The same tensor identity remains affine if $k_a$ is an affine linear combination of them. The tube estimate requires separate uniform bounds on $k_a$ and $\partial_u k_a$. No such changes are made to the degree-fourteen numerical input above.

## Coupled cubic changes in world coordinates

The earlier [40-span result](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#a-uniform-class-of-non-affine-position-changes) proved a uniform tube for these twelve cubic monomials with both chronological endpoints fixed. Its [cubic fit](../scripts/r940_equivariant_world_cubic_deformations_of_the_forty_span_positions_and_the_independent_focal_retest.py) tested the physical updates on a second grid. The following bounds use the same spatial span with quadratic time coefficients, free chronological endpoints, a uniform tube estimate and a whole-clock convex metric test. For both exchanged endpoints use the same coefficient convention as above. Set all coefficients to zero at the middle. At each time and for a world point $x$, define
$$
  H_a(x)=x_a+W_a(x),\qquad
  W_a(x)=10^{-6}x_a\left(c_{a0}+\sum_{b=1}^3c_{ab}x_b^2/4\right).
$$
Each coefficient is quadratic in Bernstein form on every temporal half-link. At each of its three control points impose, for every $a$ and $b$,
$$
 |c_{a0}|+3\sum_m |c_{am}|\le70,\qquad
 |c_{b0}|+\sum_m |c_{bm}|+2\sum_a |c_{ab}|\le70.
$$
These inequalities persist throughout each half-link. On the convex hull of the original surfaces $|x|\le2$. The two bounds control the row and column sums of $DW$ respectively, since
$$
 10^6\partial_b W_a=
 \delta_{ab}\left(c_{a0}+\sum_m c_{am}x_m^2/4\right)+x_ax_bc_{ab}/2 .
$$
Consequently $\|DW\|_{\rm op}\le s=70\cdot10^{-6}$. For unit directions $u,v$ the absolute value of each component of $D^2W[u,v]$ is at most $3\cdot10^{-6}\sum_m|c_{am}|$. Thus $\|D^2W\|\le\sqrt3s$. Every true position $H_t(X_t)$ is an embedding. Applying the normal-chord estimate above, with lower and upper Lipschitz factors $1-s,1+s$, gives
$$
 \operatorname{reach}(H_t(X_t))\ge
 \frac{(1-s)^2\cdot .298749}{1+s+.298749\sqrt3s}>.29867545 .
$$
The new initial diameter is below $2.9864602(1+s)<2.986670$. Each point changes by at most $2s$. The same two axial material pairs as above have a half-chord gain exceeding $.896484760639-4s-.0000005>.300068D_0'$ on the last half-micro-unit interval. The endpoint interval exists since the original increase is greater than $.00079$ and the loss is at most $4s$. The maps preserve all three coordinate mirrors. The same critical-value choice on the interval gives positive image displacement at a time attaining this material bound.

For the actual material vectors $V=dX_t$ and $L=DW(X_t)$, let
$$
  P_t=V^\top(I+L+L^\top)V,\qquad
  G_t=(d(H_t\circ X_t))^\top d(H_t\circ X_t).
$$
The tensor $P_t$ is affine in all physical coefficients. Simultaneously on the entire material surface, clock and tangent circle,
$$
 P_t\le G_t\le(1+\xi)P_t,\qquad \xi=\frac{s^2}{1-2s}.
$$
Indeed $G_t-P_t=V^\top L^\top L V$ and $P_t\ge(1-2s)V^\top V$. Write $e$ for a feasible maximum relative error against one free common target for $P_t$. The corresponding target for $G_t$ may be multiplied by the midpoint of $1-e$ and $(1+\xi)(1+e)$. The additional relative cost then equals
$$
  \frac{(1-e^2)\xi}{2+(1+e)\xi}\le\frac{\xi}{2}.
$$
Starting from $G_t$, divide its lower bound by $1+\xi$ and use the same midpoint normalization. Thus the optimal common-target price of the true physical family and that of the affine tensors differ by less than **.002451 ppm**, including after taking infima over the allowed controls. This target rescaling requires a free comparison metric.

The original positions and their material derivatives are cubic in time on each half-link. The affine tensor $P_t$ has degree at most 14, and the true $G_t$ has degree at most 22. The [physical position solver](../scripts/r940_move_the_entire_thick_sphere_by_three_coupled_cubic_world_coordinate_maps.py) uses the degree-14 tensor and the global remainder above. It fits all twelve coefficient functions together, updates the active material points on two entire spatial grids and evaluates the resulting positions on two further grids. Certifying the continuous spatial domain at one ppm still requires a successful choice of coefficients and spatial enclosure.


## Degree-five world maps on the same whole motion

Put $\mu=10^{-6}$ and $z=x/2$. In each world component take
$$
 W_a(x)=2\mu\sum_{|\alpha|\le2} c_{a\alpha} z^{m(a,\alpha)},
 \qquad m(a,\alpha)=2\alpha+e_a ,
$$
where $e_a$ is the $a$th coordinate vector. This gives thirty spatial coefficients. At every quadratic temporal Bernstein control impose all three bounds
$$
 \sum_\alpha |m(a,\alpha)|\,|c_{a\alpha}|\le70,\qquad
 \sum_{a,\alpha}m_j(a,\alpha)|c_{a\alpha}|\le70,\qquad
 \sum_\alpha |\alpha|(2|\alpha|+1)|c_{a\alpha}|\le70
$$
for each indicated row $a$ or column $j$. The cubic controls above, extended by zero in degree five, satisfy the third bound by their row budgets. The resulting class contains the full preceding one.

On the box $|z_i|\le1$ the first two sums bound the absolute row and column sums of $DW/\mu$. For each component the total absolute sum of the second partial derivatives divided by $\mu$ is at most $\frac12\sum_\alpha |m|(|m|-1)|c_{a\alpha}|$, the third sum. Thus the same $s$, $\sqrt3s$, reach, diameter and simultaneous displacement bounds hold. Since $DW(X_t)$ has temporal degree at most $4\cdot3+2=14$, the affine comparison and true Gram tensors have degrees at most $20$ and $34$ on each half-link. The same $.002451$ ppm bound applies to their optimal prices. The [whole-time implementation](../scripts/r940_move_the_entire_thick_sphere_by_equivariant_degree_five_world_maps.py) starts from the twelve-field control vector and fits the full thirty fields. These derivative estimates certify geometry for every feasible control vector. A whole-surface one-ppm metric estimate still needs physical coefficients and spatial verification.
