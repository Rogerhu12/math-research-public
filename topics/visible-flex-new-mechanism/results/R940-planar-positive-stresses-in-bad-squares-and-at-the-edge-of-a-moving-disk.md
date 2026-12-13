# Positive planar stresses on exceptional squares and on the rim of a growing disk

**Proved.** The following estimates allow a pointwise expansion test even with uncontrolled *directions* of the compression and with no modulus of the curvature. They concern a flat blow-up, before application to the [fixed middle problem](./R940-a-positive-floor-with-slack-requires-spatial-curvature-oscillation-after-forgetting-the-labels.md).

Let $T$ be a symmetric positive semidefinite matrix of measures on a closed disk, divergence free in its interior. Write $\mu=\operatorname{tr}T$. Denote concentric subdisks about an interior point by $B_s$. Suppose $B_R$ has closure in the interior. In all the estimates $0<b<1/10$.

1. Take a finite indexed family of squares $Q_i$ of side at most $A\ell$ inside $B_{(1-2b)R}$, with centers of bounded multiplicity at distance $\ell$ (each $\ell$-ball contains at most $A$ centers). Suppose $100(1+A)\ell<bR$. Then
$$
 \sum_i \lambda_{\min}(T(Q_i))
 \ \le\ C(A,b) \frac{\sqrt{\#\{i\}}\ell}{R}\ \mu(B_{(1-b)R}).        \tag{1}
$$
In particular for any fixed bound on $\mu$, **off a small area of squares the estimate is not needed, and on those squares a single line per square captures nearly all the mass in aggregate**. It is the lesser eigenvalue of the *integral* that is bounded. Directions inside one square may vary.
2. If $w(r)$ is nonnegative, bounded and nonincreasing on $[0,R]$ then, writing $n$ for the radial unit vector,
$$
 \int_{(1-4b)R<r<R}w(r)\, n^t\,dT\,n
       \ \le\ \frac{4b}{1-4b}\int_{B_R}w(r)\,d\mu .                   \tag{2}
$$
3. For any $s$ with $B_{2s}$ in the interior one has
$$
                  \mu(\overline B_r)\le (r/s)\mu(B_{2s}),\quad 0<r<s. \tag{3}
$$

Here and below a test using this cone can produce a single smooth, compactly supported tangent correction. Namely for a continuous symmetric matrix $G$ on the closed original disk, if
$$
                   \int G:dT\ge0
$$
for all these $T$, then for every $\epsilon>0$ there is a smooth vector function $V$ compactly supported in its interior such that $G+DV+DV^t>-\epsilon I$ everywhere. Indeed otherwise the affine space adding such derivatives to $G+\epsilon I$ misses the open cone of strictly positive matrices in the uniform norm. Separation and representation of continuous linear functionals by measures give a nonzero positive matrix measure annihilating the derivatives, hence divergence free in the interior, with nonpositive pairing with $G+\epsilon I$. The boundary is included in this argument.

## The two directional estimates

We prove the needed determinant estimate directly. Normalize $R=1$. Smooth $T$ by a nonnegative even smooth convolution kernel supported at radius $4(1+A)\ell$, bounded below by $c(A)/\ell^2$ at radius at most $2(1+A)\ell$. The smooth result $S$ on $B_{1-3b/2}$ is positive and divergence free with trace integral at most $m=\mu(B_{1-b})$. On this simply connected disk write
$$
         D^2u=\begin{pmatrix} S_{22}&-S_{12}\\-S_{12}&S_{11}\end{pmatrix}.
$$
The two closed rows integrate to first derivatives, which integrate again by symmetry. Subtract an affine function so both $u$ and its gradient have mean zero. Two applications of the $L^1$ Poincaré inequality give $\int |u|\le C m$. On $B_{1-7b/4}$ convexity then gives $|\nabla u|\le C_b m$. For detail, on a slightly larger interior disk the upper bound for $u$ follows from averages over balls. To bound it below at $x$, integrate $u(x)\ge 2u((x+y)/2)-u(y)$ on a fixed small ball about $x$. Difference quotients against these two bounds control the gradient on the smaller disk. Adding $\alpha |x|^2$ makes the gradient injective, so change of variables and then $\alpha\downarrow0$ yield
$$
                \int_{B_{1-7b/4}}\det S\le C_b m^2.
$$
On the $\ell$-ball about the center of $Q_i$, $S\ge c(A)\ell^{-2}T(Q_i)$ in matrix order. Thus the integral of $\det S$ there is at least $c'(A)\ell^{-2}\lambda_{\min}(T(Q_i))^2$. Sum using bounded overlap, and use Cauchy–Schwarz. This proves (1), including after scaling back.

For (2), test the divergence with $x\phi(r)$ in coordinates centered on the disk. This gives
$$
          \int\phi(r)\,d\mu +\int r\phi'(r)n^t\,dT\, n=0 .
$$
The pushforward in $r>0$ of $r n^t\,dT\,n$ has density $\mu(B_r)$, by integration of the distributional identity. There is no added constant, as can be seen with tests constant near zero and then zero near the outer radius. In particular the radial measure has no atoms on positive radii. Using $w(r)\mu(B_r)\le\int_{B_r} w\,d\mu$ gives (2). Since the trace dominates the radial part, the function $\mu(B_r)/r$ is nondecreasing in distributions for positive radii. Taking one-sided limits gives (3).

## Use with one primitive per bad square

For example suppose $G_i$ is supported in $Q_i$, $|G_i|\le K$, and for each fixed unit vector $e$ we can add a compactly supported symmetric derivative $DV_e+DV_e^t$ there so that the resulting $H_i$ has norm at most $K'$ and $e^tH_i e\ge a_i$ for a bounded scalar function $a_i$ supported there. For a given $T$ take the greater eigenline of $T(Q_i)$ as $e$. Testing on the polar matrices of $T$ or using Cauchy–Schwarz for measures gives
$$
 \int G_i:dT \ge \int a_i\,d\mu
 -C(K'+\|a_i\|_\infty)\big(\mu(Q_i)\lambda_{\min}(T(Q_i))\big)^{1/2}.
$$
The choice of $e$ can depend on $T$. The sum of these errors is controlled by (1) and bounded overlap, even though the desired final tangent correction must work on *every* line. On the rim an analogous estimate uses the local tangent of the circle and (2). The final separation above is what removes dependence of the correcting field on $T$.
