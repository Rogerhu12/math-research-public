# Run 60. Natural return of both concave ports and the complete spheres

[Public run 46199512333, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46199512333) used triggering source `65a0790672182c5a35660bf1ced999cb2ab3b1e5` and checked public rules commit `b2ecf732454437ee1a7062ff1a03b69268bce801`. [Job 141148310245](https://github.com/Rogerhu12/math-research-public/actions/runs/46199512333/job/141148310245) succeeded at 2026-11-29T00:24:32Z. Its retained24, retained46, released24 and released46 original workers (PIDs 2633, 2634, 2635, 2636 respectively) all returned exit zero. Each of the four families provided three actual refinements and five complete logical reports per refinement, covering caps, both ports, shooting, guide geometry and its fitted closed sphere. Each report covers seven original time nodes and six midpoints.

The table uses the actual closed-stage values over all 13 physical phases from 0 through 0.9. The search family at the finest resolution is the same one named on that row.

| Original family | Coarse maximum relative Gram | Middle maximum relative Gram | Fine maximum relative Gram | Fine absolute principal curvature | Fine pre-meridian chord excess |
| --- | --- | --- | --- | --- | --- |
| retained24 | 408818.479 at 0.9 | 363621.638 at 0.9 | 356979.68 at 0.9 | 123509709000 at 0.525 | 6.01157314 at 0.75 |
| retained46 | 1137740.1 at 0.9 | 994923.331 at 0.9 | 979451.958 at 0.9 | 639742823000 at 0.6 | 15.6705437 at 0.9 |
| released24 | 448687.623 at 0.9 | 399419.619 at 0.9 | 392447.096 at 0.9 | 1449592260000 at 0.9 | 0.995042537 at 0.825 |
| released46 | 1416451.83 at 0.9 | 1275158.32 at 0.9 | 1254826.61 at 0.9 | 59880124900 at 0.9 | 1.01608208 at 0.825 |

Each finest closed-stage Gram maximum is attained at 0.9 and exceeds 350,000. Every finest branch also has a positive measured excess of endpoint chord over the recorded pre-meridian path length. Releasing the two branches cut that excess to about one world length, while the metric and curvature defects persisted. This whole-sphere test rules out each returned fitted candidate. Large sampled witness distances did not repair the global metric.

| Original family | Fine endpoint phase held sample | Fine cap six-jet mismatch at endpoint | Independent shooting (chord defect, orientation norm) at endpoint |
| --- | ---: | ---: | --- |
| retained24 | 0.7760390787429563 | 0.001414666089956218 | (0.161701, 0.1144977), (0.5371068, 0.4780438) |
| retained46 | 0.7753810613701034 | 0.005793815302487015 | (0.1908766, 0.1353079), (0.5371068, 0.4780438) |
| released24 | 1.0010310123379973 | 0.001414666089956218 | (0.161701, 0.1144977), (0.5371068, 0.4780438) |
| released46 | 0.9846731416895024 | 0.005793815302487015 | (0.1908766, 0.1353079), (0.5371068, 0.4780438) |

The public terminal index `r797-run60-entire-dual-port-spheres-46199512333-1-index.json` is 40624 bytes, SHA-256 `b296674d3e275b8bbf68941118573927054a650b98afa3455dc1d80bdc430a39`, Git `cf863438023f08219c6c92315eb86749199ce28d`. It preserves the original scientific source set, all 60 report byte counts and whole SHA-256 identities and independent finite extrema. Its original complete inventory is 64207 bytes, SHA-256 `64c8c6e43bea2d6a1c6a5a6d9650598b2e7cbcd22e6811da27b7c7df28ed5ce3`, covering all 481 runner products. The separate public rules-read ledger `r797-run60-entire-dual-port-spheres-46199512333-1-reads.json` is 959 bytes, SHA-256 `6f9f4df8f15d2bc9e094400a1a69d3036fe305dd144183ce2114b1964872ddb5`, Git `53a094387f39fc720121e78fe83072d81cfb1cfc`. The underlying reproducible coordinates, reports and logs remained runner-local.


2026-12-08: every original index scientific field is retained in [the complete tables](2026-12-08-run60-complete-retained-terminal-tables.md), with whole-index recovery. The conclusions and unchanged launch/source/pull records above remain valid.
