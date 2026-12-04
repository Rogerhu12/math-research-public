# A physical Cartesian angular field has bounded independent Lie strain on the retained complete support layouts

The new field is defined in world coordinates, then projected onto the tangent planes of the same complete spatial surface from [47334747981](2026-12-04-47334747981-the-bracketed-continuous-small-support-completes-in-actual-height-with-controlled-curvature-and-an-unresolved-material-metric.md). Its largest measured normalized half Lie derivative is **0.4706097651** on the working layout and **0.5848972996** on the independent layout. The preceding [two material-coordinate programs](2026-12-04-47338521844-two-general-material-velocity-programs-have-large-independent-lie-residuals-on-the-supported-small-disk.md) had independent maxima above 38000. These are different finite velocity spaces on exactly the same paid spatial jets. This does not identify the cause of the former large residual, exclude other fields, or establish a small metric error.

## Physical field and the exact strain read

Let $X$ be the fixed spatial map, $N$ its chosen unit normal, $I=dX\cdot dX$, and $II=-N\cdot d^2X$. For an arbitrary Cartesian vector field $B$, its tangential projection $T=B-(B\cdot N)N$ satisfies
$$
\frac12\mathcal L_{dX^{-1}T}I
=\operatorname{sym}(dX\cdot dB)-(B\cdot N)II.
$$
The new base interpolates the actual native angular vector and the actual constant-curvature core angular vector with $x^2(3-2x)$. Corrections have 5 radial factors $4x(1-x)T_j(2x-1)$, all 17 real angular modes through frequency 8, and 3 Cartesian components. Three additional coefficients allow the actual core's three intrinsic Killing fields at the upper boundary. There are 258 free coefficients. This is not a divergence-free, Hamiltonian, or parity-restricted search.

The spatial coefficients are bounded by 2 and the three core corrections by 4. The core coefficients returned are $(0.0000152408884,0.0003592049580,0.551076279559)$, in the convention that the third coefficient includes the original angular vector. They do not supply a certified circle action or a common orbit period. Literal open boundary fields and the inherited spatial hard collars remain unresolved.

The complete $X,X_s,X_u,X_{ss},X_{su},X_{uu}$ are restored from the earlier working and independent archives. No old height geometry, old material-velocity LP, or old shoulder PDE is recomputed. The two projected derivatives are differentiated from the same raw field and normal. Evaluating their strain directly agrees with the displayed identity within $5.06\cdot10^{-15}$.

## Returned values

| Quantity | Working | Independent |
|---|---:|---:|
| Points | 4144 | 8195 |
| Maximum normalized half Lie derivative | .47060976512888797 | .5848972996152874 |
| Median | .40313887374667357 | .4047066260740504 |
| 90th percentile | .44321052274995426 | .4450258415546934 |
| 99th percentile | .4588682128105132 | .4755545591150235 |
| Maximum actual tangential speed | .8364965772778371 | .8366183424674281 |
| Worst radial fraction | .5967741935483871 | .07142857142857142 |
| Worst original angle | .7976840346677369 | 4.824685104364684 |
| Projection identity discrepancy | $4.62\cdot10^{-15}$ | $5.06\cdot10^{-15}$ |

The unoptimized physical base has working maximum 1.3196760926. The optimized maximum raw normal component is .630428 on the working layout and .633045 on the independent layout; only its tangential projection is used as the material velocity.

Each symmetric normalized strain matrix is tested in 8 unoriented unit directions for the linear program. Eleven active-row programs grow from 1149 to 3846 direction rows. The final polygon objective is .43896662047080126; the largest violation over **all** working direction rows is $4.7646\cdot10^{-13}$. The actual spectral norm is evaluated separately, so the smaller polygon objective is not reported as the matrix bound. The intermediate objectives and full-row violations are saved after every exchange. The solver is highs-ipm with pinned NumPy 2.3.5 and SciPy 1.16.3. No continuous spatial bound, all-time metric bound, or whole normal tube follows from these finite checks.

## Execution and complete recovery

[Run 47346004343](https://github.com/Rogerhu12/math-research-public/actions/runs/47346004343), job 145085757263, trigger `c57aa817656ce4a5303224e7a2d92a7553fabe2b`. Source `e3ddbfbb8dfeb261229c9a93fafe305dd4565199`, configuration `80cfd42f0f4a255aece8c474b5725d93f55cf553`, workflow `91e56e14667460be8f633f22c937179051130647`. Source SHA-256 `7597b355cf27d9a6db54b4d93ca7976fcafc699b4271d849754fc48f44fe0bde`, configuration SHA-256 `51b859aeb7d95062be2307781e0cc1dc7a7a4d9007f05048b3033b203ce1be65`.

Scientific time **43139631848 ns**, including operator construction and all 11 new exchange programs. Outer command time **43635223246 ns**, including imports. Summary 7839 bytes, SHA-256 `d90b1034445729341743f91e2d75668c5ec63ee8599146c384e096bd5f5eb84e`.

[Artifact 15846654146](https://github.com/Rogerhu12/math-research-public/actions/runs/47346004343/artifacts/15846654146): 100574632 bytes, SHA-256 `b36fab86b992d56fdbd4a8d89ebc2a147aaa7f4215d862ceda4cf4b4a00a4785`.

| Saved member | Bytes | SHA-256 |
|---|---:|---|
| working-physical-velocity-operator.npz | 29819653 | `29f20424401e638bb1ba3e986c1155cd9fa447a55354521b1e1d8e43750b3657` |
| independent-physical-velocity-operator.npz | 67280928 | `192cc98b7cdacbc342709f7cff06d35f27dfc8c0de3a1c90867d26912e5f07ff` |
| selected-physical-angular-field-working.npz | 1219487 | `25ee39b005443910ebc47ad342743ead5915a980576cd070de4e60707958d1df` |
| selected-physical-angular-field-independent.npz | 2509248 | `555850a50fd6b5e1ef023316263a281a605dab0797c007bc88461d45170c665c` |
| physical-velocity-exchange-10.npz | 10777 | `364c5628fdb11338427478974d8cfd0e57452c16514e65e48e4a6b3520d67b34` |

The selected field files retain the complete original spatial six jets, $x,u$, coefficients, raw $B,B_s,B_u$, projected $T,T_s,T_u$, and directly evaluated normalized strain. They provide a reproducible fixed world field for an actual shape variation. Changing that shape is a new design step; it is not refinement of an already accepted common metric. No accepted fixed-metric closed carrier has been obtained.
