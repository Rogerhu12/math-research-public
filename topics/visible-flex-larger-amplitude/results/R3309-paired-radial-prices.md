# R3309. Pair the two radial partitions before maximizing

On the R3305 motion with R3297 and R3301, the R2698 relative Gram price is below **1.491353 ppb** on $[0,1]$, and below $1.456$ outside piece 13. Keep both accurate intervals, all 27 maps and accurate neighborhoods, R3082 amplitude, continuity into spatial $C^2$ and reach $>.3307$ throughout. Change only the scalar normalization of R3301's last chord. Full accuracy remains open.

**Other pieces.** Use R3305 on shoulder 9. In job 151044841859 the spectral mass is below $.007624$, and columns 7 and 9 are below $.166885$ ppb and $.264\cdot10^{-6}$. With the R3305 multipliers the transfer and cross term are below $.2933$ and $.0059$. Thus the price is below $1.00004(1.156)+.2933+.0059<1.456$. On 3,4,5,8 the B bound is $.891$, transfer $.410$, and on 14,15,16,21,25 these bounds are $.643,.591$ by R3227 and R3362. Use R3305's $.032$ cross term. On the fifteen unchanged B pieces use $1.00004(.84)+.591$. All disk bounds and remaining interfaces outside 13 fit $1.456$ by the same R3305 argument including R3297's $c=.25$.

**Piece 13.** For each R3362 shoulder cell take $B$ the largest final R3275 price among all intersecting R3179 cells. Use their exported endpoints with gap tolerance $10^{-12}$, covering both binary64 roundings. For $B\le.997$ the price is below $1.00004(.997)+.364+.0064<1.368$. For the other 585 cells use the R3305 formula with local maxima. Take 128 radial and 512 longitude intervals per quadrant and $5n$ phase intervals for R3362 degree $n$. The spatial secant products at degrees $(34,294),(24,250)$ are below $1.23,1.13$ respectively. The second covers the displacement square too. R3179's phase formula gives a factor below $1.053$.

Let $H$ be the increment difference in ppb, $K$ the reference defect and $S$ the displacement norm on this grid, in R3305 column order. Put $d=1-1.23(K+2\cdot10^{-7})$. Use
$$
 1.00004B+1.053\left(\frac{1.13(H+.00103)+.00003}{d}+.000201\right)+.000201
 +\frac{2\cdot10^9(.00000129)}{.22476}
   \sqrt{\frac{1.053(1.13)}{d}}(S+10^{-13}) .
$$
All arithmetic and approximation allowances of R3305 still apply. The contraction lengths are unchanged, spectral mass is below $.008$, clock mass below 40, displacement clock mass below 6 and $d>.9$. [Run 49191657144](https://github.com/Rogerhu12/math-research-public/actions/runs/49191657144) uses R3179 and R3275 artifacts 16659691125 and 16663959861 with the cited report hashes. The largest result is below $1.491353$ at cell 574 (zero based). Report SHA-256

    599a26ded7d77178bb759c77a4327f8e1dd705235b7ea9f35701d2c8e01c621a

The R3293 chord costs below $1.001$.

**The R3301 chord.** Replace $c=5.25$ by $c=4.749$. With $v$ the fraction toward $F(h)$ use $R=10^9(g(L(f))-g')$ and $Q=10^9 g(F(h)-L(f))$. In units of $g'$ the shoulder upper bounds $A_\pm$ for $\pm(R-vQ)$ at $v=0,1/4,1/2,3/4,1$ are
$$
 A_+=(.480,.465,.460,.460,.460),\qquad
 A_-=(.520,2.670,5.230,7.780,10.405).
$$
Use R3301 at zero and its $0\le Q\le10.5g'$ for the last step. On the three interior nodes test $g'\mp10^{-9}m(R-vQ)>0$ directly on all 1378 cells with $m=4\lceil10^9/(4A_\pm)\rceil$. Combine the packed integer polynomials before conversion. Margins after the usual reserve exceed $.00000136$. [Run 49193008061](https://github.com/Rogerhu12/math-research-public/actions/runs/49193008061), report SHA-256

    610ae6f69e6e6c79dcbe0dc3a970915d01aec84d7c81ed6e3b8b217b5089aa2f

Extend $A_\pm$ affinely on each quarter. The scaled chord costs at most the larger of
$$
 \frac{.01v+(1-v)(A_\pm(v)\pm cv)}{1-10^{-9}c/4} .
$$
Checking endpoints and internal maxima of eight quadratics gives at most $27114881000000000/18915999977541979<1.434$. The disk costs below $.08+.01+c/4$ divided by the same denominator, using R3301. The smaller dilation preserves reach and the marked decrease.
