# A finite cotangent test for a fixed physical motion, with free vertex registrations at the time knots

**Proved.** Fix a physical movie $Y_t$ of connected closed embedded surfaces as in the [exact registration theorem](R940-uniformly-near-isometries-on-a-fixed-physical-movie-can-be-replaced-by-exact-ones-with-their-marked-tracks.md). Assume a common positive lower bound for reach. The input may be $C^2$ in space and continuous in spatial $C^2$. Let $X=Y_{t_*}$ be an actual reference pose with its induced metric $g$. We give a scalar test on vertex positions at finitely many time knots that recovers near isometries of the **same physical movie**. In the limit, on this fixed movie, vanishing test costs suffice for a continuous exact $C^2$ registration. The converse holds as well.

There are no sign constraints on the assigned triangles and no lower bound on their areas. Nor must the registration at one knot be supplied as a parametrization of a surface. The input physical surfaces themselves must satisfy the geometric requirements, including between knots.

## Test

Take a shape-regular inscribed chord triangulation $S_h$ of $X$, of maximum edge length $h$, projected homeomorphically onto $X$ by nearest projection. Write its vertices $x_i$, triangles $T$ and flat triangle areas $a_T$. Shape regularity means $\operatorname{diam}(T)^2\le C a_T$. Group triangles into cells $B$ whose projections have intrinsic diameter at most $b\ge h$. The one-triangle cells with $b=2h$ suffice. At the reference knot take $y_i(t_*)=x_i$. At every other knot $t_j$ choose arbitrary vertex positions $y_i(t_j)\in Y_{t_j}$.

For each triangle with vertices numbered cyclically, use its **source** angles $\alpha_i$ and the cotangent energy
$$
             W_T(y)=\tfrac14\sum_{i=1}^3\cot(\alpha_i)|y_{i+1}-y_{i+2}|^2.
$$
Define
$$
\begin{split}
 \delta &= \max_j \sum_B\left(\sum_{T\in B}(W_T(y(t_j))-a_T)\right)_+,\\
 \gamma &= |X|-\min_t|Y_t|,\\
 s &= \max_{i,j}|y_i(t_{j+1})-y_i(t_j)|,\\
 \omega &=\max_j\sup_{t_j\le t\le t_{j+1}}
        \max_{k=j,j+1} d_H(Y_t,Y_{t_k}),\\
 \Delta&=\delta+\gamma+b^2+s^2+\omega .
\end{split}                                                          \tag{1}
$$
Vertical bars on surfaces denote area. Taking a minimum-area pose as reference makes $\gamma=0$ automatically. We include both endpoints and the reference time among the knots. For a piecewise jointly $C^2$ parametrization in the spatial variables and a clock on each piece, include the junctions and one may replace $\omega$ in $\Delta$ by the square of the maximum knot step in those clocks.

For small $\Delta$ there exist $C^2$ embeddings $G_t:X\to Y_t$, continuous in $C^2$, with $G_{t_*}={\rm id}$ and
$$
                (1-C\Delta^{1/3})g\le G_t^*e\le(1+C\Delta^{1/3})g . \tag{2}
$$
Here $e$ is the Euclidean metric. If also $a_T\ge c h^2$ and $b\le C_0h$, then
$$
 \max_{i,j}|G_{t_j}(x_i)-y_i(t_j)|
       \le C\big(\Delta^{1/3}+\sqrt{\delta\log(2/h)}\big) .           \tag{3}
$$
Use units with $h<1$. The constants are uniform for the fixed movie and the stated mesh quality bounds. Thus the knot marks suffice when $\delta\log(2/h)\to0$. An ambient alignment test between any two knots loses at most twice the error in (3), as is seen by applying the same rigid motion to the altered vertices in one of the two poses.

## Proof of (2)

Let $L_t$ interpolate the assigned positions affinely on each flat source triangle and linearly between time knots. Directly using the gradients of the affine basis on $T$ gives
$$
                    W_T=\tfrac12 a_T |dL_t|_{\rm HS}^2.
$$
In detail the gradients at vertices $j,k$ have lengths equal to the opposite edge lengths divided by $2a_T$ and their angle is $\pi-\alpha_i$. Their dot product times $a_T$ equals $-\tfrac12\cot\alpha_i$. The gradients sum to zero, giving the displayed difference formula. In particular $W_T$ is convex and nonnegative even on an obtuse source triangle. The sum of positive cell excesses at any intermediate time is at most $\delta$. More locally each cell excess is bounded by the linear interpolation of its two nonnegative endpoint charges.

Let $P_X,P_t$ be nearest projections to the corresponding surfaces. On a source triangle $P_X$ changes lengths and areas by factors $1+O(h^2)$. Indeed the graph heights above a vertex tangent plane are quadratic, so the chord triangle normal differs by $O(h)$ from a surface normal by shape regularity. The differential of nearest projection has the tangent projection factor and the inverse parallel-surface factor at distance $O(h^2)$. We use estimates on individual triangles, with all area or energy integrals ignoring their edges. The total flat area in a cell is $O(b^2)$ by the local surface area bound. Hence
$$
      \operatorname{diam}(L_t(T))^2\le C W_T\le C(b^2+\delta).
$$
The six endpoint positions for any triangle on a time interval therefore have diameter $O(b+\sqrt\delta+s)$. They lie within $\omega$ of the new surface $Y_t$. Project them individually and use a single tangent graph of $Y_t$ containing the resulting points. Every convex combination lies within $O(\omega+b^2+\delta+s^2)$ of $Y_t$, by the graph height bound.

For the alternative clock estimate, within one piece write the physical parametrization as $Z(t,u)$ in local coordinates. All six positions come from nearby parameters, within $O(b+\sqrt\delta+s+\Delta t)$ of one another where $\Delta t$ is the clock step. This follows by first moving the parameters to the same time and using the uniform local inverse bound and compact separation of distant parameters. A convex combination of the six positions giving $L_t$ uses clock barycenter $t$. By Taylor's estimate it differs from $Z$ at the barycenter of clock and spatial parameters by $O(b^2+\delta+s^2+(\Delta t)^2)$. These arguments give $\operatorname{dist}(L_t,Y_t)=O(\Delta)$ in either version.

Define on $X$
$$
                  F_t=P_t\circ L_t\circ(P_X|_{S_h})^{-1}.
$$
The map is the identity at the reference time. It is continuous jointly, piecewise $C^1$ and Lipschitz in space. Degree one follows from this path and the original parametrizations. Tangent projection is contractive and the remaining differential factor of $P_t$ has norm at most $1+C\Delta$. Thus
$$
         \int_{P_X(B)}\tfrac12 |dF_t|_g^2\le
                   (1+C\Delta)\sum_{T\in B} W_T(L_t).
$$
The sum of $W_T$ over the mesh is bounded by the total flat area plus $\delta$. Consequently (3) of the [weak scalar energy theorem](R940-weak-scalar-energy-and-total-area-recover-uniform-metrics-even-from-folded-degree-one-maps.md) holds with cost $O(\Delta)$. The area shortfall is at most $\gamma$. Applying that theorem, from the reference instant in each time direction, proves (2) in the smooth case.

For $C^2$ targets the proof there through the nearest-projection construction gives $C^1$ diffeomorphisms varying continuously in $C^1$, with the same metric and position estimates. The graph, energy and degree arguments require only $C^2$ surfaces, and the projections are $C^1$. To raise the registration regularity, write these diffeomorphisms in the fixed smooth parameter manifold of the movie. Smooth in the source variables in charts, using a finite partition of unity, in an auxiliary smooth embedding of the parameter manifold, and retract to it by smooth nearest projection. One may obtain the auxiliary embedding directly using the partition functions and their products with the local coordinates. The smoothed maps are uniformly $C^1$ close over the compact time interval and vary continuously in $C^2$. They remain diffeomorphisms by local invertibility and degree. Precompose by the inverse at $t_*$ and return to the given $C^2$ physical parametrizations. This can make the additional metric and position errors less than $\Delta^{1/3}$.

## Proof of (3)

We provide the pointwise argument because the degree-one projections $F_t$ need not be embeddings. Use $l=\Delta^{1/6}$, up to a fixed factor as in the weak scalar energy theorem. At a fixed time write $q_B$ for the interpolated nonnegative excess charges of the cells. Their sum is at most $\delta$. On a tangent-coordinate annulus of radii $r/4$ to $2r$ about a mesh vertex $x$, with $C_2h\le r\le l$ and $C_2$ sufficiently large, we have
$$
                    \int_{\rm annulus}|dF_t|^2
                              \le C\left(r^2+\sum_{B\sim r}q_B\right),             \tag{4}
$$
using just the cells touching the annulus. Their union has area $O(r^2)$ and each cell occurs a bounded number of times over dyadic radii, by $b\le C_0h$. At the last radius comparable with $h$, the bound $a_T\ge c h^2$ gives a local derivative bound $C(1+\sqrt\delta/h)$ by the preceding estimates on $W_T$ and the projections.

Take any smooth radial probability weight in the plane supported at radii between $1/2$ and $1$. Denote by $m_r(F_t)$ the mean in the tangent chart with this weight scaled to $r$. The difference of two successive means at $r,r/2$ is bounded by a constant times the square root of the left side of (4), by Poincaré on the annulus and scaling. Sum on dyadic annuli down to the last scale, using Cauchy-Schwarz on the charge terms. On the remaining disk use the local derivative bound. For $r=l$ and $r=l^2$ this proves
$$
            |F_t(x)-m_r(F_t)|\le C\big(r+\sqrt{\delta\log(2/h)}\big).             \tag{5}
$$
Both starting scales are greater than $C_2h$ for small meshes since $\Delta\ge h^2$.

Use now the target chart at $y_0$ and the holomorphic approximation $H$ of the weak scalar proof for this $x$. Equation (5) with $r=l$ and the boundary and energy estimates of that proof place $F_t(x)$ within $O(l+\sqrt{\delta\log(2/h)})$ of $y_0$. When this expression is small, the point is in the same uniform target graph as the smoothed point $Q_t(x)$, on a disk of bounded slope. At $r=l^2$, the tangent projection of $m_r(F_t)-y_0$ differs from $H(0)$ by at most $C l^4/r=C l^2$ by the $L^2$ approximation and holomorphic mean value. The projected $Q_t(x)-y_0$ also differs from $H(0)$ by $O(l^2)$. Graph comparison and (5) give the desired full position estimate. When the logarithmic error is bounded away from zero just increase the constant by the bounded diameters of the fixed movie. The reference correction and smoothing cost $O(l^2)$. At every knot $F_{t_j}(x_i)=y_i(t_j)$, proving (3).

## Exact limit and converse

Suppose for the same surfaces, time interval and reference pose we have a sequence with $\Delta\to0$. By (2) and the exact registration theorem there are exact continuous $C^2$ registrations of all these images, approximating the recovered near registrations in uniform position. Thus a positive marked margin verified by the vertices with vanishing right side in (3) survives. Conversely, given an exact movie, use the actual marked positions as the vertex choices. Every small edge has the same intrinsic length in both registrations. The uniform short-chord estimate gives squared chord discrepancies $O(h^4)$, or $O(\operatorname{diam}(T)^4)$ locally. Since the cotangents are bounded, this gives $\delta=O(h^2)$ on a shape-regular triangulation. The areas agree and $s,\omega$ tend to zero by continuity under time refinement. Shape-regular, quasiuniform chord triangulations can be taken, for example, by subdividing a fixed smooth triangulation at dyadic barycentric-coordinate grids and interpolating the embedding at the nodes. Local Taylor estimates and nonsingularity give the uniform shape bounds, and the closest projections are homeomorphisms by $C^1$ closeness on each face, local graph estimates across the edges and degree one.

## On the 142-piece sphere

Use the [physical trajectory and its knots](R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md), splitting the 86 straight links at their clock endpoints and using the 56 remaining cubics. The clock estimate applies on the individual pieces since the positions are combinations of fixed spatial $C^2$ fields with affine or cubic coefficients there. One can use a minimum-area reference when independently optimizing the knot vertex positions. For a baseline on the published marking take the middle instead. The [106 ppm bound](R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) with $\epsilon=.000106$ gives the following separate scales, uniformly over all poses:
$$
 \frac{\gamma}{|X|}\le\epsilon,\qquad
 0\le e_t-J_t
   \le 1-\sqrt{1-\epsilon^2}<5.619\cdot10^{-9}.
$$
The last inequality follows by maximizing half the square of the difference of the singular values in $[\sqrt{1-\epsilon},\sqrt{1+\epsilon}]$. For the original vertex assignments $\limsup_{h\to0}\delta/|X|\le\epsilon$ since affine interpolation of the $C^2$ fields gives convergence of the first derivatives in each face with uniform $O(h)$ error, and $e_t\le1+\epsilon$. Thus the signed *conformal* energy defect is already quadratically smaller than the known upper bound on the total local scalar discrepancy. This does not give $\Delta\to0$. The time-knot test permits independent new positions, but fixed physical images with different areas would still preclude exact recovery.
