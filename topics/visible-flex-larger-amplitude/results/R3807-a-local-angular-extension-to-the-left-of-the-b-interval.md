# R3807. A local angular extension to the left of the B interval

Keep R3719's original B initial embedding and metric. Join R3735 near $a=7/12$ to a direct arc on piece 33 from $a$ to $b=29/48$ (stored clocks), then to R3595. This extends accuracy through every clock and the entire material sphere on $[a,5/8]$. The exterior upper bound $.371$ ppb is retained. The whole peak on $[5/8,2/3]$ is unchanged. In particular this insertion on R3783 retains $.41575<M<.421654$ ppb and its seventeen strict decreases. It extends the accurate closed interval without a further whole-motion decrease.

In R3539's formula use [16710890626](https://github.com/Rogerhu12/math-research-public/actions/runs/49191656423/artifacts/16710890626), SHA-256 of the NPZ below. The end maps are the third positions plus the stored two rows of `edges`. Add the degree-eight interior rows of `low` and both degree-32 interpolants `combined` and `local_high`. Retain the stored binary64 coefficients as they stand, including the factor $1.33$ already applied to slot 2. All three arrays have zero end rows. The last interpolant has the high knots, 147 harmonics per Cartesian component, and only the first 89 radial controls, padded by zeros. Apply R2546 to those controls too. On cell $i$ the quintic uses controls $i$ through $i+5$, so the new layer vanishes from knot 89 onwards and on the disk. It preserves the reflection and sewing rules.

**Gram verification.** Use R3619's two half-interval tests, $M=100100000000$, degree 32 with every added time polynomial exact. Change the angular packing width on affected shoulder cells to 294. For largest mode $m=293$, the component parity and derivative phases are unchanged. In each component, for mode $m'$ of fixed parity, the two slots $(d\pm m')/2$ with $d$ the component maximum have indices from $0$ to $293$. Shift the axial product by one slot to align the centers. Product indices through 586 are separated by stride 587 and tensor time powers by 587 times the radial product length. Retain width 184 otherwise. Use all modes in the coefficient masses, including in the angular second derivative sum. The eight checks of [49198166678](https://github.com/Rogerhu12/math-research-public/actions/runs/49198166678) give margins above $2.39\cdot10^{-7}$ on both signs on both halves of $1234+802$ cells. The rational tangent remainder $\eta$ is below $7.683\cdot10^{-39}$, giving $M^{-1}+2\sqrt{1+M^{-1}}\eta+\eta^2<10^{-11}$.

**Geometry.** [49198166752](https://github.com/Rogerhu12/math-research-public/actions/runs/49198166752) uses the full 294 angular entries in R3539's geometry test, raw temporal order 48 with jet remainders below $10^{-50}$ and paired displacement mass below $1.017$. Both signs at $3.02378$ pass on $1234+812$ cells with margins above $.0003107,.43561$. Displacement and regular first derivatives relative to R2151 below $.000103,.000993,.002665$ give reach above $.3307$ by R3179.

**Joins.** The right edge agrees with 16658039817 by direct comparison. The fit copied the left edge exactly from 16707866596. At $a$ let $D$ be this new position minus the uninserted R3735 position. The field difference in [49196144307](https://github.com/Rogerhu12/math-research-public/actions/runs/49196144307) uses the latter's first-grid and 16687885270 piece 11 end corrections with minus sign and the new third and edge corrections with plus sign. Piece 12 has the identical end correction. On $890+576$ cells the positive test gives
$$
 150000000000\,dD^tdD<g_B.
$$
Thus the straight segment from the old to the new position costs less than $.324617+1/600<.327$ ppb by the squared chord identity. The two regular derivative bounds for $D$ in millionths are $(.410,2.497)$ and $(7.262,.810)$, the sums of the two Hessian charges below $.000206,.005325$. Hence R3134 permits $p=.000008,q=.0054,b=.20,h=401$ using R3179's carrier mass bounds. The loss
$$
 (2kp^2+2pq/b+3h(p/b)^2)/8<.00000030
$$
at $k=3.02378$ fits the increase to $3.02388$. The R2694 position and first derivative tests persist by convexity. Therefore inserting the new endpoint just **before** $a$ works by continuity. Explicitly blend the old motion linearly over $[a-r,a]$ to the constant new endpoint with sufficiently small $r>0$. The compact frozen segment has strict bounds, hence so does this blend. It leaves the direct arc intact and is continuous in spatial $C^2$. No prescribed movement at the other positions, endpoint, or mesh time changes.

SHA-256 of fit state, eight Gram parts in index order, geometry and join reports shoulder first

    6576f6a6d68cafffe27c020b06223e1c3564dfffb854fdead8a15200d5c3ec73
    8657442b818d7e621e15801959e05fdec2770a5e18056fdf3881d385954459cf
    4444896cf26db809b7fcf12a03d67064b6f6ee1b0adaaeebb36dfbf6d378f342
    9258313d2054d11d5500bebe757287baf6ebcded2005b06aac521fca40ec67fe
    372a5ae3293e71aa39b846c68ca94b978a2679174eba2914e78f6edd3b63e379
    a76ac3b935457db0bf8dce0e7b407dca00206882f2aabc0fba307bc59d3c64cb
    6ba45924c78be945d5591bf7e23e44ce8d374811c6168b47074f55fb53ce1dec
    0ca05ff29aff08cfb0b0fb69ff533718aae945ca481a723f7cdb489474892f91
    91cf059609978959f0b0c487ee038b5cc3cc028c708c4ca3e83cd290eaf865ea
    285d5a72fa10e2a94d133c244cf59fd098efc56dd94eef0c73b3062a0e54ece9
    2feb5a57080a05b97e891b7ca1b82350b19589f96d5a30f24bfdfc6e60f2379f
    70165d0e21bdb3e5fe147a5097a4116789651c232b39cff86d8ecff01ffa4958
    46239505a4c19207381729f5be5911f8b2e0f814f078573ee9195141c6feace3
