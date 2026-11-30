# R395 waist with the frozen 04b6 reference

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-30. Public run 46425308577, job 141870622445, completed. The scientific tree was `9c246ab7f5bc78ffa8c13be1aca850c743776317`, workflow `e2fd6102950fa6a33b8db9b0346b0c06871c3cdb`, request `5daf4e6822591681971e0f4f6b8595295762d1b3`. The public and private pulls reached `21ab9370f1a66e8363aa74f88e1430c039689530` and `5df2ce6a07bcebc95f3b816fc29e0e0e58b2a77a`, respectively. All three rule blobs matched.

## Strict descent for a single fixed metric

On the four moving charts let $g$ consist of the exact angular Parseval means of the two squared tangent lengths of the literal 64-span, degree-55 position `04b6e22d5f6adc4ced49b4ea78287a853db51c8110b6ec6135bda37fa99bef35`. The mixed mean vanishes by reflection. On the fixed marked region use its actual induced metric. The reference NPZ had SHA-256 `9ffae45d034ec2eee66277b259a39e22caf3be4740f3eb4d462f2129c8c4a65a`. The child position at 128 spans and degree 61 had coefficients `db3b24cb6cce4ed17f6fdba837b00c665a73096cb0518b3eb7729a5820bfca7f` and NPZ `0364ef52b1b77d27bf9a25633bb3a5667b70c08bbc5b2cab4459e9fc499ad546`. These identities distinguish this solve from 796a/43e5 in R400.

For the relative spectral error $e(X)=\sup\|g^{-1/2}(I_X-g)g^{-1/2}\|$, an outward point evaluation gives $e(X_{64})>0.00004829430741075495$. The exact finite angular degree and the centered radial derivative enclosure from R398 apply on every radial segment. The adaptive consumer bisects each unpaid radial segment and checks the full angular period there. It counts the sum of exact rational radial widths across the four charts after each pass.

| Angular nodes | Radial segments checked | Segments unpaid | Total paid radial width |
| ---: | ---: | ---: | ---: |
| 384 | 4104 | 1364 | 4269/1600 |
| 512 | 2728 | 1048 | 11163/3200 |
| 768 | 2096 | 170 | 8107/2048 |
| 1024 | 340 | 0 | 4 |

The resulting closed family satisfies $0.00003528092740073727<e(X_{128})<0.00004828805768468350$. Thus the same-metric decrease exceeds $6.24972\cdot10^{-9}$. The physical phase action rotates the moving sheet and translates material angle, which preserves this complete spectral supremum. The stationary pieces have zero error. This run paid the metric of db3b. Its own continuous reach and diameter require a geometry cover of the same coefficients. The R400 geometry cover with different coefficients supplies no such transfer.

The exact CLI, source tree, input regeneration, radial partition and full consumer call are recorded in the frozen workflow. The relevant consumers are `scripts/3f95_short_waist_correlated_radial.py` and `scripts/3f95_short_waist_adaptive_correlated_rows.py`.

## Nonaxisymmetric initial metric

A separate trial fixed the complete, angle-dependent first fundamental form of db3b at phase zero. It used actual indexed phase harmonics $(\cos(kh)-1,\sin(kh))$ in the clamped Cartesian position for positive multiples of three. The target at moving angular coordinate $v$ is the full initial form at $v+h$, including its mixed component. Three time harmonics gave starting sampled peaks $(5.90342,6.50335,6.49068)\,10^{-5}$ on three validation grids. Seven gave $(5.94477,6.62494,6.49068)\,10^{-5}$. The best Newton trials on the two spaces reached respective maximum peaks $7.30662\,10^{-5}$ and $7.8945\,10^{-5}$, and both returned exactly their zero temporal correction. This run supplies no temporal descent and no $10^{-6}$ bound.

[Workflow and terminal log](https://github.com/Rogerhu12/math-research-public/actions/runs/46425308577)
