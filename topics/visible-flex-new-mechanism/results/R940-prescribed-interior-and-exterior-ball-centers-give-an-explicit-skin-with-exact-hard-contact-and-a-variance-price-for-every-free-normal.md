# An implicit closure with prescribed inside and outside ball centers

For a fixed time, write \(p_i,N_i\) for actual hard positions and outward unit normals. Fix \(R>0\), set \(a_i=p_i-RN_i\), \(b_i=p_i+RN_i\), and take a nonempty compact set \(A\subset\mathbb R^3\) containing every \(a_i\). Require \(\operatorname{dist}(b_i,A)\ge2R\) for every \(i\). The hard sets can be continua. Further exterior centers \(b\) can be prescribed under exactly the same separation inequality. This construction makes a definite spatial field and a bounded solid for each choice of \(A\). Recovering a regular sphere and realizing a common metric require further tests.

For each barycentric representation \(c=\sum\lambda_j a_j\) with \(a_j\in A\), \(\lambda_j\ge0\), \(\sum\lambda_j=1\), let \(V=\sum\lambda_j|a_j|^2-|c|^2\). Set
\[
  2R f(x)=\min_\lambda \bigl\{|x-c|^2+V/2-R^2\bigr\},\qquad
  \Omega=\{x:f(x)\le0\}.
\]
The minimum exists by compactness of the convex hull of the lift \((a,|a|^2)\). Define \(L(c)\) as its lower boundary above \(c\), extended by \(+\infty\) off \(\operatorname{conv}(A)\). The minimizing mean \(c(x)\) is unique since it minimizes \(|c-2x|^2/2+L(c)/2\). Firm nonexpansiveness of the proximal map gives
\[
 |c(x)-c(y)|^2\le 2(x-y)\cdot(c(x)-c(y)).
\]
Differentiating the attained value gives \(\nabla f(x)=(x-c(x))/R\). The preceding inequality gives \(\operatorname{Lip}(\nabla f)\le 1/R\).

At a hard point \(p_i\) the minimized expression is exactly
\[
 \tfrac12\left\{\sum\lambda_j |a_j-b_i|^2-4R^2+|c-a_i|^2\right\}.
\]
It is nonnegative, and vanishes at \(c=a_i\). Consequently \(f(p_i)=0\), \(\nabla f(p_i)=N_i\). Prescribing the entire actual hard patches reproduces their actual zero surface and material positions there. Prescribing only a finite sample reproduces that sample. For every representation of variance \(V\le2R^2\), put \(\rho_\lambda=(R^2-V/2)^{1/2}\). The solid is exactly the union of \(\overline B(c,\rho_\lambda)\) over all such representations. In particular \(\operatorname{diam}\Omega\le\operatorname{diam}A+2R\). For every prescribed exterior center \(b\),
\[
 |b-c|^2=\sum\lambda_j|b-a_j|^2-V\ge4R^2-V
 =2R^2+2\rho_\lambda^2\ge(R+\rho_\lambda)^2.
\]
Thus \(B(b,R)\) misses the entire solid. This also permits a continuum of exterior centers chosen to force a long path around an obstacle.

At a zero \(x\) the optimal representation has \(V=L(c)-|c|^2\), and
\[
   R |\nabla f(x)|=|x-c|=\sqrt{R^2-V/2}.
\]
If the supremum of this optimal variance over the entire zero set is at most \(v<2R^2\), the zero set is a compact regular embedded \(C^{1,1}\) surface. For any ordered pair of zeros, the gradient Lipschitz estimate and Taylor's formula imply
\[
 |\nabla f(x)\cdot(y-x)|\le |y-x|^2/(2R).
\]
The unit-normal chord inequality on the regular level set then gives reach at least \(\sqrt{R^2-v/2}\). This applies across distinct components as well. Connectedness and genus must still be established for the target sphere. For \(R=1.03\), the sufficient variance budget for reach \(1\) is \(0.1218\). At \(R=1.022\) it is \(0.088968\). A prescribed, smaller required radius \(r_*\) costs \(v\le2(R^2-r_*^2)\), with \(r_*\ge D_0/10\) evaluated on the same actual body.

For finite \(A\), this implicit solid is an equal-weight instance of the classical skin surface (one-half shrink, input ball radius \(\sqrt2R\)). On an open mixed cell, \(c\) moves in a Delaunay face with direction space \(E\) and \(2x-c\) in its orthogonal dual. Hence \(D c=2\Pi_E\) and \(D^2f=(I-2\Pi_E)/R\). At a regular zero in an open cell the largest absolute principal curvature is exactly \(1/|x-c|\). Indeed the tangent plane meets either \(E\) or \(E^\perp\) in a unit vector, since one of these two spaces has dimension at least two. The restriction of the Hessian to the tangent plane attains the asserted norm on that vector. The zero set need not be \(C^2\) at mixed-cell interfaces. The global regularity and reach argument above does not differentiate the Hessian at those interfaces. See Edelsbrunner, *Deformable smooth surface design*, Discrete & Computational Geometry 21 (1999), [DOI](https://doi.org/10.1007/PL00009412).

### Actual shifted hemisphere with a moving positive-exit disk

The smaller stationary hemisphere has \(S=1.22\), horizontal shift \(0.62\), and the \(d=.25,C=.40\) upper disk is scaled by \(2.72\) and raised to \(H=6.42\). The complete continuous hard pieces, in their original signed orientations, have already passed the [directed all-phase hard tests](R940-two-stationary-displaced-hemispheres-and-a-moving-positive-exit-disk-have-directed-full-phase-rolling-diameter-and-rigid-invariant-marked-budgets.md). The following new solids use finite true positions and normals at the initial time plus free centers. Coordinates were rounded to eleven decimal places to merge duplicates. The new diameter envelopes refer to the finite control sets.

| Free centers | Mesh vertices | Components | Euler characteristic | Diameter envelope | Smallest observed normal radius |
|---|---:|---:|---:|---:|---:|
| Fill inside the hard-center hull | 9424 | 1 | 2 | 9.855062 | .785567 |
| First exterior half-plane | 10262 | 3 | 6 | 9.962329 | .943934 |
| Second exterior half-plane | 8948 | 3 | 6 | 9.896390 | .977095 |

The mesh for the first fill is closed and connected, with a weak-point to lower-rim mesh path of length 4.23506. The two carved meshes separate the upper and lower components. The analytic inequality gives the field for each actual control set. Marching cubes and approximate proximal evaluations give numerical surface and topology diagnostics. The maximum dual gaps on their vertices were .004334, .001638 and .000828. For a trial lift with mean \(c\), height \(v_0\), let \(a\) be nearest in \(A\) to \(2x-c\). Its dual gap is \((2x-c)\cdot(a-c)-(|a|^2-v_0)/2\). It bounds the unnormalized objective error from above. No spatially uniform variance bound or common metric is inferred from these meshes. A closed \(C^2\) family would also have to maintain both displacement witnesses through any subsequent smoothing and registration.

Source `scripts/r940_construct_the_complete_zero_surface_from_actual_inside_ball_centers_of_the_high_disk_the_shifted_hemisphere_and_a_carved_sterner_return_passage.py`, blob `020114ca299584b3fc5a0f859f17a556eb71d245`, commit `f6f1627cccbdb0f64f0641280c188ae1ee930be9`. Trigger `9fd986a40640b7a2e97c2bbe6ad53b18051e15a7`, run `47668665925`. Each artifact contains the complete mesh, sampled hard fields, free centers, scalar grid, upper and lower proximal objective gap, and weak-point edge distances.

| Mode | Job | Artifact | Bytes | SHA256 |
|---|---|---|---:|---|
| 0 | 146142413469 | 15994938994 | 1185301 | 6a6b5d7ffe41f6b4b9bda930c98002b30206d562a614e48a248af9945ee2fe0d |
| 1 | 146142413403 | 15995961125 | 1785266 | 323e8d41b5ab58361efabcff1b63094ff4c5fe4981db4a4b672e8b40f35b3442 |
| 2 | 146142413076 | 15996135115 | 1729344 | af4ba64ec2f6c8a493885c675257b41f86a141bca59699a9fd970c4dce3cc3d5 |
### Free weighted balls, exact focal values and material response

A free site \(a\) can be assigned its own radius \(w_a\ge0\). Replace the constant \(-R^2\) in the minimization by \(-\sum\lambda_a w_a^2\), keep the divisor \(2R\), and leave \(w_{a_i}=R\) on hard sites. The lifted height is now \(|a|^2-2w_a^2\). The preceding proximal and gradient proof is unchanged. Each hard contact is exact if every free site obeys \(|a-b_i|^2\ge2w_a^2+2R^2\), since the hard-point expression becomes
\[
 \tfrac12\{\sum\lambda_a(|a-b_i|^2-2w_a^2-2R^2)+|c-a_i|^2\}.
\]
At a zero, the squared normal-radius value is \(\rho^2=|x-c|^2=\sum\lambda_a w_a^2-V/2\). An independently prescribed exterior ball \(B(b,R_b)\) is safe if \(|a-b|^2\ge2w_a^2+2R_b^2\) for every site. If \(w\) is \(1/\sqrt2\)-Lipschitz on the sites, the pairwise variance formula gives \(\operatorname{Var}(w)\le V/2\). Thus every nonempty blended ball lies inside \(\operatorname{conv}\bigcup_a\overline B(a,w_a)\), because \(\rho\le\sum\lambda_a w_a\). Free sites deep inside an existing diameter envelope can use larger radii. The actual hard contact conditions remain part of this choice.

Here is an exact finite-site test over the entire spatial zero set. Take a face \(\sigma\) of its regular Delaunay subdivision and its dual closed power Voronoi face \(V_\sigma\), using powers \(|a-v|^2-2w_a^2\). Choose the unique \(o\in\operatorname{aff}\sigma\) for which this power has the same value \(k\) for all vertices of \(\sigma\). For \(c=o+z\in\sigma\) and \(v=2x-c=o+y\in V_\sigma\), the affine spaces give \(z\perp y\). The power equality gives
\[
  \sum\lambda_a|a-c|^2=k+2\sum\lambda_a w_a^2-|z|^2.
\]
Consequently \(f=0\) in this mixed cell is exactly the single equation \(|z|^2-|y|^2=2k\), at which \(4\rho^2=|z|^2+|y|^2\). The two closed convex faces can be varied independently, since their incidence is precisely the optimal proximal condition. The squared norm on either face runs through its entire interval, with infinite supremum allowed for unbounded dual faces. Put
\[
 I_\sigma=[\operatorname{dist}(o,\sigma)^2,\max_\sigma|z|^2]\;
 \cap\;[2k+\operatorname{dist}(o,V_\sigma)^2,\,2k+\sup_{V_\sigma}|y|^2].
\]
The zero set meets the closed cell exactly when this intersection is nonempty. There its smallest squared radius is \((\min I_\sigma-k)/2\). This proof allows nonsimplicial power faces and applies at cell interfaces by continuity. A single zero in a relative-interior pair of dual faces gives a true open-cell curvature witness by the Hessian calculation above. In three dimensions a candidate of dimension two or less can take rational barycentric \(c\), choose a rational direction orthogonal to \(\operatorname{aff}\sigma\), and solve the one radial equation by a square root. All power comparisons against every other binary rational site then reduce to the sign of \(a+b\sqrt t\). A three-dimensional simplex instead fixes \(v=o\) and solves radially for \(c\).

For a regular zero inside a simplex and a differentiable variation of its sites/weights, its physical normal speed is
\[
  v_N=\frac{1}{2\rho}\sum_{a\in\sigma}\lambda_a\bigl[(2x-c-a)\cdot\dot a+2w_a\dot w_a\bigr].
\]
This follows by differentiating the attained objective at fixed barycentric weights and applying the level equation. It is a physical control column for the linearized metric equation. At a change of active face, differentiability with respect to the controls must be checked separately.
For finite sets the connectivity check can also be performed before any mesh is made. Put an edge between \(a,b\) when \(|a-b|\le\sqrt2(w_a+w_b)\). The connected components of the skin body are exactly those of this finite graph. First, every mixed ball lies in the union of the enlarged balls \(B[a,\sqrt2 w_a]\), since on that ball \(\sum\lambda(|x-a|^2-2w_a^2)\le0\). Second, every nonempty mixed ball can be joined inside the body to some input center. Its center \(c\) is in the body. Mix its distribution linearly with an atom \(a\) of nonzero weight for which \(w_a^2-\mathbb E(w^2)-(|a-c|^2-V)/2\ge0\), which exists by averaging. At fraction \(s\) the new squared radius is the old one plus \(s\) times this nonnegative expression plus \(s^2|a-c|^2/2\). The straight segment of means to \(a\) stays in the body. Finally each graph edge gives a segment of means in the body: for weights \(1-t,t\) the nonnegative squared radius condition follows from \(w_a^2/t+w_b^2/(1-t)\ge(w_a+w_b)^2\). These arguments also cover contacts at equality. A quantitative regularity margin remains necessary when using such a connection for a smooth level set.

More generally one can compute the Betti numbers with the weighted alpha complex. Edelsbrunner's Theorem 18 gives the skin-body homotopy statement in the nondegenerate case. There is also a direct cohomology check for finite configurations, including ties. For \(t=1/2,1\) consider the compact semialgebraic correspondence
\[
 K_t=\{(x,c):c\in\operatorname{conv}A,\quad |x-c|^2\le t(|c|^2-L(c))\}.
\]
Its projection to \(c\) has ball fibers over the same compact base \(\{c:|c|^2\ge L(c)\}\). Its projection to \(x\) has convex fibers: the left minus right side is a convex function of \(c\) for \(0<t\le1\). The two \(x\)-images are respectively the skin body and the union of the enlarged balls, since at \(t=1\) the inequality is an affine average of \(|x-a|^2-2w_a^2\). The Vietoris–Begle mapping theorem for proper maps with nonempty acyclic fibers therefore gives identical cohomology groups over any field for both images. For these compact semialgebraic sets Čech and singular cohomology agree. This is useful when a visually closed computed mesh has several components or tunnels. It does not enforce regularity or prescribe an identification of material across parameters.