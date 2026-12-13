# R3455. Lower the true peak on the complete eighth B piece

On $g_B$ replace only piece 8 of R3423, $[1/3,5/12]$ in stored clocks. Including the live $19/48$ insertion the whole-sphere peak drops from $>.4077$ (R3459) to $(.30608,.325640)$ ppb. By R3463 the exterior of open 13 now costs below $.430192$. The R3398 global maxima are unchanged.

Keep R3307 with zero left endpoint and no taper. Use `values[2]` from 16686827400 for the 41 added fields. Both end shifts agree with R3307. State SHA256

    5ba9147f0584fd54dd7e81041323fc5439d425f5006ff2a967894552cf43b0be

[Run 49142145544](https://github.com/Rogerhu12/math-research-public/actions/runs/49142145544), parts 0–3, 1132 shoulder and 720 disk cells. Use R3459's extended arithmetic with $192c_0$ since $2+6+2+59+6+84+4+2<192$. The clock sum below 29 enters through absolute weights in $c_0$. At degrees $37,366$ use $112,544$ divisions and factors $1.34,1.004$ ordinary and filtered. Take degree 29 in time and 90 over $D^2$ for Gram, 720 phase intervals, factor $1.020$. For early acceptance below $.363$ halve all counts with ordinary factors $4.1,1.083$. On the shoulder `PRICE_TOTAL` gives $<.325638$ and witness $>.306090$, losing at most $.000004$ by R3423's move off the live support.

On positive disk cells use R2686 directly for the degree-37 numerator over $r^2$. With $r\propto |1-z e^{i\theta}|^2$ the phase $37\theta-4\arg(1-z e^{i\theta})$ has derivative at most $35+2\sqrt{1.125}<38$. Thus even on the half grid the spatial factor is at most
$\sec(38\pi/112)\sec(366\pi/1088)<4.3$, also valid on the regular central cell. The disk maxima yield
$$
 1.083\left(\frac{4.3(.060352+.000636)+.000002}{1-4.3(.022335)}+.0000201\right)+.0000201<.315 .
$$

R3307's degree-72 geometry test with rational tail passes at $3.02378$ with margins above $.00002160,.39687$. `FRESH_JETS` bounds position, differential and Hessian in the tested frames by $(2\cdot10^{-7},.000006822,.000975)$ and $(4.87\cdot10^{-8},.000001201,.001933)$. Even with disk factors $17/16,(17/16)^2$ this fits R3179's tube test giving reach $>.3307$.

At $19/48$ shrink to a common support if necessary as in R3346. Frozen jets fit R3307 with first derivatives below $.804,.617$ millionths respectively. R3310 gives variance coefficient below $(\sqrt{.020}+\sqrt{10^9}\cdot.805\cdot10^{-6}/.22477)^2<.065$. Thus the price is below $.325638(1-s)+.009904s+.065s(1-s)+.000002\le.325640$.

Report SHA256 in job order

    cc0b01bbcbfb161ea4517c1547800c17d54dc0a94914f6db831aac39765e40a7
    90328934388db3f55a4052a0bbd21663493b7ee1aa0f03b0641330fd835a47a2
    a51e25a987bd386fc8d0e000cf54700142e07531d03e01152cf7c95020b2357d
    391e48bc5988ccebb4df30e16aabfc5dfe4d15d081a44bbb6a9d97e9d31b0168
