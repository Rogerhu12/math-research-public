# Four actual Cartesian steps for one fixed complete marked-window metric

The physical parent is the complete R9009 inner-window surface, including its unchanged outer cuff and the two exact circular windows. The unmarked parent is denoted Y(y,u). The amplitude q=9/20000, all original constants, both actual cuff curves, and the time interval 0≤h≤π/3 are fixed.

## The complete reference is fixed before solving

Set S=|Y_u|, a(y)=〈S〉 and U(y,u)=a(y)⁻¹∫₀ᵘS(y,θ)dθ. This is the common circumferential arclength material coordinate. Let V=Y_y−Y_u U_y/U_u. Choose once

$$g_0=e_0(y)dy^2+a(y)^2dv^2,\qquad e_0=\langle |V|^2 U_u\rangle.$$

The lower shell has the reflected metric. On either cylindrical wall extend its endpoint angular arclength coordinate independently of height; on the two marked patches use their exact initial metric, which is time-independent by R9009's rigid local patch identity. These definitions agree at the cylindrical seams. The target includes the entire closed material surface.

Every candidate has actual unregistered position X_c=Y+∑B_j(y)c_jk W_k(u). The first and last three quintic controls are exactly zero, so both endpoint two-jets are unchanged. In the fixed material chart define Z_c(y,v)=X_c(y,U_y⁻¹(v)). The phase family applies v↦v+h and the common ambient postrotation, with the same two moving markers. The complete target g0 is held fixed throughout the Cartesian solve: the functions U,e0,a are evaluated from the original R9009 parent, never from c.

At the inner cylinder U=u exactly. At the outer cylinder its threefold and reflection symmetry gives U(kπ/3)=kπ/3. Thus the outer witness labels and both inner marked patches are retained exactly by the new parametrization and by every clamped candidate. The absolute material witness >.06910 and positive image noncongruence remain available once the candidate is embedded; the diameter and tube for a changed position must still be proved for that position.

The physical first derivatives in the fixed material chart are X_y−X_u U_y/U_u and X_u/U_u. The program includes the full mixed Gram component, uses the complete symmetric relative Gram spectrum, and differentiates those actual vectors in every Cartesian coefficient. A single fixed 768-node full-angle integration rule evaluates the defining reference integrals on every observation grid. This is numerical evaluation of the specified complete target, not a different discrete mean selected by each grid. An eventual continuous error certificate still needs its own integration-error bounds.

## Actual first space and accepted values

There are 24 meridian spans, clamped quintic splines, and full radial/azimuthal/vertical sine and cosine polarizations at angular orders 3,6,9,12,15, plus the three zero angular components: 759 actual Cartesian unknowns. The two retained grids have (73 staggered radial,72 angular) and (101 staggered radial,84 angular) nodes, also including both seams, y=.4 and y=.5. The operator adjoint relative discrepancy was 3.35165e−15; a centered difference of a full field direction agreed with the analytic JVP to 7.17087e−10.

| Physical step | Accepted scale | Joint two-grid relative Gram | Maximum sampled absolute curvature |
|---|---:|---:|---:|
| Original marked-window input | — | .011610756890973902 | 6.675169532610685 |
| 1 | 1 | .0072344135632022724 | 6.778314938127437 |
| 2 | 1 | .006531558911627626 | 6.745000692452804 |
| 3 | 1/2 | .004334455580398332 | 6.728947794770740 |
| 4 | 1 | .0032466843872460283 | 6.945442791487314 |

The third full trial increased the peak to .007127229240907131 and was rejected. The last step's two grid peaks are .0032466843872460283 and .0031826062228396657, with RMS values .0006973034886203019 and .000702193049010446. RMS is not reported as monotone: the chosen line search requires the actual joint spectral maximum to decrease. The last sampled minimum area element is .1085189836671022, and sampled 2max|X| is 1.2561560309172952. Those are finite observations, not continuous curvature, diameter or tube proofs.

All four steps use the exact same defining g0, cuff geometry, and phase interval. This is a finite nonlinear decrease, not yet the requested 1ppm field or refinement to machine tolerance. The next solve retains both old grids, adds finer staggered grids, and truly embeds these controls into 48 spans with angular orders through 24. Any own-tube calculation for the fourth field must add its real B-spline jet changes; R9009's tube alone does not transfer.

## Identities and commands

| Step | Coefficient SHA-256 | Archive SHA-256 |
|---|---|---|
| 1 | 8b51b5f9cda3f2b8bf80d71aa4ff01a8ba46d417f5b57eabf8c7fd4cfb122d78 | f2a6cbc44fafc142189f57bbb86a76fd4a401e955d17aedde292e9541e26b7ff |
| 2 | e1ff5c554afe830b11fa0aaa8f7b82944d59dbeda033d908178966548bb0fafc | 7fe3151deabc28decaa02f117f3e88c6bd55eb0cff2f8e312bb576afd9f6537f |
| 3 | 3daea0652232d0bcd2edbabfb789421cbbb7d84801f8b1365504b9054a2dd830 | 716a6bde0a22adce9e20c37a56a058470d281d0fa1cbd51687f56502c15372d2 |
| 4 | 253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630 | 26c9b262204ddb95433c2d4b1f0e3051b066de84dbc5cf361ee602673067369c |

From the topic directory, keeping all published resonant-torus sources adjacent:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
R=Astra-visible-flex-fdae9923-20261202/resonant-torus
python "$R/window_fixed_fit.py" --source "$R" --output window-fixed01.npz --spans 24 --modes 5 --steps 4 --iterations 160 --small
```

The actual producer SHA-256 is `8d013b65e5763103770748687f472d4447a8006d05a5d90b4bcb7a1481e0b517`; the runtime used NumPy 2.3.5 and SciPy 1.17.0. The full final physical correction is the fourth saved intermediate; no generated coefficient array is committed.
