# R3461. The ninth piece alone sets the exterior maximum

On R3389 and R3397, outside pieces 9 and 13 the true R2698 price is below $.820$ ppb. Consequently the maximum outside piece 13 is attained on piece 9, in $(.87928050386469,.910908)$ ppb by R3429. This is an enclosure of the same physical movie.

[Run 49252923600](https://github.com/Rogerhu12/math-research-public/actions/runs/49252923600). On the fifteen shoulders of R3413 keep each price below $.820$. Exactly six shoulders require additional work. Refine each partition from 965 to 1109 cells by including the displacement knots of R3362. In the following table $n$ is the time degree of R3179, the count is the number of new cells with parent price at least $.820$, and the last column bounds the whole shoulder in ppb.

Piece | $n$ | Count | Bound
---:|---:|---:|---:
10 | 30 | 8 | .805319
11 | 48 | 8 | .817879
17 | 28 | 6 | .819747
18 | 36 | 39 | .819769
19 | 52 | 34 | .818494
22 | 16 | 4 | .781435

On the indicated cells apply R3317 with all ten additional columns, $6n$ time intervals, 112 radial cosine intervals and 432 angular intervals per quadrant. The time factor is below $1.036$. Use the original $.023$ ppb grid reserve everywhere, even where the code permits a smaller number. There are 20 correcting columns with total clock sum below $6.422$. Native, spectral, correction and frame masses are below $1.896,.008,.000782,4.663$, inside R3179. The reference defects are below $.01342$ and the measured differences below $.389$ ppb. The first spatial estimate alone gives
$$
 1.036\left(\frac{1.32(.389+.023)+.002}{1-1.32(.01342+.0000002)}+.000201\right)+.000201<.58.
$$
Thus only skipped cells can require the larger prices in the table. Include $10^{-7}$ ppb in final arithmetic.

For pieces 3 and 5 keep the individual R3227 bounds and the corresponding R3362 column 7 maxima from job 151044841859, below $.030$ and $.081$ ppb respectively. Thus by R3317 both $1.00004(.693)+T(.030)+.032$ and $1.00004(.578)+T(.081)+.032$ are below $.780$. Piece 25 covers $[.972,1]$ (GRID_RANGE in R3362 job 151044841857), where the actual movie uses R3126 with price below $.409$ by R3305. The other relevant shoulders are below $.763$ by R3349, and disks below $.671$ by R3429. The live support and attachment estimates still apply since $.820-.010002>.55(1+.820\cdot10^{-9})$.

Report SHA-256 in table order

    7e6bcf14a7a72205cee7fe06733157c8c3bb55569cfb48ee259ad10b58c9fef4
    4937bc158b6574b73411d411b75d6ff00d1af4dcae2a85bb9398890650be8445
    6334409e0e3006bec317aca02c0e8508e786c17e77cd01e5a53d76c7c557bf2b
    1ec85372501785d9ab41b7f44021f10a866b507335fed6a727840936b245977f
    8d5d4e2154941943273c54b993a36e13ed095b6fcc61b60046e2b7b3b99edfca
    a658b87c829361593bce30b61d7b0ec0eea17726a7299b5a36c260a2cc21d2bb
