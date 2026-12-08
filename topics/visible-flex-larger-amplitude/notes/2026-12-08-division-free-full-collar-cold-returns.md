# Three cold stages of the signed spherical-cap and collar problem

Reproduction uses the seven files under `computations/reverse_6b811939/mirror_full_collar` at commit `2dbffd8b2911336f64c5f5554dc185358672a174`. Run `node mirror_cold.js .045` in that directory. The two length controls, the six mixed cap modes, the remaining waist modes, and the three tensor fields throughout the shoulder are solved together. The chosen waist inputs are the cosine coefficients of angular normal curvature at frequencies 2 and 4. The three amplitudes are (.012,.0072), (.025,.015), (.045,.027). The cap is a regular disk with a positive constant-curvature metric with pole regularity and the whole collar uses the signed Gauss equation without dividing by the hoop or mean curvature.

The angular Fourier order is six. Each of the eight smooth radial intervals uses seven Hermite–Simpson steps, with the tensor fields evaluated at endpoints and midpoints. The radial background uses 2048 RK4 steps. The cap has 12 radial spin intervals. Newton's iteration budget is 22, the length derivative increment is 0.000005, and Gauss projection uses 40 equally spaced angles (`6*J+4`). The interval signs, smoothing widths, initial lengths, and initial purely resonant length corrections are literal in the sources. The independent Cartesian audit uses 128 full angles and 144 radial cap steps. It evaluates the induced metric and generalized principal curvatures from the actual world derivatives. Shoulder defect includes all Gauss frequencies sampled on the independent angular grid.

The actual cold sequence returned the following independent finite diagnostics. Each row re-solves two meridian lengths and therefore has its own complete g; these are continuation designs, not a fixed-g refinement.

| Waist n2 / n4 | Actual full-world Gram max | Full sampled Gauss defect | Sampled C D | Formal full-latitude quarter/D | Waist height spread / tangent tilt |
|---|---:|---:|---:|---:|---|
|.012 / .0072|3.7283944104e-7|2.3417859207e-8|8.02426784369|.00404894699984|9.60272e-8 / 1.84324e-7|
|.025 / .015|9.5373905595e-7|2.1508075179e-6|8.08565503466|.00844084163017|1.95114e-7 / 3.84574e-7|
|.045 / .027|1.5759053427e-5|1.2697745719e-4|8.35438688166|.0152087615077|3.76558e-7 / 1.06510e-6|

The finite bordered residuals are4.90406e-15,1.39510e-11,5.15506e-15. Their smallness does not bound omitted Gauss modes or the actual reflected seam. The smallest input has actual cap Gram4.07299e-10, and the largest4.36882e-10; the shoulder's physical error remains dominant. The largest design's two length changes are .0016913639756465444 and .0004126978686203963. Its full sampled waist mixed trace is1.61559e-27, yet its nonzero height/tilt defects still prevent claiming a literal C² reflection closure.

Two complete V8 cold reconstructions returned identical ordinary three-line stdout,4049 ASCII bytes including one LF per line, SHA256 `9045fa5feb45f25b884f628c4dcdf23dcac1fdcb8824fbcf243c9adfccd46bda`. Generated rows remain temporary runtime data. The public pure sources, independent analytic word, all budgets and this fingerprint are the recovery specification.

Earlier4J+8 projection used32 angles at J6 and aliased quadratic products against retained modes. Its3979B/LF stdout SHA256 `38f7a8263be68041591a50fd776fe514e8d4225b88b6ceffec8f9f15bb3481d9` belongs only to the superseded algorithm. Products tested against the retained Fourier space have maximum frequency6J, so6J+4 avoids that alias. This exact finite projection still does not enforce the omitted modes.

The quarter and D diagnostics use formal reflection across the fitted waist plane. R1409 applies as a theorem only after actual embedding and labeled mirror closure hold. The largest returned material ratio here is about1.52%, far below20%. At stronger(.15,.09) the revised chain returned G≈.04336089,CD≈10.16959,quarter≈.05110390D and fails. The next(.18,.108) exhausted its22-step budget with bordered residual.028237836 and raised an error; no physical return for it is claimed. Same-g original-tolerance refinement, full angular/polar control, continuous reach and genuine image change remain open.
