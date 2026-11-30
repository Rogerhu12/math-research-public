# Necessary lengths between the two actual hard ports

On the circumference-protected material let $d^2=M_{\alpha\alpha}$, $f=M_{y\alpha}$ and $m^2=\det M$. The hard spatial endpoint circles in the given material are $P_0(\alpha),P_1(\alpha)$. All three of these radial functions and both complete endpoint maps stay fixed when the interior embedding is varied. Write
$$
 \sigma=\alpha+\int_0^y f/d^2,\qquad ds=(m/d)\,dy .
$$
The metric on this core becomes $ds^2+d^2d\sigma^2$. For each $k$ with $|k|<\min d$ and initial label $\alpha_0$, take the path whose unit tangent has angular component $d^2 d\sigma/dl=k$ and positive radial component. It can be defined directly by its radial integrals, whether or not the path minimizes distance. Its terminal material label and its length are $\alpha_0+\Delta_k$ and $L_k$, with
$$
 \Delta_k=\int_0^1\left(\frac{mk}{d^2\sqrt{d^2-k^2}}-\frac f{d^2}\right)dy,
 \qquad L_k=\int_0^1\frac m{\sqrt{d^2-k^2}}\,dy .
$$
Hence a shell satisfying the fixed relative upper Gram bound $g_X\preceq(1+\eta)M$ must obey
$$
 \max_{\alpha_0}|P_1(\alpha_0+\Delta_k)-P_0(\alpha_0)|\le\sqrt{1+\eta}\,L_k .
$$
Any one starting label suffices for a lower bound on the left. This test uses the actual noncircular waist, the actual bent polar circle, their prescribed absolute positions and the material labels retained on both open collars. It permits arbitrary regular interior deformations; a different frozen metric specifies different integrals. For $k=0$ this isolates the radial length and the net angular drift of the metric. The closed curve and the two hard endpoints are checked at phase zero, which every qualifying family must include.

There is a second test for exact isometry with reach $\tau$. These paths are geodesics by the cyclic angular first integral and unit-speed equation. At each end $i$, let $U_i$ be the physical unit tangent to the increasing-$s$ orthogonal meridian and $T_i$ the unit parallel at the actual endpoint. The directed endpoint tangent is $W_i=\sqrt{1-(k/d_i)^2}\,U_i+(k/d_i)T_i$. For every unit spatial vector $e$, put $\theta_i=\arccos(W_i\cdot e)$. If $\tau(\theta_0+\theta_1)\le L_k$, exact immersion with reach at least $\tau$ forces
$$
 L_k\ge e\cdot(P_1-P_0)+\tau\sum_{i=0}^1(\theta_i-\sin\theta_i).
$$
Indeed the spatial curvature of a unit geodesic is bounded by $1/\tau$. Its tangent angle from $e$ can decrease by at most $s/\tau$ in arclength $s$ from either endpoint. Integrate $1-e\cdot T$ on the disjoint end intervals. This second inequality needs the stipulated exact geodesic; the preceding chord inequality only needs the relative Gram upper bound. A finite quadrature discrepancy alone settles neither continuum inequality.

The accompanying diagnostic uses two positive radial quadratures over the actual spline and geometry subdivision, the exact prescribed reference rule for $f,d$, both actual end six-jets and two independent angular grids. It retains a finite witness with the actual positions, tangent directions, material length and angular drift. A signed interval enclosure of the defining radial integrals and the witness coordinates is needed before using an observed violation as an exclusion.
