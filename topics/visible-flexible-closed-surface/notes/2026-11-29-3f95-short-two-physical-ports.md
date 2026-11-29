# W040 and R329 joined by one two-ended position field

**Numerical evidence.** This is one material annulus between the actual 6144-angle W040 approximation and the harmonic-nine R329 physical mouth. The bridge uses the W040 absolute Cauchy position, tangent and acceleration and all three physical R329 radial traces, with a sign reversal in the odd radial derivative because the upper material tail runs inward. Actual meridional length coordinate on the R329 side here is decreasing radius, with derivative $dr/ds=-1$ at the seam. The corresponding radial target there is $1+w^2$. All six Cartesian two-jets match the indicated 6144 collar and the stored rounded R329 mouth data. The analytic R329 macro and its exact finite quintic at the outermost material radius require a separate tiny endpoint correction for a strict glued $C^2$ field. The quintic left factors carry the full nonanalytic curve; only the decaying *addition* uses a frequency cut.

On the normalized radial coordinate $t=s/.57$, use a left supported quintic of width .095 in $t$. For the first 80 threefold incoming harmonics replace its envelope by a quintic times $\exp(-.68\cdot.57\,m t)$. The quintic matches the first three coefficients of the original inlet times the inverse exponential, and vanishes with its first two derivatives at the other end. All remaining incoming frequencies retain their exact compactly supported two-jets. R329 enters by a right quintic. Free positions use radial degree-five B-splines in all three cylindrical coordinates, with three omitted boundary controls at either end. Residuals use both diagonal Gram entries and the cross term.

## Physical registrations

The prior session's original primitive source has now been recovered as `scripts/3f95_short_recovered_primitive.py`, SHA-256 `23b41f87d79ca230266fdb35cde3efe2224ed98ff4f0b8e2b718b26a3af926e9`. It uses angular primitives of $X_u$ and $X_{su}$ at all nonzero Fourier modes and quadrature of the radial frame at the constant mode. Its original 6144-angle state SHA-256 is `8d96292af8e3fbeb99106476a237ca9db5516cbeb36d97d0eebc3a6a596f0d2d`. On 519 radial values and 1051 angles its own full Gram error was $2.617584\cdot10^{-7}$ and its sampled absolute principal curvature was $5.157069$. The shell coupled here uses the original R329 coarse coefficients. The R329 mouth JSON has SHA-256 `baf2101c392038dbeee15188b4935f59e174e3a64089100ba3b227b14b4ec997`. Its vertical coefficient at harmonic three is $-4.933289823554761\,10^{-10}$.

The independent lower-storage double-primitive implementation `scripts/3f95_short_collar.py` uses the Gauss formula $X_{uu}=-ff' e_1+f^2 n n_0$ to reconstruct $X$ by two integrations. At $(768,16,12),(1536,20,20),(3072,26,32)$ for angular count, radial cells, and internal substeps, this gave independent relative errors $0.0114746694$, $0.0001783812$, and $0.00000157704$ and sampled maximal curvatures $6.39691$, $5.15984$, $5.15707$. The published uncorrected R328 position-source runs at 768 and 1536 angles had $0.00778982$, $0.00238307$ and sampled curvatures $16.03735$, $14.29324$. None of these finite approximants is automatically entitled to the exact PDE's analytic curvature estimate. The bridge results use the original 6144-angle primitive identified above.

## Direct observations

The previous recovered two-ended raw Hermite/Cartesian bridge had independent Gram error $.36255743$ and principal curvature $19.05771$. The following figures represent the new, complete bridge only. Phase corresponds to material angular translation, so rotational target errors generalize to all phases when bounded for every $u$. The independent checks in this note sample $u$.

| Field | Radial spans, largest cylindrical order | Independently observed angular anisotropy | Maximum curvature | Minimum support |
|---|---:|---:|---:|---:|
| Physical initial envelope | 8, 18 | .356334810 | 7.590353 | .63725214 |
| 35 position-and-metric steps | 8, 18 | .001745282 | 9.117155 | −.11230701 |
| 110 further fine design steps | 12, 27 | .001356365 | 8.732572 | −.17577212 |
| 100 steps with both principal curvatures and support in the objective | 12, 27 | .001955745 | 8.385107 | .11632054 |

The first two output-state hashes are `0f92cdacbdae11758619f2614f8acc8261ea58d1467c9776051c5cecb3466a78` and `70cb9c42de499c95b05efb8831086050bb0247684335225e28caaa140cbd54ff`. The last row attains maximum norm $1.394467$, smallest height $.50921984$, largest height $.918884$ and smallest parametric area $.6750$ on this grid. These are design states with independent angles and radial evaluations. A projected, nonnested 12 to 20 span attempt on the negative-support second design increased the initial peak to $.0152283$ and ended at $.0101376$ with curvature $9.41750$; the initial different spline projection is significant. Ongoing fixed-target comparisons use nested knots. No complete reach or tolerance certificate follows from these samples.

From the scripts directory, generate the R329 coarse tail exactly as in R329, naming its resulting physical port `port.json`. For the remaining physical source and solves run

```sh
python 3f95_short_recovered_primitive.py --physical-source 2ecf-r262-adjacent-low-ports-two-moment-physical-cut.py --out primitive.json --levels 6144
python 3f95_short_bridge.py primitive.npz port.json bridge1.npz --steps 35
python 3f95_short_bridge.py primitive.npz port.json bridge2.npz --initial bridge1.npz --spans 12 --modes 9 --steps 110 --penalty .007
python 3f95_short_curvature_bridge.py primitive.npz port.json h3shape.npz --initial bridge2.npz --spans 12 --modes 9 --steps 100 --penalty .009 --curvature-limit 8.26 --support-weight .035 --support-limit .16
```

Array byte identities are platform dependent. Field matrices, chosen data and target must be kept together in any fixed-metric or thickness check.
