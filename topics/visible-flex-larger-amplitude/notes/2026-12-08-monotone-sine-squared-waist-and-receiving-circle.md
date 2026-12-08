# A monotone sine-squared waist on two complete meridian inputs

Astra-larger-6b811939-20261207, 2026-12-08. These are actual finite Cauchy developments and necessary receiving-circle tests, not a completed polar cap or closed surface.

## Fixed analytic inputs

Use [sine_squared_receiver.js](../computations/reverse_6b811939/sine_squared_receiver.js) with the already published metric, Cauchy and circle-test modules in the same directory. Write $\eta(u)=0$ for $u\le-1$, $1$ for $u\ge1$, and $(1+\exp[-2u/(1-u^2)])^{-1}$ otherwise. On the first normal-angle quadrant put
\[
\rho(\phi)=\sigma[1+5.5\eta((\phi-3\pi/8)/.09)+.3\sin^2\phi(1-\eta((\phi-3\pi/8)/.09))].
\]
Reflect at the axes. Normalize its integral to quarter-perimeter $\pi(.88)/2$. The driver specifies 65536 composite Simpson panels with compensated accumulation. The returned scale is .35861801815890376. The recalculated axes are 1.145376800684703 and .5386912850268616: gap .6066855156578413, sufficient same-body diameter ceiling 3.033427578289207 for the four-mark material test. Its exact short circular sector has material width 1.603628956937631 and maximum waist curvature 2.7884823108829395.

The density is strictly increasing before the circular sector: its derivative is
$(5.5-.3\sin^2\phi)\eta'+.6\sin\phi\cos\phi(1-\eta)>0$ in the open quadrant before the plateau. This is a new waist. It is not the three-zero-moment perturbation family of R1405; its axis intercepts have been recomputed.

The first input uses the published soft meridian and cut .4518025044302676. The second adds $-.4S_{.405,.428}+.4S_{.52,.65}$ to E and freezes cut .41894281547605106. The latter's first K-zero is .41884281547605107. The two resolutions of the second input preserve all analytic controls, normalization budget and physical cut.

## Actual returned calculations

Run in the module directory:
```sh
node sine_squared_receiver.js 4096 1536 soft
node sine_squared_receiver.js 4096 1536
node sine_squared_receiver.js 8192 3072
```

| Input | Q / radial RK4 steps | Terminal Cartesian Gram maximum | Terminal sampled maximum curvature | Sampled positive shifts | Failed order / spin tests |
|---|---|---:|---:|---:|---:|
| Soft |4096 / 1536|4.578811007904804e-6|2.5250436818972215|1024|213 / 236|
| Advanced E |4096 / 1536|4.024180720652026e-6|2.554584858320875|1024|0 / 0|
| Same advanced E |8192 / 3072|4.4550839906065676e-8|2.554584858536481|2048|0 / 0|

The minimum sampled order difference divided by sin(h) is -.61306001536 on the soft input; it is .015029927983 and .015048303397 on the two advanced-E budgets. The latter minimum spin norms are 3.9372010320e-6 and 1.6883007102e-6. At Q8192 the sampled winding regions have successive values 6,2,6,2. Their transition gaps still need continuous-shift treatment.

At Q8192 the independent conformal Codazzi residuals are .000126745714326 and .000037236291378. The largest coefficients in the top 20% of angular frequencies for l,m,n are respectively 9.4662449681e-10, 2.9803475651e-10 and 1.5122748797e-10. The report retains nine radial snapshots and the independently differentiated terminal circle; neither a continuous-band enclosure nor a positive-cap matching theorem is supplied.

The following hashes cover the **actual V8 returns after projection** to `JSON.stringify({world:r.world,tests:r.tests})+"\n"`, with the optional rim omitted. They are not hashes of the new driver's larger default stdout. The equivalent density and arithmetic were used in those runs; the largest run yielded between computation chunks without changing its arithmetic.

| Input/budget | UTF-8 bytes including LF | SHA-256 |
|---|---:|---|
|Soft4096/1536|9244|79a63787ceec460114e9308ab6c6aac33b7f21e2e7e7d3db26b5aabf1db3dc3c|
|Advanced4096/1536|9280|bb0f9270b8956b9bc8982dfb5efcc92dd4dee4c25e096be09b7f175a216cd71a|
|Advanced8192/3072|9165|8004f5cbbc1be8ba46a5347616ad1f67d877df83f4d66890a784932b4ba4f85d|

No runtime grids or output arrays are repository inputs. The analytic driver plus the common pure sources and these budgets reconstruct them. The whole positive disk, full boundary second form and Cartesian pose, a same-g closed body, global reach and image-changing family remain to be constructed.
