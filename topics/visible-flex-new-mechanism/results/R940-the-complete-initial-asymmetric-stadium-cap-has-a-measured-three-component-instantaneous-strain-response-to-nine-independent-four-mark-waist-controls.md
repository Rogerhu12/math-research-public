# The initial asymmetric stadium cap under nine independent four-mark waist velocities

The original $.18$ stadium reference admits infinitely many instantaneous bendings supported in its planar facet. If $f$ is supported inside that open facet, the velocity $V=fN$ extended by zero has $\dot g=0$ throughout the sphere. Such a velocity leaves the waist and all four distinguished material points at rest. The calculation below instead prescribes the natural stadium speed, including the material phase speed $.32/.95$, and simultaneously permits nine independent corrections to the waist. It asks how much of that prescribed motion three finite spaces of complete Cartesian velocity fields can accommodate.

## Common initial metric and actual velocities

The space on the upper half consists of the true return of the negative belt, the ordinary cap chart, both actual cut transitions and a regular Cartesian pole chart. Central inversion defines the lower half. The reference points and native derivatives are the original 139699 upper labels. At each point the initial first tangent is normalized, and its cross product with the supplied normal supplies the other orthonormal direction. This directly constructed frame has maximum orthonormality error $6.67\,10^{-16}$. The earlier frame, constructed through the native Gram matrix, had error $1.179223\,10^{-6}$ at cut label 136413. Its material coordinates were $(.6426569245331495,17.409658413907227)$ and the native tangent matrix there had condition number $423095$. The maximum native tangent condition number on the four charts exceeded $1.16\,10^6$. All reported first strains here use the directly constructed physical frame.

Each waist correction is the derivative of a unit-speed, centrally symmetric waist perturbation. Write $T,V_0,N$ for the tangent, vertical conormal and inward Frenet normal, and $k>0$ for the planar curvature. Longitudinal and transverse scalar controls $\xi,w$ give
$$
\delta C=\xi T+(\xi_s/k)N+w V_0 .
$$
The five longitudinal modes use frequencies $0,2,4$ and the four transverse modes use frequencies $1,3$. Multiplication by $\sin^4(4\pi s/L)$ preserves the four marked points and the stated half-turn parities. The nine differential controls have maximum four-mark error $2.39\,10^{-16}$. Independent positive and negative normalized physical waist perturbations attained a four-mark error below $1.49\,10^{-15}$.

The initial natural phase derivative is obtained by differentiating the explicit finite Fourier formula for the arclength and the initial curve. Its largest discrepancy against a five-point independent difference was $1.79\,10^{-9}$. All ten velocities are propagated by the actual first variation of the fourteen-component negative-belt equations to $j=\sqrt{.20464}$. On the prescribed return they use the original clock $j(y)$. A separate two-sided physical perturbation gave errors $1.08\,10^{-9}$ and $9.45\,10^{-9}$ in position velocity and conormal-velocity components on the hard rim. The two grids used 768 and 1536 angular sites. The maximum difference of all transported rim jets was $.000311563$, and of all return jets $.000526475$. The computed reference return agrees in position with the retained original one to $1.60\,10^{-14}$.

The initial cap lift extends the waist velocity in its horizontal polar angle and tapers it near the axis. This choice gives a continuous physical starting velocity across the open cylindrical collar. The natural lift alone has maximum strain $.192184$ on the return and $56.918164$ on the ordinary cap. The lift therefore places a substantial approximation burden on the cap correction. The full Cartesian displacements use the regular initial stereographic chart and have zero two-jet at the hard edge. An ambient rigid rotation gives strain below $4.72\,10^{-16}$, and the zero displacement gives exactly zero on all four blocks.

## Finite response

At every label the test directly measures $\dot g_{ij}=dX(e_i)\cdot dV(e_j)+dX(e_j)\cdot dV(e_i)$. The working least-squares problem combines its three component errors. After projecting out the free Cartesian coefficients, each computation allows the nine hard-waist amplitudes to vary. The table compares the spectral norm on all 139699 labels with an independent weighted working norm. The constrained amplitudes lie in $[-50,50]$ in the source normalization.

| Free Cartesian coefficients | Natural hard data, full peak | Nine free controls, full peak | Nine free controls, full RMS | Nine unrestricted controls, working norm |
|---:|---:|---:|---:|---:|
| 291 | 50.71415 | 50.05363 | 5.37673 | 5.93684 |
| 675 | 45.29366 | 43.87598 | 4.78406 | 5.31151 |
| 1212 | 43.23883 | 41.80981 | 4.28467 | 4.72891 |

The last constrained solution has block peaks $4.36589$, $41.80981$, $27.41929$ and $1.27104$. Its full velocity norm reaches $77.10$, and its physical shape-operator derivative has spectral norm $2473.47$ at the worst sampled point. The unrestricted solution has full peak $41.83560$ and uses a waist coefficient of magnitude $468.67$. The reduced nine-column matrix at the finest level has singular values from $.00075202$ to $.03665003$. Because the fitting norm and peak are different, unbounding these controls can increase the peak even while the fitting norm falls.

The numerical residual functional at the finest level has action $4.7289162$ on the unmodified right-hand side, with spatial normalized-column adjoint defect below $1.04\,10^{-7}$ in the one-norm. The nine hard-column pairings each have magnitude below $7.85\,10^{-9}$. These quantities concern the reported finite matrices and numerical normalization. They give neither a continuum self-stress nor a lower bound on arbitrary spatial velocity fields. The sharp discrepancy between the natural return and the chosen cap lift is one concrete reason to vary the receiving cap field. A first-variation test with prescribed natural speed also requires time differentiability of that parametrization.

## Reproduction

[Full velocity and true-belt solver](../scripts/r940_test_the_whole_initial_stadium_metric_for_a_real_zero_strain_velocity_with_nine_independent_four_mark_waist_controls.py) and [exact input](../computations/r940-test-the-strong-cut-reference-at-zero-phase-with-a-whole-sphere-velocity-and-nine-fixed-mark-waist-controls.json). [Run 47722193564](https://github.com/Rogerhu12/math-research-public/actions/runs/47722193564) used job 146312165302, source blob `ded0f1632ad472ee17d3e54878416a6efcabb2f6`, and input commit `7e853e7fd75bd717efa3ad9e845bd2d193fa69bb`. Artifact 16018181562 has 184105123 bytes, SHA-256 `c43872e6b082a47d3cf2a2445d38b1ae20e90439baca581c2f8638035ba96870`. Files `complete-hard-tangent-traces.npz` and `three-real-velocity-components-0.085.npz` retain the negative-belt responses, nine waist controls, and complete finest three-strain and six-jet fields.

## A ruled return and a free receiving cap

A second input starts with zero velocity throughout the open cap. In the return it differentiates
$$
X_t(s,j(y))+(y-j(y))V_{t,0}(s),
$$
where $V_{t,0}$ is the genuine evolving waist conormal. The displacement from the initial reference tapers to zero with both spatial derivatives at $y=1.34$. At the hard edge $j=.30$ all six original velocity jets persist. The separate 2304-site Cauchy solve differed from the retained 1536-site rim by $.000039015$ in its full response. For the natural velocity alone the complete initial peak before fitting fell to $3.08841$, all on the return. The cap's rigid rotations and the three components of regular stereographic basis functions then become independent unknowns.

This input separates two notions of normal variation. With outward sign $b_{ij}=N\cdot X_{ij}$, adding a true normal velocity $WN$ contributes $-2Wb$ to the infinitesimal metric. At every free site where $b\ne0$, orthogonal projection of the strain onto the Frobenius complement of $b$ gives the exact minimum over an independent scalar $W$. Flat sites retain all three equations. The hard edge retains its prescribed velocity. The physical solve instead multiplies smooth scalar basis functions by a common Cartesian vector field that approximates $N$. This direction is a tensor spline of the regular initial coordinate. Its actual first and second derivatives enter the complete velocity field.

| Scalar basis size | Physical working norm | Full physical peak | Full physical RMS | Working norm allowing an independent normal speed | Full projected peak with those fitted coefficients |
|---:|---:|---:|---:|---:|---:|
| 145 | .188743 | 4.359681 | .213753 | .155255 | 1.768542 |
| 326 | .109680 | 8.541707 | .326251 | .067482 | 5.254488 |
| 577 | .072392 | 5.937823 | .257855 | .036064 | 4.509604 |

The finest physical field has peak strains $.595828$, $.781792$, $5.937823$ and $.003358$ across the return, ordinary cap, cut transitions and pole. Its actual shape-operator derivative has peak $394.72$. Giving the same physical field independent normal speeds at every free site yields projected peak $3.86903$. Reoptimizing with that freedom lowers the working norm but requires speed up to $33.36$ and has full projected peak $4.50960$. The relaxed scalar array supplies no common spatial derivatives. The observed concentration in the cut transitions motivates a whole-label maximum-norm comparison and an actual nonlinear continuation of the feasible Cartesian velocities.

[Ruled-return and physical director source](../scripts/r940_remove_the_prescribed_cap_velocity_lift_and_test_cauchy_rulings_and_free_normal_speeds_on_the_complete_initial_stadium.py), [exact input](../computations/r940-strongcut-initial-physical-ruled-collar-with-free-cap-normal-velocity.json), and [run 47723245600](https://github.com/Rogerhu12/math-research-public/actions/runs/47723245600). Job 146315524632 used source blob `21bf55ab9e887eca08e040d304e5cd9a2ae15c80` and input commit `94d3d78ea0b6031722fbc108ae68493a431f7913`. Artifact 16018138531 has 302146944 bytes with SHA-256 `11f47c071e14e7edebfcad3354297252505d5d5e746a5f426f3feeabfa55c93f`. It includes the actual complete six jets of all ten input fields and all six fitted upper-half velocity fields.
