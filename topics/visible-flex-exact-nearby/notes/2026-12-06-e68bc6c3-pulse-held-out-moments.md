# Circular moments outside the two-row fit on the double-pulse disk

**Numerical evidence.** In the [double-pulse rectangle](2026-12-06-e68bc6c3-matching-pulse-box.md) we froze one trial near a simultaneous zero of the first two *numerical* moment discrepancies. All comparisons below use its own positive disk computation and the same frozen negative donor in the same material angle. The physical frequency of row $j$ is $2j$. We use the normalized real numbers
$$
 d_j=\langle(C_+-C_*)\cos(2j\theta)\rangle .
$$

| Positive meridian trial | $d_1$ | $d_2$ | $d_3$ | $\|(d_3,\dots,d_{40})\|_2$ | $\|(d_{41},\dots,d_{80})\|_2$ |
|---|---:|---:|---:|---:|---:|
| Original R395 | $-2.391\,10^{-3}$ | $1.223\,10^{-4}$ | $6.278\,10^{-5}$ | $3.535\,10^{-4}$ | $1.654\,10^{-4}$ |
| Gaussian family, $u=.699903186793796$ | $-2.001\,10^{-10}$ | $9.654\,10^{-5}$ | $1.275\,10^{-4}$ | $1.129\,10^{-3}$ | $1.092\,10^{-4}$ |
| Double pulse, $t=.43867237036956624$, $s=.2620576191428482$ | $5.011\,10^{-8}$ | $-2.138\,10^{-8}$ | $6.310\,10^{-5}$ | $7.222\,10^{-4}$ | $2.965\,10^{-4}$ |

In rows 3–40 of the double pulse the largest magnitude is $|d_{10}|\simeq .000248135$, at physical frequency 20. The fourth moment discrepancy is $.000112317$. The 81–168 block has Euclidean norm $.0000852593$. The lower two fitted rows reduce the truncated R417 weighted energy to about $2.83\,10^{-13}$ (168 rows), compared with $1.32\,10^{-11}$ for the Gaussian one-row trial (128 rows). The unweighted 3–40 block also improved relative to this Gaussian trial, while 41–80 grew. The three computations do not give a sequence converging to a full match. A prospective third control can be tested on the fitted rows and on the separate 10th row and 41–80 block. The exact one-row existence in [R412](../results/R412-genuine-first-circular-moment-zero-on-a-positive-metric-homotopy.md) does not identify its unknown true zero with the numerical Gaussian parameter displayed here.

The fit started with 64 positive modes, 190 radial cells and 22 iterations, with the negative trace extracted directly from its 2048-angle, 2000-meridian-step simulation. A two-variable root solve at 90 modes, 290 cells and 25 iterations then chose the displayed double-pulse coordinates. They were held fixed for independent positive resolutions $(128,500,30)$ and $(168,780,34)$. For the Gaussian trial, a one-dimensional root solve at $(72,220,23)$ chose $u$ before the displayed evaluation at $(128,500,30)$. The final donor for each table row was independently sampled at 4096 angles and 3500 meridian steps. For its first 40 normalized circular moments the two negative resolutions differed by at most $4.903\,10^{-8}$. For the same double-pulse parameters the last two positive resolutions differed by at most $1.888\,10^{-9}$ in those rows.

The solver reads the signed dyadic $Q_{384}$ data, keeps the harmonics supported by its current truncation, uses the design profiles before the width-$10^{-12}$ mollification and cuts off at a finite optical length. No interval bounds on those replacements, the complete positive solution or these outputs are used here. In particular neither the near-zero fitted numbers nor the observed nonzero tail values are claimed as exact discrepancies for a specified cap.

For comparison with a future rigorous head calculation there is a uniform bound on the *true* omitted weighted energy. The [frozen negative geometry](2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md) and the [actual pulse family](2026-12-06-e68bc6c3-matching-pulse-box.md) give $\|C_+-C_*\|_\infty<6.86540+7.27<14.14$. Bessel's inequality with normalized angular measure yields
$$
 \tfrac12\sum_{j>N}(1+j^2)^{-4} d_j^2
 \le \frac{14.14^2}{4(1+(N+1)^2)^4}.
$$
This is below $2.696\,10^{-14}$ for $N=80$, $6.517\,10^{-16}$ for $N=128$, and $7.511\,10^{-17}$ for $N=168$. It can be added to a rigorous bound for the first $N$ true rows. The table does not supply such a bound.

Run the [reproduction script](2026-12-06-e68bc6c3-pulse-held-out-moments.py) with Python 3, NumPy and Node. It reuses the pinned negative-body, Gaussian and double-pulse solvers, embeds the two frozen parameter choices, and generates the design and held-out readings in memory. The local replay used Node v24.22.3 and NumPy 2.3.5. The script SHA-256 is `8581bd05349734aae4dc1b482ca6e6c6d296a9a8c96682b436521efe2be45b81` and the complete local stdout SHA-256 is `c8976e37865f057dcdd51a05c4de4b80687641e7ab0d5c43dad6eb093b3c87ad`.
