# Finite deformations of the negative-waist reference with joint curvature and metric correction

**Measured.** The actual endpoints at amplitudes .018 and .036 satisfy the one-ppm metric target on the independent layout, stay within its two bending limits, and have both signed ball tests at double-precision roundoff. The entire first time interval already misses one ppm. The remaining four endpoints have exterior ball penetrations and excessive principal curvature. The measured marked displacements are far below the required scale.

The initial sphere is the newly certified $\mu=-.08$ reference, with width .018, seam .4237197923624557, $\tau=1.851940238763785$, and cap aspect .62. Its induced metric is held fixed for every amplitude. The required radius can be conservatively represented by $r=.507$. The initial disk and the region of negative curvature both participate in the nonlinear shape change. One common set of spatially $C^2$ polar-regular spline coefficients defines every complete closed surface, including both actual poles. The archived input is the already solved radial field of run 47585752274, archive 15960810801, SHA-256 `e18c32ee6ddccec4f4a6b7703feea4f58d2df1806ddc007d2142dc63e31f36da`, member `fixed-new-reference-fields-7.npz`. Its original Taylor equations were not solved again.

The true generalized principal curvature on an $I$-unit two-vector $v$ is varied with the entire Cartesian position field. For the base-normalized physical tangent matrix $P$ (two columns), true normal $N$, and corresponding physical second derivative $H_{vv}$, put $t=(P^TP)^{-1}P^TH_{vv}$. The variation at a simple principal value is
\[
 \delta\kappa=N\cdot(\delta H_{vv}-\delta P\,t)
                     -2\kappa(Pv)\cdot(\delta P\,v).
\]
Both signs are included in the active linear constraints; the tangent basis, normal, and principal directions are recomputed after every accepted finite step. A finite directional check gave a relative discrepancy $7.91\times10^{-8}$. Every nonlinear metric solve uses all three components; the opposite-material waist chord difference is held at its prescribed value. The independent layout uses five radial Gauss stations on each physical polynomial span and 23 angles in one quadrant.

| Actual chord amplitude | Independent peak relative Gram error | Independent peak absolute principal curvature | Exterior ball penetration at .507 | Eight-point marked lower bound, numerical |
|---:|---:|---:|---:|---:|
| 0.018 | 3.9699e-8 | 1.909844 | ≤4e−16 | 0.018014 |
| 0.036 | 8.7994e-8 | 1.965055 | ≤4e−16 | 0.036055 |
| 0.054 | 5.9390e-5 | 2.019825 | 0.00011272 | 0.054136 |
| 0.072 | 3.7061e-5 | 2.074419 | 0.00058387 | 0.072224 |
| 0.09 | 1.5785e-5 | 2.140837 | 0.00148329 | 0.090348 |
| 0.108 | 5.7132e-5 | 2.195850 | 0.00625257 | 0.108504 |

The temporal rule uses the physical and material quarter rotation to extend coefficient values to negative amplitudes. On each neighboring interval a single degree-four Cartesian field interpolates the five nearest prescribed amplitude nodes (with the deterministic consecutive-node convention of the code). Seven additional times per interval were read independently. The curve is continuous in the spatial $C^2$ topology. A zero first and second derivative of a smooth time reparameterization at each knot can be used if a differentiable time parameter is desired.

For a fixed material location the true first fundamental form has degree at most eight in time. The normalized cross product before division, $C=Y_\phi/R \times Y_q/E$, has degree at most eight. On each of four time subdivisions, a fixed unit vector $n$ is taken from the middle of the subinterval. If the scalar Bernstein controls of $n\cdot C$ are positive, positivity of the Bernstein coefficient matrices of $B(n\cdot C)G\pm C\cdot H$ is sufficient for the two true curvature limits with $B=1/r$. The first term has degree sixteen and the second is elevated from degree twelve. The support column bounds $C\cdot Y-r|C|$ from below. These are floating-point polynomial controls on the independent **finite set of spatial sites**.

| Amplitude interval | Lower relative eigenvalue control | Upper relative eigenvalue control | Lower signed curvature-matrix control | Lower radial support comparison |
|---|---:|---:|---:|---:|
| 0–0.018 | 0.9999986272 | 1.0000013537 | 0.0625421 | 0.8416540 |
| 0.018–0.036 | 0.9999921690 | 1.0000091380 | 0.0073308 | 0.8028292 |
| 0.036–0.054 | 0.9999406102 | 1.0000567196 | -0.0474391 | 0.7637009 |
| 0.054–0.072 | 0.9999406102 | 1.0000570378 | -0.1020330 | 0.7243995 |
| 0.072–0.09 | 0.9999800204 | 1.0000370606 | -0.1684515 | 0.6848418 |
| 0.09–0.108 | 0.9999759074 | 1.0000571321 | -0.2234657 | 0.6449629 |

In particular $A=.009$ gave an actual independent error $1.37158\times10^{-6}$ and $A=.027$ gave $9.04992\times10^{-6}$. Thus the time failure is present in actual evaluated maps, in addition to appearing in their Bernstein controls. The minimum curvature margin over the second time interval on the independent sites was .00733; the curvature and metric conditions remain separate. The .054 and later exterior ball witnesses fail on the actual reflected point clouds.

Run 47588199987, job 145888119692, archive 15961412530 of 7262607 bytes with SHA-256 `e74b60072d6191aa96d83bbbd7a1b7914706e2da92920378a7211a09bd2c00f2`. The archive retains six actual coefficient vectors, their knots, all six Cartesian derivatives on the independent layout, the whole-time numeric summaries, and the separate original-surface directed certificate.

[Physical and temporal solver](../scripts/r939_solve_for_the_complete_finite_spindle_amplitudes_under_the_binding_principal_curvatures_and_interpolate_the_whole_mirror_equivariant_movie.py) · [Exact initial-surface certificate](../results/R940-the-new-negative-waist-spindle-with-the-same-elliptic-cap-aspect-has-a-complete-initial-normal-tube-and-an-exact-shared-transition.md)
