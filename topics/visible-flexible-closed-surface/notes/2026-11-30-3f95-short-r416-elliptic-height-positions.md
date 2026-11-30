# R416 height and planar positions on the original R407 metric

The genuine unrotated R416 sphere supplied the position and both spatial derivatives through order two. The 649 independent height controls vanish with their first two spatial derivatives on the fixed material grip and outer rim. Each accepted height step also changes both physical planar coordinates through the differentiated coframe reconstruction. The fixed target is the original R407 average over its 48 native phases.

The first run, `46479100188` / `142070042950`, stopped in the physical evaluator at an exact internal taper knot. It took no solver step. The [closed-knot provider](../scripts/3f95_r262_spatial_wing_closed_knots.cjs) at `2638b8bfc0879cc4c7ed13b56e747be543ad5042` compares the original rational one-sided derivatives through order three and evaluates the same mathematical taper on closed intervals.

Run `46483165253` / `142083786146` passed the knot check and took three real steps at each of five phases. Its scientific commit is `25ef23453a3221469e3069f59b3261eaab1e3b85`, workflow `95cace61358fc4808f0f895080990e58081258cf`, request `dada4042df102616730ab6fe9810827ecfca766d`. Two independent computations of the original metric agreed within $1.56\times10^{-15}$ on grids of 9,620, 11,715 and 20,196 material positions. The code checks all three entries before optimization.

| Phase | Peak on the third spatial grid, ppm | Largest observed absolute principal curvature | SHA-256 of the selected $649\times3$ little-endian coefficient array |
| --- | ---: | ---: | --- |
| $0$ | 9.016830 | 9.002400 | `d4cc7b3dcfa4184655b904ffaf70b44b4b27bc23c448d82f8cbd6fcab31e424b` |
| $\pi/4$ | 7.162090 | 8.954419 | `1d1b9bc466dc618d7feb6526d3fcbd59579d0760ff926c0107b5dac52b9986b8` |
| $\pi/2$ | 5.566922 | 7.221560 | `1d56b5845269ca7835e65d201c3587e4dcf362ad4b6a19d35b81c3b874b9e3c6` |
| $3\pi/4$ | 1.624110 | 8.933955 | `bb4d17168dd092a1f51fdc182c43d931971b3282c125a940ec9f6456537c069f` |
| $\pi$ | 5.917222 | 8.955380 | `689614ee1626e68c23aff413611e176ab0eda36887d464fd4be4733425942b14` |

The independent third spatial grid also measured each intermediate phase of the resulting nine-phase observation. Its overall peak fell from 11.149415601 to 9.016829721 ppm. The largest observed curvature was 9.002399562. The actual endpoint poses gave the far-bottom support comparison .05639899147652864. Two of the fifteen accepted moves used nonzero prices on a target-covariant elliptic height direction. The others used the projected metric and curvature prices or the least-squares direction. The full-domain geometry certificate in R416 applies to the incoming field. The fifteen corrected positions and their interpolant still require their own continuous bounds.

Reproduce from the scientific commit with `python -u scripts/3f95_short_r416_elliptic_height_positions.py --n 7 --steps 3 --phases 5`. The five actual control arrays can be recovered verbatim from the listed job log and checked against the table. [Physical height and planar solver](../scripts/3f95_short_r416_elliptic_height_positions.py)
