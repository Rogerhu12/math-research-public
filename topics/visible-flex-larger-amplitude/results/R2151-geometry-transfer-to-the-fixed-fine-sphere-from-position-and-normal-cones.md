# R2151. Geometry transfer to the fixed fine sphere using its position and actual principal curvatures

**Proved continuous position and global tube reduction on the exact fine R2138 redesign.** Its true initial diameter is below $3.30795$, and the two terminal displacements are above $.6636545$ and $.0653545$. Every point of the entire movie remains within $.000670495$ of the original R2118 reference at the same material label. A separate directed computation on 20,736 original space-time boxes covers the whole normal cone implied by this distance and a proposed $k<1/.3308$ bound. All boxes pass with support surplus greater than $.11476$. Thus an all-time proof of regularity and this principal-curvature bound on the new physical sphere would complete its entire tube condition. The frozen basis arrays, time coefficients and precise seam repair are specified below.

## Geometry transfer from the original thick sphere

For each time let $\Sigma=P_t(S^2)$ be the R2118 reference. It has reach at least $R=.3308$, the uniform weighted support surplus $c=.1323$ with $W=\operatorname{diag}(1,1,.12)$, and an outward normal $n_\Sigma$ satisfying
$$
 n_\Sigma\cdot WP-\!R\,n_\Sigma\cdot Wn_\Sigma>c .
$$
Write $C_W=\sup_{t,P\in\Sigma}|WP|$. Let $F_t$ be a continuous movie of closed regular $C^2$ immersions whose distance to $\Sigma$ is at most $d<R$ throughout. The comparison can use the stronger same-material uniform bound $|F_t(p)-P_t(p)|\le d$. Suppose both absolute principal curvatures of the **actual** immersions $F_t$ are at most $k$. No comparison of second derivatives of different movies is needed.

The signed distance $\sigma$ of $\Sigma$ is $C^2$ on its open $R$-tube. Its Hessian there on the $d$-tube has operator norm $\le1/(R-d)$: on the tangent directions of a parallel level its eigenvalues are the old signed principal curvatures divided by $1$ plus or minus distance times curvature, and the normal eigenvalue is zero. Use any unit material direction and a complete unit-speed geodesic for $F_t^*e$ with this initial velocity. Compactness, regularity and positive definiteness permit continuation in both directions. For $f(s)=\sigma(F_t(\gamma(s)))$ the first bound gives $|f|\le d$, and the acceleration of $F_t(\gamma)$ is normal with norm at most $k$. Hence $|f''|\le L=k+(R-d)^{-1}$. Integrating twice between $-a,0,a$ gives $|f'(0)|\le d/a+La/2$. Choose $a=\sqrt{2d/L}$ to obtain
$$
 |\nabla_{F_t}\sigma|\le \sqrt{2Ld}.
$$
For $d=0$ the tangential gradient vanishes immediately. If $2Ld<1$, the reference normal at the nearest reference point has a nonzero component along the new normal line. Choose the normal $n_F$ that has positive dot product with this reference normal at every point. With $Q=\pi_\Sigma(F_t(p))$,
$$
 |n_F-n_\Sigma(Q)|\le v=\sqrt{2-2\sqrt{1-2Ld}}.
$$
This selects a continuous normal on the whole immersed sphere before embedding is proved.

For any $\rho>0$, the difference of the two weighted supports costs at most $\|W\|d+C_Wv+2\rho\|W\|v$; raising the test radius above $R$ costs at most $(\rho-R)_+\|W\|$. Therefore if
$$
 \rho k<1,\qquad \|W\|d+(C_W+2\rho\|W\|)v+(\rho-R)_+\|W\|<c,
$$
the new sphere satisfies $n_F\cdot WF>\rho\,n_F\cdot W n_F$. Each offset $F+s n_F$, $|s|\le\rho$, is immersed and has positive support for the flow $\exp(uW)$. Projection of each offset along that flow to the unit sphere is a one-sheeted cover. On each flow orbit, level increases with $s$ (differentiate the offset in its normal direction), giving disjoint levels and global reach at least $\rho$. This simultaneously proves embedding of $F$. A radius greater than $R$ is allowed if the *new* curvature bound and the transfer inequality admit it. [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md) · [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md)

With same-material position errors $d_0,d_1$ at the endpoints, the true new initial diameter satisfies $D'_0<3.3068+2d_0$. Both displacement distances decrease by at most $d_0+d_1$ under the perturbation, by the triangle inequality before taking the infimum over the full Euclidean group. Thus the new terminal witnesses exceed $.6649-d_0-d_1$ and $.0666-d_0-d_1$. To meet the new reach target one must choose $\rho\ge .1(3.3068+2d_0)$ or use a sharper certified new initial diameter. The small old radius surplus is never assumed to carry to a changed initial sphere.

## The checked finite correction on the fine R2138 movie

The finer physical input is the section-two complete time interpolation from [run 48866342656](https://github.com/Rogerhu12/math-research-public/actions/runs/48866342656). Its ZIP artifact 16564689306 has SHA-256 a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a and its finite state SHA-256 is 49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4. It includes the physical redesign of the initial R2118 sphere and the later fixed-input corrections. The original independent spectral peak for this input was $2.6078104688\cdot10^{-9}$ on the independent material grid. The whole-time spectral audit there still ranged over finitely many spatial points.

Represent $F_t-P_t$ by the complete three terms actually used in the generator: its single original redesign initial word multiplied by the first old cardinal function, the 16 other old cardinal functions times the original redesign shapes, and the full final time interpolation of the new finer spatial words. All three coefficient families are compared in their continuous time representation. In each component the shoulder uses ordinary Chebyshev polynomials of the normalized shoulder radius, and the disk uses $y^m P_j^{(0,m)}(2y^2-1)$ of degree $m+2j$ in the normalized polar radius. The longitude uses the supplied real harmonics.

Every frozen matrix returned by the maker's null-space/QR generator is treated as a matrix of exact binary64 values and its digest is recorded. The temporal nodes are the actual stored dyadics, including nodes rounded from cosines. With the supplied alternating Lobatto weights $w_i$, the cardinal interpolation has the common denominator
$$
 D(t)=\frac{\sum_j w_j\prod_{i\ne j}(t-t_i)}
                 {w_0\prod_{i\ne0}(t_0-t_i)} .
$$
It equals one at $t_0$ and is a polynomial of degree at most the nodal degree. Evaluation of the two denominators on an oversampled exact cosine grid, followed by the scalar trigonometric norming inequality, gives a uniform bound $|D-1|<10^{-8}$ for each. The sampled time cardinal row has absolute sum $<10$. The enclosed time cardinals are used as tabulated, allowing the actual rational interpretation as well as the interpolation-time endpoints.

After multiplication by both time denominators, the positional error has time degree at most the sum of the two nodal degrees. For each of time and normalized radius use a uniformly spaced Chebyshev angle grid; use a uniform first-quadrant longitude grid and reflections for the full circumference. For a real trigonometric polynomial of degree $m$, an equispaced full-circle grid of $N$ points bounds its uniform norm by the grid norm times $\sec(m\pi/N)$ when $N>2m$. Apply one variable at a time and maximize over constant unit Euclidean test directions to get the vector bound. The first-quadrant reductions preserve the Euclidean norm under all reflections. Account for the cleared denominators by the ratio $(1+10^{-8})^2/(1-10^{-8})^2$; at the initial time only the two spatial factors occur. Trigonometric and Jacobi basis tables and cardinal weights are enclosed with 320-bit Arb and rounded only after an absolute $2\cdot10^{-15}$ comparison. Each floating contraction has fewer than 256 terms, the degree checks are explicit, and the program enlarges the complete pointwise Euclidean norm by $10^{-10}(1+\sum B_j)$ using the nodal sums $B_j$ of absolute input products. For example each raw coefficient error is bounded by $\gamma_{256}$ times its corresponding sum of absolute products, the time-cardinal tabulation costs at most $256(2\cdot10^{-15})B_j$, the remaining two tabulations cost at most $10(2\cdot10^{-15})B_j$ apiece, and the remaining dot products each cost at most $10\gamma_{256}B_j$ up to roundoff of these allowances. With $\gamma_{256}=256\cdot2^{-53}/(1-256\cdot2^{-53})$, the final allowance also covers the three Cartesian components and the norm.

The weighted radius bound for the old sphere uses the positive R2118 time weights and the radial Bernstein controls of each quintic Hermite piece. On either endpoint the componentwise absolute control is bounded by the longitude coefficient sum of $|p|+(2h/5)|p'|+(h^2/20)|p''|$, where $h$ is that radial cell width. Take the norm after applying $W$, maximize over all controls and add the recorded allowance for the old shoulder join. This supplies $C_W$ over the whole original movie.

## Exact regularity of the candidate

The numerical null-space basis need only annihilate seam constraints to floating precision. For an exact $C^2$ representative prescribe the entire second-order jet at the outer shoulder (value and first and second radial derivatives) from the exact disk jet by the original collar chain rule. At the waist set the horizontal first derivative to zero and the vertical value and second derivative to zero. Preserve the other waist jet entries. The unique degree-five Hermite amendment on the shoulder has these two endpoint jets and respects all mirror symmetries. The disk polar polynomials are regular at their origin. This interpretation is fixed at every time, preserves the reported temporal and spatial coefficient inputs and supplies genuine $C^2$ joins.

For each source group, each time node and longitude harmonic, the program encloses the six endpoint discrepancies with Arb by contracting the exact dyadic maker matrices and stored coefficients against the explicit Chebyshev endpoint derivatives and the Jacobi endpoint values. For a unit endpoint correction jet $(p,v,a)$ the absolute shoulder Bernstein control is bounded by $|p|+(2X/5)|v|+(X^2/20)|a|$, where $X$ is the whole shoulder width. Taking the two endpoint bounds together, summing across harmonics and using the cardinal bound encloses the amendment on the full motion. First and second derivatives have the Bernstein difference bounds (up to $10/X$ and $80/X^2$ respectively); longitude differentiation costs up to $m^2$ and the mixed derivative up to $10m/X$. These give a separate coordinate-jet allowance for transferring a future curvature certificate. The Gram/curvature of this exact representative must include this amendment or be computed directly on it.

## Whole-time and initial position return

The continuous check uses time degree 112, radial degree at most 119 and angular degree 57. The counts of intervals in the three norming coordinates are 336, 357 and 86 (the last in one quadrant). The two cleared denominator deviations were below $3.23\cdot10^{-15}$ and $1.88\cdot10^{-13}$. The two full-time absolute cardinal sums were below 2.73 and 4.22. The computed absolute grid allowance was $1.017\cdot10^{-10}$ after rounding upward. With the exact seam amendment included, the true Euclidean distances satisfy
$$
 d_0<.000574924,\qquad d<.000670495,\qquad C_W<1.987276 .
$$
The all-time component upper bounds are $(.000588894,.000505456,.000662131)$; at the initial time they are $(.000269391,.000371593,.000573385)$. These aggregate and component certificates use their respective vector or scalar norming procedure; the Euclidean result need not equal the norm of the three separate upper bounds.

The exact fine state has spatial/time settings $(59,57,32,133,94,98,96)$. The recorded matrices, rather than an independently repeated floating null-space calculation, define the three exact dyadic bases. All products of these matrices with their saved coefficients are interpreted as real products. The artifact contains the arrays under names of the form $g0\_m0,g0\_m1,\ldots$, then $g1$ and $g2$. The combined identity is SHA-256 of the ASCII, comma-separated list of array SHA-256 hex strings in this group order and ascending harmonic order. Each array hash uses the C-contiguous little-endian binary64 bytes, without a header. The combined digest is 3d4125773d6d8ce92c58809c041351878c0237f6e37af302093acb9c85d4a616. The matrix file geometry-spaces.npz has SHA-256 244d228fa488a0916809c4bc3fa90e51de36609ea71279b5443eb98f0492b668. The new fixed metric is the pullback by the exactly repaired initial map. The reported old finite-grid Gram readings are diagnostics on the numerical precursor; a final metric verification can use these locked matrices and the exact endpoint amendment directly.

The following numbers are outward-rounded upper bounds on the six shoulder coordinate-jet changes due solely to the exact Hermite amendment. The disk is never changed.

| Scope and world coordinate | Position | $x$ | $q$ | $xx$ | $xq$ | $qq$ |
|---|---:|---:|---:|---:|---:|---:|
| All times, Cartesian $x$ | $2.659\,10^{-13}$ | $4.152\,10^{-13}$ | $2.149\,10^{-12}$ | $1.033\,10^{-12}$ | $3.368\,10^{-12}$ | $3.197\,10^{-11}$ |
| All times, Cartesian $y$ | $3.941\,10^{-13}$ | $6.202\,10^{-13}$ | $2.435\,10^{-12}$ | $1.544\,10^{-12}$ | $3.818\,10^{-12}$ | $2.930\,10^{-11}$ |
| All times, Cartesian $z$ | $2.519\,10^{-13}$ | $4.149\,10^{-13}$ | $1.296\,10^{-12}$ | $8.922\,10^{-13}$ | $2.177\,10^{-12}$ | $1.518\,10^{-11}$ |
| Initial Cartesian $x$ | $6.555\,10^{-16}$ | $1.039\,10^{-15}$ | $8.823\,10^{-15}$ | $2.554\,10^{-15}$ | $1.394\,10^{-14}$ | $1.504\,10^{-13}$ |
| Initial Cartesian $y$ | $1.576\,10^{-15}$ | $2.490\,10^{-15}$ | $8.940\,10^{-15}$ | $6.178\,10^{-15}$ | $1.414\,10^{-14}$ | $1.062\,10^{-13}$ |
| Initial Cartesian $z$ | $1.385\,10^{-15}$ | $2.249\,10^{-15}$ | $8.190\,10^{-15}$ | $4.763\,10^{-15}$ | $1.397\,10^{-14}$ | $9.190\,10^{-14}$ |

Thus $D'_0<3.30795$, and the two terminal displacement witnesses satisfy $\delta_{\rm mat}>.6636545>.2D'_0$ and $\delta_E>.0653545$. The old radius $.3308$ exceeds $.1D'_0$ even after the allowed increase in the initial diameter. At $\rho=.3308$, any prospective new actual principal-curvature bound below $1/.3308$ implies $2Ld<.0082$ and $v<.091$ by the signed-distance estimate; for the latter numerical comparison one can substitute $d=.000670495$ explicitly, which gives $2Ld<.00812$. The global extrema $c,C_W$ alone are too coarse to establish the resulting weighted support throughout the whole normal cone.

[Complete position and seam certificate](https://github.com/Rogerhu12/math-research-public/blob/6439b98e15421b3d4b2667cb0d7cc3e0ac0bc1b7/.github/workflows/larger-6b811939-fine-physical-sphere-tube-transfer.yml) · [Run 48870649110](https://github.com/Rogerhu12/math-research-public/actions/runs/48870649110), job 150285889211, artifact 16567381659. ZIP SHA-256 7f31054ada06236aa203c5cd5dbae3db5b5651669caa11344d3593d2e7e98865. Data report SHA-256 91146a6f54f82ef71ef85937eeecec4387e2b55f2e43e5dab8a958783ebdfd7b.

## The reference support on each complete normal cone

The additional calculation uses the original R2118 joint positive time-angle-radius nets. For each reference leaf take its original central unit normal $n_*$, its central tangents and its enclosed squared tilt $t_*$ from R2034. There is a choice of unit reference normal at each material point with distance to $n_*$ at most $\sqrt{2-2\sqrt{1-t_*}}$. To cover the extra distance $.091$ from the true reference normal and the position displacement $.000671$, put
$$
 b=\sqrt{\,2-2\sqrt{1-t_*}+10^{-12}}+.09100001 .
$$
For a hull position $P$ and the central real scalar $\gamma$ of the original support test, use the normal expansion
$$
 (n_*+e)\cdot W\big(P-\rho(n_*+e)\big)
 = n_*\cdot W(P-\rho n_*)+
   e\cdot[W(P-2\rho n_*)-\gamma n_*]
   -\gamma|e|^2/2-\rho e^T W e .
$$
It uses $e\cdot n_*=-|e|^2/2$ for the actual unit normal in the enlarged cone. Lower-bound the first term at all hull vertices, upper-bound the norm of the square bracket there, and subtract $b$ times that bound, $b^2\max(0,\rho\|W\|+\gamma/2)$, and $.00067101$ for the position change. The code uses outward allowances for the squared tilt, squared radius and the last scalar tests inherited from R2118. It explicitly sets the two old tangent-subtraction coefficients to zero: a new normal need not annihilate the reference tangent plane. Positivity for $e$ corresponding to the unperturbed material point itself also confirms that the chosen reference normal has the positive outward sign. The geometry of the new movie enters through its preceding two uniform tolerances; the controlled reference point can be the *nearest* point without any assumption that the two nearest material coordinates coincide.

All 20,736 joint space-time roots passed already at depth zero, covering both spatial charts, all three time slabs, the symmetry sectors and their axes. Minimum certified support remaining after allowing the entire cone and position error follows.

| Section | Roots | Unresolved | Lower support |
|---:|---:|---:|---:|
| 0 | 5184 | 0 | .11485134 |
| 1 | 5184 | 0 | .11478561 |
| 2 | 5184 | 0 | .11476145 |
| 3 | 5184 | 0 | .11478467 |

Consequently, a uniform **actual** principal-curvature bound $k<1/.3308$ on the regular exact repaired sphere suffices for embedding and reach at least $.3308>.1D'_0$ throughout its physical movie. The farther-point interaction and global tube ordering are paid by this cone certificate. This result does not assert that curvature on the fine redesigned sphere has already passed between every space-time sample. The old bound $3.022$ was on the unrefitted R2118 sphere, and the curvature rows measured on the redesigned movie remain discrete until a separate continuous proof is given. The exact endpoint displacements and upper diameter bound above do not depend on this remaining condition.

[Complete normal-cone workflow](https://github.com/Rogerhu12/math-research-public/blob/379a63951bc1603fcf829e065cf5c87dc8f9205b/.github/workflows/larger-6b811939-fine-sphere-reference-normal-cones.yml) · [Run 48870653616](https://github.com/Rogerhu12/math-research-public/actions/runs/48870653616). The source incorporates the original R2118 joint-net generator, Git blob f88e339c8873fd09bc9336c3a8727eee8d92140a. In section order the output archives are 16567207257, 16566563693, 16567092827 and 16568101243. Their SHA-256 digests, likewise in section order, are 087f76d27de56bc8ff61b57c484d46c6f7048e92af6d088edabb0a24cb5f1dde, c6548f47c3262289c5c83f788850e24d5d809c8931ea125935d4ba9792fcccac, 71c60cc1a2873bead5377e7a9bb3b32a412ea17d1ba0c81b22c4ae828953e291 and 721ff3bba0692c76c52870c3f9757fe20d7ca13f898ceb96715746b5802fd564.
