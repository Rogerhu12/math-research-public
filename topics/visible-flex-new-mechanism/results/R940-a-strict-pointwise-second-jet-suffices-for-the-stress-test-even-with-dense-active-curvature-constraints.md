# A strict pointwise jet suffices for the stress test in a bounded-Hessian graph class

**Proved.** The [polar stress test](R940-second-variation-on-one-free-concentric-annulus-forces-zero-entire-disk-defect-at-a-genuine-local-minimum.md) uses two-sided freedom on open sets. For compactness by a $C^{1,1}$ graph bound, sites with saturated Hessian may be dense, so even a strictly admissible Hessian at a point of twice differentiability does not give that hypothesis. The following replacement works at such individual points. In particular, in this class a nonzero defect at a minimum forces saturation almost everywhere in certain **open** regions. The result concerns a bound on the graph Hessian in fixed coordinates. It does not identify this bound with an invariant reach constraint.

## Assumptions and conclusion

In a chart of a physical disk write $F(y)=(y,f(y))$, $\operatorname{Lip}(\nabla f)\le B$ on a ball, $B>0$. This is a closed local budget compatible with compactness in $C^1$ for bounded initial jets. At a point taken as $0$ assume
$$
 \nabla f(y)=p+Ty+o(|y|),\qquad T=T^t,\quad \|T\|<B.                 \tag{1}
$$
Apart from the stated graph bound, suppose sufficiently small $C^1$ replacements with this bound supported sufficiently near the point are admissible. It suffices that small fixed convex fractions of the replacements be admissible. Hard data and any auxiliary compactness bounds are included in this proviso. For example on a graph ball all pairs of points in that ball already satisfy the reach inequality for radius $1/B$ by Taylor's estimate, since
$$
 2|N(x)\cdot(F(y)-F(x))|\le B|y-x|^2\le B|F(y)-F(x)|^2 .
$$
So for requested radius at most $1/B$ only pairs from the support to outside that ball need separate tube slack. Strict diameter and remaining distant margins persist by compactness. A generic chart in a finite symmetry class can be copied to its disjoint translates if they have identical bounds by symmetry.

Take a local minimum of the complete disk functional of the [physical pressure formula](R940-two-global-adjoint-potentials-give-the-full-physical-shape-pressure-and-a-zero-defect-stationarity-criterion.md), allowing local minimality even in the $C^{1,1}$ norm in this graph class. Use the same convention
$$
 D\mathcal J_h[\gamma]=\tfrac12\int S:\gamma\,dA_h,\qquad h=F^*e.
$$
Assume regular harmonic coordinates, locally bounded first derivatives of the primal and adjoint potentials, and continuous stress near our point. Then $S(0)\succeq0$. No positive-size neighborhood of strict pointwise Hessian control is required.

## Replacement with a shrinking transition region

We use the sharp one-jet extension theorem of D. Azagra, E. Le Gruyer and C. Mudarra, [*Explicit formulas for $C^{1,1}$ and $C_{\rm conv}^{1,\omega}$ extensions of 1-jets in Hilbert and superreflexive spaces*, J. Funct. Anal. 274 (2018), 3003–3032](https://arxiv.org/pdf/1706.02235), Theorem 3.4. Jets $(f_x,p_x)$ on a subset extend with gradient Lipschitz constant at most $B$ if and only if for every pair, $d=y-x$,
$$
 \left|f_y-f_x-\tfrac12(p_x+p_y)\cdot d\right|+
 \frac{|p_y-p_x|^2}{4B}\le \frac{B|d|^2}{4}.                   \tag{2}
$$
For necessity one can compare the lower Taylor paraboloid at one point to the upper at the other and minimize the difference over a third point, then exchange the two. When both data lie in a small concentric subball of a larger graph chart this still proves necessity there. The minimizing point is the midpoint displaced by $\pm(p_y-p_x)/(2B)$, at distance at most $|d|/2$ from the midpoint.

Set $Q(y)=f(0)+p\cdot y+y^TTy/2$. For a fixed smooth bump $\psi$ supported on $|y|<1/2$ choose $a>0$ so small that $\|T\|+a\|\nabla^2\psi\|_\infty<B$. For small $r>0$ prescribe
$$
 f_\pm(y)=Q(y)\pm a r^2\psi(y/r)\quad (|y|\le(1-\delta_r)r),\qquad
 f_\pm(y)=f(y)\quad (r\le|y|\le r_0)
$$
with full gradients, where $\delta_r\downarrow0$ and $r_0$ is a small fixed radius. We claim that one can realize both prescriptions with the **same** bound $B$.

Indeed the jets from either individual part satisfy (2), using the entire quadratic plus bump on the inside. Let $B'<B$ bound its Hessian norm for both signs. Comparing two of its jets in (2) leaves slack at least $(B-B')|d|^2/4$ by applying (2) with $B'$ first (increase $B'$ slightly if zero). For a cross pair take $y$ on the outside. There the perturbation of the quadratic jet by the actual data is bounded by $\omega(|y|)|y|^2$ in value and $\omega(|y|)|y|$ in gradient, with $\omega$ nondecreasing and tending to zero by (1). The change on the left of (2) is bounded by
$$
 \omega(|y|)|y|^2 +(\tfrac12+B'/(2B))\omega(|y|)|y||d|
             +\omega(|y|)^2|y|^2/(4B).
$$
For $|y|\ge 2r$ use $|y|\le2|d|$ and take $r_0$ small. Otherwise use $|d|\ge\delta_r r$ and $\omega(2r)/\delta_r^2\to0$, for example $\delta_r=\omega(2r)^{1/3}+\sqrt r$. This proves (2) and gives the claimed extensions. Use them only inside $r$ and keep the old graph elsewhere. The budget is preserved along every segment by partitioning at the circle and using the common boundary gradient.

On the missing annulus the differences from $f$ are $O(B\delta_r r)$ in gradient and $O(B\delta_r^2 r^2)$ in value by integration from the outer circle. On the inner region the differences from the old graph are $\pm a r^2\psi(y/r)+o(r^2)$ and the analogous first-derivative formula by (1). The combined estimates hold uniformly on the whole ball. For a fixed small fraction $\theta>0$, replacing each extension by $(1-\theta)f+\theta f_\pm$ gives the same estimates with amplitude $\theta a$, while making the $C^{1,1}$ norm of the change arbitrarily small uniformly in $r$.

## Eliminating the tangential term before estimating the second-order cost

Let $N_0=(-p,1)/\sqrt{1+|p|^2}=(n,m)$ be the fixed normal. Reparametrize the replacements inside the chart as $F+\tau_\pm N_0$. This is an interior coordinate change fixing the boundary, so it has no effect on the objective. In detail, for the replaced height $\tilde f_\pm$ solve
$$
 f(y)+m\tau_\pm(y)=\tilde f_\pm(y+n\tau_\pm(y)).
$$
The derivative in $\tau$ of the difference is bounded below near zero by half of $m-p\cdot n=\sqrt{1+|p|^2}$. Monotonicity gives the small root with $|\tau|=O(r^2)$, zero outside the changed ball. Differentiating and using the Lipschitz bound at the displaced arguments gives
$$
 \nabla\tau_\pm=\pm c r\,\nabla\psi(y/r)+o(r),\qquad
 c=\theta a/\sqrt{1+|p|^2}.
$$
Thus the coordinate change is the identity plus a map of Lipschitz constant $O(r)$, invertible and supported in the chart. Since $(DF)^TN_0=O(r)$ on the ball, the two metric changes satisfy
$$
 \|\gamma_\pm\|_\infty=O(r^2),\qquad
 \gamma_++\gamma_-=2c^2 r^2\,d\psi(y/r)\otimes d\psi(y/r)+o(r^2) .
$$
Here $d\psi(y/r)$ means the covector of derivatives of $\psi$ evaluated at $y/r$, without a chain factor.

For clarity the necessary localized Taylor remainder in the functional is $O(r^6)$, sharper than the global sup norm estimate. In the support of area $O(r^2)$, the conductivity and area changes have $L^\infty$ norm $O(r^2)$, $L^2$ norm $O(r^3)$ and second-order Taylor remainders of $L^1$ norm $O(r^6)$. Subtract the two uniformly elliptic Dirichlet equations. Testing by the zero-trace solution difference gives $H^1$ norm $O(r^3)$ of that difference by the local bound on the old gradient. Expand the energy and the analytic moment functional. Terms quadratic in the solution difference cost $O(r^6)$ by bounded derivatives of the kernel on the unit disk. Products of one coefficient change and a solution or gradient difference also cost $O(r^6)$ by Cauchy–Schwarz. In the linear term in the solution difference, test the exact subtracted equation by the old adjoint. This leaves its first-order conductivity term and an error bounded by the local sup norm of the adjoint gradient times the product of the two $O(r^3)$ norms. The coefficient Taylor remainders cost $O(r^6)$ because the old gradients are locally bounded. Thus
$$
 \mathcal J(h+\gamma_\pm)-\mathcal J(h)=D\mathcal J_h[\gamma_\pm]+O(r^6).
$$

Add the two minimum inequalities and divide by $r^4$. By continuity and the change $y=r z$,
$$
 0\le c^2\sqrt{\det h(0)}\int S(0)(d\psi,d\psi)\,dz .
$$
For each bump we could take a different positive $c$. Taking $\psi(z)=\chi(z)\sin(k\,\xi\cdot z)/k$ with fixed nonzero cutoff, then $k\to\infty$ after division by $c^2$, gives $S(0)(\xi,\xi)\ge0$ for every nonzero covector by oscillatory averaging. This proves the pointwise claim.

## Consequence for a compact minimization

Suppose on the preimage of a whole registered concentric annulus the other admissibility hypotheses hold in such charts. If the twice differentiable strict sites are dense there, continuity gives positive semidefinite stress on the whole annulus. The [annular argument](R940-second-variation-on-one-free-concentric-annulus-forces-zero-entire-disk-defect-at-a-genuine-local-minimum.md#a-concentric-annulus-is-sufficient) now applies. Nonnegative trace, zero angular mean and analyticity annihilate the moment potential. The positive moment weights then give all off-diagonal moments zero. The remaining traceless positive stress vanishes on the annulus, so the holomorphic Hopf differential vanishes throughout and the disk is an exact radial carrier. This uses the regular harmonic and conformal coordinates of that argument. Conversely, if the defect is positive, there must be an open subregion where the stress has a negative direction and thus $\|D^2f\|=B$ almost everywhere, since the Lipschitz gradient is differentiable almost everywhere.

In particular one no longer needs a whole free annulus of uniformly slack Hessians or even one open patch of slack Hessians. What remains is to preclude almost-everywhere saturation on an open subregion for the chosen physical minimizer, or impose it as an alternative to test. A $C^{1,1}$ minimum alone does not supply this, and a zero defect at that regularity still requires the spatial regularity and all geometric and displacement conditions for the intended construction.
