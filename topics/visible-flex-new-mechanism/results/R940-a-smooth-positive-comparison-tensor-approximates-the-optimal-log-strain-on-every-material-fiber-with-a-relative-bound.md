# A smooth positive tensor with a relative bound on the optimal logarithmic metric error

Let \(H_1,\ldots,H_m\) be positive definite bilinear forms on a two-dimensional material tangent space. For another positive form \(G\), put
\[
 T(G)=\max_{i,j}|\log\lambda_j(G^{-1}H_i)|,\qquad T_*=\inf_{G>0}T(G),\qquad
 \chi(s)=\cosh s-1.
\]
The [four-time frame criterion](R940-four-times-and-two-balanced-frames-eliminate-the-full-static-material-tensor-on-a-moving-surface.md) gives sharp lower bounds without guessing \(G\). The following construction supplies a positive comparison tensor as well as differentiable physical loads. It works across repeated eigenvalues.

For integer \(p\ge2\) and constant \(\delta\ge0\), define
\[
 A_i=H_i^{-1/2}GH_i^{-1/2},\qquad
 P(A)=\tfrac12(A+A^{-1})-I
     =\tfrac12(A-I)A^{-1}(A-I).
\]
Minimize \(\Psi(G)=\sum_i\operatorname{tr}(P(A_i)+\delta I)^p\) over \(G>0\). Write \(G_{p,\delta}\) for the solution and \(K=(2m)^{1/p}\). Then
\[
 \chi\!\left(T(G_{p,\delta})\right)\ \le\ K\chi(T_*)+(K-1)\delta . \tag{1}
\]
In particular at \(\delta=0\),
\[
 T(G_{p,0})\le2\operatorname{arsinh}\!\left((2m)^{1/(2p)}
                    \sinh(T_*/2)\right)\le (2m)^{1/(2p)} T_* . \tag{2}
\]
For 33 sections and \(p=128\) the relative factor is below 1.01651 at every strain scale. For a requested tolerance choose a positive \(\delta\) proportional to \(\chi\) of that tolerance in (1). This retains smoothness at points where all section metrics agree. The product expression for \(P\) avoids cancelling nearly equal order-one matrices.

**Existence, uniqueness and regularity.** Every term depends only on generalized eigenvalues. Under any material change of basis the minimizing bilinear form therefore transforms by congruence. In a fixed basis \(A_i\) is affine in \(G\); \(P(A)\) is positive semidefinite and matrix convex by convexity of the inverse. The scalar function \(B\mapsto\operatorname{tr}(B+\delta I)^p\) is convex on the positive semidefinite cone and strictly increases when \(B\) increases by a nonzero positive semidefinite matrix. The increase of the inverse over its tangent line on any nonconstant affine segment is positive semidefinite and nonzero in its interior (equivalently, its second derivative is \(2A^{-1}VA^{-1}VA^{-1}\) in a nonzero direction \(V\)). Thus the objective is strictly convex even at \(\delta=0\). An eigenvalue of \(G\) tending to zero or infinity sends at least one eigenvalue of \(P(A_1)\) to infinity. The minimum exists and is unique.

If \(\delta>0\), the second derivative contains the strictly positive term
\[
 p\,\operatorname{tr}\big[(P(A)+\delta I)^{p-1}A^{-1}VA^{-1}VA^{-1}\big]
\]
for every nonzero \(V\), in addition to the nonnegative Hessian of the trace power evaluated on \(dP\). The finite-dimensional implicit function theorem gives the same spatial regularity as the \(H_i\), analyticity for analytic inputs, and compatibility on overlapping material charts by uniqueness. At \(\delta=0\) positive Hessian need not hold, including when all data agree. Continuity still follows from uniqueness and compact sublevels. No differentiation of the minimizer is needed for the derivative of its minimized objective. One holds \(G_{p,\delta}\) fixed and differentiates the input tensors.

**Error proof.** The largest eigenvalue of all \(P(A_i)\) is exactly \(\chi(T(G))\). Thus \((\chi(T(G))+\delta)^p\le\Psi(G)\le2m(\chi(T(G))+\delta)^p\). The minimum of \(T\) exists by the same compact-sublevel argument. Compare \(\Psi\) at its minimizer and at this minimizer of \(T\) to obtain (1). Identity \(\chi(s)=2\sinh^2(s/2)\) and the concavity of \(\operatorname{arsinh}\) on \([0,\infty)\) give (2).

For a continuous metric path, if every time lies within logarithmic metric distance \(\zeta\) of one of the chosen sections at every material point, transitivity of the two Loewner inequalities gives \(T_{\rm all}(G_{p,\delta})\le T(G_{p,\delta})+\zeta\). This final \(\zeta\), the true common material correspondence, and a bound for a numerically approximated minimizer must be supplied for an entire physical movie. A sampled value alone does not verify (1) for a saved numerical tensor. A certified logarithmic error at most \(\log(1+\varepsilon)\) suffices for the requested two-sided relative error \(\varepsilon\).

**Local computation.** In a basis with the candidate \(G=I\) diagonalize \(A_i\) with eigenvalues \(a_j\); in these coordinates these are the reciprocals of the eigenvalues of \(H_i\). Write \(V_{jk}\) for a candidate variation in that eigenbasis, \(b_j=\delta+(a_j-1)^2/(2a_j)\), and \(f(a)=[\delta+(a-1)^2/(2a)]^p\). For the \(i\)-th term the gradient on \(V\) and the Hessian on \(V,V\) are
\[
 \sum_j a_j f'(a_j)V_{jj},\qquad
 \sum_{j,k}a_ja_k f'^{[1]}(a_j,a_k)|V_{jk}|^2 .
\]
The divided difference \(f'^{[1]}(a,a)=f''(a)\) is continuous at repeated eigenvalues. Here \(f'(a)/p=b^{p-1}(1-a^{-2})/2\) and \(f''(a)/p=(p-1)b^{p-2}(1-a^{-2})^2/4+b^{p-1}/a^3\). Only a three-component Newton step is needed in each material fiber. All powers can be divided by a common positive scale before assembling this step.

## The minimized tensor drives eight further physical and material changes

Starting with the ten-step spherical movie with independent odd and even interior time modes, use \(p=32\) and \(\delta=5\,10^{-15}\). Each material fiber contains the full list of work clocks together with the separated physical contact times. The same mathematical tensor defined by that list is then used at every independent clock. The optimizer changes the literal world, its material map, and an auxiliary explicit fixed positive tensor. The additional objective uses the smooth implicit center from this theorem. With a trial world, the price at the old center is an upper bound on the new minimized price, so a decrease at that old field supplies a genuine descent test for the active fibers. Work sites are selected afresh after each accepted physical change.

The numerical derivative of the minimized tensor price agreed with an independent centered perturbation to \(7.75\,10^{-10}\). The derivative through the physical shape, the signed parallel displacement and the angular material map agreed to \(9.31\,10^{-8}\). On the independent sphere grid of 2,562 material sites and 65 clocks, eight further physical and material changes reduced the peak logarithmic strain of the implicit comparison field from **.28254314 to .27345608**. The corresponding work peaks were .28068103 and .26472127. The largest independent supporting-plane lower diagnostic changed from .26995640 to .26100182. The least normalized tangent lower ratio on those independent material fibers exceeded .99999999996 in both evaluations. All these grid and floating-point diagnostics remain separate from a directed uniform error estimate.

On the eighth changed object, the diameter estimate is 7.10528021, the two marked estimates are 2.13612623 and 2.61463618, and the smaller sampled normal radius is .71358422. The preceding ten-step object's all-time chart and its directed markings do not supply the geometry of this changed object. The implementation is in [the relative center and its envelope loads](../scripts/r940_solve_the_covariant_relative_power_center_and_its_actual_material_metric_loads_on_the_sphere.py) and the [physical update](../scripts/r940_change_a_thick_spherical_movie_and_one_global_positive_tensor_built_from_its_actual_pullback_metrics.py). The physical coefficients, marks, material parameters and independently evaluated tensor fields are in run 48887279847, artifact 16579270717, SHA-256 `b20afd201e81f4717fbd4141ddcdaa65796ba8568f62485c9c97b26abe70445e`.

### Directed endpoint geometry of the eight physical updates

On this same eighth world the full material Jacobian is greater than **.14448527** over all directions and all times. The directed upper bound on the initial diameter is 7.10558631. The two independently optimized signed material witnesses exceed **2.13617338930** and **2.61461675836**, against \(.3D_0<2.13167559010\). The lower bound on the terminal diameter is 7.5303, so half the diameter change gives an unmarked Hausdorff difference greater than .2123 under every rigid motion. The physical tube computation left 494,448 unresolved angular cells in a partition of 182 time leaves, all residual cells in the last eighth of the movie. The retained dyadic time and angular data are in run 48892606327, artifact 16579558463, SHA-256 `ed415ec990d3f45b7c45a99176bb2f3f5bc1c1aad55bb12683cd435f4e4a7ff1`.

### Further physical changes with all fifth- and sixth-degree material harmonics

The preceding eight-step movie has a [complete embedded tube of radius greater than .69279466](R940-changing-both-ends-and-the-interior-of-a-direct-spherical-movie-reduces-the-complete-registered-metric-error.md#two-further-quartic-movies-have-complete-embedded-tubes-at-975-percent-of-the-requested-radius) throughout time, at least \(0.0975D_0\).

Starting from those actual coefficients, six further updates made all 49 degree-at-most-six material coefficients available. The five physical profiles used 46, 48, 43, 36 and 32 variable spatial coefficients, respectively, and the relative center used \(p=64\). All six updates changed the numerical movie. Independent checks on the combined derivative of the physical, material and target fields differed by at most \(1.13\,10^{-7}\) at clocks \(0,\frac58,1\).

On the common 65-clock validation grid the peak absolute log strain of the smooth implicit comparison field decreased from **.27283921214** to **.25864015030**. These prices evaluate the same tensor against all 65 true pullbacks at each material site. The separate explicit comparison field gave an independent peak **.29898777062** at the last state. The numerical initial diameter was 7.09946770 and the two signed marked estimates were 2.13445899 and 2.61266944. The smallest sampled normal-radius budgets on the working and independent grids were .71404730 and .71427454, respectively. The directed chart, marked and tube bounds of the preceding eight-step movie apply to its own coefficients. The new physical and material coefficients, positive tensor and independent measurements are retained in run 48892594697, artifact 16580731103, SHA-256 `7036c706f70c1fe833510e72617991909d10180186989810ca146bbdd569a52f`.

For this six-step family, independent interval evaluation gives \(D_0<7.09976457\), \(D_1>7.53226\), unmarked endpoint distance greater than .21624 and signed material displacements greater than **2.134505443935** and **2.612649705813**. The diameter threshold is below 2.129929370087. The degree-six material corrections on the original chart have raw determinant numerator greater than .14930064737 throughout time and angle. The full-radius spatial tests closed on the first seven time eighths. The complete subdivision had 180 leaves and 521,586 residual angular cells, all in the final eighth. The endpoint and spacetime estimates are in run 48899874909, artifact 16582677104, SHA-256 `138f70d7d320ae6776c20a694b5459f54a2b048ac96506e164e666ff3abde61d`.

The next computation evaluated the two genuine endpoint parallel transfers and used the actual retained fine coordinates on all 64 residual time leaves. Both endpoint transfers passed. At 232 actual moment times the full-radius calculation retained 174,673 fine angular cells. At radius fractions \(0.999,0.995,0.99\) it retained \(119081,2789,0\) cells respectively, so the six-step physical sphere is embedded for all times and has reach at least \(0.099D_0\). The two signed witnesses, unmarked separation and positive material Jacobian recorded immediately above refer to these same coefficients. The retained fine intervals are in run 48901472196, artifact 16584618680, ZIP SHA-256 `dd578b5302a33ad419ee9ab15bd5c0cc603dfd5bb23dee83fb0190295844adb5`.

On the same six-step sphere, the surviving 174,673 angular cells were refined over 155 time leaves using 610 directed moment evaluations. At the full requested radius 2,939 cells remained. At \(0.999\) times that radius 1,368 remained. Every cell closed at \(0.995\) times the requested radius. Consequently the complete physical movie satisfies \(\operatorname{reach}(F_t)\geq 0.0995D_0\) with the same signed and unmarked endpoint bounds. The reusable unresolved cells are in run 48903592465, artifact 16585632882, ZIP SHA-256 `973975f6f4331ca3ea8b1305faa6b6638c410a8a186d1d1b4e362b3b88b41687`.

Further subdivision of the remaining 2,939 cells used 59 moment evaluations on 14 time leaves. All cells at \(0.999\) times the requested radius closed. This proves \(\operatorname{reach}(F_t)\geq0.0999D_0\) on the entire six-step movie. At the full requested radius the finer partition retained 3,688 cells, all in the final thirty-second of time. The reusable cells are in run 48905487234, artifact 16586955188, ZIP SHA-256 `6fb0fd3beb422602f2f0b5c11ebec1b5a1a6bb633e7b635a1906e99da63cce9a`.

### Full requested tube for the six-step physical sphere

The final 3,688 angular cells were refined within their actual 17 time leaves using 70 directed moment times. Every remaining full-radius cell closed. Thus for every \(t\in[0,1]\) this same six-step physical sphere is embedded and satisfies
\[
   \operatorname{reach}(F_t)\ \geq D_0/10,\qquad
   D_0<7.09976457 .
\]
At the single terminal time its two signed material displacements are greater than \(2.134505443935\) and \(2.612649705813\); the unmarked endpoint separation exceeds \(0.21624\). All use the material map with positive determinant throughout this same movie. A directed test near \(t=0.9999847412109375\) on one of the last candidate rays gave a focal radius above \(0.71084\). The independent 65-clock strain .25864015030 is a finite measurement. A common metric at one part per million, followed by fixed-input refinement, remains open. The final all-space-and-time calculation is in run 48908355657, artifact 16586119982, ZIP SHA-256 `3924b229ceeae1d9ddcd946a55e7bf2f09b48c5577395395a0c91fad88054fab`.
