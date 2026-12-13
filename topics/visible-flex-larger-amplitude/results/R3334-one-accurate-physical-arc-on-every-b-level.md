# R3334. Make one entire accurate material arc common to the seven B levels

There is now a full interval at solver tolerance **on B**, with the unchanged $g_B$ of the seven-level sequence R3310. In every one of the seven movies the same physical arc can replace
$$
 I=[a,b]=[.697,.703125]
$$
(binary64 endpoints). Its entire closed-surface error on the closed interval is below $.00973$ ppb. The strict whole-peak decreases of R3310 are retained. At the last step all sixteen prescribed positions and agreements on neighborhoods persist, and the global price is unchanged. This is different from the R2994 arc over the same times, which starts from a different metric.

### Exact prescription

Use the R2151 background $P$. For $e=a,b$ use the fourth physical B map $Z_e$ of R2678, including the unmodified native last field. They are the positions at these times of R3306. With $u=(t-a)/(b-a)$ start with
$$
 Q_1(t)=P(t)+(1-u)(Z_a-P(a))+u(Z_b-P(b)).
$$
For $h=2,4$ add to $Q_1$ the degree $h$ field having zero endpoint values and interior values given by the new positional corrections with indices $8j/h$ at $(1-\cos(\pi j/h))/2$, $0<j<h$. The correction vectors are stored in order $4,2,6$. Use the common knots checked by read_part, with configuration $(1229,768,92)$. No time rounding is part of this polynomial. The generation uses the two old endpoint increments and fits the three extra fields to the physical secant with the actual background at the interior times. The generation error at those times need not be estimated since the test acts on the resulting binary vectors.

Let $E_h$ be the true supremum on the whole interval in ppb. Then
$$
 E_1>100>26.2>E_2>2>.00973>E_4.
$$
The three paths have embedded spatial $C^2$ slices with reach $>.3307$ and depend continuously on time in that topology. These are two steps of temporal refinement on fixed spaces. Only the last path is used to make the common replacement on the seven levels.

### Surface, time and thickness

For lower bounds use the minus form $g_B-L(g_{Q_h(t)}-g_B)$ in the shoulder frame of R2698 on the first cell. COARSE_SIGNED gives the following upper bounds for its least eigenvalue at raw grid positions, including the $2\cdot10^{-5}$ allowance.

$h$ | Stored time | Local radius | Angle | $L$ | Upper bound
---:|---:|---:|---:|---:|---:
1 | .7000624999999999 | $-.5$ | .9694758579437253 | $10^7$ | $-2.0050$
2 | .6981981681236608 | $-.25$ | .9265243958829272 | $5\cdot10^8$ | $-2.2942$

For $h=2,4$ test the two signed forms with $(N,L)$ respectively $(24,10^8)$ and $(64,119\cdot10^9)$. At **all** $N+1$ stored Lobatto times, both signs pass every one of the $1234+802$ metric cells. Use the R2698 convolution, radial tails and measurement reserves as in R2994. The highest mode before the Gram convolution is still 183 and the native and spectral bounds are checked in the test. The Chebyshev coordinates differ by less than $2\cdot10^{-13}$ from their nominal values, so the angular covering radius is at most $\pi/(2N)+10^{-6}$.

Apply R2990 on this same background as in R2994. In the degree 10 and 8 approximation the time polynomial of the squared speed has degree at most 18 after dropping the square of the difference. The corrections have degree at most four. Use the $.000201$ ppb allowance on each side of norming. The two prices are bounded by
$$
 2.614(10+.000201)+.000201<26.2,\qquad
 1.107(1/119+.000201)+.000201<.00973 .
$$
The time estimates use the background jet remainders, without interpolating the measured residuals between arbitrary neighboring times.

The common endpoint corrections lie in the R2694 sets. On the shoulder and disk the three additional fields have position and two differential column costs in millionths below $(.172,.745,5.439)$ and $(.00145,.138,.030)$ respectively, by INNER_ALLOWANCE including the regular polar division. Even allowing the factor $\sqrt8$ as in R2970 keeps the R2742 interior allowances, so R2694 gives embedding and reduction to the focal check. Apply the R2778 test at $3.02378$ with degree 17 and R2850 radial conversion. The retained mass is below $6.80$, the radial tail below $4\cdot10^{-51}$, and the discarded time mass below $1.01\cdot10^{-24}$. The same $6\cdot10^{-6}$ reserve of R2970 works for all three choices of at most five columns. On the $1234+812$ curvature cells the lower stretch bounds exceed $.21608,.81765$ and final signed margins exceed $.001446,.31051$.

### Insertion

Use $Q_4$ on all of $I$ and the original R3310 movies elsewhere. No other prescribed time is in the open interval. On the exterior side of each endpoint keep the neighborhoods of R3306. On the interior side use the identical new arc instead of the old law of exact background increments. This preserves equality on neighborhoods and continuity in time into spatial $C^2$. For the first five comparisons use the unchanged large witnesses on pieces 8 and 13 from R2874 and R2822, and the R3107 witness on 13 as in R3310. All old upper bounds exceed the inserted price. The last maximum remains on 13 by R3330 and R3275. For mixing the two final movies, the difference field vanishes identically on $I$, so the same variance bound and strict step estimate of R3310 hold. The insertion leaves both physical endpoints of the whole movie and the R3179 mesh clocks unchanged.

### Reproduction

[Run 49060566432 source](https://github.com/Rogerhu12/math-research-public/commit/7143f256589e24e34de4e78ca30b44d91b6943ae) (interior fields), [Run 49076011509 source](https://github.com/Rogerhu12/math-research-public/commit/f6e7df23574c2b33f38d247f22ce6d4b47f759c0), parts 0–5, [Run 49069768431 source](https://github.com/Rogerhu12/math-research-public/commit/792fa9b6008a432ded435e99b3a72f6a072c064d), parts 0–9, [Run 49069944501 source](https://github.com/Rogerhu12/math-research-public/commit/2cf1e28f3bbc8f17cb9ab3ccf0b53a6c344f1155), parts 0–5. Use the archived endpoint inputs in read_part. Below are the interior archive content hash, its audit hash, then the ARC_COMPLETE and TIME_FOCAL report hashes in the indicated order (SHA-256).

```
6a8a026c8d57bce50a98d04697f2858ccebbb6b726d45fbf271531375965e46a
c5a6770f2842c608ef474786a97bd3f021e227226a1f96e836ccd12534eeb5b6
802d19c3110c1a4e54f175df7f6e7a5984520bbe965e2772102c00972b3ccbee
97f4c9584e94989ffcefe7df5fe1031b2a18faaebb8121f70e200c3f0627088e
23adfefa62402a2ed425f47baaa726ad17ebbbb59d601cfdc699683cf221f807
b2581625e67dfc85cc6ea406edc693c079a220722d7cb5b11ef531dd2b1f419c
901911a7d4d34347c3a4ffee211d80a644efa656afa127096276b55ed797b990
22a12cda2efb4c4b20ddebee0ceaca2d5dfb623137a16375920a9eea4f03b60f
a5cfd6740486ad2e5418912985bdff5b2176062e835804d6f41a85ac4637b63d
c7f9a83a493d441ad80949af552a9b672f1eabdd5ad5e20f8c411747fa8eab19
3f21fdc0940a7e2adf77f6567e73fd67a2c03584d298fdcba289d36a51447c1b
86dc196e7dbdd9eadd84da1f836b455c52eaaafec95d65a196871e2d7d96b664
514027db9dbf3610a231b1fb4e314f16691868b27829ebc218b2e6b751eccb0b
a212582d8fcb8e0d16693392b158f95dd87903c176a00b422c93b6184a0f5be9
97b55c8c153ee3b842b6bb96a1bc85104e11901ed91990de404e1e8e2e182c13
50dc9ee4f1b01ab209450967439857d1377ab0778261ac030cab90289068adeb
2b6d2950141456742d582a93bd9e22f8ef0f65233b67cce8c9b71c9099698ddb
8553e5b8b4c7243f537711d7334c10ccb5c204cf829f266bbad815af46541dbf
070763bf82d84ebb60fb2994dc08721787572b11a91a941c5f892a020a20b34d
7571a4324b6ce608ecec3bf974d215509266dfbdcaed16f3fee1fe295ed9d857
7e523001ac3e53bde4c1eac6ebf3be47c5650a043c85f3ac972053d4a5de868d
f90a74dd3f76b8f1535bea50b7d1bd90696f570f8035c28bc961e3fb82560dfc
22fc601f85e8ff1646f6c59ec995cfea09493cdf8546657987670678f814812f
aba32d588696ac4b97e6d2442dea6a9b693e1c2e06b604c5dce5306091ad8228
```
