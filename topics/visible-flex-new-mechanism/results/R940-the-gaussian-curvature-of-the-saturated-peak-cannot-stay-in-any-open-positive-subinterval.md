# The Gaussian curvature of the saturated peak cannot stay in any open positive subinterval away from the endpoints

**Proved.** On the peak sphere selected by [the superlacunary objective](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) at a positive infimum and almost every permitted radius, write $k=1/R$ and let $K$ be the Gaussian curvature of its **actual** induced metric. There is no nonempty open region on which
$$
                   0<K\le k^2-\delta\quad\text{almost everywhere}    \tag{1}
$$
for any constant $\delta>0$. No positive lower bound or continuity of $K$ is assumed. In particular $K$ has no continuous representative on the whole sphere. These assertions do not apply to the frozen target by substituting its curvature for $K$.

## A local convexity argument at a single twice differentiable point

Suppose (1). Use a small graph $u$ of the $C^{1,1}$ surface over a plane. Then $\det D^2u=K(1+|Du|^2)^2>0$ almost everywhere by the graph curvature formula. This is also the intrinsic $K$ by the weak Gauss formula in the [conformal derivative proof](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md). Choose a differentiability point of the gradient at which the Hessian is definite. Change the sign of the graph if necessary, subtract its tangent affine function and center the point at zero. Thus
$$
       Du(x)=H x+o(|x|),\qquad
       u(x)=x^T H x/2+o(|x|^2),\qquad H>0 .
$$
On a sufficiently small disk $D$ centered there the graph is strictly above zero on the boundary. Every slope $p$ in some open disk $B$ about zero is attained at an interior absolute minimum of $u(x)-p\cdot x$ on the closed disk. Shrink $B$ so that the boundary values of $Du$ have winding number one about each $p\in B$, by the straight homotopy to $Hx$.

Almost every such $p$ has exactly one inverse point under $Du$ in $D$. Indeed the null set of nondifferentiability or nonpositive determinant has null image by Lipschitz continuity. At every inverse point of a remaining value, linear approximation with nonsingular positive determinant isolates the point and gives local degree one on a sufficiently small surrounding circle. There are only finitely many such points by compactness and the boundary separation. Their winding numbers add to the boundary winding number, proving uniqueness. Also the preimage in $D$ of a null set of slopes is null by the Lipschitz area formula and strictly positive determinant almost everywhere. Equivalently, on the differentiability set of nonsingular derivative one may split into countably many pieces with a common positive lower Lipschitz bound by grouping points according to the scale and lower constant in their linear approximation and then by small disks.

On a still smaller disk $D'$ with gradients in $B$, almost every $x$ therefore gives a supporting plane from below for $u$ on $D$. The plane through $x$ of slope $Du(x)$ has to be the one given by the absolute minimum. The support inequality extends to all $x$ of $D'$ by continuity. Thus the graph is convex on $D'$. In particular the sign of both principal curvatures for the original orientation is fixed almost everywhere on that smaller open patch.

## Consequences

By the actual almost-everywhere saturation, one curvature is now of fixed sign and magnitude $k$. The other has absolute value $\le k-\delta/k$ by (1), contrary to [the strip exclusion](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md). Hence (1) is impossible. In particular an open patch with $K>0$ almost everywhere has essential supremum $k^2$ on **every** open subpatch.

If $K$ had a continuous representative, its integral $4\pi$ would give a positive value. The integral follows directly by integrating the weak conformal equation on the round sphere. By (1) and connectedness the representative would have to be identically $k^2$. Then $dN=\gamma\, dX$ almost everywhere for a scalar $\gamma=\pm k$ by the tube bound. Taking weak exterior derivative gives $d\gamma\wedge dX=0$, hence $d\gamma=0$ in every chart by pairing against the two Lipschitz dual tangents. These products are justified by integration by parts on Lipschitz tests since $\gamma$ is bounded. Thus $X-\gamma^{-1}N$ is constant. The prescribed opposite axis points have separation strictly greater than $2R$, which excludes that sphere. This proves the asserted discontinuity. In particular even a continuous intrinsic curvature of the actual peak, without an extrinsic smoothness assumption, would suffice to contradict a positive infimum with this selection.
