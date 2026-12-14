# R3736. Direct signed tests of the central pressure

For R3524 pressure on arc 36 without a patch, the R3719 shoulder strips $55,22,89,0,148$ (zero-based) have prices below $.37229,.29165,.33313,.51661,.36451$ ppb in that order over all times and angles. This is a local statement.

[49233788486](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788486) takes the second half then the first. Use R3719 with its own rational time approximation of degree 32, splitting the radial strips further only at pressure knots. Retain its initial Gram $G=g_B$ and its degree-64 Bernstein rows for $E=10^9(g_{\rm mov}-G)$, subtracting in integers before dividing. Also retain the corresponding degree-32 moving and constant initial differential series $T,B$ **before** rounding to the dyadic grid. For moving and initial pressure differentials $D,U$ in nanounits test
$$
 E+2\operatorname{sym}(T^tD-B^tU)+10^{-9}(D^tD-U^tU).
$$
Restrict both time series to each affine segment clipped to the half by Bernstein subdivision. Elevate $T$ to degree 63 and multiply by $D$ as in R3640. For the square of $D$, combine the left square, symmetrized cross and right square with weights
$$
 (64-j)(63-j),\quad 2j(64-j),\quad j(j-1)
$$
divided by $64\cdot63$. These are exact degree-64 product rows, so convexity applies.

Use R3600 on each such row with radial and angular degrees $2d,24$, where the R3719 pack uses $d=8$ or $10$. This suffices in radius even for pressure products. At each sample use R3740's Cholesky triple to test against $G$. Apply R3600 with $(vs+h_W+.0006)/(s-h_G-10^{-6})$, checking $s-h_G-10^{-6}>.02$, then apply R3580.

Use R3719's time tail below $10^{-30}$ and charge $5\cdot10^{-20}+6\cdot92\cdot11/2^{84}$ per retained tangent for truncation and rounding. Hence the effect on $E$ in chart units is below $10^{-7}$ by R2159. The R3540 Laurent bound from degree 25 with $b=2.005$ bounds omission from frequencies up to 366 on intervals shorter than $.0219$. In mixed terms start at 19 with $b=1.003$ since the other factor has degree six and Chebyshev mass below $\sqrt{14}\cdot1050$ by R3740. Including twice the tail for alias and masses below $10^5$ for $E,G$ and 100 per tangent, the loss is below $10^{-9}$.

Apply R3740's separation of the pressure conversion error before interpolation ($1.7\cdot10^{-6}$ per differential) and evaluation error ($4\cdot10^{-8}$). Here the normalized radial arguments use Arb subtraction before division. The phases use Arb at 640 bits with at most 366 rotations, below $10^{-70}$ before final conversion even allowing factor two per rotation. For $T,B,G$ allow $10^{-9}$ in evaluation, and $10^{-7}$ for $E$, since each path uses fewer than 1000 roundings on those masses with nonnegative Bernstein reweighting. Thus the mixed sample error including both squares and final additions costs below $.000006$ by
$$
 4(1.57\cdot4\cdot10^{-8}+1050\cdot10^{-9})+10^{-6}.
$$
The two interpolation factors together cost below $25$ by R3740. Even adding $.0002$ for transforms, signs and Hessian arithmetic as there fits the indicated reserves.

SHA-256

    cdb4b46c36d17d5b9d452c6126fae46b393f7bca4e30c1f8e51ddadd916e4df2
    54809e57c0ed1f963a285c2e3928d198941f7d621573be471c0cc95af01bb048
