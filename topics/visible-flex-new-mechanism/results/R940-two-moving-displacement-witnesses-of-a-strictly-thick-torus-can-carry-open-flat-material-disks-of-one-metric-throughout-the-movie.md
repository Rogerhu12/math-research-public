# Two moving displacement witnesses carry exactly matched open material disks on a modified thick torus

The [repaired torus and its continuously scaled movie](R940-a-complete-repaired-initial-torus-has-a-strict-rolling-tube-and-its-least-continuous-time-similarity-preserves-both-terminal-displacements.md) supply two actual material points and the same terminal phase for both macroscopic bounds. One can change the physical surfaces and their registration near these points so that the induced metric agrees *exactly*, for every time, on two fixed open material disks. The property still required for the problem is convergence to one metric on the complementary surface. The construction here proves that positive radii exist. It does not give a measured lower bound for their sizes.

## Strict margin in the actual input

Set $r=18967/20000$. The earlier initial certificate proves both focal pencils strictly positive on a finite cover. Its other cover excludes every double normal of length at most $2r$, using either strict separation, strict nonorthogonality, or the short-chord angular gap. On the compact set of pairs outside a neighborhood of the diagonal this excludes equality as well. Near the diagonal no double normal occurs, uniformly in the normal directions. The characterization of the first normal-tube contact therefore gives $R_0=\operatorname{reach}(F_0)>r$. This uses the strict tests in the archived certificates. A lone weak lower bound would not imply a margin.

Fix $R_1=(R_0+r)/2$ and then $R_2=(R_1+r)/2$. Use the continuous factor $\max(1,R_1/\operatorname{reach}(F_t))$ in the earlier explicit prescription. It equals one initially. The compact spatially $C^2$ family now has reach at least $R_1$ at all phases. The original two marked points retain their initial positions and their terminal chord is at least 8.48022448. The terminal diameter is at least 12.072189983 and the initial diameter at most 9.4835.

## Exact local replacement

Let $p_j$, $j=1,2$, be the two registered material labels. At their world positions take continuous oriented orthonormal frames in the true tangent planes, for example by orthonormalizing the two fixed material coordinate vectors. For a sufficiently small common $d>0$ each surface near each label is a graph over $|x|<d$ in this plane. Denote the height by $f_{tj}$. The center height and its first derivative are zero. Compactness of time and distinctness of the two permanently registered points give uniform disjoint neighborhoods, including in material space.

Uniformly on these graphs $\|Df\|=o(1)$ as $d\downarrow0$, and
$$
\|D^2f\|\le (1+\|Df\|^2)^{3/2}/R_1 .
$$
Choose a smooth scalar $\chi$ which equals zero for $|x|\le b$ and one for $|x|\ge d$, by composing a fixed smooth step flat at both endpoints with $\log(|x|/b)/\log(d/b)$. If $L=\log(d/b)\ge1$, then $|x||D\chi|+|x|^2\|D^2\chi\|\le C/L$ on the transition ring. Replace $f$ by $\chi f$. Integrating its Hessian along rays gives $|Df(x)|\le M|x|$, $|f(x)|\le M|x|^2/2$ for $M=\sup\|D^2f\|$. Consequently $\|D^2(\chi f)\|\le M(1+C'/L)$. First take $d$ sufficiently small and then take $L$ sufficiently large to make this strictly less than $1/R_2$. These choices work at both labels, at every time, and remain valid when $d$ decreases further with $b=d e^{-L}$. The new central disks are precisely planar; their original center positions and oriented normals are unchanged.

The modified embeddings converge to the unmodified movie in spatial $C^1$, uniformly in time as $d\downarrow0$. They remain embeddings for all sufficiently small $d$. To check the global tube, suppose a sequence of modifications has a double-normal chord of length at most $2R_2$. Extract limiting times and material feet. Distinct limiting feet would give a double normal of the original movie of length at most $2R_2<2R_1$. If the feet coalesce, project into a common local graph of small slope, on which a nonzero chord cannot be perpendicular to the whole tangent plane at its first foot. Such graphs exist uniformly by compactness and $C^1$ convergence. The strict curvature estimate and these two alternatives exclude every first contact below $R_2$. This argument deals with possible new contacts between a transition ring and the rest of the surface.

## One fixed registration on both disks

Use the initial tangent-plane chart $x_0$ and the current chart $x_t$ on material space at a label. The germ $x_t^{-1}\circ x_0$ is an orientation-preserving spatial $C^2$ diffeomorphism, continuous in that topology over time. It can be extended to a torus diffeomorphism with fixed support in the selected neighborhood, uniformly equal to that germ on a smaller disk. For completeness write the germ in the initial chart as $\eta_t$, with derivative $A_t\in GL^+(2)$. Its polar factors are a positive matrix and a rotation with a continuous lifted angle starting at zero. The time-one flows in an auxiliary variable of the two associated linear vector fields, multiplied by a fixed spatial cutoff, realize $A_t$ on a common small central disk and are the identity off the neighborhood. The remaining germ $\eta_t\circ A_t^{-1}$ has derivative identity and quadratic displacement. Multiplying this displacement by a second cutoff on a sufficiently small disk makes its derivative perturbation smaller than $1/2$ everywhere. Adding it to the identity gives a global diffeomorphism equal to the germ near its center. The two disjoint extensions commute. The auxiliary flows require no derivative in the movie parameter.

After this registration the inserted disks are parameterized at every phase by
$$
p\longmapsto \widehat F_t(p_j)+E_{tj}\,x_0(p),
$$
where $E_{tj}$ has orthonormal columns. All three components of the induced metric therefore agree *exactly* there with those of the modified initial embedding. The curved outside and the transition regions are still present.

Let $e$ be the largest positional change in the graph replacements; $e=O(d^2)$ uniformly, and subsequent registration preserves each image. The initial diameter is at most $9.4835+2e$. The marked bound stays at least 2.878919047 since the two center trajectories are untouched. The image-displacement bound is at least $1.294344991-2e$ by the endpoint diameter comparison. Taking $e$ small ensures both $R_2>(9.4835+2e)/10$ and $2.878919047>.3(9.4835+2e)$. This gives one genuinely changed, continuously thick, spatially $C^2$ closed movie with both terminal bounds and exact common metric on two fixed material disks. It leaves open the common metric on their complement.

## Registered tangents of the unmodified movie

At the two genuine trajectory labels the multiplicative gate of the 102-step material map vanishes together with its first derivative. At those labels its Jacobian is the identity. Each original harmonic chart and its inverse still have to be accounted for. The verifier solves for both raw footpoints, encloses the inverse error by the rational cardinal-spline residual times its certified inverse Lipschitz bound, and evaluates all chart and physical tangents on every intersected knot cell. It includes the three actual ambient maps and their normalization. The initial feet each touched four cells; each terminal enclosure stayed in one cell.

Suppose the same two endpoint metrics $G_0,G_1$ at a material point could both lie in $[(1-\epsilon)g,(1+\epsilon)g]$ after multiplying each by an arbitrary positive scalar. For $\kappa$ the condition number of $G_0^{-1}G_1$ this requires
$$
\kappa\le\left(\frac{1+\epsilon}{1-\epsilon}\right)^2,\qquad
\epsilon\ge\frac{\sqrt\kappa-1}{\sqrt\kappa+1}.
$$
For a rigorous lower bound one may divide the Rayleigh quotient of any nonzero rational tangent direction by the quotient in another such direction. At the two separate marked material points the verifier found respectively
$$
\epsilon>15202421/10^{10}
\quad\text{and}\quad
\epsilon>15142277/10^{10}.
$$
The larger lower bound is 1520.2421 ppm. Thus the earlier thick movie under its specific retained material registration cannot pass the one-ppm test, for any choice of common metric or any endpoint conformal factors. This conclusion allows a new registration with free derivatives, including the one used for the modified flat disks above.

The first direct discriminant computation in run 48119598198 stopped at a nonpositive interval lower bound before giving a certificate. The two exact Rayleigh tests were returned in run 48120261276, job 147668591528, artifact 16195860023, 1728 bytes, SHA-256 `96eed624bbef0734cbd42c40298ff02f4b61992ca49ceaf6fda90e4a79b40c92`, source and trigger `0b40ffaa0bea8c186474bc0f194bd25728e37558`.
