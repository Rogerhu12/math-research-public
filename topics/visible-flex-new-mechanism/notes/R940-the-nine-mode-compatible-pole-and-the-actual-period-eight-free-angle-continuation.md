# Two distinct Cartesian continuations with complete registered spectra

**Numerical evidence.** Both runs use actual Cartesian cap positions. They have different material fields and different targets.

## Full common tensor and compatible polar Hessian

The [script](https://github.com/Rogerhu12/math-research-public/blob/913016dfff21d954c5d9654557a981702ac1c06a/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/913016dfff21d954c5d9654557a981702ac1c06a/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48744797836 returned 40 accepted steps. Archive 16503394367 has SHA-256 a7817b5c7cae935fb5c6b30f1d130eddecd365d4d5940701f06dcc50ac2c35b5.

| Output | Independent clocks | Max spectral error | Max focal ratio | Initial radius | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| compatible-pole-0.npz | 17 | 0.028063232 | 1.067999202 | 1.490284293 | 1363bd8ba60acf4264cb7827cd13a4a281cb72e6adbfaf0106bef6c822ad039a |
| compatible-pole-1.npz | 17 | 0.028732760 | 1.040805138 | 1.490849546 | 0de7255683ae7019766e5246948f0bb60503388777f672ef4d627864ff91111d |


The [preceding corrected physical run](./R940-the-first-physical-pole-family-and-the-corrected-mixed-coefficient.md) had an independent peak near .041675. Its four-mode comparison was embedded exactly in the nine-mode comparison. Physical mixed coefficients still carry the full factor of two. The signed Hessian transformation fixes the prescribed Gaussian curvature $-.2$ at the pole. Despite lower sampled strain, both stages miss the focal target. The second stage has the smaller focal excess. Its tensor was allowed to vary during search.

## Direct angle on the implicit Cartesian area branch

The [script](https://github.com/Rogerhu12/math-research-public/blob/ad20dcb4c95d4cb29faf9f573f7b6a2a207d2fa2/topics/visible-flex-new-mechanism/scripts/r940_free_the_true_cartesian_material_angle_in_its_own_arclength_frame_and_price_all_relative_gram_components.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ad20dcb4c95d4cb29faf9f573f7b6a2a207d2fa2/topics/visible-flex-new-mechanism/computations/20261211-direct-registered-material-angle-of-the-actual-cartesian-cap.json) in run 48749817160 returned 34 accepted steps. Archive 16506086048 has SHA-256 437cf658e437a3dec42af889746337c7683d228f88a29da34a9ad2af707cfc6d.

| Output | Independent clocks | Max spectral error | Max focal ratio | Initial radius | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| cart-angle-0.npz | 9 | 1.806595415 | 1.450229328 | 1.495724537 | f0da3611e710318cc33bc7b30c6faeb5587736b7ea33c778500d85c5879a04c3 |
| cart-angle-1.npz | 9 | 1.007348837 | 1.214743668 | 1.494372750 | a076f7bdcce27ba4d554c5c2ad65f5093a7d0773696f7ce374da71ca64eea31e |


The physical input is the [returned Cartesian curl branch](./R940-two-actual-cartesian-implicit-integral-continuations-and-the-material-angle-successor.md). The angle lives on its own period-eight material coordinate and its sine correction has clamped waist jets. The second stage's largest error at time zero occurs at $(.0025322,.15690104166666666)$ in the saved chart. Although the error decreased relative to the first stage, the independent relative spectrum and the physical shape both fail. Neither run is a whole-time certificate.

## Real second-stage continuation with the same signed polar determinant

The [next pole solve](https://github.com/Rogerhu12/math-research-public/blob/8166a7dc2f78ea7fa4e6b18a8c245d69175ff6e6/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8166a7dc2f78ea7fa4e6b18a8c245d69175ff6e6/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48757948309 retained the nonzero mixed coefficient with factor two, added missed physical extrema and priced the two generalized eigenvalues. Both 17-clock Cartesian checks of the Hessian at the new accepted fields gave determinant discrepancy below $4.17\,10^{-16}$ from $-.2$. This does not imply a small metric error elsewhere.

The two stages accepted 20 and 27 steps. Over the 17 independent test clocks, maximum relative errors were .03612816 and .03175216, the corresponding maximum focal ratios were 1.104972 and 1.097574 and initial enclosing radii 1.48362779 and 1.48557441. The final metric peak is at $t=0$ and meridian parameter .082716. Neither returned field beats the earlier best complete relative error. In particular the extra inspected shoulder sites alone did not preserve the tube inequality or provide monotone spectral improvement.

Archive 16513740436 SHA-256 d6362c365d83a5fc0e1ac7c0063267165cf2da8cc1447ddbdd39ab30263dc7be, `compatible-pole-0.npz` and `compatible-pole-1.npz` SHA-256 2d7b7201ed6b459cc0575c47fc92af25aae3a4c12a993c87ffef431289705519 and 3f74b1bf19dc608433ecd853065c637d4c447a86cff88e751c7b32b8aafd1221.

## One free signed Gaussian curvature for the physical and common polar jets

The [signed continuation](https://github.com/Rogerhu12/math-research-public/blob/0aa21394c1b672ae9874bfc34b9890105891f0c5/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0aa21394c1b672ae9874bfc34b9890105891f0c5/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48768207651 resumes the actual negative-determinant field at $K=-.2$. The positive eigenvalue is $\lambda=\exp(\eta)$ and the other is $K/\lambda$. Rotate this diagonal matrix by the actual cubic angle. The stored mixed quadratic coefficient is twice the matrix entry. This chart allows $K$ to pass through zero without changing the sign convention or dropping the polar compatibility constraint.

For $r=1-y$ the correction to the first reference component is
$$
 -(K-K_{\rm base})L^2 r^2 y^3\exp(-48r)/3,
 \qquad K_{\rm base}=-17.644230670712933
$$
in the code's normalized frame. A single common column enters this term and all four physical polar control blocks. The full cost derivative in this column at input was 1795.231628 with relative centered difference error below $3.8\cdot10^{-9}$ at step $10^{-5}$. The physical jet checks on 17 clocks at input and after each stage have maximum determinant discrepancy below $4.8\cdot10^{-16}$.

| cumulative accepted steps | shared $K$ | peak relative spectrum | focal | initial radius | minimum target determinant |
|---|---:|---:|---:|---:|---:|
| 26 | −.16845423 | .04423512 | 1.069039 | 1.483599 | .78866 |
| 60 | −.11407731 | .02812276 | 1.023513 | 1.483784 | .79790 |

The independent 17-clock recheck gives the last spectral maximum at $(t,y,x)=(0,.0039306,.4609375)$ close to the waist. The largest focal ratio is instead at $(1,.917521,1.837890625)$. The maximum mirror ratio is .916823 and the minimum sampled area factor .88534. The fit has not crossed $K=0$. The focal overshoot and the large registered metric error remain. These calculations provide no all-time tube certificate.

Archive 16517860398 SHA-256 ce95c0e4e95afe74067dd4bbe7986c310ed9dbabb0ebda576fff73836b24ed31. `compatible-pole-0.npz` and `compatible-pole-1.npz` SHA-256 52085ec8833f53ab91d28fe596662b091ab28e14b7f79152566c6aa18c4a2ed2 and f1d270eefd4bc349afac1a033cc16673cbd1be66cbd4461619ad90496e36967d.

## Two derivatives of the physical fields under three knot insertions

The [prolonged physical disk](https://github.com/Rogerhu12/math-research-public/blob/f6ce46f1cde7b6e1338722dd7165a41700cc95b3/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f6ce46f1cde7b6e1338722dd7165a41700cc95b3/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48776484365 continue the signed determinant and all three metric components together. The radial basis gains .0051, .022 and .915. The profile basis dimension rises from ten to thirteen. The comparison field goes from nine to eleven Fourier modes with both signs of the nonzero frequencies. Its old values agree after coefficient insertion at the tested points to floating-point zero. The relative errors for the position basis through two derivatives are below $6.7\cdot10^{-16}$. The polar Hessian determinant discrepancies over all three checks are below $4.45\cdot10^{-16}$. Centered differencing in the shared polar curvature at step $10^{-6}$ gives relative cost derivative error $3.55\cdot10^{-9}$.

| updates | shared polar curvature | peak spectrum | peak focal | initial enclosing radius | min comparison determinant |
|---|---:|---:|---:|---:|---:|
| 32 | −.12367959 | .03805842 | 1.185950 | 1.484557 | .796180 |
| 84 | −.15133487 | .02890586 | 1.049072 | 1.485449 | .795669 |

The verification grid has 17 clocks. The final peak spectrum is at $(t,y,x)=(0,.302373,.0888671875)$, and the focal ratio at $(0,.987445,.2705078125)$. Thus the actual new branch has not improved on the previous 60-step field in either independent peak. The first stage has a large discrepancy between its training and testing clocks. This motivates freeing time controls and retaining the literal waist between lattice shifts. The sampled determinant and initial radius do not furnish a continuum proof.

Archive 16527104316 SHA-256 fb7847eed5ee9952b5dca491a7513d5579fda92a7d2bed3e0adbc022e09ca725. `compatible-pole-0.npz` SHA-256 34123e88a3b8f8546b963603dce129f9ea293299aecea72c9b9d26ea39568faa, `compatible-pole-1.npz` SHA-256 af01f1dca3526d17cfa41bc3266910977f4181431f6f0ff662e49fdd52950a7e.

## Literal fractional clocks and the anisotropic normal support

In [the time extension](https://github.com/Rogerhu12/math-research-public/blob/b805cdefbb65725c2e0f6bf583332678a392674f/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b805cdefbb65725c2e0f6bf583332678a392674f/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48799029931 the continuous physical phase is used before folding to the axial seed. Fractional lattice shifts apply complex phase factors to the Fourier expansion. The literal analytic waist and its first two derivatives at the same unrounded time supply the difference from the filtered extension near the boundary. The new cubic spline controls at $0,.17,.347,.642,.827,1$ reproduce the initial global cubic through two time derivatives with absolute differences below $6.76\cdot10^{-14}$. At $t=\sqrt{.2}$ the exact waist two-jet test has discrepancy $5.33\cdot10^{-15}$. The three 25-clock pole tests have determinant errors below $5.56\cdot10^{-16}$. The directional cost derivative in the shared polar curvature at step $10^{-6}$ has relative error $1.03\cdot10^{-9}$.

Using [weighted support](../results/R940-positive-weighted-support-of-the-inner-offset-gives-a-full-tube-even-with-saddle-poles.md) with vertical coefficient .24 gives the following actual samples at $R=.2982$. The plain support column uses coefficient one. Both columns use the inner offset.

| updates | independent grid including controls | peak spectrum | focal ratio | weighted minimum | plain minimum |
|---|---:|---:|---:|---:|---:|
| input | 23 | .02890586 | 1.049072 | .133316 | −.280089 |
| 21 | 24 | .03022410 | 1.299016 | .130721 | −.279671 |
| 56 | 32 | .03128891 | 1.163728 | .133260 | −.281317 |

At the last field the sampled joint weight interval contains $[.015849,.486963]$. This removes an actual failure of the ordinary support criterion. The focal peak is at $(5/27,.990715,3.7978515625)$ and the spectrum peak at $(4/27,.97261,3.478515625)$. Both requirements fail. The polar determinant is −.1485596, the sampled initial radius 1.485132. The separate continuous phase and weighted support changes are useful in the canonical chart calculations even though this direct branch has regressed.

Archive 16535686340 SHA-256 ebd93401efd28de6f1fe9206e5b414991f2810c28607aaa79a21d952f0ef03b0. `compatible-pole-0.npz` SHA-256 d55e93151a681e42a7a7bb8545d18e7e8d39275cad651a8182b6cdc7242a2df1, `compatible-pole-1.npz` SHA-256 9a208d8323c7d6d87eb29043804bf7b7d7f1b3c88fed982b11abc920540783e5.
