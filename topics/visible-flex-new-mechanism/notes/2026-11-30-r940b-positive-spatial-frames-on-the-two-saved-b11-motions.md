# R940B positive spatial frames on the two saved B11 motions

[Public run 46537998369](https://github.com/Rogerhu12/math-research-public/actions/runs/46537998369) finished on 2026-11-30 at 23:42:38 UTC, job 142268946464, head `1a0502d56a3d9b919d0817dfb7ce0d982efe88e5`. Both paths use the same fixed phase-zero induced material metric. Each started from its own saved path in run 46535432692. Two candidate frame/body combinations per path reached the full-rule replay. Path 0 accepted one spatial change. Path 1 retained its parent. Both retained their material map.

The new 208-angle rule queried 42,224 material labels. The metric envelope uses three Bernstein subdivisions per segment, including intermediate times at those labels. The initial sampled diameter used in both ball tests was 10.242913910879034.

| Path | New spatial | Gram envelope | Sampled-time Gram peak | Largest sampled curvature times radius | Two-component labelled lower | Finite-label upper |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | .05129290433573819 | .04832109711169985 | .9665337586730753 | .08499566688167143 | .08511158701959076 |
| 1 | 0 | .048084394623831295 | .048084394623831295 | .9681789925233095 | .2713410686539982 | .27965650666640696 |

Path 0 attained its largest sampled curvature at time 1 on the lower patch at parameters (.42424242424242425, 6.141723014903038). On path 1 it occurred at time 1 on the upper patch at (.5454545454545454, 4.570926688108142). The largest signed-ball defects were $5.45\times10^{-15}$ and $5.38\times10^{-15}$ in magnitude. Both pairs were lower/tube seam copies at the same angular coordinate .009575816069115043, with signs $+1$ and $-1$ respectively. The two labelled lower bounds divided by the sampled diameter were .008297996802589275 and .026490613024268996. These are sampled-diameter ratios. A continuous diameter upper bound, continuous reach, full spatial metric precision, and the required material amplitude remain open.

The scientific ledger recorded 386,012,266,670 additional exclusive ns. The public artifact is 15434269279 (579,021 bytes, SHA-256 `6f6404fc1f4d32bcc800a7e22b88cd7171f240e1e9f4bed538cf2bc1399c6789`). It contains the accepted frame and body coefficients and the unchanged second branch.