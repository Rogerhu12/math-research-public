# R3462. Refine the final B piece to degree sixteen

On piece 61 of R3442 take the 16th-degree Lobatto displacement (17 controls with zero ends) of run 49138065807, state 16686703983. Keep the original R2151 and both secant ends. The true ppb peak on that piece falls from $>.412$ by R3454 to $<.254$. Both whole-movie prices are unchanged since 20 alone exceeds $.528$. This isolates a successful local time refinement.

Apply R3446 on all $1234+812$ cells with degree 16 and $6\max(16,d_{13})$ time intervals. Correction sum below five is checked at the nodes. The spectral sums remain below $.007624,.021896$. In R3438 change length 10 to 18 (182 to 190 in the correction term), still within $2.5,9$ times $10^{-13}$ per entry, using the observed mass bounds $1.897,7.219$ for native and $.000374,.0122$ for corrections. Use grid reserves $.030,.071$ ppb. With the per-cell grid maxima $m<.125081,.039601$, extended reference defects $k<.018648,.034411$ and $c=1,1.266$, the maxima of the following cellwise prices
$$
1.155((1.39c(m+d)+.002)/(1-k)+.000201)+.000201
$$
are below $.254,.234$ respectively. Use the paired readings in each row since the two columns need not peak on the same strip.

R3442's six jet bounds before time weights become $.827,2.642,19.37,.071,.244,.077$ in millionths, to be multiplied by at most $\sqrt{32}$. Keep the R2850 signed tests with 17 columns. Time degree 41, stretches above $.22695,.81765$, margins above $.000121,.002029$. Hence the reach and embedding persist.

Runs 49142681333, 49142681814, 49142682384. SHA-256 of input, jet, two focal and two price reports

    f80a254a247ff8140fe5b027e365d75bdc53101e7729252916a4e80a4e385945
    a4a91e2d3be6f77aadf2333e69660971c444d442d6903223ce541e3c35abb897
    fe966e97fde6a57f914d8572964e8b8f97106d8dba28155e3b9bce641e34dd9f
    fda89aa16c36fc3654eedd9308eb5b66159b5cba89cdb8f2c27e0dd0c12bad3e
    9d2fc3afe58f48ed6ab3dab6577f91bef5507b40e96b315e1b8a63aa1719967d
    0859a2e0a0217fd070739e53e399e9afd697941f0233db71bf8efdeeaddb802d
