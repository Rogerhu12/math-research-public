# Exact coefficient checks for the upper hard point

[Public run 46459501000](https://github.com/Rogerhu12/math-research-public/actions/runs/46459501000), job 141991522843, completed at 16:14:24 UTC on November 30, 2026, at head `082ae93a38ac6d847badf7cf4232475bfecbd717`. Its 1,141-byte artifact 15397219837 has SHA-256 `4e156600f9de2493dc30ac145f9d4a25b6bcaea7a44685432ff5b5a6c1583457`. Scientific time was 22,156,011 ns.

All 19 rational comparisons passed. Each of the three actual primitives had 48 intervals of degree six and zero total position jump between adjacent stored intervals. The two quarter-turn endpoint increments were $5439520272171735/18014398509481984$ horizontally and $1359880068042935/4503599627370496$ vertically. The least controls of both velocity components were zero. The stored mild-bend vertical speed was bounded by $1726032380037/562949953421312$, and its horizontal speed differed from one by at most $323005/68719476736$.

The terminal vertical separation at the fixed scale-four upper point was
$$
\frac{638565836269475599379568288069709}{324518553658426726783156020576256}>1.96491 .
$$
Together with the registered initial path estimate these comparisons establish the finite-coefficient endpoint application of [the upper-cap displacement bound](../results/R938-motion-forced-on-the-upper-hard-cap-of-the-scale-four-reference.md). The three tested primitives cover the wall and the two endpoint bend amplitudes. A contemporaneous whole-sphere solve evaluates other amplitudes as separate numerical fields.
