# A common metric in normalized arclength with fixed endpoint marked chords

**Status.** The two-invariant reduction and endpoint mark constraint below are exact. Four joint time fits preserved the angular metric to $1.34\,10^{-12}$ on independent Cartesian grids and retained the marked half-chord gap $.6456773$. All four failed the radial and mixed metric tests.

## Common arclength and common scale

Use normalized arclength $u$ on the material circles in advance, with period $2\pi$. Tangent directions $T_t(y,u)$ of unit length and zero mean give centered closed shapes $Z_t=\partial_u^{-1}T_t$. Write $H(y)>0$ for their common circumference divided by $2\pi$. All material maps take the form
$$
X_t(y,u)=R_t(y)H(y)Z_t(y,u+\theta_t(y))+a_t(y).
$$
Here $R_t$ is a proper rotation. Primes denote $y$ derivatives. Let $\eta=H'/H$, $[w_t]_\times=R_t^TR_t'$ and $\tilde b_t=R_t^Ta_t'/H$. At the shifted argument put
$$
V_t=Z_{t,y}+\eta Z_t+w_t\times Z_t+\tilde b_t,\quad
h_t=T_t\cdot V_t+\theta_t',\quad
d_t^2=|V_t-(T_t\cdot V_t)T_t|^2 .
$$
Then the three metric entries in the actual fixed material coordinates are
$$
g_{uu}=H^2,\qquad g_{yu}=H^2 h_t,\qquad
g_{yy}=H^2(h_t^2+d_t^2).
$$
These follow from $R_t^TX_{t,u}=HT_t$ and $R_t^TX_{t,y}=H(V_t+\theta_t'T_t)$. Therefore common $h_t$ and $d_t^2$ at each fixed $(y,u)$ are necessary and sufficient for a common metric. Positivity requires $d_t^2>0$. The circumferences enter the dimensionless equations only through $\eta$. Given positive initial circumference, integrate this scalar derivative to recover $H$. Pose reconstruction solves $R_t'=R_t[w_t]_\times$, $a_t'=HR_t\tilde b_t$.

For any set of sample times, eliminating a common target in the unweighted sum of squared differences of either invariant amounts to subtracting its pointwise time mean. This is a joint constraint across the frames. The independent check below compares positions directly with the actual initial metric and uses additional times.

## A hard material condition with movable endpoint shapes

The reference is the balanced physical sphere and the [R1783 free reflected waist](R1783-a-free-centrally-joined-waist-with-the-exact-angular-metric.md). Choose the material clock using the reference metric's centered arclength, once for all times. The original two opposite marks $q_*=-\psi,q_*+\pi$ then have two fixed normalized angles $u_*,u_*+\pi$ at the waist. At both end times the latitude and the angular registration at $y=0$ are fixed. The spline variations of shape and clock are multiplied by
$$
(y/2)^2+\bigl(1-(y/2)^2\bigr)4t(1-t).
$$
This leaves them free at every interior time on the waist; it fixes their values at the two endpoint marks there. Central symmetry fixes the waist center throughout. The direction representation includes the geometric-median normalization and a periodic primitive. Away from the waist the two end shapes can change. The free-circumference words write $H=H_0 e^\zeta$ with three even functions in $\zeta$ vanishing at the waist and through second order at the polar rim.

The pole-facing rim uses all nine measured Cartesian two-jets at $y=2$ from run 48711041092, job 149734123102, interpolated by a cubic spline in time between the nine original states. Interior direction and pose variations have five shared cubic time controls. After normalization the Cartesian position is generally nonpolynomial in time. The central band is defined throughout the time interval where the angular clock stays regular and the median stays separated from its sampled directions. Its error is evaluated at finite grids. The separate outer polar caps and their time-interpolated joins still require full certification.

## Original results

The first joint fit sampled five times on $17\times32$ spatial points for 11 iterations. The second sampled nine times on $25\times48$ for 16 iterations. Each uses three angular frequencies, seven radial subdivisions and a matrix-free derivative with the pointwise centering applied in both the forward and transpose products. Independent checks use nine and seventeen times, with doubled angular counts and radial intervals. They integrate the proper poses and differentiate reconstructed positions in both material variables.

| Word | Final $yy$ against initial $g$ | Final $yu$ against initial $g$ | Final $uu$ against initial $g$ | Largest sampled band curvature |
|---|---:|---:|---:|---:|
| Linear, fixed $H$ | .53576 | .21720 | $1.34\,10^{-12}$ | 3.08545 |
| Linear, free $H$ | .53859 | .21765 | $1.32\,10^{-12}$ | 3.05650 |
| Rotating, fixed $H$ | .40570 | .12548 | $1.01\,10^{-12}$ | 3.09100 |
| Rotating, free $H$ | .40631 | .12582 | $1.02\,10^{-12}$ | 3.09409 |

All four fine grids give endpoint marked chord lengths $2.6466766291$ and $1.3553220153$. Half their difference is $.6456773069$, giving the usual lower bound on material displacement modulo the full Euclidean group for these two marked positions. The greatest sampled radius of the **initial band** ranges from $1.58684$ to $1.58763$. This is not a certified diameter of a completed closed surface. The largest central-inversion position discrepancy is below $1.91\,10^{-15}$. Against the best sampled time mean, the rotating fixed-$H$ word gives radial and mixed errors .26968 and .10307. Its two endpoint metrics alone differ by .001815 and .002472 in those rows. The identity of the angular row and the retained marked displacement do not repair those differences. The sampled curvature does not establish a global normal tube.

## Reproduction

Run [common_arclength_movie.py](../scripts/r1787/common_arclength_movie.py) with `COMMON_ARC` set to the word below and `WORLD_CAP` set to the completed case 2 Cartesian polar archive. The original 511950-byte `world-tilted-disk.npz` has SHA-256 `e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee`. The producer imports the R1739, R1747, R1763, R1775, R1779 and R1783 scripts. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-thread BLAS. Run 48714314491 completed all four words. The coefficient arrays and spatial boundary data are retained at both levels.

| Word | Job | JSON bytes | JSON SHA-256 | NPZ bytes | NPZ SHA-256 |
|---|---:|---:|---|---:|---|
| linear_fixedH | 149744969436 | 6017 | `49aa61af45a86528b580496a7689652818bc92fe764cfafa7f9570097ff5cc39` | 104592 | `eb0433cd31c53641548e521c119d17445d8d41666ad965c832ecb19941de796b` |
| rotating_freeH | 149744969779 | 6156 | `59065df52c23a5cdecfbb50d426b4d88866f98daa1f3177fcaff16f6f47cfe07` | 104271 | `709a65701da34e154f2eae008f3a392d05e086b380f8b2fb9cddd447f865e47f` |
| rotating_fixedH | 149744969822 | 6035 | `282df52656b26d726e391e971fffe5a5bdf4d4234e168eceb42aa70a4c44a631` | 104253 | `410b49369d008b7ebdb2e234a5c27b676b7d3688ac0fed585721e66d289bad38` |
| linear_freeH | 149744969823 | 6157 | `f8591e6495f2d1883e0c94456199e59cf57f2f614afcb19cfa85e4a0e5f57e74` | 104602 | `167bdbd81a6c884f623b850bd411e93a8d879376969b038268c6cf9c7c32f98a` |
