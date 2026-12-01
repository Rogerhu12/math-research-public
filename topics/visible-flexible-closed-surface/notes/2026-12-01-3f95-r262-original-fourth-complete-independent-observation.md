# Complete independent observation of the original R262 fourth field

The local replay finished all 285 blocks of the independent before-and-after observer. It evaluated both complete fields on 6,818 radial rows and 1,536 angular positions per row. The before field was the authentic third archive `6aafee941eefdada991efa93316f89f9ddbdcd57f05c8bf33a51d19fe74e3d61`. The fourth archive was `5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8`. The observer used the immutable common physical background in each block and independently added each of the two position fields. The block boundaries, material coordinates and angular order agree with the original observer.

| Quantity | Observed value |
| --- | ---: |
| Independent peak before the fourth update | $6.072528479124516\times 10^{-10}$ |
| Independent peak after the update | $5.438487573019811\times 10^{-10}$ |
| Final weighted energy | $2.8103873339483024\times 10^{-21}$ |
| Final peak indices, radial and angular | 2623 and 1157 |
| Observed maximum absolute principal curvature | 6.428917515311991 |
| Observed minimum support | 0.8178848938021277 |

The unmodified stage-four normal solve used regularization $10^{-13}$ and accepted the full step after all 244 nonlinear training batches. The direction digest was `2766a29a6f32d78e82e8017b4329e264d3d659672737c32d0d73494410325f6f`. Its training maximum was $5.376994763128501\times 10^{-10}$. The completed independent result has SHA-256 `c6ba76b69dac019297d831a372836aaeddc5b024b6ae673eb9b9323704cabcb2`.

The exact local recovery loads the original 25 inputs and runs the four stages in `replay_plain_original.py --through 4`. The paired observer obtains its physical terms and controls from those original stage records. Its resume path `single_original_g12_observation_resume.py` retains each authenticated before/after row. Both accumulators must reach the 6,818th row before the fourth result is written. Public Actions run 46525913985, job 142226935790, independently recovered all four original field digests and all three original mesh digests. The original fourth field carries the prior continuous strain upper bound $9903518366085737341/4951760157141521099596496896<2\times10^{-9}$. Its historical reach-to-diameter ratio is below the current $0.1$ requirement. The [original four-file delivery](2026-12-01-3f95-r262-original-four-file-delivery.md) records the authentic coefficient archive and mesh identities.
