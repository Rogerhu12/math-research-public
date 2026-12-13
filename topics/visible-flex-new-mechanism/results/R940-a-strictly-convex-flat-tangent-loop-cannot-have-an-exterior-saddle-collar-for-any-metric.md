# A strictly convex flat tangent loop cannot have an exterior saddle collar for any metric

**Proved.** Let $\Omega\subset\mathbb R^2$ be a bounded convex domain whose boundary is $C^2$ with strictly positive curvature. On a full outer collar of $\partial\Omega$ there is no graph satisfying
$$
     u=0,\qquad Du=0\quad\text{on }\partial\Omega,\qquad
     \det D^2u<0\quad\text{in the open collar}.                              \tag{1}
$$
Only $C^1$ regularity up to the boundary and $C^2$ in the interior are needed. No lower bound on the magnitude of the negative curvature near the boundary is needed.

Thus one cannot join a flat rigid disk or strictly convex planar patch to a strictly negative annulus directly along its whole rim with the same tangent plane. This applies without angular symmetry, regardless of the material metric. The orthogonal projection of a thin enough attached collar is a graph by local invertibility and compactness, and its Gauss curvature has the sign of the Hessian determinant. For the [positive-side result](R940-a-flat-tangent-strictly-convex-loop-determines-the-positive-side-for-any-power-law-metric-at-C2.md) a curvature growth hypothesis is required. Neither result excludes sign changes arbitrarily close to the rim, a curved inlet, or a collection of separate strips.

## 1. An inverse gradient covering

Translate the origin inside $\Omega$. Suppose (1) holds. The map $x\mapsto p=Du(x)$ reverses orientation and is a local $C^1$ diffeomorphism in the open collar. Choose a small outer parallel with no zeros of $Du$, possible since interior zeros are isolated. For $0<|p|<\epsilon$ with $\epsilon$ below the minimum gradient norm on that parallel, the number of preimages between it and the rim is constant and finite. Indeed the map over the punctured disk is proper and locally invertible, since the whole inner boundary has image zero. The count is nonzero by continuity from the rim and local invertibility. There are only finitely many interior zeros of $Du$ as well. Any finite set of such zeros would each contribute a distinct preimage for every sufficiently small nonzero value.

Take a thinner collar containing no such zeros. For sufficiently small $\epsilon$ the preimage of $0<|p|<\epsilon$ in this collar is connected. It contains a full outer neighborhood of the rim. Every component of the finite covering maps onto the punctured disk, so must meet this neighborhood by the positive lower bound for $|Du|$ on its compact complement in the thinner closed collar. Thus we have a connected finite covering of degree in absolute value $n\ge1$. In polar coordinates on the covering, $p=r e(\phi)$ with $e=(\cos\phi,\sin\phi)$, $0<r<\epsilon$ and $\phi$ of period $2\pi n$. Write $x=x(p)$ for the inverse on this covering.

The curve $x(r,\cdot)$ is a simple closed curve enclosing $\Omega$, traversed clockwise. Indeed it is a generator of this annular neighborhood, with the smaller radii on the side of the rim. Orientation is reversed from the angular coordinate in the $p$ plane. One can also see enclosure by taking a parallel to the rim inside the smaller-radius portion and using the annulus between it and the level loop. Uniformly $x(r,\phi)$ approaches the boundary set as $r\to0$. By the area formula for a simple plane curve,
$$
                 \int_0^{2\pi n}\det(x,x_\phi)\,d\phi
                            \longrightarrow -2|\Omega| .                   \tag{2}
$$
No bound on the lengths of these curves will be needed.

On this covering define the single-valued function
$$
                          U(p)=p\cdot x(p)-u(x(p)).
$$
It has gradient $x$ in local planar coordinates. It tends uniformly to zero and $|U|\le C r$ by radial integration. For any sequence $\lambda\downarrow0$ consider $U_\lambda(p)=U(\lambda p)/\lambda$. The common bound on the gradients gives a subsequential locally uniform limit $U_*$ on the whole punctured $n$-fold angular cover. Locally $DU_\lambda=x(\lambda p)$ approaches the set $\partial\Omega$ uniformly.

## 2. The limit has straight characteristics

Let $h(v)=\max_{x\in\overline\Omega}x\cdot v$ be the support function. For $v\ne0$ the maximizer is unique and $Dh(v)$ is that point. Equality in $h(v_1+v_2)\le h(v_1)+h(v_2)$ for nonzero $v_i$ requires identical maximizing points, hence the same direction by the unique outer normal. In particular $h$ is strictly subadditive for distinct unit directions.

In any small Euclidean chart, integration on segments gives
$$
                       U_*(p_2)-U_*(p_1)\le h(p_2-p_1).
$$
At each point $p$ equality holds along a short straight segment in some unit direction $v$, on both sides in increasing parameter. To prove this, take local unit-speed curves through $p$ whose velocities are the outer normals at the nearest boundary points to $DU_\lambda$ along the curves. These are continuous vector fields on such a chart for small $\lambda$ since the gradients are uniformly close to the smooth compact boundary. Take the curves over a fixed short symmetric time interval inside the chart. Along them the derivative of $U_\lambda$ equals $h$ of the velocity up to a uniform error tending to zero. Pass to a uniformly convergent subsequence of the curves. On their full interval the support length of the limit is at most the increment of $U_*$, by subadditivity on each finite partition followed by the supremum over partitions. The segment inequality gives the reverse comparison with the support of the chord. The same reasoning holds on subintervals. Increments are strictly positive on each nontrivial interval since $h$ is bounded below on the unit circle by a positive constant. Thus all chords have the same direction. The resulting segment has positive length on both sides of $p$.

Using the segment endpoints $p\pm t v$ for some $t>0$, the support inequalities toward and from nearby points squeeze $U_*$ between two differentiable functions touching at $p$ with the same gradient $Dh(v)$. Consequently $DU_*(p)=Dh(v)\in\partial\Omega$. The direction is unique and continuous. Indeed the preceding segments on compact subcharts have lengths bounded below uniformly on each side, and any limit direction gives another equality segment at the limiting point. This also proves that the unit direction field
$$
                     V(p)=\nu_\Omega(DU_*(p))
$$
is constant along each such segment. Straight segments therefore continue maximally as straight lines lifted to the angular cover, until possibly reaching the puncture.

Moreover the convergence of $DU_\lambda$ to $DU_*$ is strong in local $L^2$. The gradients converge weakly on compact patches by the uniform bound and uniform convergence of the potentials. The differences $h(V)-DU_\lambda\cdot V$ have negative parts tending uniformly to zero, and integrals tending to zero. For gradients a fixed positive distance from $DU_*$ they have a uniform positive lower bound for all small $\lambda$, by compactness and uniqueness of the maximizing point. This gives convergence in measure, hence the stated strong convergence.

## 3. Angular orientation of the limit

At any point where $V$ is not radial the entire line through that point misses the puncture. In a neighborhood $V$ is constant. To see this, nearby lines still miss the puncture and have directions close to the first one. Each complete line has angular span $\pi$, with endpoints given by its two directions at infinity. The chosen lifts of all these angular intervals lie in a common interval of length less than $2\pi$ after shrinking the neighborhood. Thus any intersection of two projected nonparallel lines would lift to an intersection on the cover, contradicting uniqueness of the direction. The nearby lines are parallel with the same orientation by continuity.

Consequently on a fixed circle in the cover each nonradial component has constant $V$ and angular length $\pi$. Its endpoints have radial direction by continuity, so these are successive collinearities of $e(\phi)$ with that constant vector. A component filling the entire circle is impossible since a constant direction is radial somewhere. There are only finitely many such intervals. On the remaining arcs $V=e(\phi)$ or $-e(\phi)$ with constant choice of sign on each arc. Hence
$$
           x_*(p)=DU_*(p)=\nu_\Omega^{-1}(V(p))
$$
is constant on the nonradial intervals and traces the boundary in the **positive** direction on every remaining arc. Since the origin is inside $\Omega$,
$$
                         \int_0^{2\pi n}\det(x_*,(x_*)_\phi)\,d\phi\ge0.   \tag{3}
$$
The formula also holds in weak derivatives. In fact $V$ is locally Lipschitz. Near a point of fixed radius, the expression on its small neighborhood is a continuous selection of $e(\phi),-e(\phi)$ and locally constant values on the nonradial pieces. On each compact radial segment $V$ is constant, since a nonradial value gives an open and closed interval of constancy there, and otherwise the sign of the radial direction cannot change. On angular intervals the description just obtained gives the Lipschitz bound. The inverse normal map is $C^1$ with bounded derivative by the strictly positive curvature assumption.

## 4. Passing signed area without a length bound

We finish by justifying passage from (2) to the contradiction with (3). For any of these gradient maps $Y=DU_\lambda$ or $Y=DU_*$, set
$$
                  A=Y\cdot e,\qquad B=Y\cdot e'(\phi),\qquad \tau=\log r.
$$
The gradient relation gives $A_\phi=B+\partial_\tau B$ by commutation of the polar derivatives of the potential. Angular integration by parts gives
$$
 \begin{aligned}
       \int\det(Y,Y_\phi)\,d\phi
          &=\int(A^2+B^2-2B A_\phi)\,d\phi\\
          &=\int(A^2-B^2)\,d\phi-\partial_\tau\int B^2\,d\phi .
 \end{aligned}                                                            \tag{4}
$$
Test against any smooth nonnegative function of $\tau$ of compact support with integral one. For $DU_\lambda$ the left side then tends to $-2|\Omega|$ by (2). The right side tends to the tested right side for $DU_*$ by local strong $L^2$ convergence, after moving the derivative to the test function. That right side is nonnegative by (4) and (3). This contradiction proves (1) impossible.
