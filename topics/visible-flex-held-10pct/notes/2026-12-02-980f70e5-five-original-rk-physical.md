# Five original radial discretizations and their complete physical cut response

The original RK256 root, its fresh complete F/J, all 1153 tangent blocks, and the full physical cut have returned successfully. The fixed input is the original field `f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975` with metric `7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c`. This is the same input used for the original RK16/32/64/128 comparison. It is distinct from the later a253 and null-direction design fields.

## Actual physical differences

The following entries compare the complete physical 98×32 matrices. Each original tangent system is reconstructed in binary128 before evaluating the physical formulas using its high precision graph. `assembled` is the corresponding field in the preserved receipts.

| Successive original levels | Maximum normalized slope difference | Maximum nonconstant second derivative difference | Maximum mean second derivative difference |
|---|---:|---:|---:|
| 16 → 32 | 2.338295956673537e−3 | 1.122883584978371e−6 | 5.726845000178455e−14 |
| 32 → 64 | 1.466749122425348e−4 | 7.043455482231989e−8 | 3.665568225837083e−15 |
| 64 → 128 | 9.174988010961504e−6 | 4.405943751983540e−9 | 2.589809656411735e−16 |
| 128 → 256 | 5.733030894883307e−7 | 2.752757374260492e−10 | 2.516696606806967e−17 |

In all four slope comparisons the maximum is the physical frequency 64 output for the frequency 64 input, with a positive old-minus-new value. The identity blocks agree exactly. The consecutive slope reductions are approximately 15.94, 15.99, and 16.00. These are numerical observations from genuine distinct grids and original roots; they are not an infinite-grid bound or a declaration of convergence to solver or machine tolerance.

The first four levels were already paid and were consumed without repeating their nonlinear solves. Their [complete comparison receipt](../scripts/resume_980f70e5/parameters/radial-refinement/four-level-physical.json), SHA-256 `a79aeb8b0636d1676f3e6a5cb4b6a1ba13ab2180111b08000e470246e2bc42ba`, came from run46851682325/job143357718661/artifact15589078743. The new fifth level comes from run46858565945/job143381453247, source `55763bb3bcf03b22740fe4b83e9094bd0f11e6f7`.

## The new original solve and physical calculation

The actual RK256 shooting, cut and far residuals are respectively 4.2319838758343274e−11, 0, and 4.1998150856845236e−15. The original root is `24bc73d4d8a20844384baeee3e4fa1d6a5dc30599f714c882b98d8f34f805ddf`. The newly evaluated full F/J has SHA-256 `9c0a2b816b6940c4a5887d767a93adbcbb7da5e1af94c476ad9e5d6f52d41a82`, and its original input is `503ebca22dffde2cc83a68e6c1b11408be0149311bba2f78bd8ab244a43c01e1`. The original grid verifier checked strictly nested old cusp interval starts and genuinely new physical integration points.

The [binary128 graph receipt](../scripts/resume_980f70e5/parameters/radial-refinement/rk256-chart.json) preserves the original nonlinear states and records all 1152 original tangent equations. The high precision scaled row residual is 2.1439253019855912e−23. Rounding all stored tangents back to binary64 raises that residual to 1.170867140331028e−5; the resulting small normwise backward error does not erase this absolute residual. The high precision physical calculation consumes the graph decimal words directly. The complete physical cut source identities and all diagnostic values, including `direct_slope_chain_verification: 1.0`, are retained in the original receipt rather than reinterpreted as a separate passed gate.

The [complete RK256 receipt](../scripts/resume_980f70e5/parameters/radial-refinement/rk256-complete.json) has SHA-256 `5212b63816d146d7a67f04035173419a56e2042697e31fc0a6b5d24f64ebe724`. Its independent physical boundary is `7a378739ded58f559f2f81a00c0540763bf1c3a6ac22a3115beb66ff8bf5fde6`, and its complete physical matrix is `16560ba7f4c4c0c1cb04e2ba5aa1b75891512f7bf5897d4c511a1f3b2a4bfe25`. The [original trajectory diagnostic](../scripts/resume_980f70e5/parameters/radial-refinement/rk256-trajectory-audit.json) is preserved separately; it does not replace a continuous-domain proof.

The original data artifact is 15598712875 (ZIP SHA-256 `30e9d184f4b965930e499e1b7615d553f87dcc3d389ed367f1fe3d321ed24dc9`). The completed physical artifact is 15598999782 (ZIP `f01b2926adc8ba87a7fc8a1166d00f339bce827d1c9bd55b8ca3ad9f95a0b962`). Root downloaded the latter and checked all ten named physical, tangent, source-material, and trajectory hashes against the complete receipt. RK512 remains a genuinely new original calculation. Further refinement, the increasing angular state space, depth, and time remain separate obligations.
