# R3321. A ninth sextic with exchanged constraints

In R3309 write $b=.6597413646832804$ and
$$
 f=.6590291767717364,\qquad h=f+3\cdot2^{-27}=.6590291991234782
$$
in binary64. Change only $[f,b]$. Put $h_*=b-161(b-h)/256$. The accurate interval $[h_*,t_3]$ through R3297 now has relative R2698 price below $.01$ ppb and a strictly decreasing marked half-distance with drop above $.0920282$. The remaining sextic from $h$ to $h_*$ passes $.011112$ ppb. Keep all 27 prescribed positions and neighborhoods, both endpoint maps, the R3301 left interval, the R3082 amplitude bounds, continuity into spatial $C^2$, and reach $>.3307>.1D'_0$. Retain R3309's full bound.

On $[h,b]$ start at the R3293 map at $b$, adding
$$
 \sum_{j=1}^6 x^j\Phi(W_{1,j-1},Z_{1,j-1}),\qquad x=(b-t)/(b-h)
$$
in that same basis. [Fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49193007812), artifact 16710881300. Use the stored dyadics. Row 0 matches R3293 exactly. Add high-residual radial and angular labels, project the candidate endpoint and correct the midpoint against the mean endpoint residual with a field multiplied by $4x(1-x)$. The two held prices on 3385607 labels each are below $.009877,.009900$ ppb. ZIP, report and array SHA-256

    ad2d1a089dc2fa7559b96430d3a7192079b24f985de604e90fd0823a39101d06
    66e4ffd5aa620078bbf8428a251dd1c6950523e9bf70d5cc557e74e354137e34
    b5ecec58eeed0164deddf595e2b967fb91069194fbcedb739b67d74d90d37627

[Full sextic](https://github.com/Rogerhu12/math-research-public/actions/runs/49198574590). Repeat R3293 on 1278 shoulder and 834 disk cells. On the disk Gram margin, regular stretch and signed margin exceed $.00006714,.70740,.37583$ respectively. On the shoulder regular stretch and signed margin exceed $.21727,.00037896$. All but 19 shoulder cells pass the $.01$ ppb test directly. Use [the refinement](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688209) on precisely those 19 cells, identified by their nonpositive Gram test in the first report. The multiplier $10^{11}$ passes up to $x=161/256$ on all 19. Indeed on the recorded trees keep contiguous positive leaves starting at zero, with each $(d,j)$ representing the interval $[j,j+1]/2^d$. At multiplier $9\cdot10^{10}$ all 19 pass over $[0,1]$. For comparison with $P$ split in quarters and use the R3293 time formula with $g=.49462127685546875+(.504119873046875-.49462127685546875)x$ at their midpoints. Position and regular differential differences are below $.000292,.001508$ on the shoulder and $.000116,.002662$ on the disk. The R3157 normal distance is below $.007$, preserving R2694 support slack. The six Bernstein coefficients of the marked derivative in $x$ lie in $(.00047587839362,.00047587839363)$. Combine the value above $.92700317783$ at $h$, losing less than $95(.00047587839363)/256$ up to $h_*$, with R3297's $.83479834$.

[Connection](https://github.com/Rogerhu12/math-research-public/actions/runs/49198574814). Use the scaled R3257 chord from $L(f)$ to $F(h)$ as in R3293 with $c=3.45$. On 1378 shoulder and 909 disk cells the variances are below $6.9$ and $.01$, and the endpoint prices at $f$ below $.58$ and $.08$, giving a scaled price below $(.58+2.882^2/13.8)/(1-3.45\cdot10^{-9}/4)<1.183$ ppb. The test margins exceed $1.59\cdot10^{-5}$. The regular stretch and signed margin of the unscaled chord exceed $.21759,.0002046$ and $.81765,.37946$. Changes in position and regular differential are below $.00001048,.000255$ so R3293's support argument applies. Dilation preserves reach. The marked decrease rate exceeds $.28225$ before dilation, which costs below $.078$.

SHA-256 of sextic then chord reports, shoulder before disk, followed by the refinement

    6cf115c344c9c5a7ecbd0379d78408430ce1fd44d8a6a1845eceeb3ab63c74d5
    ebe683f0614f291f3316e1bb9fd4b05cb1a4fa284c0d816e8f3039584938825d
    19adde6c2026236d3469d4de3e7748b03f68eec507e56eb1e199c7cb2d17e3e5
    7dda8a29f12ae8aad5d1c401b8f216ab4c60daadc578e670c104d586c4ab8d22

    229e1e5678af9b27f937b2cec7002c6ad0fefcd7e79c94e5fc349c961257292c
