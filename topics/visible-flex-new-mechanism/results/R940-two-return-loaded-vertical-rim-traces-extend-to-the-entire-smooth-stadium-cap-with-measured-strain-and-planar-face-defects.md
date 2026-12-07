# Two measured rim velocities on the actual smooth upper cap

The initial stadium cap was evaluated in its original upper chart, the two physical transition strips of the asymmetric plane cut, and a regular Cartesian polar chart. Sixteen physical Cartesian velocity fields on this cap were constructed from the two vertical rim velocities measured in the [coupled return computation](R940-a-fully-moving-stadium-return-can-hit-both-physical-rims-with-a-nonaffine-cap-height-but-retains-large-first-strain-and-focal-variation.md). The smallest maximum first metric error over all 34867 sites was $.89210936$. The two smallest RMS errors were $.06262894$ and $.06467661$ for the two loads. All sixteen fields produced a positive directional variation of the outward second form on the sampled subset with initial second-form norm below $10^{-10}$. At an exactly planar point the analogous positive value violates a necessary one-sided condition for an exact locally convex isometric branch.

## Physical extension

The uniform initial material perimeter is $L$. On the open receiving cylinder write $T(s)$ for its horizontal tangent, $n(s)$ for its inward horizontal principal normal and $k(s)>0$ for the plane curvature. For prescribed vertical speed $B(s)$ a smooth first isometry on that cylinder can take the boundary values
$$
Z(s)=A(s)T(s)+\frac{A'(s)}{k(s)}n(s)+B(s)e_y.
$$
Its derivative in the cylinder direction is $-B'T-(B''/k)n$. The base fields use the three continuum traces retained by the moving return. In one solve we kept all those traces fixed. In the other, a smooth additional horizontal $A$ was optimized while the vertical $B$ and its induced transverse trace were kept fixed. The Cartesian interior velocity was expanded in degree-five tensor products on the regular stereographic direction chart. The interior basis and its derivatives vanish in a literal open cylindrical neighborhood of the rim. The angular lifting uses the value and the first two actual derivatives in bearing.

Derivatives were evaluated in an initial orthonormal tangent frame. The first vector is the normalized first native tangent, the second is the outward normal crossed with the first, and the native coefficient change is obtained from the two actual tangent vectors. Thus the working derivative data have $X_i=Q_i$ and covariant $X_{ij}=b_{ij}N$ before applying the ambient basis. For each real spatial velocity $Z$ we evaluated
$$
\dot G_{ij}=Q_i\cdot Z_j+Q_j\cdot Z_i,\qquad
\dot b_{ij}=N\cdot Z_{;ij},\qquad
\dot S=\dot b-\tfrac12(\dot G S+S\dot G).
$$
These formulas use the original Levi-Civita connection and symmetric orthonormalization of the moving tangent frame. All three metric components and all three second-form components entered the least-squares systems. They used 12160 locations distributed across all three charts. The evaluation reused all 34867 reference locations and therefore includes independent samples. The RMS is an unweighted sample RMS; the minimization used separate fixed chart weights and a second-form regularizer.

| Load and boundary choice | Interior spacing | Maximum first metric error | RMS | Maximum absolute shape rate | Positive $\dot b$ on an initially flat region |
|---|---:|---:|---:|---:|---:|
| 0-0, saved horizontal rim | .072 | .89211 | .06450 | 126.99 | 1.66168 |
| 0-0, saved horizontal rim, weaker second-form penalty | .072 | 1.40158 | .06263 | 132.51 | 2.07358 |
| 2-1, saved horizontal rim | .072 | 1.27008 | .06468 | 127.33 | 1.91905 |
| 2-1, free horizontal rim | .072 | 1.72910 | .06627 | 130.47 | 1.57966 |

The two prescribed height speeds agree at the 64 reference rim vertices to within $1.27\cdot10^{-14}$ for every fit. Maintaining the saved horizontal velocities gives a maximum discrepancy there below $3.45\cdot10^{-13}$ and retains the true weak half-diameter slopes $1.59291$ and $3.41360$. Allowing $A$ to change moves these observed slopes as well. The smallest maximum metric error in the table occurs in the cut transition chart; the corresponding maxima on the main chart and the pole chart are $.464151$ and $.001987$. The code counted 9405 locations with $\lVert b\rVert_F<10^{-10}$ across the three charts. The wrong-sign diagnostic applies to that numerical flat set. For an exact open planar contact face the [boundary reconstruction theorem](R940-the-complete-planar-material-face-of-the-stadium-cap-is-recovered-from-its-moving-boundary-by-three-concave-envelopes.md) gives a separate continuous criterion.

The finite transfer map on an earlier 422-triangle cap preserves its edge lengths. This smooth calculation uses the original cap as its reference. Its measured first strains and shape rates quantify the remaining discrepancy, without excluding other physical velocities or certifying any finite common-metric time interval.

## Reproduction

[Source](../scripts/r940_extend_the_new_nonaffine_vertical_rim_controls_over_the_complete_smooth_initial_convex_cap_and_its_actual_flat_face.py), [input](../computations/r940-complete-smooth-stadium-vertical-rim-dirichlet-responses-at-the-two-actual-new-loads.json), [run 47729137793](https://github.com/Rogerhu12/math-research-public/actions/runs/47729137793). Job 146334198494 used source blob 339a2ec908ce84f008481b058213d446e4012121 and trigger c12d119dd7a87ba45c9839d668366ae89a26cc19. Artifact 16021325836 contains 156338025 bytes with SHA-256 f97843278ee33e582c6fdcf8e1db74c5fc5814c90d284cf61b8d83bcb7a59027. Every velocity field includes the physical coefficients, the full three-component first metric and shape variation, its angular trace controls and the actual measured values at the upper rim.