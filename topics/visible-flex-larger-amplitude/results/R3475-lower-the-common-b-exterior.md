# R3475. Lower the common B exterior below .406238 ppb

On the R3455 exterior replace piece 21, stored $[.856,.916]$. Its true peak drops by more than $.06551$ ppb, from above $.400510$ by R3463 to below $.335$ including live insertions. R3463 on the remaining pieces now gives the stated bound outside open 13.

Start from R2586's original degree-eight piece, omitting the R3179 addition. Use the R3307 space $(332,191,84)$ and [16685063107](https://github.com/Rogerhu12/math-research-public/actions/runs/49132306744/artifacts/16685063107), `field_21[:,0]`. Add their degree-24 interpolant at stored `nodes_21` times
$$
 s(u)s(1-u),\qquad s(u)=1-u(32u^2-32u+6)^2/36,
$$
in local affine time. Both end increments vanish exactly as for R3179.

[Full verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49137504851). Use R3459 and R3455 with $192c_0$, 35 correcting columns counting the reference, absolute clock mass below $5.89$. With R2618 degree 31 take Gram degree 68 and 544 time intervals. For degrees $37,366$ take $112,544$ spatial intervals. Use ordinary factor $1.34$, eighth-order $1.004$ only on the shoulder and time $1.020$. Allow all three counts halved with ordinary factors $4.1,1.083$. On positive disk cells clear the denominator and multiply the ordinary spatial factor by $1.266$ throughout. The 1132 and 720 cells give prices below $.324857,.323822$.

R3307's geometry proof uses raw degree 41 with clock tail below $10^{-24}$ and added degree 34 with cosine mass below $21.34$. Both curvature signs pass above $.000114,.001494$. New displacement costs below $4.24\cdot10^{-8}$ and regular derivatives below $1.26, .763$ millionths including the $17/16$ factor fit R3179 for reach $>.3307$.

At either end retain any R3306 insertion, including the new parent in its maximum defining $m$. The frozen chords and geometry estimates persist by identical endpoints. The cost on this piece is below
$.324857(1-v)+.04v+.41v(1-v)+.000002<.335$
for insertion weight $v$. The same substitution on the last three R3398 motions keeps their global peaks, common maps and localized descent.

SHA256 of state, then Gram and geometry reports in chart order

    aa6bd2cc3b2a76b37676550e783b0721523bd1243991c08ac11bb9a59f82127c
    8b01f26204d10db419b8a770a6388a47e1eaff380949ed09467816bac1a08291
    0b52090e82f3b6990f67c11bf49f0141d6de13e35fa09b76b1e9d2bfcaf362ad
    a68b782662be197a1c912dca01cb1f4d900d11fdcaf8218dbd3273e81cf8f2c5
    e79e80e8c492881c19a9a729ece796f273ade760b27f4e65b213a0c8c257c173
