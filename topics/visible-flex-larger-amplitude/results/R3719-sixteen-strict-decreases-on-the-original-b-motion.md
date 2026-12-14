# R3719. Sixteen strict decreases on the original B motion

Follow R3530 with one more motion. Keep R3735 outside open 13 and R3595 through $5/8$. Replace $[5/8,2/3]$ including the transitions of R3346. With the original sphere, labels, $g_B$ and time domain the whole peak in ppb satisfies
$$
 .42720889990195512<M<.444445<.47086.
$$
The endpoints, five meshes, R3523 displacement bounds and existing prescribed positions and their neighborhoods persist, shrinking the latter if needed. The price still exceeds the required $.01$.

By R3350 the thirteenth piece is $[.622,2/3]$. R3735 covers its exterior below $.371$ ppb, and R3595 and R3539 cover $[29/48,5/8]$ below $.01$. The two new pieces cover the remainder. Retain R3619 as well; its unchanged left endpoint agrees with the right endpoint here.

Split at $31/48$, using stored clocks. Use R3539's formula with the following endpoints and interiors. Start with the R3438 third positions at the three clocks. Use [16703071250](https://github.com/Rogerhu12/math-research-public/actions/runs/49174947083/artifacts/16703071250) on 36, its `low` interiors at degree 8 and its `combined` at degree 32. On 37 use piece 37 of 16615491506 at degree 8 and 16688512216 `second-state.npz`, `values[24:41]` at degree 16. Add each high interpolant including its ends exactly once. Thus when the affine endpoint chord already uses both high endpoints, subtract that high chord from the interpolant. The common high position agrees and the two outer positions are R3246 and R3342 by the exact endpoint comparisons with 16658746128 and 16664401185.

[36 Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/49178674481), parts 0–7. Use R3539 on both halves of 36 with multiplier $2325000000$ except for the second half on shoulder cell 55 (zero-based), where the multiplier is $2250000000$. Use this smaller multiplier for the overall bound. For bisection form the exact Bernstein rows of the multiplier times $g_{\rm poly}-g_B$ first. Let $R$ sum the largest coefficient $\ell^1$ per entry of any row and of $g_B$. If the computed $R<9\cdot10^5$ allow $2\cdot10^{-12}(1+R)$ extra. Each half uses positive weights $\binom jk/2^j$ or reversal. At degree 64 ten splits cost below $(2000+6)2^{-52}(1+R)$ per entry in this coefficient norm including conversions and addition. Twice this bounds spectral error. Use exact splitting otherwise. Position degree 32, tangent remainder $\eta<1.621\cdot10^{-38}$ and signed margins above $1.12\cdot10^{-7}$ on all $2(1234+802)$ cells give the upper bound by $1/2250000000+2\sqrt{1+1/2250000000}\eta+\eta^2$.

[37 Gram and both disks](https://github.com/Rogerhu12/math-research-public/actions/runs/49196144295). Apply R3459's extended arithmetic with 43 or 27 columns. Use $235c_0$ since $2+6+2+43+6+92+4+2<235$. The correcting clock sum below 48 enters in $c_0$ through absolute weights. Use R2618 degree 16, hence Gram degrees 64 and 32. At spatial degrees $37,398$ on $112,576$ intervals use factors $1.36,1.005$ and time factor $1.020$ on eightfold degree. Permit all counts halved with ordinary factors $4.4,1.083$. Use the radial square and $1.266$ rule on positive disk cells. The $1234$ shoulder cells of 37 give below $.367014$, the $812$ disk cells each on 36 and 37 below $.120332,.348695$ respectively.

For the lower bound evaluate both Gram triples directly in 640-bit balls with binary64 $u=.6545084971874737$ on 36 and shoulder radius $.04707692307692307+2^{-45}$, angle $.9877255591204444$. Use the exact clock and take the larger absolute root of $\det(g-g_B-\lambda g_B)=0$. In [49198166721](https://github.com/Rogerhu12/math-research-public/actions/runs/49198166721) the ppb value is between $.4272088999019551234$ and $.4272088999019551235$.

[36 geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49178674659) and [37](https://github.com/Rogerhu12/math-research-public/actions/runs/49175312488) parts 2–3, apply R3539 with degree 48, raw weight remainder below $5.261\cdot10^{-57}$ and paired mass below $1.032$. Both signs pass at $3.02378$ on $1234+812$ cells above $.00006983,.34726$. Position and regular derivatives over R2151 cost below $.000103,.000988,.002653$. R3179 gives reach $>.3307$. The exact joins permit R3539's inside cutoff on both ends, missing the interior witness. Use the common law on the smaller neighborhoods of all levels.

Report SHA-256 for the four cited Gram and geometry groups in order, increasing part number in each

    d5a5a9856ee91ac5fc760b9433392cdb99668e9f3247d397f38efbe2adac9d09
    8d2b1699cc24f7404c9bf37f87c54909730fa48e15cd0a3490858cc0b68018a5
    8cd8c59d99e3b239bf12836e82f4f8d3d814c3cb7e455c1e1b6262137c378cd8
    82528e219d0f2c3705588ce1e6c21b0ff2c3cb96da1a16ff85baaa52d4e5d940
    a5cc1360e28fd4d990d232fbe5468c01f5d6aab9d23c87712a55c99229b3de08
    56b82eb4e3a35138d992fe932ce160d5e69b7207cf402a4f274376303c7cdbf3
    5d21d7555dc6004052dfa3dc627904380013fde81c83a1d40cab7d7ff90605da
    b14711602c7fe3380a4362543b0d1d96776bf06e57126db96f3092f2c1fa76d2
    2516991e59ff4cbc027dd84774ca78448a35ce4d17a7c6e48be287a91a86e5ea
    0f6c7283612dd21d6635ec9cebd0078008395fe4f750d111bf2e7add41ff3d1a
    7ca30edb7515cf47ed50f36899539dedf1461e8cb147bc579671a0b1af89fd5d
    80157e5dc4073a2a108fbeeb6425110319d8fba6cfca8960e89f5f6652cecb35
    1ca876607dc0565bc1b46e5a9e0f859b6a8db3210a2784656d3299725f1b5ed3
    4acc99a7b606b012aadbafe742dd278013dfaa6d00464aac4e8f351d3a5b94e1
    bd12e0daa3a0f3a9d759d497b32d584e0daba2f8f5e9f746512b243c47f1a72f
