# R3619. A contiguous accurate interval through three B arcs

On both final motions of R3398 replace $[2/3,.697]$ by the following arcs, retaining R3334 through $.703125$. Use stored clocks. No changes to $g_B$, the endpoints or the last two peaks. The direct arcs are accurate on the entire closed sphere and at every time. For agreements on neighborhoods one may use R3539's common cutoff.

Use R3539 on R3438 pieces 38 and 39, split at $33/48$. Take the seven low columns from 16675439526 and 16674728827. Use the R3342 and R3334 outer positions. At the join add 16693026907 `edges[3]` to the common third position. For the high interior terms use

* On 39 the same file's `correction[2,1,1:4]`.
* On 38 use 16694924080 `correction[1,3,1:16]` with degree 16. For $x=1-2u$ add
$$
 \tfrac12(T_{15}-T_{17})(x)\sum_{j=0}^{15}T_j(x) A_j
 +7u(7(1-u)/6)^6 w Z.
$$
Use 16696832850 `amplitude[3]` for $A$, 16697837190 `addition[4]` for $Z$ and binary64 $w=.8$. The generation of 16694924080 explicitly copies `edges[3]` from 16693026907 at the internal join. The first term vanishes at all 17 clocks. Fit its coefficients to the intervening Gram errors, then clip the residual jointly with the one extra field. Both additions preserve the end maps exactly.

Use R3539 with $M=100100000000$. For 38 form the polynomial separately on both halves. On each, both Gram signs are tested by Bernstein controls, subdividing by exact bisection where needed. On each arc's $1234+802$ cells the least margins are above $2.36\cdot10^{-7}$ and $5.92\cdot10^{-7}$ for 38 and 39. Degrees 32 and 18 give $\eta<4.062\cdot10^{-38},3.127\cdot10^{-17}$, so the bound $M^{-1}+2\sqrt{1+M^{-1}}\eta+\eta^2$ on each relative metric error is below $.01$ ppb.

Both geometry tests use all $1234+812$ cells, raw remainders below $10^{-45}$ and paired mass below $1.042$. Both signs at $3.02378$ pass above $.000298,.31585$ on shoulder and disk. Position and regular derivatives over R2151 cost below $.000102,.000983,.002640$, giving the same reach by R3179.

Runs under [Actions](https://github.com/Rogerhu12/math-research-public/actions), each Gram then geometry

    38   49166856977   49166856879
    39   49156257650   49156256857

Fit runs in order 49153175840, 49156257746, 49160931946, 49164544375. The verification sources pin the ZIP and array SHA256 digests.

Report SHA-256 in the displayed run order, increasing part number within each run

    0ca5eabd127092b98b3823c62cdd25d316341990d046376df91434bf23a18b31
    add4120e7506e8653f29060bcaea3b9f55a6723464028a2cee70862cfc03c0da
    af75869fb38e0902affdf3c8d294ff44fda8c2b115a65834a6a63a12ba437690
    f56d7dfd56397b90deaf2cf2d72317c0adee5e7843aca8469dc165fe907bf4fe
    f0115979cf0224b584a20a01a7709161fe457128725f98831f2e09b38366a4a6
    7341fcf2ba3dbd61bb14c77ac8ef90cb73915fca74187506eb0d33dd5d02b0f4
    858b8cc7800b8cb334616789f7ed45ea56d1107bdc2c7cffce8f0b1ea9c5c3f7
    58c25fb23cee05825c08b5f6072003b732d9b4811915c82363a42849868a5f6a
    bcbd7f1abc4297045db3f10ea1ffb8be8549a6b8450958563b7c47542b10277a
    bb652b32d4983543af19376ab4b0d6bdb561381e31ac09b0aea71fb0e73a4a87
    fece6d688de23cf88efacdf6c2ac602bf4bce9f6444f992682b77b0bef7db136
    e728d9550a07dad8e506400f9406704ffc2a999191bef70d339077c6221bb522
    f27fcc5f49b277435510bef3242937f6bdd0559b26ad3854c90024ff06134af4
    61a934fd6ad72cf2d1f11525a59f868d27ae87e4c4bd8a4b9e39806a392e2cd7
