# R2509. Physical metric fitting across as many as eighty overlapping material patches of one polar disk

On the two early R2151 sections, compact, reflected Cartesian position fields reduce the measured cap error of R2485 while retaining the same initial metric. Both experiments cover the full polar disk and its joined outer shoulder. Each variant fits one actual position map, retraces its first and second derivatives, and evaluates the complete Gram tensor. In the following table, the paired numbers are maxima on two held grids with different radial and angular offsets. Units are parts per billion of relative Gram error.

| Physical time | Polynomial position patches | Patches built from integrated signed directional errors | Negative-curvature subset in the integrated fit | Near-parabolic subset in the integrated fit |
|---|---:|---:|---:|---:|
| $5/256$ | 0.306052, 0.314173 | 0.306024, 0.292029 | 0.264063, 0.267133 | 0.269342, 0.275750 |
| $0.0199404296875$ | 0.319601, 0.315138 | 0.261382, 0.258619 | 0.249773, 0.249810 | 0.255460, 0.258619 |

Negative and near-parabolic in the table mean $K<-.012$ and $|K|\le.012$ on the physical output. The integrated patch construction chooses a fixed world direction $e$ on each patch and integrates a correction along its chosen material coordinate $s$. Writing $\delta=g_0(\partial_s,\partial_s)-|F_s|^2$, its local directional equation is $u_s=\delta/(\sqrt{(e\cdot F_s)^2+\delta}+e\cdot F_s)$ with the direction oriented positively. Edge compensation, two-dimensional cutoffs, reflections and the simultaneous minimax solve change this local equation. The table prices their complete effect. The held grids contain up to 65 and 80 nonzero patch contributions at one point, respectively. The largest measured absolute cross-patch quadratic term in these two integrated fits is $5.212\times10^{-9}$ ppb. Principal curvatures have magnitude below 2.99812 on these grids. The joined shoulder/disk two-jet mismatch is below $2.78\times10^{-15}$.

At $5/256$, both held integrated fits attain their maxima on an elliptic patch near material radius 1.172. At the second time the worst point moves between an elliptic patch and a near-parabolic patch when the grid changes. These measurements identify the remaining material regions and give reproducible improved Cartesian positions at two times. They do not establish the all-time or continuum maximum.

**Reproduce.** Use `.github/workflows/larger-6b811939-spatial-four-fans-1661.yml` at the commits below. Use the fixed R2485 input archives with the checksum check in each runner. The polynomial program uses 16, 21, 27 and 32 centers in its four stages. Its public run is [48945271966](https://github.com/Rogerhu12/math-research-public/actions/runs/48945271966), commit `2de7e0d72dcb4748d9b2fd5b2f060454ccf20071`. The independent signed-direction program is [48945485646](https://github.com/Rogerhu12/math-research-public/actions/runs/48945485646), commit `b6b814fa73c590a1fb4a32d6e3ae2c7556040e27`. Its held grids use 167 and 217 interior polar radial samples, with 17 more interior angular samples in each quarter and the edges included. Each archive contains the physical position coefficients and the JSON report with their SHA-256.

| Run and job | Artifact ID | Archive SHA-256 | JSON SHA-256 |
|---|---:|---|---|
| Polynomial 150539487628 | 16604849665 | `25066079ed65a67cac7130ae8fcc7622bced5762a38b4be87edc24383db61f50` | `9a331e74c2f3753c226e0ca2004a2382d2adf87ba441ebe3e26b6a1f9099b09a` |
| Polynomial 150539487629 | 16605148965 | `a828bdf32c83238af8c1527815f47d57123ec05a171db1b528f0cb5cfc869ca3` | `90a29accb78173d9627e7ab4b3309b96395a1dfc4ba783d658ef7fd664f05865` |
| Integrated 150540189537 | 16604969876 | `5622e6b77a024ac84d7153c647dcb96818055bab40012bc4597e0567a20928bb` | `3240229012943161439bbf703da52dc95a271a7df7cf3f2fa4dd2e5fc38cfa81` |
| Integrated 150540189532 | 16606525473 | `2af6ef81cd6944a3c8cb57efdfb8e9e535cf9c97adacfa440c9d67475e84aa15` | `c20dedb17c00bc14f3faede842976279bb0dff0cebd6e20b8c410c80112383e7` |
