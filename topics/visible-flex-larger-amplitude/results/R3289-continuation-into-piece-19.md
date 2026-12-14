# R3289. Continuing the accurate W13 arc into piece 19

With the stored binary64 values $a=.776$, $b=5/6$, $e=.856$, put
$$
 t_i=a+(b-a)i/6,\qquad i=0,1,2.
$$
Extend R3281 through $t_2=21485172622308847/27021597764222976$. Thus $[.6599787790940888,t_2]$ has relative Gram error below $.01$ ppb at every material tangent for $g'$ of R2698, and the waist half-distance decreases strictly there by more than $.08850$. Keep the R3273 left interval, all prescribed positions and their accurate neighborhoods, the endpoint maps, both R3082 amplitude inequalities, continuous dependence into spatial $C^2$, reach $>.3307>.1D'_0$ and full time price below $2.217$ ppb. The later connection has a small increase of half-distance. Full time accuracy remains open.

## The motion

Use $Y_R$ on piece 19, including $P(t)$, the affine interpolation of the endpoint displacements from $P$, and the degree-eight correction through the cosine nodes (artifact 16608599516). Let $X_a,X_e$ be the original R2698 positive positions and put $D_j=X_j-Y_R(j)$ at $j=a,e$. On each $[t_i,t_{i+1}]$ take
$$
 F(t)=Y_R(t)+(1-v)D_a+vD_e+
 A\sum_{k=0}^8 L_k(x) Z_{8i+k},\quad
 v=(t-a)/(e-a),\quad x=(t-t_i)/(t_{i+1}-t_i).
$$
Here $A$ uses the $(1229,768,92)$ basis of R3273, and $L_k$ uses its nine nodes. Row zero vanishes, giving $F(a)=X_a$ exactly. The two octics share the row at $t_1$. Archive entries are exact dyadics.

[Position fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49157131932), [recovered positions and held test](https://github.com/Rogerhu12/math-research-public/actions/runs/49162990612). The original job stored its fitted fields before a name collision stopped the held test. The second job checks the saved coefficients, keeps the same fields and obtains held prices below $.005853,.008755$ ppb on 2,420,294 labels. Use artifact 16696828809 with ZIP, report, array and separate held SHA-256

    c8d7aa0edbff95a91b594db59551b8083782ed45ee181a6621c959de13a332e1
    72042a668f7823fdfa4436480762a177467622ba9f24d51d5d92912b8fcbdcd6
    c3bc461d5d5167d7aea445a5990fc71c979b5aea0eadaccb9059f9701fd6d5f5
    ceffba94c9d508feed0c293c8f8e18ae8f0a08fb19883f5b07ec99295b979623

## Full checks

Apply R3281's Gram tests at $M=100350000000$ and its curvature tests at $3.02378$, with the same reserves. For curvature use degree 40 with weighted jet mass below $.631$ and raw remainder below $1.248\cdot10^{-55}$. In each row use the same unrounded rational time in $P$ and $F$.

$i$ | Degree, differential error | Gram margins | Shoulder stretch, margin | Disk stretch, margin | Rate of decrease
---|---:|---:|---:|---:|---:
0 | 18, $2.754\cdot10^{-16}$ | $.000001200,.00022674$ | $.21537,.00053348$ | $.81765,.18864$ | $(.63857081,.64773762)$
1 | 18, $3.077\cdot10^{-16}$ | $.000002126,.00003968$ | $.21539,.00028430$ | $.81765,.17468$ | $(.63607544,.64538845)$

The rate bounds use eight equal subdivisions per row, with endpoint values above $.85011948$ and below $.83785091$ on the combined interval. Changes from $P(t)$ in position and the two regular chart differentials are below $.000102,.00119,.00279$. The R3157 normal distance bound is $.0053$.

[Gram](https://github.com/Rogerhu12/math-research-public/actions/runs/49166746642) and [curvature](https://github.com/Rogerhu12/math-research-public/actions/runs/49166746407), SHA-256 per row in that order with shoulder before disk

    1074f8240cf79b6a02a8d1eaf2911b3213ce39f4e5b362be9d5da187b79853d0
    765c93275cbc9d1b23e6e8d95578c7e395d6d43f2d8dd765e96fab2f64e49ce0
    bf4f76cfb2f24e2dbba1ddc4890a9bc7eb93bc8f313e2370eb3e6daddf909151
    d7b9c858da4996bae6f490ba8fc8964812010df05d396bc28d0610748aed914a
    43d0f30ac01bd686415660f2cd371f8e0a02df7d45f439b57cfef6f3f2b9ca21
    8a24034af1ddc56866f8b446f0f1f7cac212dd19f43396f14daebd3d1b93ce14
    3dfe4037c5e80149b56a44818698bd0901c72f42c26e5a932c66cdf2174f57ae
    50ae220155c47627de90bbc972f5c6080596be92c0f55ac925fd4e909c19d760

## Right connection

On $[t_2,f]$ with $f=.7951111334628529$ in binary64, use R3245's scaled chord at constant parameter speed from $F(t_2)$ to $L(f)$ of R3362. Use piece 19 of the exterior, including $W$ and the full degree-eight interpolation of the paired differences in 16666379906. Here there is no additional position correction. Resume R3458 at $f$. This replaces the right connection at $a$.

[Connection check](https://github.com/Rogerhu12/math-research-public/actions/runs/49167521731), second row. R3257's variance test passes at multiplier $2\cdot10^9$ on 1378 shoulder and 909 disk cells. Thus $Q<.5$ and $c=.25$ preserves the $2.217$ ppb bound. The regular stretch and signed margin on the unscaled chord exceed $.21744,.00017501$ and $.81765,.18458$. Across its endpoints the position and regular differential differences are below $.000000150,.00001013$. By convexity the R3157 normal distance relative to $P(t_2)$ is below $.0054$ on the chord, which leaves R2694 support slack above $.11476-.000103-.0054(1.987947+2\cdot .3308)>.100$. Dilation preserves the reach bound. The half-distance at $L(f)$ is larger by less than $3.009\cdot10^{-9}$. This interface lies outside the asserted strict decrease.

Report SHA-256

    f76f23a537107d11decac9ed9a0aad800ee60e08ce309ee322e021e6900aa633
    ee9018b1cc9a25b7c3f37ecffcb2e202495f01e3d3ed04c06675f08d17885caa
