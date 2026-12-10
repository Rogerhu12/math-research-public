# Full-time normal-ball and shape-operator bounds on moving-chart sites

Use the [time-dependent material construction](./R940-moving-the-two-complete-lids-in-a-rotating-chart-forces-a-finite-nonradial-material-spectrum-and-a-time-enclosure.md). Fix a shifted coordinate label at each site. The labels in the estimate need not remain at fixed material coordinates because the desired tube is a property of the entire image at a given time. Suppose each site's physical position and two spatial derivatives are affine in $1,\cos\psi,\sin\psi$. This holds also for a reflected chart evaluated at $-\psi$, with the reflection and the sign adjustment to transport the normal. The estimates of this note use a full period of auxiliary phases.

## A positive trigonometric denominator

For a scalar polynomial of trigonometric degree at most $d\ge1$,
$$
 \|p''\|_\infty\le d^2\|p\|_\infty .
$$
Here is an elementary verification. For nodes $s_j=j\pi/d$, $0\le j<2d$, the cardinal function
$$
 L(s)=\frac{1+2\sum_{k=1}^{d-1}\cos(ks)+\cos(ds)}{2d}
     =\frac{\sin(ds)\cot(s/2)}{2d}
$$
has value one at zero and zero at the other nodes. Its translates interpolate up to an omitted multiple of $\sin(ds)$, which has zero second derivative at zero. Indeed a degree-$d$ polynomial vanishing at all these nodes is a multiple of that sine by multiplying by $e^{ids}$. Hence $p''(0)=\sum_j L''(-s_j)p(s_j)$. The diagonal coefficient is negative by the finite cosine sum. The other coefficients have signs $(-1)^{j+1}$ by the cotangent formula. Applying the rule to $\cos(ds)$ evaluates the sum of absolute values as $d^2$. Shifting proves the bound.

If $0\le p\le M$, subtract $M/2$ before applying this estimate. The loss from a true extremum to the nearest of $m$ equally spaced phases is at most
$$
 h_d M,\qquad h_d=\tfrac14(d\pi/m)^2 .
$$
Thus a nonnegative polynomial with sampled minimum $a$ and maximum $b$ lies throughout the time interval in
$$
 [a-h_d B,B],\qquad B=b/(1-h_d)
$$
if $h_d<1$. Write $\mathcal S_d(a,b)=B/(a-h_dB)$ whenever the denominator is positive. This also bounds the ratio of the global maximum to minimum across a family of nonnegative polynomials when the samples use joint extrema. Apply the same loss bound to each member using the common global upper bound.

## A ratio test

Suppose nonnegative $U,V$ have degree at most $d$, $V>0$, and $\max V/\min V\le\Gamma$. If $U/V\le L_m^2$ at the sampled phases, then
$$
 \max\sqrt{U/V}\le L_m/\sqrt{1-h_d\Gamma}
$$
provided $h_d\Gamma<1$. In fact for $L^2=\max U/V$ the polynomial $L^2 V-U$ is nonnegative, has a zero and is at most $L^2\max V$. A grid neighbor of the zero therefore has value at most $h_d L^2\max V$ and at least $(L^2-L_m^2)\min V$. This argument avoids differentiating a normalized unit normal.

## The two applications

At a chart site write $M=X_x\times X_y$, $a=|M|^2$. A fixed positive scaling of each coordinate tangent can be used, including the radial comparison scales. When testing curvature, use the corresponding linear combination of physical second derivatives with the same tangent coefficients. Let $\Gamma_a$ be the estimate $\mathcal S_4$ for $a$. Let $\Gamma_g$ be the estimate $\mathcal S_2$ for $|dX(v)|^2$ using the joint sampled extrema over all unit coefficient vectors $v$ in this coordinate frame. These extrema are precisely the smallest and largest Gram eigenvalues over the grid. They require no directional discretization.

1. For a radius $r$, the squared dimensionless normal curvature in the direction $v$ has
$$
 U=r^2(M\cdot X_{vv})^2,\qquad V=a|dX(v)|^4 .
$$
Use $d=8$, $\Gamma=\Gamma_a\Gamma_g^2$. The numerator has degree at most six, the denominator degree at most eight. The sampled $L_m$ may be the largest absolute dimensionless principal curvature at this site. Apply the ratio test separately at each fixed $v$ with these uniform constants, then take the supremum.

2. For another site $Y$ take $D=Y-X$ and let $\Gamma_D$ be $\mathcal S_2$ for $|D|^2$. The squared normal-ball quotient has
$$
 U=4r^2(M\cdot D)^2,\qquad V=a|D|^4 .
$$
Use $d=8$, $\Gamma=\Gamma_a\Gamma_D^2$. The reversed ordered pair uses its own first normal. The strict lower test for $|D|^2$ also checks distinctness of these sites at all phases. At the waist and the axial poles of the indicated motion the normals are constant in the moving chart, so one may use a fixed unit normal for this second test. The curvature at the waist is fixed by the common two-jet and the prescribed pole travel is a translation to second order there.

The [implementation](../scripts/r940_solve_a_nonradial_material_metric_and_the_true_moving_space_lids_in_the_rotating_angular_chart.py) reports both sampled and enclosed ratios when the denominator tests hold. The argument is exact for exact finite extrema or outward bounds. It supplies time control **at the chosen sites**. Distinctness of the sampling sites is not a global embedding theorem. To infer a tube for all points one must also control the spatial variation, including nearly coincident labels and both sides of the seam.

## Higher phase orders in the actual solve

If the position has harmonics through order $H$, the same proof uses $\mathcal S_{4H}$ for $a$, $\mathcal S_{2H}$ for directional length squared and squared chord, and $d=8H$ for either ratio. This follows from the degrees $2H$ for $M$ and $H$ for a chord or a second derivative. In particular the second order position fit uses degrees $8,4,16$ respectively. The bounds are stated for a fixed choice of all coefficients.
