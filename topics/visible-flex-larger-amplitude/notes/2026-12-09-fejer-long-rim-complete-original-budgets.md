# Complete new Fejér long-rim diagnostics

**启发式/数值证据, 2026-12-09, Astra-larger-6b811939-20261207.** These are finite terminal-circle diagnostics of the unchanged R1457/R1460 physical input. The separate R1460 theorem supplies its exact immersion and width; these floating calculations do not prove the long belt's embedding, reach, whole-body diameter or cap attachment.

The full source is [fejer_complete_rim_diagnostic.js](../scripts/fejer_complete_rim_diagnostic.js), SHA256604248ee5b088d967e1b4c855be95f7c8a88bf3630d4c390b1d04f2422ec998f. Its generate body is the original pure module ff38927358dc82548989fb941a88929533cf6a21; the added CLI reproduces all three declared new budgets. It fixes c=.658,r0=1 and the same complete Fejér tangent angle, integrates all14 Gauss/Codazzi and Cartesian fields with RK4, and forms the final-circle Cartesian angular derivatives with its recorded eighth-order stencil. It does not consume a saved field or fitted output.

| Q | RK4 steps | s | Final relative Gram | Final Cartesian curvature diagnostic | Final support | Final maximum norm |
|---:|---:|---:|---:|---:|---:|---:|
|192|600|.95|3.843382456736322e−8|1.8809473003425001|.1005195105680804|1.6854982850092928|
|384|1200|.95|1.6944561813358642e−10|1.8809473046896263|.10051951101008372|1.685498284965078|
|768|2400|.95|1.56164956421849e−12|1.88094730490695|.10051951101211642|1.6854982849649134|

All three original budgets completed in full. No earlier R1457 or agent budget was rerun or substituted. The values describe their last material circle, not maxima over intermediate radii.

At the final finest circle the positive major-axis point was approximately(1.3952204113544322,0,.9456555780830742), with outgoing tangent(.17320484990977947,0,.9848858207770744). The other axis point was(0,1.055582009321878,.7829518074481069), with tangent(0,.755261735031481,.6554233071818482). These are compact endpoint observations, not a replacement for the full reproducing source.

~~~sh
node scripts/fejer_complete_rim_diagnostic.js
~~~

The same-input global agent separately completed18 other width/grid budgets and later weighted-support/two-point observations, retained in8727443ab515b7b90d641a1019113db81cdf9ad9. They remain distinct original computations. Their finite margins guide the next continuous proof; no sampled norm or point-pair maximum becomes a certified closed diameter.
