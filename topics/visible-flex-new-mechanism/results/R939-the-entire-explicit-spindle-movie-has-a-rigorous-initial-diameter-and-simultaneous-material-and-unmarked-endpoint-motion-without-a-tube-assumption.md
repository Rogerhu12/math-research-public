# The explicit spindle movie has a rigorous initial diameter and simultaneous marked and unmarked endpoint motion

**Proved for the saved map.** For the explicit $C^2$ family in [the three-candidate reconstruction](../notes/2026-12-05-47494659686-a-single-twice-differentiable-spindle-movie-keeps-two-analytic-moving-caps-and-reveals-an-off-grid-bending-peak.md), the whole initial and terminal image diameters and the two endpoint displacement quantities satisfy
$$
D_0<7.126511247,\qquad D_1>8.446609430,\qquad
\delta_E>0.660049091,\qquad \delta_{\rm mat}>2.288903164.
$$
The last two inequalities hold at the same pair of times under registration by the full Euclidean isometry group. The material displacement exceeds $0.3D_0$ by more than 0.150949790. These inequalities require only the positions of the explicitly defined map. In particular, a proof of reach at least 0.713 at all times would suffice for the one-tenth diameter thickness condition on this candidate.

The input file `movie-0.npz` has SHA-256 `3dcc4cace97f5dbedb3de1b8c0ef5ca1b8f7537a1e13e759a54f86937c62bb0c`. The two endpoint evaluations interpret its free Cartesian Fourier coefficients, radial stations, cap parameters, quaternions and center coordinates as their exact binary rationals. The radial group indices are those selected by the saved model's grouping algorithm. Time interpolation passes through the stored values at the endpoints. The polar orientations use the rotation of each normalized quaternion.

## Radial intervals and angular curves

On each fine radial interval the core is a quintic polynomial in the original radial coordinate. Its three endpoint derivatives are obtained by two exact integrations of linearly interpolated accelerations followed by the two moment corrections. For a cell of length $h$, denote the position, first derivative and second derivative at the left end by $x,v,b$ and use primes for the three quantities at the right end. The six Bernstein control curves are
$$
x,\quad x+hv/5,\quad x+2hv/5+h^2b/20,\quad
x'-2hv'/5+h^2b'/20,\quad x'-hv'/5,\quad x'.
$$
Each is a finite Fourier curve in the material angle. For any fixed angle the complete cell lies in the convex hull of its six control positions. Every cell meeting the support of the body field is included for the upper diameter. For the terminal lower diameter the computation uses only actual knot values lying in the unmixed core.

All operations forming these Fourier coefficients are rational. For a control curve, the sum of the absolute Cartesian real and imaginary coefficients bounds its norm, and the same sum weighted by squared frequencies bounds its second angular derivative. The largest such second derivative bound among all initial control curves was below 3.719705. The angular distance to the chordal interpolant through 144 equally spaced points is therefore at most $3.719705(2\pi/144)^2/8$. The coefficient dot products use exact fixed-point integers. The true trigonometric entries are enclosed before integer conversion. At the 144 specified angular nodes the coefficient, trigonometric and Cartesian quantization errors together contribute less than 0.000023870 in position. The unsampled arc contributes a separate chord-interpolation error below 0.000885225, so the full Fourier-curve enclosure has position error below 0.000909095. The cap enclosure below dominates this sum.

## The caps and the joining regions

Each annular interpolation is a spatial convex combination of the genuine spindle and the Cartesian body. The full initial body is consequently enclosed by adding the entire cap through polar angle 0.86 to the corresponding core control curves. For the terminal lower diameter, only actual cap points with polar angle less than 0.62 are counted. The two caps have 24 radial intervals and 96 angular intervals each.

In a spindle frame the only non-elementary Cartesian coordinate is
$$
S\int_0^\eta (1-h^2\sin^2 v)^{1/2}\,dv.
$$
In the verified parameter domain the square root is greater than 0.43. A bound on the second derivative of the integrand is $h^2/d+h^4/(4d^3)$ where $d$ is the lower bound on the square root. Composite midpoint quadrature over 26 intervals encloses each integral with absolute error at most the product of this bound and $S(0.86)^3/(24\cdot26^2)$. All other coordinates and the rotated positions are evaluated by directed arithmetic. The two principal curvatures have absolute value less than $3/S$ on this cap. Its spherical metric then bounds the two pure coordinate accelerations by $3S$ and $4S$, respectively. Linear interpolation in each variable contributes at most one eighth of the corresponding second derivative bound times the squared step. The combined spatial error of the initial enclosure is below 0.002742334.

## Diameter and rigid registrations

The initial computation includes 176,736 control or cap vertices, and the final lower computation includes 57,600 actual core or cap sample vertices. For each cloud the exact integer dot-product range is computed in 3,169 directions, using integer cube faces with largest component 16. Widths are unchanged by reversal of the direction. For any unit direction a proportional vector on the appropriate cube face can be rounded in its two free components with total error at most $1/\sqrt2$. Its angle to the selected lattice direction has cosine at least $\sqrt{1-1/(2\cdot16^2)}$. Thus the largest initial width, plus twice the point-error bound, divided by this cosine bounds the complete initial diameter. One terminal directional width minus twice the terminal point error already gives a lower bound. Directed endpoint enclosures gave
$$
D_0\le 7.126511246656341772474486302931,\qquad
D_1\ge 8.446609430039729004735918821750.
$$
Diameter is invariant under all Euclidean isometries and changes by at most twice the Hausdorff distance of compact sets. Half the change in the distance between the two specified material poles likewise bounds every maximum registered material residual. The same two endpoint images give both bounds. The indicated dimensions and motions do not establish embedding, a normal tube or a common induced metric for the complete family.

Run 47494947413, job 145595828536, attempt 1, trigger `455ce2cd85990a966d8aaf8b8083dca7d211bda2`. [Directed Cartesian support](../scripts/r939_enclose_the_unregistered_diameter_and_the_same_endpoint_spindle_displacements_without_a_prior_normal_tube.py) blob `0a3a6b2ebca93e128c8aef950dc74a0c69218d70`. [Driver](../scripts/r939_certify_the_first_full_spindle_movie_diameter_directly_from_its_saved_cartesian_fourier_and_polar_coefficients.py) blob `a56b56854340bfee3cabd69247894bbba7dc913b`. [Configuration](../computations/registered-entire-first-diameter-and-unmarked-motion-for-the-explicit-saved-spindle-movie-without-reach-20261205.json) SHA-256 `95f0a3e4f2549430e7f40dc94edeb0c582600a926d7e79d3c3d1a93f0e235a00`. Wall time including import 7.254102357 s. Summary 1,654 bytes, SHA-256 `156e33ea1afa77d77b622cb4a3447806d42f98faf95427f298b82e362bebf480`. Artifact 15922330594, 1,292 bytes, SHA-256 `6247e3beb0ddedae3a07fa24f29ec53d7f32d64e59d54275453a950ce87f130a`.
