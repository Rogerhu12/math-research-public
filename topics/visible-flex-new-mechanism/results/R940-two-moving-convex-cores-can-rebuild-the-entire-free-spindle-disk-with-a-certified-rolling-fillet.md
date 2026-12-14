# Rebuilding the entire free spindle disk while preserving a uniform normal tube

For each of the two parameter paths below there is a continuous family of closed star-shaped $C^{1,1}$ spheres of reach at least $.202$ for **every** $a\in[.66,.83]$. Each contains the entire prescribed [inclined moving spindle disk](R940-every-latitude-of-the-full-inclined-spindle-patch-survives-on-one-calibrated-nonconvex-movie.md) and an open neighborhood of it with its original position. Smoothing with respect to the spatial variables gives closed $C^2$ families of reach $>.201$ with that disk fixed. The complementary physical disk and its concave circular fillet both move. The construction gives actual positions for a subinterval of the original motion. The common metric on the complementary disk remains to be found.

Put $t=(a-.66)/.17$, $R=.202$, $R_2=.225$. The first solid $\Omega_1$ is the former capped spindle, cut at $v=1.03$ and tangent there to a spherical cap of radius
\[
 d_a=\frac{a\cos(1.03)}{\sqrt{1-a^2\sin^2(1.03)}}.
\]
The second solid is $\Omega_2=K+B_{R_2}$. The core $K$ is the sum of the centered $xz$-disk of radius $d$ and the box with center $(c,0,0)$ and half-widths $(w_x,w_y,w_z)$. The five listed numbers are $(c,d,w_x,w_y,w_z)$. Interpolate each entry linearly in $t$.

| Endpoint | Exact decimal entries |
|---|---|
| $.66$, both paths | $(-.42653418,.58156254,.10000000,0,.32000000)$ |
| $.83$, path 0 | $(-.30182243,.29402582,.37323139,.10093632,.08897410)$ |
| $.83$, path 1 | $(-.17097910,.32454166,.13724855,.08396036,.09668917)$ |

For a spatial point $Y$, translate by $-(c,0,0)$ and subtract its coordinatewise projection onto the centered box. Write the residual as $(u,v,w)$ and put $b=(1-d/\sqrt{u^2+w^2})_+$, taking $b=0$ at zero. Then $\delta(Y)=(bu,v,bw)=Y-\pi_KY$. This follows first by minimizing over the box independently in the three coordinates, then over the planar radial extent. The residual is one-Lipschitz. Its change at fixed $Y$ along this linear family is at most
\[
 (|\Delta c|+|\Delta d|+|(\Delta w_x,\Delta w_y,\Delta w_z)|)\,|\Delta t|.
\]

Inflate both solids by $R$, take their union, then erode by $R$. The spindle's circular principal radius is at least $d_a$, its other principal radius is its reciprocal on the original part, and the tangent cap has both radii $d_a$. Thus $\Omega_1$ is a convex $d_a$-parallel body. The lower bound on the radii also holds across the tangent join by integration or smoothing the support function. At a common point $Y$ of the two inflated boundaries, let $n_1$ be the first outward normal and $n_2=\delta(Y)/L_2$, where $L_2=R_2+R$. Write $L_1=d_a+R$, $T=2R$. The certified strict inequality is
\[
 n_1\cdot\delta(Y)>
 \frac{T^2-\sqrt{(L_1^2-T^2)(L_2^2-T^2)}}{L_1}. \tag{1}
\]
It says that the angle between the two normals is less than $\arccos(T/L_1)+\arccos(T/L_2)$. Therefore the full segment joining $L_1 n_1$ to $L_2 n_2$ has distance strictly greater than $2R$ from zero. The right side of (1) decreases with $a$.

For clarity, let $E$ be the closed complement of the open inflated union. Each proximate inward normal to $E$ at a contact comes from a positive combination of the two active outer lengths. This is the normal cone rule, since (1) gives a common strictly outward direction there. For each active vector $V_i=L_i n_i$ one has $-\langle V_i,z-Y\rangle\le |z-Y|^2/2$ for $z\in E$ by expanding the interior tangent ball of the inflated component. Averaging and dividing by the length of the positive combination gives the unique projection inequality beyond distance $2R$. Single active boundaries have radii $L_i>2R$ as well. The level $d_E=R$ has a tube of radius $R$. Both original solids contain the centered $.225$-ball, because $d+w_x-|c|>.24$ along both paths. The inflated union and its erosion are star-shaped with an open centered ball in the kernel, so this level is a single sphere. The same argument, with a slightly larger rolling radius and correspondingly larger inflation, applies by the strict margins over the compact contact set. This gives room for local smoothing of the signed distance away from the retained disk. Local curvature follows from the parallel-surface Hessian bound in a sufficiently narrow tube. Uniform $C^1$ convergence and the two-point rolling inequality transfer the separated pairs; the local graph estimate covers the remaining nearby pairs. The spindle is smooth on a neighborhood of the retained disk, whose largest latitude is $1.025$.

## Complete verification

On the quarter meridian use $G=a\sin v$, $H=\sqrt{1-G^2}$, $Z=\int_0^v\sqrt{1-a^2\sin^2 u}\,du$. Inflation moves $(a\cos v,Z)$ to $(a\cos v+RH,Z+RG)$. The second chart covers the entire cap by normalizing the linear interpolation between $(H(1.03),G(1.03))$ and $(0,1)$. The half azimuth is $0\le\varphi\le\pi$, using both $y,z$ mirrors. A closed parameter box is discharged if its distance range misses $L_2$ or if (1) holds throughout its possible contacts. Independently the old point survives when $|\delta(Y)|>L_2$ at its outward center. The code checks this on every box that can meet $v\le1.025$ and $\cos v\cos(a\varphi)+.157-.29\sin v\ge0$.

Here are the bounds used for the box radii. In the first chart, the separate derivative bounds in $(t,v,\varphi)$ for $Y$ are $(.40,1.25,1.04)$, and for $n_1$ are $(.22,1.20,1)$. They follow by differentiating the preceding formula and using $H>.70$. On the cap the corresponding bounds in $(t,u,\varphi)$ are $(1.10,1.64,1.04)$ and $(.32,2,1)$: the vector being normalized has length at least $1/\sqrt2$, $d_a<.62$, $|\partial_a d_a|<1.51$, and the cap center is $Z(1.03)-d_a a\sin(1.03)$. More precisely $d_a<.611$ on this interval, giving $2(d_a+R)<1.64$. The integrand's second derivative in absolute value is below $3$, so 64 midpoint panels give $Z$ with absolute error $<.000035$. At an actual contact, if the position/core error for the residual is $e$ and the normal error is $s$, the lower error in its dot product is at most $e+L_2s$. The $2\cdot10^{-8}$ elementary arithmetic allowances are additional to the quadrature error. The sine/cosine polynomials are the same degree-35/36 Taylor polynomials on $[-\pi,\pi]$ used by the [original physical energy verifier](R940-two-actual-short-spindle-returns-require-more-than-six-percent-metric-error-under-every-interior-registration.md). For the radial shrink at length well below $d$ the output is exactly zero, regardless of the large auxiliary quotient. Near the threshold, and throughout the nonzero branch, its denominator exceeds $.29$. All other elementary quantities in the accepted bounds have magnitude below $100$. IEEE binary64 accumulation of the 64 integrand values has absolute error below $10^{-11}$; the decimal, square-root, threshold and other elementary operations are covered by the stated allowances.

| Path | Closed boxes tested, spindle plus cap | Positive terminal boxes | Smallest hard distance margin | Smallest contact dot margin |
|---|---:|---:|---:|---:|
| 0 | 24,488 + 8,144 | 21,931 + 7,630 | $>.00001462$ | $>.00001277$ |
| 1 | 21,512 + 8,056 | 19,327 + 7,553 | $>.00001264$ | $>.00001753$ |

Every subdivision replaces one box by all eight closed children. There are no unresolved boxes. [Complete geometric source](../scripts/r940_verify_the_complete_moving_fillet_and_full_spindle_disk_for_two_deforming_rectangular_cores.py) · [Native run 49259092162](https://github.com/Rogerhu12/math-research-public/actions/runs/49259092162).

## Observed change of the actual disk responses

Before rounding the fitted entries to eight decimal places, the two paths lowered the independent 44-ring, 12-boundary-mode Dirichlet discrepancies from $.118506$ to $.080096$ and $.071653$, respectively. On path 0 the sampled complementary areas were $5.72461$ and $5.71344$. On path 1 they were $4.85685$ and $5.71344$. The direct comparisons use a harmonic extension on each physical return separately. The five-degree world Stokes tests moved from $.092779$ to $.063394$ and $.056926$, respectively. These are quadrature results on the endpoint disks, with no rigorous estimate of the boundary-response discretization error. They motivate actual geometry changes while the complete rolling and hard-patch bounds above have an independent closed-box verification. The required $10^{-6}$ full-disk common metric remains open. [Physical response calculation](../scripts/r940_move_the_two_convex_receiver_cores_and_rebuild_their_complete_rolling_fillets.py) · [Native run 49258447996](https://github.com/Rogerhu12/math-research-public/actions/runs/49258447996).
