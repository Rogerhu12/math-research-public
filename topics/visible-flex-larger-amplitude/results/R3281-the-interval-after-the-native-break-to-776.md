# R3281. The interval after the native break up to the original .776 knot

Keep the W13 motion of R3273 with the following extension. At every label and in every material direction the relative Gram error is below $.01$ ppb on $[3/4,.776]$ against the same R2698 metric $g'$. The half-distance of the two waist marks decreases strictly by more than $.0168362$. This extends R3269's interval to $[.6599787790940888,.776]$ with a total strict drop above $.07624$. Retain R3273's left interval, all $27$ prescribed positive maps, the endpoint maps, strong spatial $C^2$ continuity, both R3082 amplitude bounds, reach $>.3307>.1D'_0$ and the $2.217$ ppb full bound.

## Two position archives

Use R3229's formula with $r=t$ throughout. Replace its cardinal sum by the interpolants below. Use exact times
$$
 t_j=3/4+(.776-3/4)j/16
$$
with the stored binary64 endpoint. The row at $t_j$ uses the exact archive key, including for fractional $j$.

[First fit](https://github.com/Rogerhu12/math-research-public/commit/180f78417fbd01f305d4946469fcbe1a1768b606), [run 49101107376](https://github.com/Rogerhu12/math-research-public/actions/runs/49101107376), artifact 16680121196. ZIP, report and array SHA-256

    7e0dbdeec9adcd3cda033114c560cb21064f78ff638ae8253d735f6533128c5e
    8abc1fd6818eae223979acf7845e727a1f5b636fcb91ac40dda6d5a5bc5fff09
    6cd6a3e7bb5e100ccabf78a8b1c0eaf5612f1021915af89d2b269caabb6d2f84

The held price on 2420294 labels at phase $.317$ exceeded $.03270$ ppb on the first eighth of the first panel. From $t_1$ onward the same check gave less than $.008711$ ppb. Keep only this latter part.

[New beginning](https://github.com/Rogerhu12/math-research-public/commit/d0dfb933838ace5d100714d5c02d479a06b956bc), [run 49128202715](https://github.com/Rogerhu12/math-research-public/actions/runs/49128202715), artifact 16685792177. ZIP, report and array SHA-256

    b7f69a09a0bbabd9add6739e0b3bf92e364416a5fbad760831392bf383d6114b
    810e8476bce29a2d5d260fab78b022999a857d676135f6b4a66553f63d4c4036
    f37243ebba4259e072a74281886e657931b87f45164ffb8fb8780a2212629180

Keep both ends of $[t_0,t_1]$ fixed and solve at seven interior positions. The target residual at each such position is the affine interpolation of the two endpoint residual matrices. The held tests at phases $.317,.863$ on 2420294 labels each now gave prices below $.009535,.009462$ ppb respectively. SHA-256 of the three held reports in the order above

    58df01de4fb9b98ca37d093c6fe021eb4a5d49bd95699395503b09db7bbd9c80
    be98af487e8125b1eae344ed37e88b8e8282169aa7319968c14d55bad71b09bf
    fe1e389b7be94017fc972a544fba1a617f0f0c1c17ecc4c68c25a607965def2b

Argument $j$ | Archive | Interpolation keys
---|---|---:
$[0,1]$ | New beginning | $i/8$, $0\le i\le8$
$[1,4]$ | First fit | $0,\ldots,6$
$[4,8]$ | First fit | $3,\ldots,9$
$[8,12]$ | First fit | $8,\ldots,12$
$[12,16]$ | First fit | $10,\ldots,16$

Use the cardinal polynomial through all the indicated keys **including those outside the argument interval**. All internal joins use common rows. The verifier checks the two shared fields of the two archives and the agreement with the source of R3153 at $3/4$ and $.776$. Thus the two original prescribed maps occur with the same material labels.

## Full time and both charts

Use R3265's ball and integer tests for the two signed Gram forms at $M=100350000000$. The interpolation degree $n$ for the rational background and its certified relative differential error $\eta$ are in the table. The two margins cover all 1278 shoulder and 834 disk cells including R2698's $2\cdot10^{-5}$ reserve. Each row has $M^{-1}+2\sqrt{1+M^{-1}}\,\eta+\eta^2<10^{-11}$.

Interval | $n$ | Upper $\eta$ | Shoulder margin | Disk margin
---|---:|---:|---:|---:
$[0,1]$ | 10 | $1.647\cdot10^{-14}$ | $.0000003319$ | $.00011359$
$[1,4]$ | 14 | $1.727\cdot10^{-15}$ | $.0000004749$ | $.00021534$
$[4,8]$ | 16 | $9.508\cdot10^{-17}$ | $.000001328$ | $.00068281$
$[8,12]$ | 16 | $1.511\cdot10^{-16}$ | $.0000008084$ | $.00005423$
$[12,16]$ | 16 | $1.437\cdot10^{-16}$ | $.000001591$ | $.00058597$

For signed curvature at $3.02378$ take the same cosine and regular jet calculation as R3265 with $6\cdot10^{-6}$ reserve on 1234 shoulder and 812 disk cells. The actual half-distance speeds use Bernstein division on eight equal subintervals of each row. The weighted jet mass is below $1.241$ and the raw weight remainder below $1.651\cdot10^{-47}$.

Interval | Degree | Shoulder stretch, margin | Disk stretch, margin | Forward drop rate
---|---:|---:|---:|---:
$[0,1]$ | 24 | $.21701,.0019541$ | $.81765,.24549$ | $(.64972436,.65119594)$
$[1,4]$ | 32 | $.21633,.00099022$ | $.81765,.23523$ | $(.64747056,.65191513)$
$[4,8]$ | 32 | $.21599,.00007197$ | $.81765,.22426$ | $(.64533937,.65133429)$
$[8,12]$ | 32 | $.21600,.00013030$ | $.81765,.21493$ | $(.64372986,.64980182)$
$[12,16]$ | 32 | $.21600,.00062445$ | $.81765,.20560$ | $(.64209541,.64824228)$

The half-distance endpoints are above $.86695569$ and below $.85011949$ respectively. Compared with R2151 at the corresponding time the position and chart differentials change by less than $.000102,.00117,.00280$. With the R3157 comparison stretches $.22777,.86250$ this bounds normal distances by $.0052$, leaving support slack above $.11476-.000102-.0052(1.987947+2\cdot.3308)>.100$.

[First row verifier](https://github.com/Rogerhu12/math-research-public/commit/2f5350337ec093ec96ef114470fded75e0f7c7e1), [run 49137931317](https://github.com/Rogerhu12/math-research-public/actions/runs/49137931317), [remaining rows](https://github.com/Rogerhu12/math-research-public/commit/237c702aa6ba245ec71e105aea0e882f1669fce9), [run 49125179500](https://github.com/Rogerhu12/math-research-public/actions/runs/49125179500). SHA-256 in the table order with the two shoulder and one disk metric reports followed by the two curvature reports per row

    f6d43c9a8824ab2913ef742295b65e800a2f05f1ee0d7a00d169ecf839e98250
    55265a1e9aff182e0555d87812b0eae3cbe1e05085dbcea3dca5b9241ef1ed59
    e18d2a8b0bfa9c7e1b439d5c502f658909f251ca5d2dcbcee2f4bb999e27e58a
    2b1bd645817699b0f76f8240a455e68929447274a08da7b27217aaf717f66e89
    73f9b4a142f3ff56f9a6a948e9346fa487fec0bda323094f7d32f45feca89114
    6cec9c0dbe3005d696ff71c770145531bb887de67575a98c8439adf239649e87
    74b97b1af4fe38a50a2ff8599be5e7585af1c7aff4dbe849158aa868f1ec0ccd
    1f5b36948030f53b8b77de26304653eaab9fc15d071b5db258c3cbcc5e35a8c8
    20d42a185695b39e1192a9632234463a0e59967f60455ed4e12e025c8b7b3b15
    e610dfc36e0ea0ffc28896bc2cced5084894463369e10c6e20f56764068338e9
    5db24722e85bb4b7d6911b4c349c2f467d606490d55c1719a9075708d72fa3f6
    7a7d5f5d82fc6fc71c63b449a7c6100e89cf69a77f29f02c9f6ea03917e18362
    c23c1e6d95e79e48df9471b19a8d1e067416835218a0bf9633ece1f22f65e430
    a82a75675d8ddb065940ba50a238a5358c271bd9688487e0a51a3941bd5595f1
    f0b0619fbe375ed5dd0a557fe4aa6028bec77f7d84efc1d3901f16c85236c884
    093dd4e317e2501274a68ecf1720a27330ae716b1eb0faf18f1a0b40844a1685
    3db71c1c0c9286bb34def8a4af1603339cb37a8db89a36e5a3e4a46dde0394f3
    dc44250c66c1e3f12bc639b6fd64696370784955d119d4eb6cc644287675a777
    a2c9c16248536293fd54d0e92a135f86dca88ca5701e9c3167a861f911aba29f
    54456f2de2ddd27aa49d972942a13a5896a0c03b22163a07acb2acc0d50ecffa
    dacf39c1ff3233dd94fc23e3b96ac68089ce4e3315093ef4ed155b39a068bdde
    10963eea1ef909c0e05b245ea6eba44cb84ec224b71679fa18f5055cd49e4ca9
    37e63b1bd34cdf66a09d6fd532f956f4fd7de5ea0891f92188e210fd5f9238fa
    12808eefe3c511334112a15b65c3b1ea82becdb4d64093e5055054f68e335c77
    5858843d75de3e47c4e3f5ffc84eda7ed04534660446249b9e2fc3b98a85e875

Keep the R3249 and R3257 right half-support of $.776$ on the R3458 exterior with $c=.55$ and delete both old inner connections. The endpoint maps agree exactly. The $3/4$ neighborhood of R3265 is now contained in the extended interval. Full-time $\,.01$ ppb remains open.
