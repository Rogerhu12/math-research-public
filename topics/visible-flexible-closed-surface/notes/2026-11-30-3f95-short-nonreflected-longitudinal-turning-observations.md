# Three genuine fixed-transverse-metric position solves and the two accepted 350-control fields

All three calculations use the original R407 48-phase metric and start from the R412 non-reflected physical position. The coordinate $X$ is perturbed directly and the transverse position is reintegrated at every trial, solving the horizontal closing moment with $L=(g_{yy}-X_y^2)^{1/2}$. Thus $G$ is preserved by construction on each position where the positive closure branch exists. The counts below refer to real nonlinear material evaluations. Continuous estimates of the child's spectral supremum and normal tube remain separate. R412's complete geometric certificate applies to the common original parent.

| Run and job | Actual physical input and search | Outcome |
|---|---|---|
| 46448950822 / 141953876347 | 175 longitudinal Cartesian controls, source `a9c6d159cb2040170cd30a16b5457124602e99a0` | Three accepted on two selecting meshes. The untouched $77\times144\times23$ observation increased from $9.606896\,10^{-7}$ to $9.844112\,10^{-7}$. |
| 46450959298 / 141961064186 | The same 175 longitudinal controls with 24 exchanges of signed Rayleigh supports, source `494051c6209b1ed63a14250f1f0ffa453d482415` | No accepted position. The whole affine trial crossed fresh directions, and the zero control was kept. The unchanged fourth-grid peak was $9.649440\,10^{-7}$. |
| 46452913193 / 141967979366 | 175 longitudinal and 175 transverse turning controls, five time slots including $\cos t,\sin t$; source `28c581ad732952db8373d7c215ffb892602b7d3f` | Two accepted physical positions. The independently observed $117\times185\times33$ peak fell from $9.6281514993\,10^{-7}$ to $9.5741408163\,10^{-7}$ on the measured $x\ge0$ material half. |

In the final run, the two analytic control derivatives at a genuine nonzero parent differed from bilateral differences by $8.33\,10^{-14}$ and $5.56\,10^{-14}$, against true signals $4.9976\,10^{-7}$ and $8.5984\,10^{-8}$. Two exchange steps were accepted at scale $1/2$. The third step yielded no new accepted field. The first control SHA-256 is `db04041ae650a76a93e07ba6dea4dcf6ab6580a0544df387bf6e8537285f660a`, and the final control SHA-256 is `243d30a112413d0835645324d7996f837db00790d3d536264dde1c75fc1c0224`.

| Material mesh | R412 parent | Final real positive-half observation |
|---|---:|---:|
| $47\times101\times14$ | $9.6252869405\,10^{-7}$ | $9.4908731865\,10^{-7}$ |
| $67\times118\times17$ | $9.6379948804\,10^{-7}$ | $9.4873020983\,10^{-7}$ |
| $87\times144\times23$ | $9.6072492960\,10^{-7}$ | $9.5309387540\,10^{-7}$ |
| $117\times185\times33$, independent | $9.6281514993\,10^{-7}$ | $9.5741408163\,10^{-7}$ |

The sampled principal-curvature maximum for the parent and selected field on the last mesh was $8.9271511271$; the transverse metric discrepancy was below $1.78\,10^{-15}$. The original run placed both *types* of control in an odd longitudinal basis. Its positive-half observations therefore do not imply identical observations for its original negative half. A separately defined physical extension in commit `9ee1dd2493aebd8a026daf74e757027a8ef0e7ee` takes the turning controls even in $x$ and keeps the first-coordinate controls odd. The true positions, ground metric, first derivatives and second derivatives at $x>0$ agree between these two definitions, and the new negative half is obtained by the actual Cartesian reflection. All perturbations vanish on a neighborhood of $x=0$. The scalar list and array hashes identify the controls, while the physical evaluator commit distinguishes the two whole fields.

Run the following commands in the public topic's scripts directory. The small replay program reads the original complete stdout control list, validates the order of both accepted states, the little-endian $2\times 7\times5\times5$ coefficient bytes and the measured final identity, then directly checks the separately defined signed position. It avoids solving the optimizer again to recover the controls.

~~~sh
gh run view 46452913193 --repo Rogerhu12/math-research-public --job 141967979366 --log > /tmp/unequal-joint-141967979366.log
python 3f95_short_unequal_replay_coupled_243d.py /tmp/unequal-joint-141967979366.log
~~~

The original coupled workflow was `b1ccaf649ef3f06605b26f44910aa27261e80428` and its request was `666a073c39e273c5a3d5e63b0859fe15b834b452`. The incoming R412 directed normal-tube calculation also ran to completion in that job.

## Two independent transverse closure moments on the whole width

The held rectangle is registered by its measured center and tangent. The angle is free at the material line $y=0$. Two real implicit scalars impose both end displacement components. The target is still the original R407 48-phase tensor. The source used by run [46455523716](https://github.com/Rogerhu12/math-research-public/actions/runs/46455523716) is `9366cece42cd4daa684cefc4dbd95cb9b930156f`. Its held and derivative fixture and its separate position fit both succeeded. The earlier run 46454697268 completed the derivative fixture but caught a mismatched quadrature shape before its position fit. Rebuilding the frozen tensor on the actual second quadrature fixes that shape.

On three selection grids of sizes $47\times101\times14$, $67\times118\times17$ and $87\times144\times23$, the starting peaks were $9.6252869404,9.6379948803,9.6072492960$ in units of $10^{-7}$. Three steps of lengths $.75,1,.5$ gave $9.3244637307,9.2531739120,9.2127330441$ in those units. Job 141977332735 printed every accepted raw little-endian binary64 control hash. The three in order are

- `3b0575fe75875d54e0f1d8bfbf1a4364a3a7f2da9e2bfa98fc24ecc76dd3de22`
- `ef2817e6f4e7ad6006e30f4bebc392b3c969e74af2f9e5556b484b466949fd58`
- `991df8f3796992e0ca5a99f83c05f250ba52fbe7c4f7605f45cbcb2392be5913`

The independently evaluated $117\times185\times33$ peak changed from $9.62815149923263\cdot10^{-7}$ to $9.453810683617042\cdot10^{-7}$. The latter occurs at $(x,y,t)=(.3733333333333333,.000069258,\pi)$. Its measured maximum absolute principal curvature is $9.020276811344656$, and its transverse Gram discrepancy is at most $1.78\cdot10^{-15}$ on this grid. The source prints the complete final control in the independent observation row. These are finite-grid observations. The independent replay of an earlier field from a different job failed at the log fetch before touching its coefficients. The GitHub CLI explicitly requested permission to redirect ANSI escape sequences to the temporary log file. The new two-moment computation did not read those old controls.
