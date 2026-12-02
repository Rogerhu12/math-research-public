# Two original high angular residual-continuation branches turn back

Run 46888132424 of commit `2121153e791d56f68cb9bacc471107961d00906b` continued the two actual fixed-metric annular partials with an added scalar arclength equation. Both jobs stopped at the declared exit for an accepted negative residual parameter with negative secant parameter derivative. The genuine augmented solve passed the earlier small fixed-parameter steps, traced positive-domain states around the turn and crossed zero in the reverse direction. A unit solve was not reached.

| genuine run | M40 | M48 |
|---|---:|---:|
| cloud job | 143484614027 | 143484613567 |
| cloud artifact | 15611780374 | 15610507253 |
| paid starting parameter | .32327447143554694 | .02480370556640625 |
| initial unit tangent $d\tau/ds$ | .6418568041 | .4316276439 |
| arclength attempts / accepted | 35 / 28 | 19 / 14 |
| maximum among new accepted parameter samples | .3232945084425315 | .024803418395253476 |
| penultimate accepted parameter | .009042178184094835 | .00660583770684402 |
| last accepted parameter | −.035948218306921687 | −.0008293911808270209 |
| normalized last secant $d\tau/ds$ | −.9997851644 | −.9991727682 |
| largest accepted archived offset residual | $4.248\,10^{-10}$ | $2.701\,10^{-10}$ |
| least accepted positive-domain diagnostic $D$ | .9936173010 | .9936173010 |

The original cloud base field, actual native physical cut, independent original native completion, paid starting state, and full saved last state/tangent are bound in `true-angular-verified-folds.json`. The continuous half-width or the exact maximum of either mathematical branch is undetermined from the accepted samples.

The independent replay derives the normalized native slope Jacobian from the complete high-order physical response with the production formula $J=\mathrm{binary64}(\mathrm{longdouble}(.295)\,[J_{\text{mean slope}};J_{\text{nonzero slopes}}])$. The final M40/M48 source angular blocks use all 158,274 and 189,538 original node/midpoint/endpoint rows, respectively. In addition to the last saved state $X_1$ at $\tau_1$, the prior accepted state can be reconstructed to working precision from the last normalized secant $(q,\eta)$ and the archive's previous $\tau_0$,
\[
 X_0=X_1-\frac{\tau_1-\tau_0}{\eta}\,q.
\]
The independently recomputed original residual at its actual offset has max norms $3.308\,10^{-11}$ and $4.360\,10^{-11}$ at those prior states, then $1.866\,10^{-11}$ and $5.883\,10^{-11}$ at the final states. Both independently reconstructed source arrays reproduce their original cloud SHA-256 exactly. M40 reproduces `3752a56ca08c82352de738d07f4b90acfcaae6e5bec0f6f014900925af696284` with NumPy 2.3.5, SciPy 1.17.0, OpenBLAS 0.3.30 in Haswell mode and NumPy AVX512 dispatch disabled (`AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR`). M48 reproduces `55570909fdd5517c50f2c5e7673788535202fb709553eb6e8f11e0fbb001a950` with the same releases, SkylakeX OpenBLAS and the default NumPy CPU dispatch. Each worker uses one OpenBLAS/OMP thread and asserts the cloud digest before evaluating either accepted state. The previous default-dispatch M40 replay digest `69c59f3b…` is preserved separately.

At zero, the last secant predicts $X_1-(\tau_1/\eta)q$. Its offset residuals are $8.584\,10^{-6}$ and $5.926\,10^{-7}$, above the $2\,10^{-9}$ root tolerance. It is a reproducible predictor on the returning side. The two accepted points straddling zero carry the stated all-row residuals.

Archive SHA-256 values `a80de0f58e0f9aad998f1d1c151aaa4e593da18c13f72235df8d35be13dd22ea` and `781c6bdc9c89dcc67bb00a2fd8b99b648f4a8fb86ff184a8c368f32c3d3324c3`. Verification source `scripts/resume_a1252693/geometry/fixed_native_angular_fold_replay.py` SHA-256 `d6b55112d128206d9896c37d355aa36d7781a1c126b1c184032526f517d2a1ed`; small receipt `true-angular-verified-folds.json` SHA-256 `1bb72027dfd289c1f12587ada84ddf4476aa2b618dd7044c385ecc50950bbf53`.

The root independently reran the complete stated replay from the original downloaded artifacts and reproduced the small receipt byte for byte.
