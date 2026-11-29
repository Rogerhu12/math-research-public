# λ = 0.32, M48: verified first Jacobian and a full accepted Newton step

The closer R87 design stage returned its first nonlinear Newton assignment at `α = 1`. The maximum original Hermite/BC residual fell from 0.02142681850495526 to 0.000020559809420728214. The maximum five-point Lobatto RMS over all 1,716 intervals fell from 0.1624640423955779 to 0.0015172167960936166. The design tolerance is `2e-7`. The highest complete BVP acceptance remains λ = 0.256 at the time of this assignment.

## Verifying the complete surviving operator

The original M48 stage accepted the initial domain, with maximum absolute nodal RHS 17.182195466641055. Both original derivative pairs returned for all 1,717 nodes and 1,716 midpoints. The native CSR producer reported all 1,716 interval blocks and 193 boundary rows assembled. Its owner later returned signal 9 after 574.231804577008 seconds, with kernel maximum resident size 981228 KiB, during its native factorization. The outer record for zero elimination had not been written.

The effective row pointers in the surviving file reach 78,606,304 entries. Every effective value is finite and nonzero. A complete row-by-row expansion put all values back at their original collocation and parameter columns. The Hermite parameter block uses the sign of `-h/6` for its structural zeros. The original unpruned boundary block survives beyond the compact prefix, including the signs of its structural zeros. All three reconstructed **unpruned** arrays matched the native producer's SHA-256 hashes exactly. The verification covered every original coefficient and every column index.

| Array | Original 84,166,394 stored entries | Effective 78,606,304 nonzeros |
| --- | --- | --- |
| data | `c200ef849916410e015aeebcd54b12c9e5719c44681274c6f5613463028ef4e4` | `ba2f09ce08fb30ede510cf2caa22904b98de4e00270e0d1667505a07b368e562` |
| indices | `6f3947c8cf8c2dc50796a4eaed3e25d35f9e9e3a6a1b5d635b33ffcaeb7ca2d5` | `699d1dece2abd7f8f79c8cdd02b7e0b904fc8a7b3ac53e4311759da93136c5d1` |
| indptr | `90c097fbcbb6fd178c97dfbad47c7b6e2f8222641758d6a6b7421b2152b571f2` | `ea4a4e06f64a55fba28fb98095785662bd1a4ac07065e61da56abe668ff133f7` |

The recoverable candidate manifest is `f9f458c8-M48-lambda320-compact-verified/candidate.json`, SHA-256 `579c3ad42c3da8f47ca39740ce2a3db262c83cb7aedfc6e38f8ddc94f05b11e8`, relative to the ordinary execution root. Run `resume_f9f458c8_verify_compaction.py STAGE_COMMAND NEW_DIRECTORY` to repeat the complete comparison.

## QR, direction and first line search

All 1,715 QR pairs and the endpoint LU returned in 22.56951012299396 seconds with peak resident size 79448 KiB. The full 249,013-dimensional matrix infinity norm is 563537.1681752637, and the packed endpoint LU has SHA-256 `06e2a0958945cc20727922e2cf5e32bcaabef5ebff4a64681e2f9f0430ab73d9`. The factor directory is `f9f458c8-M48-lambda320-J1-QR`.

At the actual first-J state the complete nodal RHS matched the original bitwise. The full direction had infinity norm 8870.861383876016 and squared norm 267417795.91555393. Its SHA-256 is `3e0f86f34a7350ea5d0dfabd7964802a3887b4e6d21d1a22c55c8907ae8de6b5`. After two refinements, the normwise backward error was 1.6699852682672996e-27 and the componentwise value was 1.0. This does not establish a componentwise inverse bound.

At the full trial, the original node/midpoint and both off-midpoint domain groups passed. Its strict cost upper bound was 160450677.54933235 and the measured cost was 1136552.1295635332. This trial solve's componentwise backward error was 0.0015009163729347256 and its normwise error 9.264735349861303e-27. The worst interval moved from `[0.130625,0.13083333333333333]` to `[0.075,0.07625]`. The complete new field has SHA-256 `3231bf2965eee7da15e580727926829afa9feba1362a40ea7c6f44e37d29774a` and is stored in `f9f458c8-M48-lambda320-J1-Newton/trial-00/iterate.npz`, alongside the complete next direction for the original full-step chord iteration.
