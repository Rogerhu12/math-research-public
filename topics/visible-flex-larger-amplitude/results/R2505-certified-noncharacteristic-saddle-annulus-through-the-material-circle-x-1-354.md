# R2505. A complete noncharacteristic saddle annulus through the material circle x=1.354

For the fixed R2151 movie, all times, all angles and either mirrored shoulder, the closed annulus
$$
                 0.266872\le |x|\le 1.521047
$$
satisfies the following uniform inequalities. Write $a,b,c$ for the contractions of $F_x\times F_q$ with $F_{xx},F_{xq},F_{qq}$, respectively, and $N=II_{qq}$ for the angular second form entry with unit normal.

| Quantity | Whole annulus | Material circle $x=1.354$ |
|---|---:|---:|
| $-K$ | $>0.0000117890$ | $>0.03098515$ |
| $\lvert N\rvert/g_{qq}$ | $>0.182126$ | $>0.23342856$ |
| $\lvert c\rvert$ | $>0.0400739$ | |
| $\max_\pm\lvert (b\pm\sqrt{b^2-ac})/c\rvert$ | $<2.417717$ | |
| $2\sqrt{b^2-ac}/\lvert c\rvert$ | $>0.00116713$ | |

The angular normal-curvature test alone gives $\lvert N\rvert/g_{qq}>0.16364392$ on $0\le |x|\le2.157076$, including the waist. The type changes before the waist. On half-cell blocks covering $[0.080674,0.242223]$ and $[1.578456,3.2]$, the old interval records each contain a time/angle subbox with strictly positive $K$. The sharper run also records, for example, $K>0.00046739$ on radial knot cell 24, slab 0, angular knot cell 10, with (angular depth/index, radial depth/index, temporal depth/index) equal to $(2,3,1,1,2,0)$. Thus the negative-curvature hypothesis of R2510 cannot hold on either entire cylinder $0\le |x|\le1.6$ or $0\le |x|\le1.8$. Its fixed-width metric-transfer conclusion applies on the enlarged annulus above.

**Reproduction.** On each angular, radial and time box the procedure contracts the positive rational Bernstein matrices of R2477 and adds the stored signed Cartesian jet correction for its encompassing native cell. The five enclosed derivative vectors suffice. With $D=\lvert F_x\times F_q\rvert^2,\ G=\lvert F_q\rvert^2,\ \Delta=b^2-ac$, the tests are $-K=\Delta/D^2,\ \lvert N\rvert/G=\lvert c\rvert/(\sqrt D\,G)$. The speed bound uses $(\lvert b\rvert+\sqrt\Delta)/\lvert c\rvert$. Vector products, divisions and square roots round outward. The old control allowance from R2245 is enlarged to $1.30\times10^{-7}$. Input Cartesian controls are checked below 100 in magnitude. In each positive rational subdivision, multiplying a computed normalized coefficient back by its computed weight cancels the common denominator up to the local multiplication/division rounding errors. The degree times depth is at most 200 angularly and 125 temporally. The resulting positive-weight contraction errors are below the extra allowance. Unresolved boxes are split, with a joint three-dimensional control hull used on finer boxes. A failed inequality is kept as an unresolved entry. The summary checks all twelve radial shards, every eighth of each radial cell and all twelve temporal quarters. The four angular quadrants follow by the two vertical mirror symmetries.

Public run [48947091762](https://github.com/Rogerhu12/math-research-public/actions/runs/48947091762), commit `12c09c7fd3c1c208859b1798b62c2f7276086dd2`, summary job `150550058061`. The full report archive `16606250200` has SHA-256 `a34a8946d3de5e6857caad17a52b5ad6a191d038703cda7adb5f6e7f96ffdb55`. Its `all-time-cauchy.json` has SHA-256 `06eff505b62e9a10dae5877caa95318a49c89126c9f445dd757a9b03044ab185` and records the twelve input JSON digests. The complete joint radial range has endpoint indices 456 and 1364 on the eighth-cell partition. The displayed decimal endpoints round inward. The independent earlier-table reduction, job `150545378605`, checks 596,736 original shoulder boxes. Its archive `16605346776` has SHA-256 `aa698fff9cf8fabb487677ff034ffb58dc879f41323409bc8b78d5c0a7b49381` and its JSON has SHA-256 `5614a070bdf83ff4b23a4bcb382a9050b8e43335527f24cf048ab1cdf67b76a8`.
