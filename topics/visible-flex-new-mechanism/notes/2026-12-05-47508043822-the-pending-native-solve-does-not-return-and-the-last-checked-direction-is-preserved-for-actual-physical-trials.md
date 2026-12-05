# The pending frozen-metric solve did not return before the terminal deadline; the last checked direction and all paid fields remain available

Run [47508043822](https://github.com/Rogerhu12/math-research-public/actions/runs/47508043822), job **145636713813**, restored the unique unfinished model 00-06 from the actual 47499051756 artifact. It restored all nine forward fields and 6,804 scalar responses at the unchanged 47496814885 evaluation 5, with fixed-metric peak **.426040513009466**. No new forward, adjoint or coordinate-column equation was completed. The old ten completed models and the later six completed models were not solved again.

The last completed direction, model 00-05, was independently checked against its original saved quadratic. Its maximum original primal violation was **3.056582764671134e-15**, hard violation **1.3322676295501878e-15**, relative stationarity residual **3.3363961314188984e-13**, complementarity residual **1.273613821449412e-15**, and dual nonnegativity error **0**. The retained response matrix differences were zero, with maximum response-equation residual **2.9126399000059554e-16**.

The pending model contains **1,657 hard** and **308 metric** rows, with requested uniform error **.3834364617085194**. Its initial direction is exactly the last checked direction. File records are:

| File | Bytes | SHA-256 |
|---|---:|---|
| uniform-master-00-06.npz | 1456411 | 6e45f53aabf774a14f907f2af09b27aec31f31acfdce5a5ca566602f83d40349 |
| uniform-direction-00-exchange-05.npz | 3577 | 74edbbf84f4b945d635fcb5cfa91f3619d06ead40887894a287e3eed0c1da292 |
| uniform-master-00-05.npz | 1245693 | 333d3d3fce05fab46ad7eb7c954c0ffb4946b7d62719203ae5678cb10144adaa |
| uniform-master-00-05.txt | 114818 | dbd8f7207ae41dd88f1a32b2954d87a7dfa8e2ee2652dd1134f2f939bfaa008f |

The last scientific console record was emitted at **10:11:41.8358553 UTC**. The terminal killed the scientific step at **10:41:44.6618242 UTC** after its **30-minute step limit**. The planned Python 120-second per-model signal and outer deadline did not produce a returned exception or a final scientific receipt. A native call can delay Python signal handling; the log does not identify its exact internal location. The record therefore does not assign a fabricated solver runtime, solver residual, accepted quadratic or physical step. Neither a new quadratic completion nor a physical-amplitude result was logged.

The unconditional artifact upload preserved **500 files**. Archive **15928517020**, **167,207,737 bytes**, SHA-256 **ad5b12c59871847a5696263fc0d5dd0904b89b22f8d493b90a2797d47fbd0a8b**. The current complete worlds, response data and copied original matrices remain recoverable.

The next continuation bypasses this stalled pending numerical call. It takes the already checked 00-05 direction directly to the originally registered finite physical amplitudes, retains its actual unseparated metric rows, and applies every original geometry, coordinate and fixed-reference gate. This was the stated fallback in the registered bounded continuation, which could not be reached while the native call remained in progress. Passing those physical gates will not be called completion of the pending affine separation. No completed model, equation or old physical trial is repeated.

Source blob **7e48a8813a29544409c8f8fff755e1d4a9495f5d**, trigger **80d56a2fe805d1e4fc7ce5c613088094e4a46125**. [Registered bounded continuation](../computations/registered-bounded-resumption-of-the-retained-pending-frozen-metric-quadratic-20261205.json).
