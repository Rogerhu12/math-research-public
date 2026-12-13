# R3217. A longer certified left arc through direct physical positions

Retain R3213 except on the closed interval from $t_9$ to $a$ specified below. In particular the four sextics and the eight autonomous cubics there, with their left attachment, give way to the direct interpolation. All their previously accurate times remain covered. Put $q=.622$, $a=.697$, $d=t_7^{\rm R3169}+2^{-34}$ with $t_7^{\rm R3169}=.731015625$ using binary64 inputs exactly, and
$$
 t(x)=a-(a-q)x/32,\quad t_j=t(j),\qquad J=9.
$$
The maximum relative metric error in ppb against the same R2698 initial metric $g'$ is below $.01$ over all directions and labels on $[t_J-2^{-51},d]$. The marked half-distance decreases strictly there, by more than $.03639$ using the R3213 bound at the right end. The motion retains all twenty-four R3205 positive maps and the separate $.409$ ppb estimate on the R3126 terminal interval. It is continuous in spatial $C^2$ through embeddings of reach $>.3307>.1D'_0$ on $[0,1]$, with global error below $20.18$ ppb and the same $\delta_{\rm mat}>.66289,\ \delta_{\rm E}>.06459$. A full-time solver-tolerance bound remains open.

## The left arc

Write $P$ for R2151 and $D_t=Y_t-P(t)$ for the two R2698 displacements at $q,a$. With the usual 553104-column physical spline map $A$ and the stored field array $Z_j$, define
$$
 U_{p,n}(x)=\sum_{j=p}^{p+n}Z_j\prod_{\substack{p\le i\le p+n\\i\ne j}}\frac{x-i}{j-i},\qquad
 F(t(x))=P(t(x))+\frac{x}{32}D_q+\left(1-\frac{x}{32}\right)D_a+A U_{p,n}(x).
$$
Use each stencil in the table below on its entire indicated closed interval. The clock runs backward as $x$ increases. Adjacent stencils meet at an integer common to both, where their corrections equal the same stored vector. At $x=0$ that vector vanishes. Continue by R3213 from $a$ onward. These are joins of the exact material maps on both charts.

[Physical solves](https://github.com/Rogerhu12/math-research-public/actions/runs/49052038536), artifact 16654577993. ZIP, report and NPZ SHA-256

    64efc784c4977722895dd25803e818b8e263b893d4b5466ea192a41f5e8e9717
    0229914e12ca34a85c804bd7c23776ec799f72a98231e9291328975c099a1dfc
    9f155450d00df3b9b35a0984797927f92ac9ff5f0fd54319fd38cded9a367ac4

The screen in [run 49066803554](https://github.com/Rogerhu12/math-research-public/actions/runs/49066803554) checked two independent grids with 2420294 points each. Its price for the first clock gap reached $.009914$ ppb rounded upward. The following continuum verification uses the rational background directly and retains the exact displacement polynomial.

## Complete signed tests

Use the R3165 proof on each rescaled clock interval, with the degree $m$ in the table for the interpolation of the rational body at $i/m$. The tail $\eta$ is its bound on a $g'$-unit tangent by Bernstein division of the scalar residuals and summing the native and spectral derivative gains. With $M$ the listed multiplier, bound both signs $g'\pm M(G-g')$ on every time Bernstein control after midpoint subdivision where needed. Use the R2698 spatial conversion, mass below ten, tail below $5\cdot10^{-20}$, coefficient rounding within $2^{-84}$ and final $2\cdot10^{-5}$ reserve. For a retained tangent radial degree $k$, time powers have stride $367(2k+1)$ and radial powers have stride 367, enough to separate all product coefficients. Compare against direct ordered pairs in the first cell of every part. Product control weights are positive and sum to one. Every row covers all $1278+834$ cells. The listed true bound in ppb includes
$$
 10^9\left(1/M+2\sqrt{1+1/M}\,\eta+\eta^2\right).
$$

$x$ | $(p,n)$ | $M/10^9$ | $m$ | $\eta$ below | Final margin above | True bound
---|---|---:|---:|---:|---:|---:
$[0,1]$ | $(0,5)$ | $100.01$ | 12 | $7.385\cdot10^{-17}$ | $.0000008485$ | $.009999148$
$[1,5]$ | $(1,8)$ | $105$ | 16 | $1.49612\cdot10^{-14}$ | $.0000022519$ | $.009553732$
$[5,9]$ | $(1,8)$ | $105$ | 16 | $1.51351\cdot10^{-14}$ | $.0000010502$ | $.009554080$

For the focal estimate apply R2778 and R2850 as in R3165 with time degrees $28,40,40$ in the order of the table. For displacement column $j$ let $r_j$ be the absolute time cosine mass, taking the larger before and after subtraction of the fixed comparison displacement. For each jet component let $e_j$ be the absolute spatial power and harmonic mass of that column, with both polar cancellations performed first. The checks $e_j<100$, $\sum r_j<10^{12}+1$ and $\sum r_j e_j<50000$ hold cell by cell, the last with ten units of rounding reserve. The two exports at $2^{-52}$ relative plus $2^{-130}$ absolute and the R2654 dot-product allowance therefore cost less than $2\cdot10^{-10}$ in total coefficient mass per component. Indeed there are at most eleven columns and each displacement has only $6\cdot184$ possible spatial entries per component. Use $10^{-9}$ extra per norm. Keep R3165's rational residual, radial tail and final $6\cdot10^{-6}$ reserve.

The stretch and signed margins at $3.02378$ exceed $.21540,.00030327$ on the 1234 shoulder cells and $.81765,.31932$ on the 812 disk cells per panel. Position, shoulder and disk differential changes from $P$ are below $.000102,.00104,.00282$ respectively, combining the two differential column bounds in quadrature. The R2694 nonlocal test therefore applies. The actual half-distance of the fixed opposite waist marks decreases from a value in $(.91574727247,.91574727248)$ to one in $(.90174683989,.90174683990)$, with speed enclosed in $(.6594005,.6683476)$ by Bernstein division of the true rational derivative on eight subintervals per panel.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/f577834d08eba7ad834ee7f054db0fefe2beb27f), [metric run 49080647830](https://github.com/Rogerhu12/math-research-public/actions/runs/49080647830), [geometry run 49080647825](https://github.com/Rogerhu12/math-research-public/actions/runs/49080647825). In each group the order is that of the table with shoulder before disk. Metric and geometry report SHA-256

    45184bd32154e7d90c95d6245d751dfac895e9b56c84524c353e4ad920b2cca6
    1df717a075759ac50988b54a0b2e2ccb7e322733cbd1112ff2df9b1ac4ed0c47
    55383af7030b6383e6883ffb5757675af7752269b584e154c1d29d70d7f00a48
    9a8c3f21aba353119c6556964ee8ae0fed71a4f83f577b31428e1415a2960376
    828d99cc648094ddeab7a2ae26652e1c303bc9157c4e6427b26f8c6653c1e865
    d8177f331a2ea4d9236282fc1a68611dbc3dba03a29483bdc0b3fb375191f573

    4649cf0d530a3034794c472cc307739041e37de24856aa7590aaf4fe956285cf
    2eeb1bf6f3b925351254b524d1012045a7bdfa0ef6a3e1c698d04fb9408ef297
    63c692d0653bd9e07235134067d147a25740ad12a758be4256a9acb8e1557cc6
    b7c6c3ee2c4ad509c6dcd51f9581146d1f1d7467b427fea529c15880fc92e7c6
    2bb35e8f902bfcfbb8c1c8122c3e963d37140f377a51227906740bc83d5bf3ff
    c33d657c90ae62d92c2f3595db615368fb270b3f94f4ba53989d828841f5a5f7

## Actual exterior connection

Use the R3181 left chord to $t_9$ unchanged. In particular its speed and accurate interval of length $2^{-51}$ on this side persist under R3198. The new position at $t_9$ is exactly the R3181 map because $9$ is a stencil point. All subsequent positions through $a$ need no further label change. The R3205 positions at $t_{10},t_{11}$, both attachments and both accurate neighborhoods remain unchanged.

## Compatibility with the R3173 joint motions

For the three joint levels use the same extension on the left of $.697$, now with their own R3162 relabeling on the joining chord. The entire replacement lies on piece 14, after $2/3+10^{-6}$ and hence off the supports of the R3090 exterior joins. The coarse rule changes pieces 8 and 13, so all three B parents agree on this piece. At $.697$ the same full R2698 position is used on all levels. The joining chord costs below $21.80$ ppb by its pretransport estimate and R3162. Every other new position costs below $.01$ ppb. Consequently both strict decreases in each of the first three R3178 rows persist, and the last row holds on the enlarged accurate interval of this result. Indeed the two lower witnesses on the unchanged core remain, and every added part of the enlarged interval is already below $.01$ ppb on all three levels. All twenty-four prescribed maps and all three full-time reach estimates are retained.

Alternatively use the final R3218 motion as the third level with the R3198 relabeling on the new chord. The fine whole-time bound is then $20.18$ ppb, since the chord fits this price and the two R3218 window changes lie outside the replacement. Keeping the old joint fine level immediately before it preserves R3218's additional strict global drop above $5.64$ ppb. Indeed its lower witness on the strip just beyond $2/3$ is untouched.

At $x=9$ the current stencil includes the same $Z_9$ and gives the exact R3181 position. The present accurate interval covers its right half-neighborhood. The unchanged R3181 attachment gives the left half. Thus all twenty-four R3205 positions persist. The R3177 continuous comparison extends to the enlarged accurate interval by its final argument, since all new positions outside the core are common and already accurate.

The R3197 comparison also applies since the new positions are to the right of the support on both sides of $5/8$, the full left attachment has price below $12.191$ ppb before transport, and all new times on the comparison interval use common accurate positions.
