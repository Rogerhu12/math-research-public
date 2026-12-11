# R1929 A smooth sphere with full thickness and the counterturn motion on a positive-width meridian network

The circular limit in R1925 gives the following smooth result. There exists a family of spatially smooth closed embedded spheres, continuous in the strong spatial $C^2$ topology, satisfying simultaneously
$$
 D_0<9.98,\qquad {\rm reach}(F_k)\ge .999\quad\text{for every phase}.
$$
The displacement of fixed material labels modulo the full Euclidean group exceeds two on an open interval where the unmarked images are also separated from the initial one. A single material first fundamental form holds on the entire moving belt of half-width $w-.001$ and on all eight genuine positive-width meridian strips from that belt to the flat polar crossings. This includes open extensions on the free sides. Here $w=1.004/.67$ and the longitudinal period is $4(5.09)$. The eight complementary sectors require their own metric solution. In particular the large-curvature area adjustment of R1909 is not used here.

## Exact data on compact interior patches

Keep the ideal R1925 surface $S_k=\partial(K_k+\overline B_1)$ for $-.67\le k\le.67$. Reserve the compact belt $|Y|\le w-.001$ and slightly wider collars strictly inside the ideal full belt. Reserve also the eight meridian strips with transverse width strictly inside that supplied by the R1925 axial portions. They extend in arclength all the way to the true mouth $Y=\pm w$ at every phase and a short distance onto its plane panel. In particular their lengths measured from the thinner belt are exactly $L+.001$. Use nested choices of widths, with room for a further common neighborhood of each reserved set.

There are smooth exact first-form realizations of this prescribed network converging in spatial $C^1$ to its ideal realization, with all curvature magnitudes at most one. Use the R1777 smoothing with cutoff width decreasing to zero. Its profile converges with the tangent, including at the moving cuts, and $0\le \phi'\le1$. On the two axes use the modified onset $\delta$ of R1925 throughout. Insert a short initial straight, smooth the angle with the even arclength kernel of R1885 and preserve a terminal horizontal flat. On the last positive turns allow radius $1+\xi(k)$, with a small nonnegative continuous $\xi$ strictly monotone on a terminal interval. Use the same choice on the two axes at zero. The common pole height can be kept at the ideal value as the mouth positions vary slightly.

Here the uniform endpoint correction follows as in R1905. On the long side the two controls are the straight inclination and the last horizontal length, with nonsingular determinant $b_l(1+\cos T_l)$. On the short side eliminate the latter length by the radial equation with derivative $-(1+\cos T)$. The derivative of the remaining height equation is
$$
 b+2v'(1+\cos v)\big(\tan(T/2)-\tan(v/2)\big)>0
$$
on each side of $T=a$, with $v'=1$ or zero. The R1925 strict bounds and compactness keep both elimination steps uniform. With the new onset only the magnitude of the angle excursion changes. The one-sided derivative formulas still hold because the excursion subtracted from $\min(T,a)$ is constant in T. The actual short straight insertion, small radius change, smooth convolution and belt correction perturb the integrated position maps and these one-sided derivatives by terms tending uniformly to zero, by the bounded moving-indicator argument in R1905. Consequently the two coordinates are attained exactly, continuously in the parameter and with the same length and directions. At zero the two corrected profiles agree by local uniqueness. Their Cartesian extrusions realize $ds^2+dv^2$ in fixed signed distances, and coincide in the flat end neighborhoods. The initial straight extensions agree exactly with the true affine belt formulas in $(X,Y)$ near every mouth.

## Smoothing the other regions at the same curvature scale

Use the defining function
$$
 d_k(x)={\rm dist}(x,K_k)-1
$$
in a fixed small tube about $S_k$. On $|d_k|<b_0<1$ it has unit gradient and locally Lipschitz first derivatives, continuously dependent in $C^1$ on k on compact subregions, by the unique projection and the continuous cores of R1925. Its almost-everywhere Hessian on that tube has norm at most $1/(1-b_0)$. In detail, writing $t=1+d_k$, the projection $\pi$ onto the core has pointwise local Lipschitz bound $2/(2-t)$ by the two-foot calculation of R1925. Its derivative where defined is symmetric positive semidefinite, since $\pi$ is the gradient of the convex supremum of $x\cdot p-|p|^2/2$ over the core. On the gradient line of $d_k$ the derivative of $\pi$ is zero by the radius-two estimate. On the tangent plane
$$
 \nabla^2 d_k=(I-D\pi)/t,
$$
giving the bounds $-1/(2-t)$ and $1/t$.

Mollify $d_k$ in ambient space at a scale tending to zero. This gives uniform $C^1$ convergence on smaller tubes. On a shrinking tube at the zero level the Hessian is bounded by $1+o(1)$, since convolution averages the distributional Hessian and the first derivatives are locally Lipschitz. We must also retain the exact smooth network. On fixed ambient neighborhoods of the smaller prescribed charts, use instead the oriented local signed distances to the exact networks just constructed. These functions are smooth in space and converge in $C^1$ to $d_k$ there.

For detail on the latter assertion, within a slightly enlarged hard chart the exact surfaces are graphs converging uniformly through first derivatives and with principal curvatures bounded by one. By taking the chart small we may use slopes below $1/4$ in its fixed tangent coordinates. The graph Hessian is then bounded by two by the two fundamental forms. The squared distance to a nearby point is strictly convex in those graph coordinates on a sufficiently small convex chart, since the Hessian of the half squared distance is the Gram matrix plus the signed vertical difference times the graph Hessian. On a smaller neighborhood the minimum is interior, uniformly in the approximation. This gives unique local feet converging with their normals to those on the ideal surface, and gives the smooth distances by the inverse function theorem. Their Hessian norms are bounded by $1/(1-|s|)$ at signed distance s by differentiating the normal parametrization. The neighborhoods can be chosen by a finite cover in phase and space, with all spatial cutoff derivatives bounded independently of the smoothing. Where different local distances are used near a prescribed point their feet agree: use compactly nested patches of the same enlarged network, with neighborhoods small enough that the limiting foot is in their common interior. If two approximating feet differed, they would converge to the same foot and violate the strict local graph test.

Blend these distances and the mollified function with a fixed partition of unity in phase and space, smooth in space. Use only the prescribed distances on a neighborhood of the retained compact network and only the ambient smoothing off the larger neighborhoods. Use invariant choices under the two mirrors and J. The derivative errors from differentiating the cutoffs twice are $o(1)$ in the Hessian because the blended functions converge to the same $C^1$ data. Thus for the resulting functions $g_k$,
$$
 g_k-d_k\longrightarrow0\ \text{in }C^1,\qquad
 \|\nabla^2g_k\|\le 1+o(1)\quad\text{where }|d_k|=o(1).
$$
The latter uniform statement holds along every sequence tending to the ideal zero levels. All estimates are uniform in the phase.

## Quantitative reach after smoothing

Take the zero level of $g_k$ in the tube. It is a smooth embedded sphere since along each short ideal normal segment the derivative is uniformly close to one and the function has opposite signs at the ends. These segments give coordinates by R1925. The level contains the exact network and varies continuously with all spatial derivatives for each fixed smoothing. It converges with its normals to the ideal surface.

If the desired radius .999 tangent-ball inequalities failed for arbitrarily close choices, pass to a limiting phase and a pair of limiting points. For distinct limiting points the radius-one inequality on the ideal sphere gives strict slack at .999. For coincident limiting points use Taylor's formula for $g_k$ along the straight segment between the actual points P and Q. This entire segment has $|d_k|=o(1)$ by the unit Lipschitz bound. Therefore
$$
 2|\nabla g_k(P)\cdot(Q-P)|\le(1+o(1))|Q-P|^2,\qquad
 |\nabla g_k(P)|=1+o(1),
$$
again giving strict slack at .999. This proves reach at least .999 by the nearest-foot criterion and covers pairs across all cuts and across different sectors. The initial diameter bound follows from uniform convergence and the R1925 strict margin.

## Preserving the material motion

Fix one sufficiently close smooth choice. Carry labels of the initial sphere forward over small time intervals by the normal graphs over the sphere at the beginning of each interval. Correct these maps on the enlarged prescribed neighborhoods to the exact material maps. Explicitly, pull the prescribed maps back by the normal graph identification. They are uniformly $C^1$ close to the identity on these neighborhoods when the interval is small. Cut off the displacement to zero outside, then project back to the starting smooth sphere by its tubular projection. This agrees exactly on the smaller neighborhoods and gives a diffeomorphism by $C^1$ closeness. Compose over finitely many intervals, choosing invariant cutoffs to maintain the symmetries.

The two belt labels $X=0,2d$ at $Y=w-.001$ have half-change of distance $2Q(w-.001)>2$. Thus the marked displacement exceeds two on a terminal interval, independently of the chosen registrations on the free sectors. There remains an open cylindrical rectangle inside the last positive turn of uniform positive area, with $|II|^2=(1+\xi(k))^{-2}$ constant there. This follows since the chosen angle is affine on a uniform interior subinterval even after convolution. Distinct phases of the strictly varying radius therefore require disjoint positive-area regions on the initial compact surface if their images are congruent to it. At most finitely many phases on that interval can be congruent. Removing them gives an open interval with both witnesses. This argument uses full Euclidean motions, including reflections.
