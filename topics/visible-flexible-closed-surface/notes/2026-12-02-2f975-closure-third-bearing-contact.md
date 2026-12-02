# 7905-variable fixed-b11c closed return with four accepted contact corrections

Start from the actual `c9aedfcb` closed field of [the two preceding refinements](2026-12-02-2f975-closure-released-bearing-return.md). Keep the two finite R464 wings on $116/125\le v\le1$, the identical closure, the complete fixed marked metric b11c, all material coordinates and the entire time domain. Exact nested knot insertion and zero padding produce 32 radial spans, real Fourier order eight, and time degree four, hence 7905 physical position variables. The two inherited finite fitting/guard grids were 17/37/6 and 23/53/9. For each current active signed eigenvalue of the fixed-metric error or second fundamental form relative to the actual induced metric, use its physical Rayleigh derivative in all 7905 coefficients. The curvature derivative includes the unit normal and changing induced metric. Select spatially separated contacts from both grids, normalize rows by Euclidean norm, solve the regularized nonnegative dual with L-BFGS-B and test actual recomputed geometry on both full grids at each line step.

All four accepted steps used the full proposed displacement, a 10% Gram target, a 2.5% curvature target and a dual regularizer of .002. These targets are linear-model targets; reported peaks below are nonlinear observed values.

| Step | Actual control SHA prefix | Selected rows | Dual iterations | Worst Gram on the two grids | Worst absolute curvature on the two grids |
|---|---|---:|---:|---:|---:|
| 1 | `22b1963a` | 137 | 21 | .287105522 | 3.045621387 |
| 2 | `bb1e4ebf` | 213 | 26 | .272219685 | 2.978430973 |
| 3 | `46914e0b` | 252 | 38 | .265034091 | 2.921616537 |
| 4 | `982bb3d1` | 254 | 41 | .263077994 | 2.858002180 |

The persisted fourth field is `982bb3d1522de6043df7bf7d51d61d5b2303f1a4548c125f19c678018babc7f8`. The process was killed after the fourth checkpoint; no fifth step is claimed. After recovering the same field, a low-memory independent observer evaluated 175812 points on all six charts (29 radial/65 angular/13 temporal plus the extra endpoint and marker rows). It forms all six spatial jets directly from tensor contractions. The peak relative Gram was .26186565054967637 at terminal time, chart 5, $x=.75$, $u=3.2370004058695816$. Maximum absolute curvature was 2.906649162557545 at time node 11, chart 0, $x=.15472413793103448$, $u=3.6236579632344794$. The minimum metric determinant was .012402956365417817. The retained wings had peak $3.751\times10^{-11}$ or less on this grid. These observations are finite.

**Directed geometry of the same fourth field.** Independently apply the original 112-bit directed size verifier to all 7905 actual coefficients. The initial physical correction is bounded by .016007617580. On the complete closed surface $D\le3.697621036280$, $\delta_{\rm mat}>.195805168956$ and $\delta_{\rm mat}/D\ge.052954363639$. No reach, embedding or endpoint image-separation conclusion is claimed. Three true approximation levels now have smaller independently observed complete Gram peaks, .486784844468, .318424129385 and .261865650550. The fixed metric still misses the requested accuracy by many orders of magnitude.

From the preceding reproduction, run

```sh
OPENBLAS_NUM_THREADS=1 python scripts/2f975-closure-bearing-contacts.py /tmp/rims/parents.json /tmp/release16/latest.npz /tmp/release32 --steps 4
OPENBLAS_NUM_THREADS=1 python scripts/2f975-closure-bearing-observer.py /tmp/rims/parents.json /tmp/release32/latest.npz
python -c "import numpy as np; np.load('/tmp/release32/latest.npz')['c'].tofile('/tmp/release32.bin')"
node scripts/2f975-closure-bearing-size.cjs /tmp/rims /tmp/release32.bin 982bb3d1522de6043df7bf7d51d61d5b2303f1a4548c125f19c678018babc7f8 13 32 8 4
```
