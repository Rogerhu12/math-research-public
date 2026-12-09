# The returned 97-phase torus improves the maximum log-metric error and retains both endpoint motions

Run 48216376570 changed the physical surface and its single smooth comparison metric. The largest absolute log eigenvalue over the tested phases and materials fell from 0.21329801145 to 0.18087404850. The endpoint proofs for this same new surface give $D_0<9.543845$, $\delta_{\rm mat}>2.913892$, and $\delta_E>1.225995$. Its physical thickness was subsequently excluded at three middle-phase points. [Directed position proof](R940-finitely-many-enclosed-world-positions-test-every-possible-rolling-normal-of-the-same-surface-point.md)

## Actual parent and field

The cancelled 49-phase run 48180737026 supplied no new coefficients. The 97-phase input instead comes from the returned reduced update 48216183280. Job 148005150097 in run 48216376570 rebuilt its full physical six jets at 97 equally spaced times, including the midpoints of the original 49 slices. Each slice had 1,584 registered material points, including 65 retained stations and 1,519 independently chosen stations. The run used head `f11d1ee3`. The 37 contact stations selected later have a separate receipt. The three-dimensional physical Jacobian included all $13\cdot135\cdot3=5{,}265$ real coefficients. A separate $9\cdot6\cdot3=162$ parameters changed the single target tensor field.

The fourth contact exchange produced an accepted full step. The maximum absolute entry of the displacement coefficient array was 0.0113999999991. The comparison coefficients reached 0.0143999999992. The positive-definiteness multiplier has the directed lower bound $139964670662961065/144115188075855872$. The largest log defect moved to time $94/96$, material row 557. Its maximum fell, while the RMS rose from 0.05161297277 to 0.05266826703.

| Measured finite quantity | Reduced parent | Full step |
|---|---:|---:|
| Maximum absolute log eigenvalue | 0.21329801145 | 0.18087404850 |
| $0.954\max|\kappa_i|$ | 1.00223562541 | 1.00000456375 |
| Largest two-sided rolling ratio | 0.99838265286 | 0.99848665045 |
| Initial sampled diameter | 9.52697065232 | 9.52697065677 |
| Endpoints' sampled material-motion bound | 2.91696110371 | 2.91711363686 |

The selected fixed target's sampled Gaussian curvature extends from $-0.761315098$ to $0.332391059$. The largest focal ratio still exceeds one. The table alone does not decide the reach requirement $D_0/10$, which depends on the true initial diameter and all times and materials.

## Directed endpoint motions on the changed surfaces

The endpoint computation used the registered value maps and the actual spatial spline controls at both ends. The final stage was job 148012208238. These rigorous bounds concern the accepted full step:

$$
D_0\le9.543844513,\quad D_{\rm end}\ge11.995835320,\quad
\delta_{\rm mat}\ge2.913892402,\quad
\delta_E\ge1.225995403.
$$

All four displayed decimals are rounded outwards. In particular $\delta_{\rm mat}-.3D_0>0.050739048$. The image-motion bound follows from the difference of the two true image diameters divided by two. The reduced parent was separately certified with $D_0\le9.543844506$, $D_{\rm end}\ge12.015691984$, $\delta_{\rm mat}\ge2.913739839$ and $\delta_E\ge1.235923739$. These two endpoint budgets refer to different physical embeddings.

The [strict middle-phase focal obstruction](R940-a-directed-middle-phase-focal-contact-excludes-the-third-torus-and-a-returned-material-spline-step-changes-the-registered-surface.md) concerns their physical ancestor. The changed surface needs fresh local and distant contact checks. Run 48218972674 rebuilt the 37 added material stations on all 97 phases. Nine overlapped the original table and verified the registration. At the ancestor’s directed middle contact the reduced and full returned shapes have numerical focal radii 0.94934666694 and 0.95143807587. The latter was the smallest on the new table. Its peak log defect was 0.17728035652, below the previous maximum. These new values are numerical six-jet evaluations. The ancestor alone has the directed 0.94802475 upper bound.

## Reproducible receipts

| Run and job | Artifact | Bytes | SHA-256 |
|---|---:|---:|---|
| 48216376570 / 148005150097, independently rebuilt six jets | 16244047225 | 21,676,196 | `ca87d0c543182560cfabb2cf40482425bb833064b4731b8edc2ba5f9e439b815` |
| 48216376570 / 148010830140, accepted coefficients and true jets | 16244416638 | 22,329,021 | `42ea3255dc2c75b8a16ddf16757a22c84192af5aa6eb88f79ecc1ac3b2ca67cc` |
| 48216376570 / 148012208238, full-step endpoint intervals | 16244556412 | 474,341 | `7aafc8b902f4cacc32334c5aa0bc92e353a0805873cebe81eeff32f6a87fc387` |
| 48218972674 / 148013948331, 97 actual phases on 37 added materials | 16244982797 | 587,929 | `fd638f3b55e93673a867557b0f4d182a8544fbad5d8f00baaf5f97c5f16fbb19` |
| 48218037117 / 148010798864, saved reduced-step endpoints | 16244182197 | 8,357 | `4397dfbbc811995acac15deb90105257d59c83e2e46313d286c7eed7a0f8d557` |

Run 48218037117 saved the reduced endpoint proof before the supplemental material reader detected two copies of its source registration note. The repaired reader in `9b89395d` checked both copies and completed the outstanding material evaluations in run 48218972674.
