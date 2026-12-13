# R3136. Exact simultaneous chord cones and coupled time controls on the full 393 motion

Take the full $P=Q_6F+C_{393}$ of R3116 on the original marked sphere. We give a finite second-order cone test on the **original 392 closed intervals** that preserves correlations between the clock, tangent correction, height, gradient and motion of the chord. The only degree increases needed in time are elevations of known polynomial data and increases in the trial spaces. There need be no subdivision of a physical interval. Under the same strict pointwise feasibility hypothesis as below, some finite test passes. The actual required feasibility at $.01$ ppb remains open.

## A vector for an ordered pair

Use the unscaled constants $d,b,A,C$ of R3088. Let $K$ be any nonempty compact convex set of possible simultaneous differences $x_i-x_j$ in ambient space. For closed height intervals $[l_i,u_i]$ impose R3112 (1) at each box with vectors $p_i$. The exact robust version of R3112 (2) for this pair is the existence of one vector $w=w_{ij}$ with $|w|\le b$ such that
$$
 l_i-u_j+\frac{|p_i-w|^2+|p_j-w|^2}{2A}
 \le \min_{v\in K}v\cdot w. \tag{1}
$$
Reverse pairs have their own vector. The same $w$ must work for all differences in the one set $K$.

Indeed,
$$
 C(|z|)=\max_{|w|\le b}\big(z\cdot w-|w|^2/A\big).
$$
Use $z=v+(p_i+p_j)/A$. Completing the squares shows sufficiency. Conversely let $z_0$ be the nearest point of $K+(p_i+p_j)/A$ to zero. Its variational inequality gives $(z-z_0)\cdot z_0\ge0$. The maximizing $w$ at $z_0$ is the projection of $Az_0/2$ onto the closed ball of radius $b$. It is a nonnegative multiple of $z_0$, including the zero case. Thus $z\cdot w\ge z_0\cdot w$ throughout the translated set. The worst robust constraint gives (1).

If $K$ is the convex hull of the seven difference controls on an interval, the minimum in (1) is just seven linear rows. This treats the entire **convex hull** exactly. It need not be exact for the curve inside. More generally take
$$
 K=\operatorname{conv}\bigcup_s
 \left\{ c_s+\sum_h E_{sh} z_h:\ |z_h|\le1\right\}.
$$
For every $s$ use $c_s\cdot w-\sum_h|E_{sh}^Tw|$ on the right. These are rotated and ordinary second-order cones. A ball uses a single scalar multiple of the identity. Matrices for common errors are subtracted between the labels **before** taking norms when the underlying perturbation is shared. All the same formulas hold at the material pole in regular coordinates.

Here is a sharp distinction for these constraints. Take orthogonal unit vectors $e,f$, $r=b/A$, $K=\{r e+s f:|s|\le r\}$, singleton heights $\pm C(r)/2$ respectively and both gradients zero. Equation (1) holds with $w=be/2$. No finite collection of enclosing closed balls testing these same gradients can cover $K$ while retaining feasibility. Each ball must avoid the open ball about zero of radius $r$. Any such ball containing $r e$ has its center along the ray through $r e$ and intersects the segment there alone. A finite union of the other closed balls misses a neighborhood of that point. This example concerns loss in enclosure, without assuming that the real metric contacts prescribe these particular heights.

## Joint time test

Fix one of the original intervals and write $[f]_k^n$ for the coefficient at $k$ of the polynomial $f$ in the degree $n$ Bernstein basis. Take one tangent field $V$ along $X=F_0$ in a fixed finite tangent dictionary. On each material box take $l_i,u_i,p_i$, and for each ordered pair use (1) with a separate $w_{ij}$. All these unknowns have polynomial coefficients in time. Degrees can differ. At the initial time one may prescribe $V=0$ and require zero in each height interval. No matching at other subdivision points is required.

Use simultaneous sets $K(t)$ as above with *known polynomial* centers and matrices. For example at the center labels use their true difference of degree six and include a ball covering the spatial box errors. Choose $n$ large enough for every product below. At index $k$ put $[f]=[f]_k^n$. Impose R3112 (1), $-d\le[l_i]\le[u_i]\le d$, $|[w]|\le b$ and the tangent bounds of R3092 on the elevated controls. For each $s$ impose
$$
 [l_i-u_j]+\frac{|[p_i-w]|^2+|[p_j-w]|^2}{2A}
 +\sum_h |[E_{sh}^{T}w]|\le [c_s\cdot w]. \tag{2}
$$
The right hand side is an **exact polynomial product** with a known factor. It is linear in the unknown coefficients. For degrees $h,m$ the multiplication weights before elevation are $\binom{h}{a}\binom{m}{b}/\binom{h+m}{a+b}$ for indices $a,b$ contributing to $a+b$.

In a fixed $g_*$-orthonormal material frame use the symmetric Gram residual $G$ and signed triple-product matrix $T$ of R3104, of degrees 12 and 18. Write $D(V)$ for the symmetric matrix with directional value $2dX\xi\cdot dV\xi$. Test the two ends $z=l_i,u_i$ by
$$
 \big\| [G-D(V)-2T z] \big\|_{\mathrm{op}}\le 9.899\cdot10^{-12}. \tag{3}
$$
Here again the product is formed before taking the control. Use certified spatial enclosures on the entire box. In dimension two each of the two signed semidefinite inequalities is a second-order cone, since the spectral norm is the absolute half trace plus the length of the traceless pair. A finite interval enclosure of each known coefficient can be handled by its vertices or a norm reserve proportional to the absolute values of the unknowns. The same procedure enforces the $V,dV$ bounds by taking matrix norm bounds on dictionary columns or convergent finite direction nets with reserves as in R3100.

At a real time take the Bernstein average. Convexity gives (1) from (2), with the correct time-dependent chord data. It also gives the height and gradient bounds, and (3) at both actual height endpoints. All intermediate heights then pass. R3112 supplies a bounded ambient $C^{1,1}$ field at this one time. The relative Gram error of $P$ is below $2.035\cdot10^{-9}$, so the conversion of the unnormalized triple product to the true second form costs less than $10^{-15}$ as in R3104. Selection in time, smoothing, the true inverse label and the implicit level construction of R3092 apply with R3116's full tube. Thus success gives a motion with the same initial metric and initial position, error below $.01$ ppb, reach above $.330655$ and the displacement bounds of R3092.

For a constant set $K$ the separate R3104 and R3112 controls imply these constraints at a common elevated degree. Choose one pair vector by (1) per old control. Elevate by convex combinations. The products $Tz$ and the degree-elevated $G-D(V)$ use the same multiplication weights, the latter by multiplying by the degree-18 expansion of one. Thus (3) follows from testing each old control with all slope controls. One may also keep the old constant enclosure on some pairs while using polynomial enclosures on others.

To see why a time-dependent vector can matter, put $z=2t-1$ on a unit interval, $v(t)=r(ze+(1-z^2)f)$ and $K(t)=\{v(t)\}$. Take the same zero gradients and singleton heights $\pm br/16$. The convex hull of the entire curve contains zero, so no constant pair vector works. But $3r^2/4\le|v(t)|^2\le r^2$, and $w(t)=Av(t)/2$ gives a uniform margin in (1). After degree elevation (2) passes.

## Why finite degree suffices with strict slack

Assume that at each time some R3092 tangent field and some ambient height with the exact R3112 budgets give strict directional slack in the unnormalized test (3) at the actual pointwise height. At zero take both zero. Each fixed pair works on a neighborhood. Take a finite time partition as in R3092 and combine the fields by convexity. All three ambient bounds are preserved, and the directional margin is uniform. Scale the fields slightly toward zero, retaining strict slack. Approximate the finitely many tangent fields in spatial $C^1$ from the dictionary, increasing it as needed.

At representative labels put the scalar and gradient of the actual ambient field on the moving point. R3112 gives singleton feasibility. Expand the intervals equally by a small positive constant. Then all the one-box and ordered pair inequalities have uniform slack, using the preliminary scaling for the one-box bounds. With the actual chord the maximizing $w$ above is continuous in time, since it is the projection of $(A v+p_i+p_j)/2$. A slight further shrink of these pair vectors makes their norm bounds strict too. Spatial uniform continuity allows sufficiently small boxes and constant error balls around the true representative chords. This preserves all margins, even between intersecting boxes. Finite spatial enclosures with vanishing excess can be used.

Approximate the finitely many continuous time coefficients by their Bernstein polynomials on each original interval, preserving the initial values. All strict margins persist. For these now fixed polynomials the elevated coefficients converge uniformly to values at the corresponding uniform nodes. Indeed the coefficient for $t^k$ on $[0,1]$ is $\binom{j}{k}/\binom{n}{k}$, uniformly close to $(j/n)^k$ for fixed $k$. This also applies to every product in (2) and (3). Thus some finite elevation passes. The argument makes no assumption that the independently optimal gradient vectors themselves vary continuously in time.
