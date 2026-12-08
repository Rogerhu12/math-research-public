# Cellwise cardinal coefficients can certify the complete C² material disk chart

**Proved sufficient criterion; no unevaluated numerical chart is declared certified.** This result applies the actual basis of [the interior chart](../scripts/r940_pull_one_radial_disk_metric_through_a_true_C2_material_chart_with_a_fixed_open_collar.py). It supplies its full-domain inverse, leaving the independent spatial Gram and normal-tube questions unchanged.

## Exact chart and cell bounds

Let the Cartesian mesh width be $h=2/n$, and let $U$ be the vector-valued tensor cardinal cubic spline with coefficients $c_{ij}\in\mathbb R^2$. For $p\in\overline D$ define
$$
 Q(p)=p+v(p),\qquad v(p)=\chi(|p|)U(p).
$$
Here $\ell=-\log|p|/\sigma$, $\sigma>0$, and
$$
 \chi=H\!\left(\operatorname{clamp}_{[0,1]}
       \frac{\ell-e}{d}\right),\qquad
 H(u)=u^3(10-15u+6u^2),\qquad e,d>0.
$$
Set $\chi=1$ around zero. Thus $\chi$ is $C^2$ on the entire plane where it is used, equals zero on the positive-width outer collar $|p|\ge e^{-\sigma e}$, and equals one for $|p|\le e^{-\sigma(e+d)}$. Extend $v$ by zero outside $D$. The positive-width collar makes this extension $C^2$.

On the square cell with active coefficient block $i\ldots i+3,j\ldots j+3$, put
$$
 M_0=\max_{0\le a,b\le3}|c_{i+a,j+b}|,\quad
 M_x=h^{-1}\max_{0\le a\le2,\,0\le b\le3}
 |c_{i+a+1,j+b}-c_{i+a,j+b}|,
$$
and define $M_y$ with the analogous forward differences. Let $H_B$ and $L_B$ be upper bounds on $\chi$ and $|\nabla\chi|$ throughout this cell's intersection with $D$. Then
$$
 \sup_B\|DQ-I\|_{\mathrm{op}}
 \le \beta_B:=H_B\sqrt{M_x^2+M_y^2}+L_BM_0.                 \tag{1}
$$

To prove this, the four one-dimensional cardinal cubic weights on a cell are nonnegative and sum to one. Their derivative is the convex combination of the three forward coefficient differences, multiplied by $h^{-1}$, with weights
$$
 \tfrac12(1-t)^2,\quad\tfrac12+t-t^2,\quad\tfrac12t^2.
$$
These also are nonnegative and sum to one for $0\le t\le1$. Tensoring with the other coordinate's original nonnegative weights gives $|U|\le M_0$, $|U_x|\le M_x$ and $|U_y|\le M_y$ throughout the complete cell. Hence $\|DU\|_{\mathrm{op}}\le\sqrt{M_x^2+M_y^2}$. Apply the product rule to $Dv=\chi DU+U\otimes d\chi$ and the rank-one operator norm formula. This proves (1), including cell boundaries by continuity.

The cutoff bounds require no sampling. Its clipped coordinate varies monotonically with radius, so directed radial endpoints give an interval $[u_-,u_+]\subset[0,1]$. One may take $H_B=H(u_+)$ and
$$
 L_B\le\frac{30\max_{u\in[u_-,u_+]}u^2(1-u)^2}
 {d\sigma e^{-\sigma(e+d)}}.                              \tag{2}
$$
The maximum is at $1/2$ if that point belongs to the interval, and otherwise at the nearer endpoint. Formula (2) follows from
$|\nabla\chi|=30u^2(1-u)^2/(d\sigma|p|)$ on the transition and its vanishing in the inner core and outer collar. Entire core cells have $H_B=1,L_B=0$; entire collar cells have both bounds zero. Rectangles outside the open disk need no coefficient bound: any possible tangent point belongs to the exact identity collar.

## Whole-disk theorem and quantitative inverse

Suppose every intersecting cell has a proved bound (1), and
$$
 \beta=\max_B\beta_B<1.
$$
Then $Q$ is a global orientation-preserving $C^2$ diffeomorphism of $\overline D$ onto itself, with the original identity open collar, and
$$
 s_{\min}(DQ)\ge1-\beta,\qquad
 \det DQ\ge(1-\beta)^2,\qquad
 \operatorname{Lip}(Q^{-1})\le(1-\beta)^{-1}.               \tag{3}
$$

Indeed the zero extension of $v$ is globally $C^2$ and has $\|Dv\|\le\beta$ everywhere. Integrating along every straight segment gives $\operatorname{Lip}(v)\le\beta$. For each $y\in\mathbb R^2$, the map $x\mapsto y-v(x)$ is a contraction on the complete plane. Its unique fixed point proves that $Q$ is bijective on the plane. The estimate
$$
 |Q(x)-Q(z)|\ge(1-\beta)|x-z|
$$
gives the inverse Lipschitz estimate. The singular-value inequality follows directly from $DQ=I+Dv$. Its determinant has positive sign, because it is nowhere zero and equals one on the exterior. The local inverse theorem now gives a global $C^2$ inverse. If $y\in\overline D$ and its preimage were outside $D$, then $v(x)=0$ would imply $x=y$, a contradiction. Conversely the same uniqueness and the fixed exterior exclude the image of an interior point lying outside the disk. This establishes the disk assertion and (3).

The inverse can be computed without a conjectural global Newton basin: iterate $x_{k+1}=y-v(x_k)$. Its position error is at most
$$
 \frac{\beta^k}{1-\beta}|x_1-x_0|.
$$
Spatial first and second derivatives of the inverse are then obtained from the actual $DQ$ and $D^2Q$ at the converging point. Their continuity follows from the $C^2$ inverse already established.

## The original radial action remains available

For the common candidate $H=Q^*(\rho(|q|^2)|dq|^2)$, the maps
$\Phi_\theta=Q^{-1}\circ R_\theta\circ Q$ preserve $H$ exactly. They agree with the ordinary rotation on the entire open outer collar. The two true disks therefore still match the cylindrical action used in [the fixed-coordinate construction](R940-two-flat-collared-cartesian-disks-give-a-dense-smooth-construction-space-and-an-exact-fixed-coordinate-test-for-the-static-carrier.md). This is a coordinate extension of that construction, not a free angular metric.

If a static physical field satisfies the **continuous** tensor inequalities $(1-\epsilon)H\preceq G\preceq(1+\epsilon)H$, pulling them back by any $\Phi_\theta$ gives the same bound for every angle, since $\Phi_\theta^*H=H$. This conditional implication does not manufacture the missing static tensor bound, a physical reach certificate, or the independently required nonconstant-image moving panel.

## Executable directed enclosure

[The coefficient enclosure](../scripts/r940_bound_the_complete_C2_material_chart_from_its_cardinal_coefficients.py) reads the actual retained chart coefficients and the actual period/collar parameters. It encloses every coefficient as its exact binary rational, uses directed Arb arithmetic for (1)–(2), and verifies each displayed floating upper endpoint by a strict Arb comparison. Its radial-scale interval contains both the runtime binary constant and the exact $2\pi/P$ for the retained binary period. It covers every square meeting the disk and reports the worst bound and (3) only when $\beta<1$ is proved. No sampled Jacobian substitutes for a cell enclosure.

A failed sufficient bound is not a failure of the actual chart: a sharper direct determinant subdivision may still certify it. At the time this source is registered, the unique actual material-chart solve48020305227 is still waiting for its specified true-waist parent48017359115. The certificate is prepared for its returned coefficients; no native result for that as-yet-unreturned chart is asserted.
