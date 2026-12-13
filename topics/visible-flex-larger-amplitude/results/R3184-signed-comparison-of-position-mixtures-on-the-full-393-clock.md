# R3184. Signed comparison of actual position mixtures with the full 393 motion

Take $P$ of R3116, with the physical positions $U$ and hat $h$ from R3148. Set $P_w=P+whU$, $0\le w\le1$. We also allow positive squared similarities $1+q$ with $q$ affine on each native interval, zero at both global endpoints and $|q|<6\cdot10^{-9}$. The physical map is $\sqrt{1+q}P_w$. The square root is taken **after** interpolating $q$. The initial metric $g_*$ is unchanged, as are the displacement witnesses. R3124 gives the entire tube. Indeed $3.02429$ and $.3308$ allow a factor $1-6\cdot10^{-9}$ while retaining reach strictly above $.330655$.


## Upper bounds against the same metric

In the fine test put $P=Q_6 F+C_{393}$. Use both parts of every R2300 strip, covering all 392 closed intervals on both charts. For every available improvement take the signed R3096 enclosure on the same parent rectangle. A strip keeps its old values for all entries without a new enclosure. The reduction checks the two source hashes in each improvement file. Each spectral estimate bounds every material direction. Passing from $P$ to $P_0$ costs less than $.000166$ ppb by R3104, since
$$
 10^9\|d(F-Q_6F)\|_{g_*}
 (2\sqrt{1+2.035\cdot10^{-9}}+\|d(F-Q_6F)\|_{g_*})<.000166.
$$

[Original strips](https://github.com/Rogerhu12/math-research-public/actions/runs/48985260262), [signed refinements](https://github.com/Rogerhu12/math-research-public/actions/runs/49040615146).


On each original row of this subdivision use both signs in order of contraction and expansion. Bound each by the smaller of its R2300 sign estimate and the common unsigned estimate. For each available improvement keep also the R3096 bound for that sign. The program checks the reused indices, complete radial subdivisions, all clock pairs and recomputed unsigned maxima against the signed-refinement archives.

For another pass charge the local variance $J_i$ defined below to the contraction sign. Flag any pair where this sum exceeds $1.5258$ ppb. Also flag unsigned prices above $1.406$ ppb outside the fifteen intervals of R3236, or above $1.49268$ ppb inside, except on strips wholly contained in $K$ of R3148 where the threshold is $1.509$ ppb. Give priority to variance flags and prices above $1.49268$ off $K$. In priority order and descending price within a class take at most 2800 pairs. Use R3096 again on the **same original rectangles** with reference multiples $1.398$ ppb outside the fifteen intervals, $1.494$ on intervals 18 and 19, and $1.49$ on the other thirteen. These tests use 32 time divisions, 384 angular divisions, and $\max(42,\lceil 2.45d\rceil)$ radial divisions for radial degree $d$. Keep every previous signed estimate as an option.

## A second refinement with a row-dependent variance cost

Write $L=1.5262737387$ ppb and $A=F+C_{197}$ as in R3128, so $M_A=E(A)>L$. For the new position take $Y$ to be $P_0$, $P$, or any continuous time mixture of these two. All combinations of $A$ and $Y$ satisfy the R3128 geometry and endpoint bounds. On each radial row $i$ take the largest R3128 relative difference bound $D_i$ over every overlapping geometric row from the same chart. The calculation uses
$$
 J_i=10^9(D_i+10^{-10})^2
$$
for a bound on $10^9\|d(A-Y)\|_{g_*}^2$. The increment covers the R3104 remainder below $8.289\cdot10^{-14}$ in passing to any such $Y$. Overlap in positive length suffices because every bound is on the closed sets and all interior limits exist at the poles in each tested direction.

Let $a_{ij},b_{ij}$ be the contraction and expansion bounds for $P$ in ppb, for interval $j$ of strip $i$, and put
$$
 H_0=.000166+\max_{i,j}\max(a_{ij}+J_i,b_{ij}),\qquad
 H_1=.000166+\max_{i,j}\max(a_{ij},b_{ij}).
$$
These constants apply simultaneously to all choices of $Y$. Indeed for $Z_s=(1-s)A+sY$, a fixed signed contraction test satisfies
$$
 z_-(Z_s)\le (1-s)M_A+s(a_{ij}+.000166)+s(1-s)J_i .
$$
The corresponding expansion bound uses $b_{ij}$ and requires no variance charge. The maximum of their affine coefficients of $s$ after taking out the common $(1-s)M_A$ is convex in $s$. Hence for $0<s\le1$,
$$
 M_A-E(Z_s)>s\big((1-s)(L-H_0)+s(L-H_1)\big).             
$$
For continuous $s(t)$ use the minimum of the right side over the time range, with a non-strict inequality when zero is included.

Suppose $H_0<L$. Then for $0\le x<y\le1$ use the upper estimate from $Z_x$ toward $Y$, with new squared derivative cost at most $(1-x)^2J_i$. The effective cost on the endpoint price is $(1-x)(1-y)J_i$, still below $J_i$. It follows that
$$
 (E(Z_y)-E(Z_x))/(y-x)\le(H_0-E(Z_x))/(1-x).
$$
A maximizing signed test at $A$ gives $E(Z_x)\ge M_A-x(M_A+H_1+.0172)$ by R3128 and the same remainder. Thus every step $x<(L-H_0)/(L+H_1+.0172)$ is strictly improved by every larger step through one. This statement bounds actual suprema at pairs of steps.

## Coverage of the independent partitions

The initial collection in [run 49114974807](https://github.com/Rogerhu12/math-research-public/actions/runs/49114974807) stopped at an equality check on adjacent radial endpoints. A positive overlap on the disk can violate that check while covering every radius. The next collection in [run 49116655694](https://github.com/Rogerhu12/math-research-public/actions/runs/49116655694) required a common row count for the two shoulder partitions. The R3156 data use two sets of correction breakpoints, while R2300 uses three. The [revised program](https://github.com/Rogerhu12/math-research-public/commit/c85aca507b3372b1b6cc86f3843dd7f2cceac4bb) checks the archived binary endpoints and complete index lists for each partition separately. It requires adjacent equality on the shoulder, the common exterior radii and full coverage of all geometric rows used in the variance bound.

The [first collection](https://github.com/Rogerhu12/math-research-public/actions/runs/49118422933/job/151093946947) reports the following complete counts and bounds. The last two columns are unsigned prices in ppb rounded up. They include all the R3096 sign improvements for the fine clock before the additional pass. The two clocks have **zero positive gaps** on both charts. Accordingly no continuation across a positive interval in the program is used in these claims.

Chart | 197 metric | 393 metric | R3128 geometry | 197 price | 393 price
---|---:|---:|---:|---:|---:
Shoulder | 528 | 645 | 645 | 2.530153 | 1.522978
Disk | 454 | 454 | 443 | 2.395408 | 1.162805

In particular the same fixed initial metric on the whole sphere and the full physical clock gives
$$
 E(P)<1.522978,\qquad E(Y)<1.523144<1.5262737387<E(A).
$$
This proves the strict ordering left open in R3128 for **every** mixture of $P$ and $P_0$. It uses the actual 197 lower witness, independently of the size of its upper bound. The correction space can be taken nested as in R3128. Its prolongation preserves the complete affine correction on the disk before adding the new modes.

## Two directional prices on a common subdivision

Use ppb and write $D=10^9$, $B=1.49281027626$, $M=E(P)>B$ by the actual R2300 witness. For a sign $\sigma=\pm1$ and an initial unit direction at any given point write $z=\sigma D(|dP|^2-1)$ for the signed error. Given upper bounds $p,y$ for this same sign at $P,P_1$, respectively, an upper bound at $P_w$ is
$$
 u=(1-w)p+wy+{\bf 1}_{\sigma=-1} Jw(1-w),\qquad J=.0000094. 
$$
Here $D|h\,dU|^2<J$ from the R3124 differential bound $9.689\cdot10^{-8}$ and the conversion factor $1.00001$ to $g_*$. This formula uses the exact variance of the two derivative columns tested on that direction. On the complement of the support keep $p$ unchanged. To compare with the **unknown** actual $M$, put $u'$ equal to the same expression with $p$ replaced by $\min(p,B)$. Then the true signed error is at most $u'+M-B$, since $z\le \min(p,B)+(M-B)$.

Both operations are done before maximizing on the support. For each radial row from R3148, use its own signed $y$ and take the largest $p$ over all original rows having positive overlap there, at that same clock interval. Every covered closed boundary follows by continuity. Outside this region keep the separate signed upper bounds from the true 393 calculation. An original row crossing the support endpoint is included also in the outside estimate. No pole or disk is changed by $U$.

For either estimate let $a,b$ be the resulting upper bounds for the negative and positive signs over **both** intervals incident to a knot. For the first and last knots use only the single incident interval. Inserting a squared increment $q$ changes each actual signed value $z_w$ to
$$
 z_w+q(\sigma D+z_w).
$$
If $E(P_w)\le10$, the last product $qz_w$ costs less than $10^{-7}$ ppb. Use the nearest multiple of $2^{-55}$ to $(a-b)/(2D)$, except for zero at the global endpoints. Thus $\max(a-Dq,b+Dq)+10^{-7}$ works at each incident end, with $M-B$ restored once for the relative estimate. On the intervening interval the signed expression at each fixed label, time and direction is affine as a function of $q$, so both endpoint estimates suffice. The endpoint comparisons apply to **the same direction at the intervening time**. The update search takes $w=0,1/64,\ldots,1$ and compares the whole-clock bounds, allowing different choices for the absolute and relative problems. It tests the size conditions explicitly.

There is a sharper formula for a pure similarity with $w=0$. The absolute comparison at the knot uses
$$
 q=(a-b)/(2D+b-a),
$$
rounded as above. Both endpoint prices are reevaluated as $a-q(D-a)$ and $b+q(D+b)$. For the relative comparison now let $a,b$ stand for the uncut bounds and put $x=\min(a,B)$, $y=\min(b,B)$. Use
$$
 q=\frac{x-y}{2D+(b-a)\mathbf1_{x\ge y}+(y-x)\mathbf1_{x<y}}
$$
with the same rounding and endpoint convention. The relative test before restoring $M-B$ uses
$$
 x-q(D-x)+q_+(a-x),\qquad y+q(D+y)+q_+(b-y).
$$
Indeed the possibly missing part from the cutoff has size at most both $M-B$ and the uncut bound minus the cutoff. This latter formula works also for the full hat against $M$ when its entire changed region has price below $B$.

## Partial steps from the original position

Suppose a choice of $w,q$ gives the relative decrease $g>0$. On $0\le s\le1$ consider the actual positions
$$
 Z_s=\sqrt{1+s q}\big(P+swhU\big).
$$
Every signed directional error plus $Hs^2$ is convex in $s$ with $H=.00001 w$. In fact before multiplication by the scale its quadratic coefficient has modulus at most $Jw^2$, and the linear coefficient has modulus at most $2D\sqrt{1+2.035/D}\,(9.689\cdot10^{-8})(1.00001) w<194w$. On multiplying by $1+s q$ the absolute half second derivative is thus bounded by $Jw^2(1+3|q|)+194w|q|$. For this argument one can sharpen the linear-coefficient estimate using $E(P_w)\le10$ to bound its modulus also by $10+2.035+Jw^2$. With $w\ge1/64$ the latter bound alone need not give $H=.00001w$ for all $w$, so use $194w$ for $w\le1/2$ and $12.036$ for larger $w$. The two bounds then fit inside $H$. At $w=0$ the expression is affine.

The supremum plus the same quadratic is convex as well. Hence
$$
 E(Z_s)\le E(P)-s(g-H)+s^2(-H).
$$
If $g>H$ this proves a linear gain from the original position for **every** positive step. There is also an interval of strictly decreasing actual errors. With $L=194w+2Jw^2+6.00001+2\cdot10^{-6}$, the supremum is $L$-Lipschitz in $s$ by the same expansion and the scale bound. For $0\le x<y\le (g-H)/(2L)$ apply convexity between $x$ and one. Since $E(Z_x)\ge E(P)-Lx$,
$$
 E(Z_y)-E(Z_x)\le -(y-x)(g-H)/2.
$$
This comparison concerns the actual maxima. It is confined to the stated interval and supplies no convergence to $.01$ ppb.


## Complete reduction and quantitative strict steps

All 847 flagged pairs fit in the additional pass. The [reduction](https://github.com/Rogerhu12/math-research-public/actions/runs/49118422933/job/151101007665) checks every assigned pair against the collected rows and confirms that none remains. The largest contraction estimate after the pass is on shoulder strip 8, interval 19. Its contraction and expansion bounds are below $1.508408$ and $1.478402$, and $J_i<.000208$. The new bounds in ppb are
$$
 E(P)<1.508408,\qquad H_1<1.508574,\qquad H_0<1.508781 .
$$
The last bound includes another $10^{-9}$ ppb reserve in the reduction. In particular every $0<s\le1$ gives
$$
 E(A)-E((1-s)A+sY)>s(.01749+.00020s) .
$$
Every step $0\le x\le .0057$ is strictly improved by every larger step through one. The common geometry and endpoint witnesses on this segment are those of R3128. This uses the complete physical interval interpolation and the original initial metric.

The exterior price for $P$ outside intervals 12 through 26 is below $1.405964$ ppb, attained in the table on interval 31. The unchanged part for the R3148 compact hat has price below $1.492475037$ ppb, with the largest estimate on interval 13. This supplies the missing exterior comparison for that hat. Write $Y$ again for **any** continuous mixture of $P$ and $P_0$. The R3148 result on the changed region gives an actual gain there of at least $.000859w$ and its initial local price exceeds $1.49281027626$. Off the changed region the upper price including the remainder is below $1.492641037$. Thus
$$
 E(Y+whU)\le E(Y)-.000169w \qquad (0\le w\le1).
$$
With $Y=P$ one may increase the coefficient to $.000335$. At full amplitude $E(P_1)<1.492475037$ by using $1.491775461$ on the changed region. This comparison uses no similarity.

For the signed choices, use the path archive with index $64w$ and the indicated formula. A strict drop refers to the initial **actual** $E(P)$, and an absolute bound applies to the entire scaled motion.

Index | Formula | Consequence in ppb
---:|---|---
9 | Absolute, mode 0 | Absolute upper bound $1.491365$
0 | Relative, mode 2 | Strict drop $.001445407$
0 | Relative, mode 0 | Strict drop $.001445307$

The shared limiting knot in these tests is 14. In particular the relative mode 2 at index zero changes only the uniform scale of each physical pose. The signed values are then affine in the step at every fixed time. Their supremum decreases from the original price by more than $.001445407s$ for every $0<s\le1$. No assertion of optimality is made for the selected sequence of scales.

The same scale sequence works on every $Y$. To see this, put $M_Y=E(Y)>B$ by the common knot witness, and $c=.000166$. A signed value at $Y$ is bounded by the minimum of $a+c$ and $M_Y$ on the contraction side. Its excess over $x=\min(a,B)$ is at most both $M_Y-B+c$ and $a-x+c$. Therefore the mode 2 calculation still bounds the scaled value after restoring $M_Y-B+(1+|q|)c$. The expansion argument uses $b,y$ in place of $a,x$. This leaves a drop exceeding $.0012794s$ at every positive step. The R3148 geometry before scaling has curvature below $3.02426$ on the changed region and reach at least $\min(.3308,1/3.02426)$ throughout by the same offsets. Thus all these similarities preserve the required margin. For the absolute choice at index 9 the reserve $(1+|q|)c$ likewise gives an upper bound below $1.491531$ ppb on the corresponding native mixtures.

The numerical conclusions are finite refinements with uniform comparisons of the true suprema. They do not establish convergence to the solver tolerance.

## Reproduction

Use [run 49118422933](https://github.com/Rogerhu12/math-research-public/actions/runs/49118422933) with the two complete original strip collections above, R3128 geometry, R3156 and the R3148 compact test. The four part archives have SHA-256 values for their respective JSON files as follows.

* `sharper-393-0.json` — `6a31db9a4b986ea52ec135f65d9e60280db13ef884cc4aaff5a8f8bd16f1b4db`
* `sharper-393-1.json` — `fb1cd1a95c1c5aa514750b57671d2a47a36d72bed48649bbbda94f4c681205c3`
* `sharper-393-2.json` — `3fdf3c880881c0bb33da4e3fda82b92584e94a29cbefdf686e87b05291325d49`
* `sharper-393-3.json` — `2fab006c7e0a31df3fbb42775c1670264e50ec06235e5f290e981fff2a3353c3`

Artifact 16679230348 contains `all-393-comparison.json`, SHA-256 `42160f25a2e6d0eb331bd88c05de30218ff4d756168e6d7e8679fbf28cfac3c4`. Its integer vectors `qnum` use denominator $2^{55}$, including the fixed zero endpoints.
