# R3441. Carry the accurate interval through the first five sixteenths of the eleventh sextic

In R3365 put $t_* = h_{10}-(5/16)(h_{10}-h_{11})$ with the exact times of R3425. The following change gives price below $.01$ ppb throughout $[t_*,t_4]$ with marked half-distance drop greater than $.09555887$. On the remaining part of the eleventh sextic the price is below $.121$ ppb. Its connection still costs below $.66$. The first, middle and later accurate intervals of R3437 now have total drop above $.10895902$ with all prescribed positions, marked distances, amplitude, reach and spatial regularity retained.

[Field and verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49252923394), artifact 16735566490. On the eleventh sextic only add $x^6 J$ in its reverse fraction $x$. On the shoulder $J$ uses the 117 stored rows in R3365's spline and 92-harmonic convention with missing rows zero. It vanishes near the waist and has zero last three control rows, so its two-jet vanishes at the rim. Extend by zero to the disk. The search used sampled rank-one cuts on the final position. Only the following direct tests are needed.

**Closed prefix.** The 160 touched shoulder cells include all 22 exceptions in R3365. Apply the R3321 degree-12 signed tests at multiplier $10^{11}$ after binary subdivision. Each reported leaf $[d,j,m,k]$ covers $[j2^{-d},(j+1)2^{-d}]$ with minimum signed margin $m$ over all controls, attained at control $k$. At subdivision the exact numerator controls and the weights are added in pairs and given common scale by powers of two. This is de Casteljau subdivision at the midpoint. There are 24 cells with nonpositive leaves. In cell 1041 the first such leaf starts at $40/128$ and in cell 1040 at $45/128$. All other exceptions start at or after $68/128$. Thus every closed point through $5/16$ is covered by a strictly positive leaf in every cell, using the preceding closed leaf at the boundary. All leaves have margin greater than $-.55672$, so the general signed estimate gives $.01(1+.55672/.22476^2)<.121$ on the remainder. Use R3365 off these cells. The marked drop follows from $.92716180397-.83175164+(5/16)(.00047587839)$ by its original speed bounds.

**Geometry and connection.** The changed shoulder cells have stretch and signed margin above $.22720,.01238$. Absolute radial and angular coefficient sums of $J$ as in R3365 give the position, two derivative and three second derivative bounds
$$
 1.943\cdot10^{-14},\quad 2.946\cdot10^{-11},\quad 1.192\cdot10^{-12},\quad
 1.007\cdot10^{-7},\quad 2.328\cdot10^{-9},\quad 1.504\cdot10^{-10}.
$$
Including the R3365 fields the position, differential and Hessian charges are below $3.51\cdot10^{-14},3.82\cdot10^{-11},1.45\cdot10^{-7}$. They preserve the R2694 and R3157 support comparisons as before.

On the chord replace $vD$ by $v(D+J)$. Repeat R3365 with $d=3.82\cdot10^{-11}$ and $\delta=d/.22476$. The variance-control increments are below $.000036$ ppb and the signed margin loss is less than $2.1\cdot10^{-7}$. Hence the price is at most
$$
 .66(1-v)+.121v+.500036v(1-v)\le.66.
$$
The chord and time attachment are unchanged on the disk and at all marks. This also preserves the estimates with the short attenuation of R3437.

ZIP, array and verification report SHA-256

    b3f9afbac526fad8898506e2e28d104004923ed63225efe1396fc9d3db1fa72e
    f81a018335a67ecdaac423ff4e278172b83c73bb6e172771f7395741d7c4a31c
    29bc5db6ec5ad29d9c0454172840d9f539690e6cda18ac62ef3d09b102a2d623
