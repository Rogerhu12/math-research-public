# R2014. An alternating-height waist with exchanged hemispheres in a single Cartesian sphere

**Exact reduction and four numerical returns.** The new component in the quarter-turn lower bound is a height change. It can be driven without a difference of the two horizontal cardinal radii. In this experiment the rotationally averaged metric loses much more accuracy than in R2002.

## A quadratic waist condition

Take the shoulder chart $0\le x\le \pi/4$ and disk coordinate $y=\sqrt2\cos x$ near their common rim. For $J(X,Y,Z)=(-Y,X,-Z)$ impose
$$
                         P(-x,q+\pi/2)=J P(x,q).
$$
For each odd $m$ use two independent radial coefficients of
$$
                 (\cos mq,\ \pm(-1)^{(m-1)/2}\sin mq,0).
$$
The plus coefficient is even at zero, the minus coefficient odd. In height use $\cos mq$ for even $m$, with even radial coefficient when $m=2\bmod 4$ and odd coefficient when $m=0\bmod 4$. This follows by substituting the angular shift. For even coefficients impose vanishing first derivative, for odd ones vanishing value and second derivative. These equations also give the matching mixed derivatives by differentiation in $q$. Since $J^2$ is the horizontal half-turn the extension is consistent. Use [R2002](R2002-whole-sphere-redesign-with-both-regular-disks-and-a-free-radial-metric.md) for both radial polynomial spaces, with $y_x=y_{xx}=-1$ at the rim. The resulting maps are $C^2$ through the waist, rim and both regular centers. Immersion still has to be tested. The diagonal means are exact in the same quarter trapezoid rule, the mixed mean vanishes, and reflection transports the entire calculation to the second half.

The two cardinal radii at the waist coincide, say $l$, and their heights are $d/2,-d/2$. Let the poles have heights $\pm a$. If
$$
                  \min(l^2-d^2/2,2a^2-d^2)\ge0
$$
then [R2010](R2010-three-quarter-orbits-without-an-equatorial-mirror.md) gives an error at least $|d|$ over the full Euclidean group. There is no central inversion assumption, so $2\max |P|$ gives only a diameter upper bound when taken over the whole body.

## Actual design computation

Use [the expansion](../scripts/r2014/source.py) as in R1966, SECTION 0–3, native run 48781872057 at d71ab955172dd476b0c1de37a55435fb62577c50. Write $t=\sin x$, $h=\cos x$ and start with the radial fields
$$
 r=Rh(1+Bt^2),\quad A=c\,t h^3/(1+bt^2),\quad
 Z=Z_0t+Hh^2\cos 2q.
$$
In the positive and negative horizontal sectors take respectively $r,-1.5A$ at frequency one and $0,-.5 A$ at frequency three. Fit the values and derivatives with relative weights $1,.15$ before the solve. Use the full R2002 differential with the new two-component horizontal basis and a scalar residual $.25(d-d_{\rm target})$. Use diagonal guards at .34 and 2.2 times the respective projected initial mean and the same other guards. Denote the axial support weight by $w$.

| Section | $R,Z_0,H,c,B,b$ | $w$ | $D,M,K$ | Solver sizes |
|---|---|---|---|---|
| 0 | 1.10,1.38,.148,.30,.56,2.4 | .65 | 19,17,7 | 44,21,40 |
| 1 | 1.19,1.29,.316,.49,.1,1.4 | .82 | 22,21,8 | 51,23,46 |
| 2 | .99,1.55,.23,.57,.89,2.7 | .38 | 24,23,8 | 55,24,50 |
| 3 | 1.30,1.23,.316,.25,−.14,3.3 | 1 | 23,21,10 | 55,26,48 |

| Section | Targets | Residual scales | Accepted steps |
|---|---|---|---|
| 0 | .32,.49,.667 | .2,.025,.005 | 54,54,112 |
| 1 | .653,.667,.667 | .23,.014,.0014 | 64,74,105 |
| 2 | .43,.63,.667 | .16,.022,.0028 | 56,72,108 |
| 3 | .58,.667,.667 | .17,.035,.003 | 65,78,115 |

For the final audit use 361 shoulder and 191 disk radii with 768 full-circle angles each. The scaled centered tests at step $10^{-8}$ gave discrepancies below $2.21\,10^{-8}$ at the twelve stage starts. All four final measured quadratic margins exceeded .86 and the waist and rim matching discrepancies were below $3.2\,10^{-10}$.

| Section | $d$ | $2\max\Vert P\Vert$ on grid | Ratio | Peak absolute curvature | Spectral Gram | Disk only |
|---|---|---|---|---|---|---|
| 0 | .172263 | 3.34717 | .051465 | 3.97149 | .042951 | .023527 |
| 1 | .447370 | 3.43477 | .130248 | 4.07192 | .025919 | .008692 |
| 2 | .476405 | 3.43047 | .138875 | 3.86858 | .036489 | .012779 |
| 3 | .276357 | 3.34725 | .082562 | 4.08926 | .035644 | .035644 |

The ratios use sampled radii and are not certificates. Even at the start, where sections 1 and 3 have ratios over .22, their spectral errors exceed .57. The large final errors occur on the shoulder for sections 0–2 and on the disk for section 3. These are failures of the specific fields with the design metric. There is no inference of a lower floor in other spatial classes.

Uncommitted state archives by section with ZIP SHA256

- 16522096418  481ecee1c09aedffcdfde62041685d0f5765336cd600b76bd72b7c3348a1937d
- 16521032858  609615c4cfbd20e43ff418e13d12d60ad07b5450dd1c006cdd7a761f086a9030
- 16521082824  599faf9ed1b1dbd9ebfdf828374e323e2fdbc6b150ea8810806c46c2eaee1611
- 16522080940  285f471baefa460f7856c55d9c01230d6c46bed879698399f72d9c49d71e5fe6
