# A moving convex core can expose two entire marked disks and still meet one exact area target

Use the same developed directrix and the fourteen-vertex hull \(H\) as in the broad rolling sphere. Reverse time, so \(\phi=.86(1-t)\). Require the cylinder to stay exposed all around
\[
 H,\quad \overline B_{1.34}((-2,3.125)),\quad \overline B_{1.34}((2.05,-3.20)),
 \quad \overline B_{.71}((-.28,2.47)),\quad \overline B_{.52}((-3.62,2.55)).
\]
The last set stays in one straight planar part at every phase. Previously the first of the large disks met a positive cap, producing a [2500 ppm one-mark obstruction](R940-one-marked-ball-excludes-every-registration-of-the-broad-rolling-sphere-fixing-that-mark-at-2500-parts-per-million.md). Here the two radius-1.30 material neighborhoods are developed Euclidean disks throughout. Their intrinsic metric balls about the marked centers have exactly the Euclidean areas: a path leaving either exposed radius-1.34 disk must first have length at least 1.34.

### The certified space for changing the shell

Let \(r=.90\), \(V=\gamma-rn\) be the true horizontal inner directrix, and \(Z_\phi(m)=(V_x(s),y,V_z(s))\) where \((s,y)=R_\phi m\). Let \(D_\phi\) be the convex hull of all mandatory centers. Its outer parallel, even with an extra .004 added to \(r\), has area below **114.028880** simultaneously at all phases. In the initial reverse phase there is an available smooth clipped cylinder inside the sphere of radius 3.52 about \((.67,0,.91)\) whose .90 outer parallel has area above **128.546747**. The gap is greater than **14.517867**.

The map to centers is one-Lipschitz in the developed plane because \(0\le r\kappa<1\). On each component of the mandatory set, its vertical fibers at fixed \(s\) are intervals between two boundary points, and \(Z_\phi\) is affine on each fiber. It suffices to sample the edges of \(H\) and the four circles. Every boundary point is within developed arclength .025 of a sample. The independently rounded dyadic sample locations have error bounded by \(.501/512+.00025\). Each of the 48 phase intervals adds its halfwidth times the maximum material radius. The complete Hausdorff allowance is below .072502. Thus \(D_\phi\) lies inside the corresponding computed polytope enlarged by the full allowance.

All facet calculations use integer coordinates at scale 8192. Qhull proposes planes. Each candidate plane is oriented and tested against every point over the integers. On each true supporting plane the code computes the exact polygon by the planar monotone-chain algorithm. Every edge has two incident faces and the closed surface satisfies Euler's formula. A closed connected component of these facets is open and closed on the boundary of the full-dimensional convex hull, so it covers that boundary. For an integer hull \(P\), neighboring face normals \(n_f,n_g\), and lengths \(l_e\), the script computes
\[
 |\partial(P+b\mathbb B)|=\sum_f |f|+
 b\sum_e l_e\,\operatorname{atan2}(|n_f\times n_g|,n_f\cdot n_g)+4\pi b^2 .
\]
The initial lower hull uses genuine interior points with horizontal gauge at most .998 and spherical clearance .006. Rounding by at most .001 is subtracted from the parallel radius. The lower hull has 2,482 vertices, 4,689 maximal planar faces, and 7,169 edges. These estimates bound whole convex bodies by surface-area monotonicity; they do not use the area of a coarse triangulated smooth surface.

### An explicit smooth kernel and a unique area parameter

Let \(P_i(\phi)\) be the unrounded spatial points from the fixed material sampling above, \(N\) their number, \(P_\phi\) their convex hull, and \(\sigma=5\,10^{-7}\). Define
\[
 V_\sigma(X)=\sup_y\left[X\cdot y-\tfrac12 |y|^2
      -\sigma\log\left(N^{-1}\sum_i e^{P_i(\phi)\cdot y/\sigma}\right)\right].
\]
This is a strictly convex smooth function of \(X\) continuous with all its spatial derivatives in \(\phi\). Its gradient is the unique maximizing \(y\), determined by \(y+\sum_i w_iP_i=X\) with normalized exponential weights. Its Hessian is \((I+\mathrm{Cov}_w(P_i)/\sigma)^{-1}\). Equivalently minimize \(\frac12|X-\sum w_iP_i|^2+\sigma\sum w_i\log(Nw_i)\) on the probability simplex. This proves
\[
 \tfrac12 d(X,P_\phi)^2\le V_\sigma(X)\le \tfrac12 d(X,P_\phi)^2+\sigma\log N.
\]
The true mandatory centers are within .025 of \(P_\phi\); \(N<3000\). At \(\lambda=.030\) the function \(V_\sigma-\lambda^2/2\) is below \(-.00013\) there.

Keep the original infinite inner cylinder with the fixed-ended rounded contour, using its convex defining function \(A\). Use \(B_\phi=(|X-O|^2-S_\phi^2)/(2S_\phi)\), \(S_\phi=3.52+5.4(.86-\phi)\). The initial northern and southern disks, free planar slot, and original source disk have strict sphere clearance as enclosed in the script and the [previous exposure estimates](R940-a-broader-common-saddle-on-a-closed-rolling-sphere-exports-a-nonzero-normal-displacement-into-the-actual-positive-cap-in-every-phase.md). The initial bound for \(H\) is below 3.517717, and that for the southern disk is below 2.770446. Every mandatory center moves at speed at most 5.25 per unit \(\phi\), so the expanding sphere retains the initial clearance.

Take the sublevel at zero of
\[
 {\rm smax}_\nu\!\left(A,{\rm smax}_\nu(B_\phi,V_\sigma-\lambda^2/2)\right),
 \qquad \nu=10^{-6},
\]
using the original convex smooth maximum equal to the larger argument outside a gap \(\nu\). This retains the literal inner cylindrical patch on an open neighborhood of all mandatory centers. The kernels have interior: for instance \(H\) contains the developed disk of radius 2, and horizontal points at \(s=-1,0,1\) give a nondegenerate horizontal triangle with vertical fiber intervals across zero. An interior point away from the lateral support planes stays strictly inside the three inequalities. At a boundary of a convex smooth sublevel with strictly feasible interior, the gradient is nonzero. The regularity of the original rounded cross-section yields a \(C^2\) outer parallel, continuously in time.

At \(\lambda=.030\) the kernel lies inside \(D_\phi+.030\mathbb B\). The preceding area upper bound may be increased by the cost of an additional .026 of parallel radius. All points of the certified dyadic polytopes have norm below \(5\sqrt3\); with the earlier parallel allowance the reference bounding sphere has radius below 9.64. Its total mean curvature bounds that of the smaller convex body by \(4\pi(9.64)\). The additional cost is at most \(8\pi(9.64)(.026)+4\pi(.026)^2<6.32\). Thus the new minimum-parameter area is below 120.35. At \(\lambda=30\) the third term is inactive and the area is greater than 128.546747. This last kernel contains the lower verification hull up to its subtracted rounding allowance, since \(B_\phi\) only decreases as the radius grows.

Area varies continuously and strictly increasingly in \(\lambda\) until reaching the last kernel. Indeed, for a proper sublevel take an interior segment to a point inside the available kernel but outside the smaller one. At its first exit the third constraint has positive weight, since the other two constraints alone are strictly feasible along the segment. Increasing \(\lambda\) strictly enlarges the convex body there; strict monotonicity of the area of its outer parallel follows already from strict support increase on an open set and the total-mean-curvature term. In particular an exact area of **124** picks a unique continuous \(\lambda(\phi)\). Any continuous area target within one unit of 124 also stays inside these bounds.

The convex parallel has reach at least .90 everywhere. Its initial diameter is at most 8.84. The prescribed two marked points, the original cylinder and the independent free planar control can now share a single closed carrier with no loss of the two flat balls. This convex carrier itself does not give a nontrivial exact isometric movie. The nonconvex graph installations, material metric on the whole complementary disk, and frozen-input refinement require separate proofs.

[Directed all-phase source](../scripts/r940_certify_a_common_area_window_for_moving_convex_rolling_cores_which_expose_an_entire_new_material_ball.py), [fixed sample and exposure data](../computations/20261211-a-reverse-time-convex-core-family-with-one-complete-flat-marked-ball.json), [48 interval bounds and lower polytope](https://github.com/Rogerhu12/math-research-public/actions/runs/48720410688/artifacts/16490156941), ZIP SHA-256 a392e23937d297877f7f836fc4d97c465b8fc3aee9d8a5985fa12e15f513e559.
