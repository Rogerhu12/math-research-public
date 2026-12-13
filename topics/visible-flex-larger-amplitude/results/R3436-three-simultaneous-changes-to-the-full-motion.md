# R3436. Three simultaneous changes to the full motion

Repeat R3420 centered at knots 175 and 225 with the saved fields of [run 49172850878](https://github.com/Rogerhu12/math-research-public/actions/runs/49172850878). Add both to R3420 before scaling. In the same six intervals around each center and through $x_9$, unscaled prices are below $.898522$ and $.943005$ respectively. The middle-layer geometry bounds common to both are $3.023796,.252,125$ in R3420's order. The extra movable-initial experiments in the run are unused.

[Run 49174665263](https://github.com/Rogerhu12/math-research-public/actions/runs/49174665263) combines the signed tables as in R3420. At 180 additional conflicts use R3412, computing disk endpoint terms by R3368 on the needed knots with their native slabs. Use the resulting R3328 increments outside intervals 9–31 except at knot 32. This gives an exterior bound of $T=1.035890958$ ppb before the knot 32 check below.

In [run 49173308378](https://github.com/Rogerhu12/math-research-public/actions/runs/49173308378) give knots 22–25 numerator $-1369094$ for denominator $2^{55}$ and the other knots 9–30 zero. This prices intervals 9–29 below $1.011588$. On interval 31 reduce $C,h$ by half. Interpolate from R3420 to the original band with weight $9/41$, charging R3396's $.0292$ variance coefficient. Recheck 512 strips directly by R3396 with R3368's harmonic dot allowance. The pair is below $(1.022437,1.036611)$. With numerator $-227101$ at both knots 31 and 32 the price is below $T_0=1.030328$. At the left endpoint of the first exterior group the same numerator passes $T_0$ with its unrounded pair. Its other endpoint retains the exterior price.

On interval 30 introduce both the reduction and squared-scale increment with weight $w=u^{2^{20}}$. The unreduced bound is $.970001$. Using the final parameters across this interval gives price below $1.25$ by R3396. Each directional error then has degree at most 12 in $u$, hence slope at most $360$ by Markov. Put $d=1-u$. Including R3368 variance and scale costs, the excess above $1.03032724$ is at most
$$
 360dw-(1-w)(1.03032724-.970001-.0124w).
$$
It is nonpositive through $d=.00006$ by $1-w\ge\min(2^{20}d,1)/2$ and below $10^{-20}$ thereafter. Thus $T$ holds globally.

Reach and endpoint witnesses persist. Interpolate from R3420 as in R3396. On the band the differential change is at most $7035(23/64)$ since $w\le u$, elsewhere at most $125$. Including the scale costs, every step $0<s\le1$ gains more than
$$
 s[1.0478896-\max(T_0+.0064,T+.000016)]>.011161s
$$
ppb by R3420's actual witness. The full step gains more than $.0119986$ ppb. The new price exceeds $1.02220125$ by the corrected R3412 node test in the exterior run at knot 187, shoulder strip 7, radial node 2 of order 64, angular node 39 of order 384.

SHA-256 for `both-changes.json` (including field digests in `claims`), `middle-and-half.json` and `revised-outer.json`

* `170719aa34cf7a3b55a499df5f077af6b6bb59ff4e7b9a0f028e89949383bb2f`
* `2de5bd5d7f382649c1b939a63fe0545c4967a3173618a6d824f5425218f421b2`
* `04706d21de82369b67efe9be572e4add36fa7cc7503ff98160ce3ad1c68fea4a`
