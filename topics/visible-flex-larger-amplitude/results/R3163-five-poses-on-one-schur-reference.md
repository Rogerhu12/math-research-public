# R3163. Signed tests for five poses with one changed reference

Take all six real positions of R3127. The denominator in every column of the following table is **the induced metric of its new position at zero**. Write $E$ for the maximum absolute relative squared-speed error in ppb, over the closed sphere and all nonzero tangent vectors. At the stored times the strict bounds are

Clock | Lower bound for $E$ | Upper bound for $E$ | Shoulder margin | Disk margin
---|---:|---:|---:|---:
$.6378843750000001$ | $1/165$ | $1/120$ | $.00008939$ | $.001869$
$.650625$ | $1/132$ | $1/108$ | $.00001839$ | $.04417$
$31/48$ | $1/151$ | $1/115$ | $.00002587$ | $.03467$
$5/8$ | $1/132$ | $1/108$ | $.00001545$ | $.08668$
$2/3$ | $1/144$ | $1/110$ | $.00003931$ | $.02610$

In particular this is a simultaneous test of both ends, both interior pressures and the common center on the same sphere. Each sign is checked on 1550 shoulder cells and 1010 disk cells per pose. No interpolation in time is asserted here.

**Actual Cartesian maps.** Use the coefficients, times and scalar parameters of R3127 as binary64 dyadics, the exact graded knots at parameter $(.76)_{64}$ on the last band, exact shared knot lists on the two prescribed irregular bands, and the exact pole and seam rules throughout. Form R3018 with the individual fourth layers and the additional R3070 left layer as in R3127. Add the six rows Z of artifact 16653577795 with indices $0,1,2,3,4,5$ for the initial surface and the five table entries in order. Write $G$ for the resulting metric at zero and $G_i$ at each positive time.

**Proof.** On every common radial subinterval and the full angular quadrant of each chart test
$$
 G\pm M(G_i-G)\succ0
$$
with $M$ equal to $10^9$ divided by the stated upper bound. The charts and reflections of R2958 cover the whole sphere. The signs together imply $G\succ0$ by averaging. Work at 640 bits up to the truncation and dyadic rounding steps of R3070, centering at 263 with radial stride 1055. The added band has frequencies at most 143 and does not enlarge that support. The total discarded derivative tail is below $5\cdot10^{-20}$, and the additional quantization charge below $6\cdot264\cdot50\cdot2^{-90}$. In the scaled polar frame and on the shoulder each derivative component has mass below ten. The loss in one entry of the transformed signed form from the two Gram constructions is less than $6(2M+1)\cdot 11(5\cdot10^{-20}+6\cdot264\cdot50\cdot2^{-90})$ for $M\le165\cdot10^9$. The remaining node sums and positive interpolation charges use coefficient masses below 1000 as in R3070. Thus the $3\cdot10^{-5}$ reserve there still applies. The table uses margins after this reserve and both linear interpolation charges.

For the lower bounds exhibit a negative direction at one node, with $M$ determined from the lower bound in the same way. The cell numbers refer to the common radial lists of this run and are zero based. The angle denotes the nearest program grid angle. The eigenvalue column includes the reserve added to the nodal minimum eigenvalue.

Clock | Chart | Sign | Cell | Local radius | Angle | Eigenvalue below
---|---|---|---:|---:|---:|---:
$.6378843750000001$ | shoulder | + | 708 | $-.25$ | $1.4910293258248433$ | $-.00991$
$.650625$ | shoulder | + | 0 | $-.25$ | $.859029241215959$ | $-.18377$
$31/48$ | shoulder | − | 0 | $-.25$ | $.8099418560036186$ | $-.08860$
$5/8$ | shoulder | + | 0 | $.75$ | $.8099418560036186$ | $-.17761$
$2/3$ | shoulder | − | 0 | $.75$ | $.8897088569736719$ | $-.13408$

[Run 49061050379](https://github.com/Rogerhu12/math-research-public/actions/runs/49061050379) and [source](https://github.com/Rogerhu12/math-research-public/commit/0df96386b169c0f9ae747a38ebaefd89a2f6fbf7). Parts 0 and 2 cover the even and odd shoulder cells, 1 and 3 the corresponding disk cells. SHA-256 of the report for each clock in the first table, parts 0 to 3 within a clock

```
34bcfa4e10686a4092a5dbb474c5b5260b4c60071bec2f839be46ae3b516089c
15fbe888d962e7d3ff5886adbea63ac6196e935a5ec94b5b3e4805dd495d0a67
01cda6b01ab7fb00d73ef45cc91dd730e6432c5a0229943f7d78204f76706ee3
3421520b81cc205303a259d7103ec8deda4a816a41d1eaf638eb39da6ed4f01c
2f44cf7ca06eddefc92237c1983b41a89e6b2a98682bfe08d589747cb733fc6f
0f5063c2b63dcc002eabb2381596605225b2f659b1b37146c2d1d592a339614f
c1565bb763d07cbc2a33b171568998c9d6ff93a71131948cd45f16f441b57bf0
2fa494a7485450e2de7f4bf9d63d32b194c338a07a7523ad37c9f12f30cc5eee
0c3e267fae7294d8a7fcae59dffd079822e4883ddd29ff703c3cd37055af143c
32dbc6ae36fee6b879831928853d6b5c2f3c7e1e851231822d099ca103d53355
7bba1eb0751ac12ef47120808a29d774b465e5bf94e687685c450ae319a5139e
7d50cf89b788ba31015a2e1ca38c926457df8f4b1e6ec825648e8cd4f07ec25f
51566378c5794b8fd47421829e5ca369ca1988f2ef54e859c2907f1a2dfe9cab
bd9aff314d2fb607324f505df34f03e462d6a85b1a68a8cbdb6d4bbdf4db431d
5883ed4665b0a2868bebd51ff958f729d0f00f356ad97d055950fac71fa7e61e
bd6a0ed229cbd8b91244c593f0f44d18734ee156ca2fd3b5832b37a1ed6b3883
7ac9f8663892f2f90e642fa88a747d56754e4401bf58bd7afcd30ce7d93cae0c
07cd48aa1ad9b053c24bd9db95eb8c25613e152835d5d6ce799b9e604720b7d9
5c83156461127f3029e1d5e0b8bc86d290457aea7cb90780c82941c05d74493f
9fe1c9f41d0026125a3c64cc3bef68ddd5a7260bc6fc3c436a7d3ab8f9f282b9
```

