# R935 — Two-dimensional radius reconstruction on the measured 47-step shell

On the fixed material `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`, this public run restored the 47-step branch, including its measured yaw and axial cap placement. Three levels each tested three radius seeds with registered hard-rim data. For every seed the reduced tensor $k=g-dr^2$ failed the sampled positive-definiteness check. The construction consequently produced zero candidates for the two-potential projection and zero full-shell trials. The accepted spatial count remains 47. Other scalar radii and unrestricted three-dimensional changes remain open.

| Quantity on the independent full shell | Returned value |
|---|---:|
| Relative metric error | 0.9074371906520559 |
| Peak absolute curvature times $0.1D$ | 2.3944193466706234 |
| Minimum squared normal-ball margin | −0.051043801968665245 |
| Initial sampled diameter $D$ | 3.173538474852659 |
| Largest phase separation on this grid | 0.8150735193257924 |
| Separation at $\pi$ | 0.8007718866536466 |
| Static grip span divided by $D$ | 0.7393170389243355 |
| Maximum weld discrepancy | $4.55\times10^{-13}$ |

The independent radial, mixed, and angular component debits reported by the observer were 0.8957275343991516, 0.809954224980856, and 0.33548819915485495. The input and terminal holdout observations agree because the physical map stayed fixed. Its cap lift is −0.0018744659297399717 and yaw is 0.001631736648197964. The sampled diameter, curvature, and rolling-ball rows require independent continuous verification for any positive qualification.

Run [46453473780, attempt 2](https://github.com/Rogerhu12/math-research-public/actions/runs/46453473780/attempts/2) completed at 16:07:58 UTC on 2026-11-30. Job 141971585247 reported 5,387 new units and 1,339,602,906,488 exclusive scientific nanoseconds. The uploaded archive has ID 15395573763, size 1,803,335 bytes, and SHA-256 `15557cb8c38c2a1b85f5685a12df8445c4d290f817dd31effc470e10c2b79559`. Attempt 1 stopped during an upstream archive download with HTTP 503 before the scientific step.
