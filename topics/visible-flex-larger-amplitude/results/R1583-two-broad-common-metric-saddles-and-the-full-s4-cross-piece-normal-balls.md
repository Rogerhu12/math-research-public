# R1583. A broad common-metric saddle pair clears the true S4 belt over the full macroscopic time interval

**Status: proved within the stated scope.**

Keep the R1532 oblique hard annulus from $h_0=3/16$ to $h_1=7/8$. There exist two explicitly placed, disjoint smooth material disks with the following properties throughout this same interval.

- Each of the three pieces has one fixed metric, and every ordered pair of points in their union satisfies the two surface-normal ball inequalities of radius $.195$.
- The diameter of their initial union is less than $1.922$. The unchanged four hard labels have registered endpoint displacement greater than $.3943089192703077$ by R1575.
- The long diameter of each disk gains more than $.300$ in endpoint chord length. For every distinct pair of times the disk supplies strictly positive finite shape-difference determinant. Its integral exceeds $.35$ from $h_0$ to $h_1$.
- Each disk is a radial graph over its spherical image with support greater than $.20$. Its isolated curvature minimum provides a material-independent image marker for any smooth embedded completion that retains a neighborhood of its center.

The two intervening annuli are required for a connected closed surface. Their metric, initial diameter contribution and quantitative normal-ball checks are still open. The radius in the statement concerns the smooth surface normals of the displayed pieces, including their one-sided surface jets at boundary points.

## Fixed physical disks

Write $t=(h-h_0)/(h_1-h_0)$, $\lambda=1+3t$, $Z=.92-.46t$, and $\psi=\pi/3-t\pi/6$. Let $a=.24$, $R=.4$, $\theta_m=11/8$, $b=R\sin\theta_m$. On the entire fixed ellipse $x^2/a^2+y^2/b^2\le1$ set
$$
 f(x)=.17x^2,\qquad g(y)=\sqrt{R^2-y^2}-R,\qquad u=f'(x),\quad v=g'(y).
$$
Use centered primitives with
$$
 A_\lambda'=\alpha=\sqrt{1+(1-\lambda^2)u^2},\qquad
 B_\lambda'=\beta=\sqrt{1+(1-\lambda^{-2})v^2}.
$$
In the R1534 axis-aligned frame, rotate $(A_\lambda(x),B_\lambda(y),Z+\lambda f(x)+g(y)/\lambda)$ about the vertical axis by $\psi$. Apply the true quarter rotoreflection $J$ to get the second disk. These poses vary smoothly on the full time interval. The first and second spatial derivatives come from this single formula. The two horizontal derivatives are positive, since $|u|\le.0816$ and $\alpha\ge\sqrt{1-15(.0816)^2}>.948$. Each disk is embedded. With $W=\sqrt{1+u^2+v^2}$ the unrotated upward unit normal is $(-\lambda u\beta,-v\alpha/\lambda,\alpha\beta)/W$. Direct dot products give the fixed Gram matrix $I+(u,v)^T(u,v)$, viewing $(u,v)$ as a row.

The initial disk lies in the centered ball of radius $.961$. Indeed, writing $y=R\sin\theta$, one has $y^2+(Z+f+g)^2\le (Z+f)^2$ at $\lambda=1$, because $Z+f-R>0$. The squared full radius is bounded by $.24^2+(.92+.17\cdot.24^2)^2<.961^2$. The same initial hard strip lies in $B(0,.884)$ by R1537, in these same centered coordinates. Rigid yaw and the improper mate preserve radius. This proves the initial union diameter bound.

## Chord release, curvature and finite positive determinant

Along $x=0$ the endpoint chord is
$$
 2B_\lambda(b)=2R\int_0^{11/8}\sqrt{1-\lambda^{-2}\sin^2\theta}\,d\theta .
$$
At $\lambda=1$ this is $2R\sin(11/8)$. At $\lambda=4$ use $\sqrt{1-s}\ge1-.509s$ for $0\le s\le1/16$. Together with $\sin(11/8)<.981$ and $\sin(11/4)>.381$, obtained by alternating Taylor bounds, this gives an increase greater than $.300$. The true meridian arclength between the same two material endpoints equals $2R\theta_m=1.1$ for every time.

R1548's translation calculation gives, for $p_\lambda=\lambda\beta/\alpha$ and $K=f''g''/W^4<0$,
$$
 II_\lambda=W^{-1}\operatorname{diag}(p_\lambda f'',g''/p_\lambda),\qquad
 \det(S_j-S_i)=(-K)\frac{(p_j-p_i)^2}{p_i p_j}.
$$
All shape operators here use a consistent orientation and the shared initial metric on material tangent vectors. For $\lambda_j>\lambda_i$, both $\beta$ and $1/\alpha$ are nondecreasing, so the right-hand side is at least $(-K)(\lambda_j-\lambda_i)^2/(\lambda_i\lambda_j)$. In the central rectangle $|x|\le a/\sqrt2,\ |y|\le b/\sqrt2$, the initial Gauss map uses slopes $|u|\le U=.34a/\sqrt2$ and $|v|\le V=(b/\sqrt2)/\sqrt{R^2-b^2/2}$. Its spherical area is $4\arctan(UV/\sqrt{1+U^2+V^2})$ by integrating $(1+u^2+v^2)^{-3/2}$. Using $.05769<U<.05771$, $.962<V<.964$ gives $9\arctan(UV/\sqrt{1+U^2+V^2})>.35$, the asserted endpoint lower integral. R1546's vector and support-weighted flux constraints on a full cap include the connecting annulus.

At any time the central point is a strict isolated intrinsic minimum since
$$
 K=-.85\,\cos\theta/(1+u^2\cos^2\theta)^2.
$$
Its two principal curvatures are $.34\lambda$ and $-2.5/\lambda$. The absolute mean curvature there takes each value at most twice as $\lambda$ increases. For a fixed compact embedded initial completion, the set of its isolated strict local $K$-minima is countable by second countability, so their absolute mean curvatures form a countable set. A congruence of surfaces preserves these quantities. As in R1524's countability argument, all but countably many times in any completed movie retaining this open center patch have images incongruent to the initial one.

## All ordered pairs on the disks

For a smooth planar arc with one sign of curvature, turning through less than $\pi$ and curvature bounded by $\kappa$, its surface-normal chord obeys $2|n_1\cdot(P_2-P_1)|\le\kappa|P_2-P_1|^2$. For our two strictly curved arcs parametrize them by increasing turning angle. If $\rho\ge r=1/\kappa$ is curvature radius, then relative to the inward center $P_1+rn_1$ the endpoint vector is $-rn_2+\int(\rho-r)T\,d\theta$. The integrand's dot product with $-n_2$ is nonnegative since the angle range is less than $\pi$. Thus the endpoint is outside the inward open ball. The outward half-plane at $P_1$ proves the other side. Reversing the arc order proves the estimate with either endpoint as base.

Here the two planar arcs are $(A_\lambda,\lambda f)$ and $(B_\lambda,g/\lambda)$. They are graphs with opposite convexities, each with total turning less than $\pi$. Their absolute curvatures are $\lambda f''/[\alpha(1+u^2)^{3/2}]<1.44$ and $|g''|/[\lambda\beta(1+v^2)^{3/2}]=1/(R\lambda\beta)\le2.5$. For a chord of the full patch, the two tangent-line remainders have opposite signs. Their sum divided by the length of the graph normal is $n\cdot \Delta X$. Each individual term after this normalization is bounded in modulus by its corresponding unit-planar-normal remainder, since the full normal denominator dominates both planar denominators.

The short graph has absolute horizontal slope bounded by $L=4(.0816)/.948<.345$. Its planar chord squared is at most $(1+L^2)|\Delta X|^2$. The long planar chord satisfies the same bound. Indeed $|\Delta z_f|\le L|\Delta A|$ and $|\Delta z_g|\le|\Delta z_f+\Delta z_g|+L|\Delta A|$, so Cauchy–Schwarz gives the bound after adding $|\Delta B|^2$. The opposite signs now yield
$$
 2|n\cdot\Delta X|\le 2.5(1+.345^2)|\Delta X|^2 .
$$
This proves smooth-normal ball radius greater than $.357$ on either disk, including pairs arbitrarily close to the diagonal. The upper disk's height is at least $Z-R(1-\cos\theta_m)/\lambda$. This lower bound is concave in $\lambda$, and its minimum over the two endpoints exceeds $.37$. The $J$-mate reverses vertical height. Its distance to the upper disk therefore exceeds $.74$ at all times, giving both cross-disk normal-ball inequalities at $.195$.

For the support calculation write $\gamma=\sqrt{1-\sin^2\theta/\lambda^2}$ and $D=Z+\lambda(f-uA_\lambda/\alpha)$. The support is
$$
 \frac{\alpha}{\sqrt{1+u^2\cos^2\theta}}
 \left[\gamma(D+g/\lambda)+|\sin\theta|\,|B_\lambda|/\lambda\right].
$$
The combined long-direction contribution is nonnegative by the tangent-line inequality for the concave graph $g$ as a function of $B_\lambda$. If $\lambda\ge2$, $D>.46-4(.0816)(.24)/.948>.377$ and $\gamma\ge\sqrt{3/4}$, giving support greater than $.30$. For $\lambda\le2$, $D>.92-.46/3-2(.0816)(.24)/.989>.726$. When $\cos\theta\ge.4$ this gives support greater than $.28$. Otherwise $\sin^2\theta>.84$, $\cos\theta>.19$ and $|B_\lambda|\ge|y|$. The last term in brackets is at least $.4(.84)/2=.168$, while $\gamma(D+g/\lambda)>.19(.726-.324)$. The prefactor exceeds $.98$ on this range. Hence the support exceeds $.20$ in all cases. For global radial injectivity, the graph contains its horizontal origin and each initial material quadrant has strictly increasing horizontal radial distance along each fixed horizontal ray up to its boundary: both primitives are odd and strictly increasing, and the defining material ellipse is downwards closed in the two absolute coordinates. Positive support then makes polar colatitude strictly increase outward along that ray. The reflected disk has the same positive support with the corresponding normal.

## Directed compatibility with the true belt

Use the selected single clock above on all 353 time cells with central $h=i/512$, $96\le i\le448$, half-width $1/1024$ and endpoint clipping for the disks. On each node the R1524 bracketing estimate gives the exact quarter root radius $25|\mathrm{residual}|$ from the dyadic proposal checked within $1/500$ of its reference. The 8192-step validated R1534 quarter propagation encloses the Frenet nodes, axis and center. Its frame/position bounds also cover the time and spatial half-cells as in that proof. The new producer normalizes the horizontal first axis by $\sqrt{1-a_x^2}>1/8$ checked on every cell. It encloses the full orthonormal change of frame, six intervals across the physical $.16$ ruling width, 128 angular intervals per quarter with both endpoint half-cells, and the four true quarter images. The image set of the entire ruling interval is unchanged by choosing either sign for the planar quarter generator, since both odd powers and both even powers are used.

On the ellipse, twelve $x$ intervals and thirty $\theta$ intervals cover the material domain. Only rectangles rigorously exterior to the ellipse are removed. The signed primitive $B_\lambda$ uses monotone left/right sums with 24 subintervals at both endpoints of each $\theta$ cell. The primitive $A_\lambda$ is enclosed by $x[\inf\alpha,1]$ with the infimum taken at maximum absolute slope on the cell; monotonicity along the segment from zero gives this enclosure. The complete interval includes the continuous rigid translation and yaw. Every Cartesian interval for a point and its two normal-ball centers is rounded outwards to the $2^{-20}$ lattice, and direct Arb comparisons verify both integer endpoints strictly. For two boxes, summing the squared nonnegative gaps of the three coordinate intervals gives a rigorous squared-distance lower bound. The integer code uses signed 64-bit sums; each coordinate lies strictly between $-8\cdot2^{20}$ and $8\cdot2^{20}$, so the three squared gaps fit.

The original four disjoint index classes together give the following lower bounds. Distances are between a ball center and the entire indicated surface, including boundary points.
$$
 \operatorname{dist}(X_{\rm disk}\pm.195n_{\rm disk},\,\mathrm{belt})
 \ \ge\ \sqrt{45752725574}/2^{20}>.20398985 ,
$$
$$
 \operatorname{dist}(X_{\rm belt}\pm.195n_{\rm belt},\,\mathrm{disk})
 \ \ge\ \sqrt{43413980109}/2^{20}>.19870778 .
$$
The same bounds hold on the improper mate by invariance of the entire belt. R1532 supplies the hard-to-hard normal-chord inequality at $.21$, which implies the one at $.195$. This proves the asserted full-time, full-pair result over the union.

The literal placement and directed producers are in `scripts/r1583`. The companion note identifies the original source bundles, native words, immutable artifact hashes and the earlier finite common-metric continuation trials. The sampled placement search proposed the displayed clock. The interval inequalities certify that fixed choice independently.
