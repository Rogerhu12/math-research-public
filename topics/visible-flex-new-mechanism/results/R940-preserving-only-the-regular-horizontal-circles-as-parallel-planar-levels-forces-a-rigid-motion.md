# Preserving only the regular horizontal circles as parallel planar levels forces a rigid motion

**Proved.** Let $X_t$ be a continuous family in $C^1$ of $C^2$ isometric embeddings of a connected closed surface into $\mathbb R^3$, for one fixed metric. Choose a continuous unit vector $e_t$ and put $h_t=e_t\cdot X_t$. Suppose that for each **regular value** of $h_0$, every component of that initial level is still in some plane perpendicular to $e_t$ at every time.

Then the entire marked motion is rigid. The new height of each circle can initially be unspecified and need not be shared with any other circle. The hypothesis imposes no direct condition on the critical levels, even if they contain open flat regions. In particular varying the heights in addition to applying arbitrary changes of angular labels on horizontal sections cannot by itself give an exact closed motion.

## 1. The winding of one level determines its transverse speed

After continuous rotations take $e_t=e_z$. A compact regular level has a small product collar on each of its circular components, with $h_0$ as transverse coordinate. Indeed the critical values form a closed set, and one may use the flow of $\nabla h_0/|dh_0|^2$ in the preimage of a small interval of regular values. Therefore along a fixed such component $C$,
$$
                         dh_t=\lambda_t\,dh_0
$$
with $\lambda_t$ constant on $C$, continuous in time and equal to one initially. This assertion uses only that $h_t$ is constant on each circle of the collar. It does not require $dh_t$ to be nonzero.

Set $w=|dh_0|^2$ on $C$, with positive minimum. Orient $C$, and write $T$ for its unit tangent and $U=\nabla h_0/\sqrt w$. The geodesic curvature $k_g=\langle\nabla_T T,U\rangle$ and arclength element $ds$ are fixed. The vector $dX_t U$ is perpendicular to the horizontal unit tangent of the plane curve $X_t(C)$. Its vertical component is $\lambda_t\sqrt w$. If $z=\lambda_t^2<1/\max_C w$, its horizontal component is everywhere nonzero, so is $\pm\sqrt{1-zw}$ times the horizontal left normal of the curve, with one sign on $C$. Taking the scalar product of the curvature vector with $dX_t U$ gives
$$
                 \int_C \frac{k_g}{\sqrt{1-zw}}\,ds=\pm 2\pi .               \tag{1}
$$
Here the total signed turning of a regular embedded plane circle is $\pm2\pi$. This can also be seen by inscribing sufficiently fine simple polygons. Uniform continuity of the unit tangent places each edge direction close to all tangent directions on its subarc. Local projection onto nearby tangent lines is strictly monotone and distant subarcs are separated, giving simplicity for fine meshes. Taking the small signed angle at each vertex gives a loop of directions homotopic to the unit tangent, with total signed turning $\pm2\pi$ by the elementary angle sum of a simple polygon.

The left side of (1) is analytic for every real $z<1/\max_C w$, and tends to zero as $z\to-\infty$. If $\lambda_t^2$ varied at all, it would attain an open interval below $1/\max_C w$ since the vertical component always has magnitude at most one. On that interval the integral, by continuity, would be one fixed nonzero constant. Analytic continuation along the real line is a contradiction. Thus $\lambda_t^2$ is fixed and $\lambda_t=1$ by continuity. This also deals with a circle containing a vertical tangent plane in its initial or some later pose.

Regular values are dense here. For clarity, in a coordinate chart the critical points where the Hessian of $h_0$ is nonzero lie locally on a regular $C^1$ curve given by vanishing of one partial derivative. The restriction of $h_0$ to that curve has derivative zero on those critical points, whose values therefore have measure zero. For the latter assertion one may cover by the open set on which the derivative has magnitude below any given small number, working on compact parameter intervals. Countably many local charts suffice. On compact coordinate rectangles the remaining critical points have both gradient and Hessian zero. Subdivide into squares of side $d$. In each square meeting these points their values have oscillation $o(d^2)$ uniformly by Taylor's formula, and there are $O(d^{-2})$ squares. This proves the density. At any point with $dh_0\ne0$ the height is locally open, so $dh_t=dh_0$ there by approximation, and hence also on the closure of that set.

## 2. A flat component with an arbitrary boundary

Let $U$ now denote a connected component of the interior of $\{dh_0=0\}$. Its initial image is a bounded open set $\Omega$ in a horizontal plane. Use the initial plane coordinates $x_1,x_2$ on it, so the metric is Euclidean. Each boundary point in the surface belongs to the closure considered above, thus $dh_t=0$ there. Compactness and the initial embedding identify the boundary of $\Omega$ with these image boundary points.

Write $u=h_t$ in the plane coordinates. Its Hessian equals the second form of $X_t$ times the vertical normal component up to the common sign convention. It is bounded and has determinant zero by the Gauss equation for the flat metric. The gradient tends to zero on the entire boundary. In particular
$$
                      |\nabla u(x)|\le C\,\operatorname{dist}(x,\partial\Omega)
$$
by integration along a shortest segment to the boundary. On the open set, with $u_i=\partial_i u$, one has the distributional identity
$$
     \partial_{22}(u_1^2)+\partial_{11}(u_2^2)
                 -2\partial_{12}(u_1u_2)=-2\det D^2 u=0 .                   \tag{2}
$$
It follows by differentiation for smooth functions and by local approximation for $C^2$ functions.

Test (2) with $|x|^2/2$ times a cutoff vanishing within distance $\rho$ of the boundary and one beyond distance $3\rho$. Its first and second derivatives can be bounded by $C/\rho,C/\rho^2$ for the cutoff, by mollifying the indicator of the set of points of distance greater than $2\rho$ inside $\Omega$ at scale $\rho/2$. All terms differentiating the cutoff tend to zero in the integral, since the products $u_i u_j$ are $O(\rho^2)$ on the relevant layer and that inner layer has area tending to zero. Thus
$$
                            \int_\Omega|\nabla u|^2\,dx=0 .
$$
It follows that $dh_t=0$ throughout this component. No connectedness or regularity of its boundary has been used.

## 3. From the heights to the embeddings

We have proved $dh_t=dh_0$ everywhere. Remove the additive height by translation. The [fixed-direction argument](R940-a-shared-material-normal-angle-to-a-direction-a-center-or-an-axis-forces-rigidity.md) now applies. Briefly, writing $Y_t$ for horizontal projection, the two differentials $dY_t,dY_0$ have the same Gram form. They have rank at least one. Their relative plane rotation $B$ is determined by any nonzero column and is $C^1$, using continuity in time to select the same orientation at full rank. From $dY_t=B\,dY_0$ its local angle differential wedges to zero with both components of $dY_0$. Hence $B$ is locally constant at full rank, and is constant along the $\nabla h_0$ flow also at rank one, since $dY_0(\nabla h_0)=0$ there. Every such trajectory meets the full rank set in finite forward time, or its height would increase forever at unit speed. Carrying neighborhoods by this flow proves local constancy everywhere. Connectedness and integration give the claimed rigid motion.
