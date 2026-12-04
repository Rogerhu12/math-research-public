# A structurally signed radius on the two moving mirror curves

The 288-interval check found a quarter-latitude frame and displacement excess of **1.4955769** at the first interior station, despite the 144-interval check giving **0.0140414** after its independent endpoint correction. This prevents accepting the returned radius and mirror curves as an entrance for a thick surface with the prescribed metric. The sampled diameter descended to 3.05777134. The actual retained shoulder witness of curvature 3.26243752 and that diameter lower bound now satisfy their joint necessary inequality. The complete closed surface has no diameter or reach certificate here.

## Input and recorded work

Public Actions run 47256125231, job 144783720370, used main trigger `de7742a58a54dbfcf089de492ae9708b2d8f9bec` and configuration SHA-256 `206ac13dd0c3ad63ab75ed3e81ac3d08f6940bc1cbd39d3dd80b04862bf43f39`. The position anchor was the accepted two-curve state from 47253781280, member `separately-evaluated-selected-physical-meridians-1.npz`, 42132 bytes, SHA-256 `36c985f5ee411f418c4c3986df4389b29a225595db6a9395d96dc15b6f074c29`. Reconstructing both degree-elevated Cartesian curves changed their controls by at most $6.7\times10^{-16}$.

For signed meridian curvatures $f_0,f_1$, set $F=f_0f_1$ and $p''=F[WF/\sqrt{F^2+0.045^2}-Q]$. Nonnegative cubic spline controls give $W,Q\ge0$ on the band. Consequently $p''\ge0$ everywhere $F\le0$. This enforces the necessary compatibility of the two mirror directions on every positive-Gauss-curvature circle. The two integral conditions on the radius and its slope were imposed by numerical quadrature on each working grid.

On 36 and 72 intervals there were eight pairs of new linear programs and 64 nonlinear line candidates. Seven changed the actual state. On each working grid the program evaluated 209 candidate geometries and 401 entire curve/radius states, including the derivative evaluations. The earlier 1557 objective evaluations were reused through the saved anchor.

| Intervals | Accepted master and fraction in iteration order | Final working hard excess | Final working frame excess |
|---|---|---:|---:|
| 36 | hard 0.60, hard 1.00, incumbent, frame 0.13 | 0.000459805 | 0.0701762 |
| 72 | frame 0.13, hard 0.13, frame 0.32, frame 0.60 | 0.000425677 | 0.0136370 |

## Independent reads

| Intervals | Radius/slope endpoint errors with frozen coefficients | Joint excess, frozen | Joint excess, moment-corrected | Hard excess, moment-corrected |
|---|---|---:|---:|---:|
| 144 | $1.8067\times10^{-5},1.9463\times10^{-5}$ | 0.0140210 | 0.0140414 | 0.00650943 |
| 288 | $1.8471\times10^{-5},1.9791\times10^{-5}$ | 1.4955769 | 1.4955769 | 0.00650892 |

Each separate fine correction reduced both terminal quadrature errors to below $1.7\times10^{-15}$. At station $1/288$ the fine corrected two-column excess was 0.69354245, signed rotation excess 0.69345232 and Codazzi interval excess 0.29046374. The largest directional curvature excess on the second mirror was 0.00650892 at station $26/288$. The design budget used $B=3.27011118$ with origin bound 1.529. The largest upper bound obtained from subdivided mirror controls was 1.52906519. At four dyadic subdivisions, the exact original-bound test returned true for the first curve and false for the second. The cleared curvature polynomial test returned false for the first and true for the second, at the stored binary64 value of $5/1.529$. A failed coefficient bound alone gives no pointwise curvature or radius violation. The sampled inner and outer normal-ball penetrations were $1.3094\times10^{-7}$ and $3.1932\times10^{-8}$ on mirror zero. Each quoted witness uses a distinct pair of physical points. Relative to the previously excluded 7719 pair, the new maximum sampled displacements on the two mirrors are 0.09736387 and 0.06291354.

A separate two-rim test used the three physical inputs previously saved by 47253781280. Its finer quadrature with signs on definite intervals gave maximum meridional four-column excesses of $-0.93885316,-1.72302158,-1.70373902$ for the seed, first-stage selection and final selection respectively. Each admits the same choice of relative lift over its registered angular labels in that numerical test. The second lift had a positive maximum in every case. This tests the fixed physical rims and allows interior meridional frames to vary. It supplies no position map for the middle annulus.

## Returned files

- The two-rim summary has 21753 bytes and SHA-256 `cfabc79cae50c42d2b11f41e26801b8e8a5fc29a724254971bcf522864a0d454`. Its outer and inner clocks were 3971494456 and 3259231651 ns.
- The joint-movement summary has 146365 bytes and SHA-256 `f8557ffccaf9ec73ed877039337d56475813fd38877edb9b6cc4ae15c9e372ae`. Its outer and inner clocks were 16017838482 and 15302179371 ns.
- The final 72-interval state is `actual-positive-chamber-1-3.npz`, 10273 bytes, SHA-256 `a26b9ae0a9c57cfdb1d222a6e38a2292e55e725fa29a9eab082d80b901b36291`. The 288-interval frozen file has 29014 bytes and SHA-256 `c2e1ab909c48bff3a449597cc2ed78dd6521f149e43d155d1e29799a37ed85d2`; the separate corrected file `moment-corrected-positive-chamber-1.npz` has 29022 bytes and SHA-256 `79a774b8d00eb8cd07b23fc86511409ff426c9f0871b3f4c63fae895e163d155`.
- Artifact 15803234961 has 181233 ZIP bytes and SHA-256 `d4eacea16734457e9c3662d29f47435d3d2a0a22a599a8cac26bd9a899f53584`. The combined outer clock was 19994060038 ns and includes both stage clocks. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47256125231)
