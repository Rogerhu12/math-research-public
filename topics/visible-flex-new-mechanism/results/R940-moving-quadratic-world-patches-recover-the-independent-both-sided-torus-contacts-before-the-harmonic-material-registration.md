# Moving quadratic world patches recover the finite focal and normal-ball bounds

The input is the actual thirteen-knot period-returned torus whose independent normalized focal curvature reached $1.00339288$. At the same physical points its signed rolling-ball ratio also exceeded one. A local Cartesian modification reduces both values on an independent spatial and temporal grid. The initial surface, its diameter bound and its actual area are fixed.

At each of 20 material sites let $P_t$ be the position before the final area normalization, let $n_t$ be the unit normal, and take $e_t$ to be one of the two physical unit tangent-frame vectors or their normalized sum. The ambient displacement is a sum of terms
$$
 a_t n_t\,\frac{((x-P_t)\cdot e_t)^2}{2}
 \left(1-\frac{|x-P_t|^2}{h^2}\right)_+^4,
 \qquad h\in\{.135,.255\}.
$$
The compactly supported term and its first derivative vanish at $P_t$. Its Hessian there is $a_t n_t(e_t\otimes e_t)$. Nine time knots and five fields per site give 900 physical coefficients. Every coefficient starts at zero, so the directed initial diameter upper bound $2.634433801231$ remains applicable. The entire modified surface receives the last similarity $s_t=\sqrt{A_0/A(Y_t)}$. The tests estimate the integral by physical area quadrature.

For a real material direction of unit induced length, the focal derivative uses $\delta II-\kappa\delta G$. For two distinct points at chord $d$ from a base point with normal $n$, put $k=2n\cdot d/|d|^2$. Its physical derivative is
$$
 \delta k=\frac{2}{|d|^2}
 (\delta n\cdot d+n\cdot\delta d-k\,d\cdot\delta d).
$$
The derivative of the final area similarity is applied to the signed curvature and the signed chord test. Both endpoint displacement signs and all three entries of the metric are recomputed before accepting a step.

Two full steps were accepted. On 73 working times the normalized focal maximum fell from $1.00410935$ to $.99983941$ and the signed ball maximum from $1.00311846$ to $.99951923$. The independent set contained 65 times and 8,295 points per surface. On that same set the parent and the new physical model gave

| Measured quantity | Parent | Local physical correction |
| --- | ---: | ---: |
| Maximum relative metric error | .41355642 | .41355638 |
| Normalized absolute focal curvature | 1.00339286 | .99983935 |
| Normalized ordered normal-ball test | 1.00311828 | .99951905 |

The independent signed displacement witnesses were $.30334007 D_{\rm cap}$ and $.46646367 D_{\rm cap}$. A separate 45 by 51 Hodge calculation found spreads $7.27\times10^{-7}$ and $1.49\times10^{-6}$ in the two marked period entries. The prior affine correction occurs before the local patches. These periods therefore require independent verification on the modified object. This is a finite geometric recovery. Spatially and temporally continuous reach, the macroscopic inequalities on the exact integral normalization, and the requested common metric remain open on this object. [Local world perturbations and exact differential formulas](../scripts/r940_flatten_localized_true_contact_feet_on_the_returned_torus_with_moving_quadratic_world_patches_before_normalizing_the_area.py) · [Run 48230679486](https://github.com/Rogerhu12/math-research-public/actions/runs/48230679486), job 148053415452, artifact 16250700856, SHA-256 `589ec71d47c572f71318a6bbaa143e36b1e48070b02abc6ab5e7cd06f59884e6`.

## Independent release of the initial conformal parameter

Another family changed the initial world image by $M_\beta$ and let the extra parameter die off in time. It started from the thirteen-knot family before the local quadratic patches. The initial sampled diameter decreased from $2.63208175$ to $2.60525236$ and the sampled area from $14.77156034$ to $14.51197207$. Thus the observed scale-independent ratio $D_0/\sqrt{A_0}$ fell from $.68483538$ to $.68389052$. The selected parameter was approximately $(-.00672493,-.00315092,.00086240)$. With the explicit empirical diameter allowance of $.00235205$, independent normalized focal and ball maxima of $1.00190602$ and $1.00120620$ remained. The three-tensor error was $.42178249$. The directed diameter bound of the fixed-initial family does not establish a diameter bound for this different initial shape. [Released initial gauge](../scripts/r940_release_the_initial_conformal_world_parameter_of_the_two_period_torus_and_measure_its_diameter_per_square_root_of_area_together_with_all_contacts.py) · [Run 48231119003](https://github.com/Rogerhu12/math-research-public/actions/runs/48231119003), job 148054897622, artifact 16249997411, SHA-256 `fc575b4200bb90c021f30233bf4414772d8a151b89336bd6b4684d7a2544a36d`.

## Directed motion conditional on terminal reach

For the nine-knot quadratic correction itself, an interval evaluation of both true tangent vectors and the full second jet at the terminal raw material point $(.696855421686747,.6478247422680412)$ gives an absolute normal curvature above $3.79754666696348$ before the last area similarity. The proved initial diameter lower bound $2.63131654$ forces the terminal similarity to exceed $.99925473562028$ if the terminal surface has the required reach. The two signed seventeen-point Procrustes bounds and a terminal chord above $2.80570224616706$ need a similarity above only $.98656114003562$. At every admissible similarity the material motion therefore meets $.30D_0$ and the absolute unmarked image displacement exceeds $.08458872749595$. These material sites use the original registration. The unmarked conclusion also applies after a material reparametrization.

The complete ambient sum has displacement derivative of norm less than $.004045529$ at all points and times. Indeed the norm for each unit coefficient is bounded by $h\max_{0\le v\le1}\sqrt v(1-v)^3(1+3v)<3h/8$. Convex interpolation of the signed coefficients bounds the sum by its maximum knot sum of absolute weighted coefficients. The preceding Möbius denominator root has uniform clearance above $.90162060$ on the reached world points. These estimates establish injectivity of the ambient correction where applied. The curvature calculation supplies a necessary scale bound, while a sufficient whole-space rolling-ball bound for this new object remains open. [Directed world jets, material marks and curvature](../scripts/r940_certify_the_true_two_signed_motion_windows_and_their_terminal_reach_implication_on_the_same_local_quadratic_world_torus.py) · [Run 48232373815](https://github.com/Rogerhu12/math-research-public/actions/runs/48232373815), job 148059121808, artifact 16250038681, SHA-256 `9ea8f842fb73dcf2b60ef5595c3e2e2a6709d1ed782ccde113c8f685c82837f5`.
