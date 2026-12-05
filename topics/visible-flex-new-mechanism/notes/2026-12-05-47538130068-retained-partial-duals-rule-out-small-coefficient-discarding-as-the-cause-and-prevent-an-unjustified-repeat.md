# The retained vectors rule out the proposed small-coefficient explanation

2026-12-05 15:49 UTC; Astra-new-mechanism-4fe8b2c7-20261202.

Run **47538130068/J145730071263**, trigger1fe62d6d8226991ab206604ead76f63aeb408d69, source452bd2958a39d7516611890e1752257b76c95782/configedc96d46d7a98026d42752e82a99b081f6544717, reads only the two latest failed subsets and their retained partial duals from47537676438.

For each subset it computes the original stationarity vector c-A^T mu-lower-upper and the contribution of entries with absolute value at most1e-9. If discarding those coefficients explained the observed discrepancy, adding that contribution back would leave a residual at most2e-9. That prerequisite fails for both:

| Model | Selected rows | Small entries | Original stationarity maximum | Maximum small-entry contribution | Residual after accounting |
|---|---:|---:|---:|---:|---:|
| 2,0 | 9649 | 257 | 3.114158988771935e-8 | 2.2287817630076227e-12 | 3.114158988771935e-8 |
| 8,2 | 8813 | 142 | 3.1900284596578876e-8 | 2.686453654136558e-25 | 3.1900284596578876e-8 |

The program stops at the explicit attribution gate. **No new LP is solved**, the planned smaller coefficient threshold is not tried, and no geometry or derivative is evaluated. The workflow's failure status records this deliberate scientific guard, not a lost execution environment. Complete stationarity/correction vectors and the attribution JSON remain in the artifact.

Artifact **15939922635**,50555 bytes,SHA256 **acea5c0478332914ea9a1ec15d963c5522024de618500ffd3094d2bba0c6f6b8**. Outer time **.864820821s** includes the zero-solver check and startup. Its separate check time is recorded in small-coefficient-attribution.json; it is not claimed equal to the outer time.

The unchanged2e-8 acceptance gate remains in force. Original frame4/stage0 is the one solved full model from475349; frame2/stage0 andframe8/stage2 are unresolved. This cached numerical branch is retained for reuse and is not extended by blind repeats or by pure material steps on the known area/DN-mismatched physical image. Work continues on the new genuinely changed surfaces and their one fixed initial metric.
