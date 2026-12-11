# R2225. Three adaptive spline fits at twenty times of the fixed fine sphere

Three nonuniform spatial refinements of the pinned R2142 time movie were fitted against the same R2138 initial metric at 20 common physical times. On a separate common grid the maximum relative Gram error was $2.8810\cdot10^{-9}$, $1.9700\cdot10^{-9}$ and $1.8027\cdot10^{-9}$ respectively. The common uncorrected worst phase was approximately $2.5929\cdot10^{-9}$. At the finest level all nineteen nonzero-time reports have a smaller independently measured error than their corresponding uncorrected frame. The largest sampled absolute principal curvature on each level was below 3.01014. The coarsest maximum exceeds the uncorrected maximum. All three corrected maxima occur at the common early time $.015225383132953851$.

Use the three immutable binary bases and actual interpolating words of R2151. Apply the prescribed unique exact-Hermite shoulder repair to each basis column, rounding the six resulting low coefficients for the numerical evaluation. Retain the original physical initial section and both physical absolute principal curvatures for the guard. Compute marginal strain scores of the uncorrected family at nine common times. An axis' score is the sum of fifth powers of normalized strain levels followed by taking the transverse spatial maximum, smoothing and a positive density floor. Begin with 26 shoulder, 16 disk, and 12 quarter-angle intervals. Bisect the interval of largest remaining density mass at its weighted median until the target counts are reached. Targets $(46,30,22)$, $(68,46,33)$, and $(92,62,45)$ give nested knot spaces for a fixed score table. Roundoff may move independently reconstructed knots slightly between runners. The archived knots specify each actual fitted chart.

The quintic bases retain the two material joins, reflection symmetries and regular disk pole conditions of R2205. For each nonzero snapshot run two linearly regularized spectral strain fits, using an ADMM iteration with a factored normal matrix and reevaluating the nonlinear Gram matrices of the candidate positions. Keep the linear waist marker fixed and test both principal curvatures on the fitting grid against 3.015 before accepting a step. The held-out grid uses 241, 155 and 173 shifted interior marks in the two radial axes and fundamental angle, in addition to the ends of each interval. The 20 times comprise the 17 cosine nodes of order 16 and three high-strain times of R2205. The actual stored selections are spatial position coefficients at snapshots. Continuous-time performance, full-domain curvature and decay toward zero with further refinement remain open.

Restore [the four source fragments](../notes/r2225-187.json) and R2217's pinned body and basis archives by the workflow. Run adaptive.py with level and slot each equal to 0, 1, or 2. In Actions run 48875200826 the following nine archives carry the spatial knots, time labels, actual fit coefficients and JSON traces. Uncorrected numerical peaks at the same early time ranged from $.0025928866$ to $.0025929145$ ppm across runners. The table reports archive-specific coefficient words; it does not identify floating evaluator results from different CPUs bit for bit.

| Level | Slot | Artifact | Coefficient NPZ SHA-256 |
|---|---|---|---|
| 0 | 0 | 16567809624 | 9074aaf75ea0edcb6dc69f5d246382764e666534c6c5df1763d8dc54c014331b |
| 0 | 1 | 16569632062 | eb2ded354492e54f115eff768e539789fc3b9bf23f28eab6737783892d4b527b |
| 0 | 2 | 16568498227 | 5462dc7824661cb7259f87974ff0c7d8c5a15a02e6b390b9eb2ee4f1566d5993 |
| 1 | 0 | 16568638285 | 721ac138a9ee684c126f454a75fe05fe3b884dddbf018b2ba249403b6c8ab620 |
| 1 | 1 | 16570170431 | 5c24a319527cc8f68b06b5eac7d9f2ffc86b5719ebe0ebf78e59a3aa7ab629a1 |
| 1 | 2 | 16569483990 | ecd63bbe111fa12145e3284a108445469be15846bfde8a5a80f33f78eabdc5c2 |
| 2 | 0 | 16568488684 | 54311297904c1b30af5d4abd5e0f785e52b7f51fad92b5ee01044145abec95b9 |
| 2 | 1 | 16569174802 | c925b841a70a68025273d63545789c65f3bda4d36d3dfa364f6126983796c975 |
| 2 | 2 | 16569557632 | 2fef53458b138c36dca0d749848d5dc34c0c4993d6296c3efd451d6e835321e4 |
