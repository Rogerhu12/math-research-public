# R3231. Eight strict global decreases with sixteen positions on B

Take the initial B metric $g_B$, the old physical clock and the six decreases through $Y_*$ of R3275. Add two levels.

* On piece 13 replace the last correction by the fourth fit from R3247. Leave every other coordinate and position unchanged. Call this movie $U$.
* Keep all of $U$ except for the correction on piece 9. There use the tapered degree-28 correction below. Call this movie $V$.

In particular **piece 8 stays fixed throughout both steps**. For the true maxima in ppb, over every clock, point of the closed sphere and unit material vector,
$$
 1.204<M(Y_*)<1.348765,\qquad
 .844<M(U)<.948890,\qquad
 .625<M(V)<.796.
$$
The new decreases exceed $.25511$ and $.048$ ppb. For the sixteen-position version the first of these decreases actually exceeds $.27388$ by R3330's lower bound $1.2227714$. The lower estimate on $Y_*$ follows from the R3179 quotient $(1.234086-.013)/(1+.013412+2\cdot10^{-7})$. Both new motions are continuous into spatial $C^2$ and retain the initial surface, five R2862 meshes, endpoints and geometry
$$
 D_0<3.306938,\qquad\operatorname{reach}>.3307>.1D_0,\qquad
 \delta_{\rm mat}>.66289>.2D_0,\qquad \delta_E>.06459.
$$
The same price intervals and eight decreases hold after inserting **sixteen common live neighborhoods** on the last four levels as in R3310. Fourteen contain accurate intervals with price below $.01$ ppb. The two late failures remain. In this version use the endpoint comparisons of R3310.

**What changes under refinement.** On 13 enlarge the $(180,123,66)$ band to include $(256,164,73)$, and replace the original cubic interpolation of a solve at 33 clocks followed by degree-64 polynomial interpolation by a fit on 73 clocks to all 119 fields in R3247. On 9 use $(249,143,77)$ instead of $(180,123,66)$. Use position, velocity and acceleration at eleven clocks and fit on 21 cosine clocks, in place of the position solve at 17 clocks in R3179. This is an adjustment of the time law, with the final degree on 9 decreasing from 32 to 28. The independent verification grids and their sizes play no part in defining the two motions.

## Unchanged pieces

In R3227 on pieces 9 and 4 one may take $d=.012$ as in R3203. The R3227 reports have native mass below $1.79$, spectral control mass below $.008$, combined correcting mass below $.00055$ and absolute correcting clock mass below $4.18$. With lengths $18,6,132$ the correcting contractions and exports therefore still satisfy R3203's allowance. The shoulder needs no denominator clearing, so radial degree $32$ suffices for both approximation terms. In R3227's cubic formula use
$$
 e_1=\frac3{128}(32\pi/112)^4,\quad
 e_2=\frac3{128}(294\pi/864)^4,\qquad
 e_1+e_2+e_1e_2<.047 .
$$
With $A'=.878619,.58643$ respectively, the price at the tested times is bounded by
$$
 \frac{(A'+1.563\cdot.012)/.953+.002}{1-1.32(.013412+2\cdot10^{-7})}
 < .961,\ .649
$$
in the same order. Consequently the whole shoulder of 9 costs below $1.182(.961+.00475+.000201)+.00475+.000201<1.147$ by R3227.

For 9 apply the preceding formula cell by cell with the local $A',k$ in place of $.878619,.013412$. This uses the actual R3227 shoulder report. The largest bound on the 867 cells whose result is below $.949$ is below $.948890$. Repeat the full test on the other 114 cells with 640 cosine intervals for degree 64 in time and R3359's two spatial tests with 112 radial and 480 angular intervals per quadrant, degrees $32,294$. Thus
$$
 m_{\rm new}\le1.013\left(
 \frac{\min\{1.32(m+.012),\,1.002(m_8+2.22\cdot.012)\}+.002}
 {1-1.32(k+2\cdot10^{-7})}+.000201
 \right)+.000201
$$
using the maximum inside the parentheses over tested times on each cell. Indeed $\sec(\pi/20)<1.013$, the ordinary spatial product is below $1.32$, and the two eighth-order errors and their product sum to less than $.0019$. The mass tests for the repeated cells use upper thresholds $1.91,.001,4.70$ for native, correcting and preconditioner bounds and absolute clock sum below $4.18$, still within $.012$ by the same arithmetic as above. The combined result on all 981 cells is below $.948890$. This refinement changes only the verification mesh.

[Active cells](https://github.com/Rogerhu12/math-research-public/actions/runs/49100815526), [source](https://github.com/Rogerhu12/math-research-public/commit/9ac135e78e3e2eb52a3a07a711c3b68bd0cfc9da). Report SHA-256

    62ad7937ab7c02f33c6d42c1f07c29fa8fa44a199d58394181c95c9dc40ca36f

For 4 the R3179 FRESH_JETS report gives $|d(Y_*-Y_R)|<4.91\cdot10^{-7}$ in ordinary shoulder coordinates for the added increment. In the R3227 time argument the two R2618 degrees are now $29,34$. Replace the high square by $.0024$ ppb since $10^9(1.002\cdot10^{-9}+4.91\cdot10^{-7}/.22477)^2<.0048$. The remaining degree is at most $29+34=63$, with 164 cosine intervals. Thus the whole shoulder price is below
$$
 1.216(.649+.0024+.000201)+.0024+.000201<.796
$$
since $\sec(63\pi/328)<1.216$. The R3227 disk bounds are unchanged.

The price on 9 of $U$ remains above $.844$ by R3227. All pieces except 9 and 13 are below $.796$ by the updated bound on 4 and R3227, R3299.

## The late piece

**Inverse with the endpoint maps retained.** In [R3247](../notes/2026-12-13-time-interpolation-on-six-physical-pieces.md) take piece 13 and the fourth fitted row at each of the 73 saved dyadic nodes, column 2 in zero-based storage. Use the same rational interpolation there in exact arithmetic. The zero first and last fitted rows leave both exterior positions unchanged. R3247's 119 fields, the 15 R2874 interiors, the two endpoint corrections and the initial correction give 137 columns.

**Full metric.** Use R3179 with numerator degree $144$ over $D^2$, hence 576 phase intervals on the shoulder and 360 on the disk. Use 96 radial cosine intervals and 432 angular intervals per quadrant. For the same degrees $34,322$ the ordinary multiplier is below $1.46$ and the eighth-order shoulder multiplier below $1.009$ by R3359. Test the same cells and the same transformed Grams as there, using the R3179 time extension with multipliers $1.083,1.237$ in chart order.

Here are arithmetic details for the more numerous fitted coefficients. For each field column $j$ let $b_j$ be the sum over constituent layers of the largest absolute coefficient mass of any one of the six Cartesian derivative entries after layer export. For the clock matrix $U$ use $\lambda=\max_i\sum_j |U_{ij}| b_j$. With row sums of $|U|$ below 301 and at most 145 columns, the added block has raw entry error below
$$
 \left[3(145+6+73)+25\right]\lambda\,2^{-53}+10^{-24}.
$$
The three contractions enter by the ordinary R3179 bound and the extra 25 pays for the at most seven layers, coefficient, clock and spatial exports, and the rounding of $\lambda$. Indeed the coefficient masses are counted before cancellation across layers, all spatial table entries are bounded by one, and every $2^{-142}$ absolute error is multiplied in aggregate by much less than $10^{15}$. In the two charts the absolute clock sums are below 37, and the weighted masses below $.00167,.01646$. In particular all correcting entry errors are below $2\cdot10^{-15}$.

With the programmed grid reserves $.015,.055$ on all 1056 shoulder and 692 disk cells, the resulting bounds are $<.757794,.326829$ respectively. Use the same native and spectral masses and preconditioner bounds as R3359. One may take $.012,.020$ in place of those two reserves. On the shoulder use R3203 for native mass below $1.79$, single-control spectral mass below $.008$ and preconditioner bound $4.67$. On the disk these are $7.20,.022,1.56$. Thus the R3111 disk raw entry cost is below $[343(7.20)+18960(.022)]2^{-53}+10^{-14}<3.4\cdot10^{-13}$. With raw Frobenius norm below 19 this gives transformed tangent error below $2\cdot10^{-12}$ and Gram difference cost below $1.2\cdot10^{-11}$ on the grid. Both reserves include $.002$ for the radial approximations. The upper price decreases by at least $1.083(1.46)(.003)$ on the shoulder and $1.237(1.46)(.035)$ on the disk by the formulas in R3359 and the time multipliers used here. Thus the two chart prices are below $.753051,.264$. For the lower price the raw shoulder maximum is above $.645426$ with initial defect below $.013412$, whence
$$
 \min(M(U),M(V))\ \ge\ \frac{.645426-.012}{1+.013412+2\cdot10^{-7}}>.625 .
$$

**Curvature.** Denote the new rational correction by $A$ and take $P$, its degree-104 polynomial interpolant at ordinary cosine nodes. Insert the latter in the R3179 signed curvature test. The cosine matrix has total absolute mass below 3000. For each component the contraction of these 119 fields contributes at most
$$
 3000(3\cdot119+10)2^{-53}+10^{-22}<1.3\cdot10^{-10}
$$
to the sum of absolute jet coefficient errors. Thus one may allow $6\cdot10^{-10},5\cdot10^{-8}$ for all tangent and Hessian errors as in R3179. At stretch above $.19$ the resulting normal error multiplied by 301, the short Gram arithmetic and the Hessian error still fit the $6\cdot10^{-6}$ reserve.

For $A-P$ use numerator degree $104+16=120$ over $D$. Test the 289 R2686 phase nodes with first power of $D$ and multiplier $1.262$. At each node bound each jet norm by the sum of absolute power and angular coefficients per component, then the Frobenius norm with mixed Hessian counted twice. This sum of norms is itself a norm on the coefficient arrays, so taking its supremum commutes with taking all dual unit linear functionals. Therefore the scalar R2686 estimate multiplied by this maximum controls the entire jet. Since the absolute clock masses of the differences are below 300, the same contraction estimate adapted to one time fits the absolute $10^{-9}$ in that calculation. Add these bounds to the old rational perturbation of R3179. For the position use the same phase test directly on $A$ and R3179's spline control bound.

[Late metric](https://github.com/Rogerhu12/math-research-public/actions/runs/49090262550), [source](https://github.com/Rogerhu12/math-research-public/commit/b277d7e19876b20e9ccec1cd09952abc14c51ecb), [late geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49090288963), [source](https://github.com/Rogerhu12/math-research-public/commit/f08f889371238a51c5c9c875bef6ca6d8dfa14ad). SHA-256 of the two full metric reports, then the two initial geometry reports, shoulder first

    a8ee82106c1b98b434d53e999cf7e72a7266ca52061072ec0004c30d3246c521
    903a266fe6eb548c6cbd0f84ec3bf25fc9922b2035cb3051a177cc5dc7d86438
    a84698f8e5b0307e3c7a30b09b45b8d471a5564e6629cc6b71cc2eb6c508a9a6
    cff8ca9c11120a00377d605e1a33c96a617171a1f6c892c97e9f1ae51c15982a

## The ninth piece

**Restoring both boundary positions while retaining the solved interior field.** On piece 9 take the position increments $Z$ from the eleven cosine clocks in the R3207 solve, on the $(249,143,77)$ physical space. The increments at the two ends are not constrained to vanish in that solve. Put $z=1-2u=\cos\theta$ in local time, and use
$$
 T=1-\left(\frac{16z^4-12z^2+1}{5}\right)^2,\qquad
 \widetilde Y=Y_R+T I_{20}(H_{10}[Z]).
$$
Here $H_{10}$ is the piecewise quintic interpolating the computed position increment and its first two derivatives in local time, as in R3255. In the implementation derivative field $k$ is divided by $8^k$ and the corresponding interpolation weight multiplied by $8^k$.

Here the factor subtracted from one is the normalized square of $\sin(5\theta)/\sin\theta$. Consequently $0\le T\le1$, $T$ vanishes at both ends, and $1-T\le1/(100u(1-u))$ in the interior. This degree-eight factor is chosen to keep the entire position increment within degree 28, the R2618 background degree on this piece. Thus the new positions agree exactly with both neighbors of R3179 and require no change to the other pieces.

Use the first arrays in archive 16660706126 from [run 49067954791](https://github.com/Rogerhu12/math-research-public/actions/runs/49067954791), specifically all three columns of field 9 in the position state committed to the artifact before the held-grid stage failed. No error or curvature estimate from that run is assumed.

**Verification.** Apply R3179 with the following parameters. There are 33 new fields and no denominator in time. Test degree 56 at 225 cosine clocks with time multiplier below $1.083$. Use the same two approximations from R3203. The band now has 77 slots and maximal frequency 153. For the transformed Gram use degrees 34 and 338 with 96 cosine intervals and 432 intervals per quadrant. The secant product is below $1.46$. The shoulder eighth-order tensor estimate costs less than $1.009$, by the same formula for $e_1+e_2+e_1e_2$ as in R3359. The correcting contractions have total length below $43+6+77+1$, and the reserves of R3179 apply. On shoulder cells with correcting row mass below $.001$ the program uses $.015$ as in R3359, since the absolute clock sum is below $4.67$, the native mass is below $1.91$ and the R3203 arithmetic applies. In the geometry calculation the additional field uses the degree-28 cosine transform. Its angular length 154 and time length 29 fit the same component allowances. Piece 9 has no rational hull perturbation.

[Ninth metric](https://github.com/Rogerhu12/math-research-public/actions/runs/49087144724), [source](https://github.com/Rogerhu12/math-research-public/commit/4143cc3db957665cc95a1dbb793bcc7ff9fb0f80), [ninth geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49087168367), [source](https://github.com/Rogerhu12/math-research-public/commit/2744f1dd85e7fbe3fdddf6187a62f3324c4010f1). Original report SHA-256, same order

    0adc9abc06742a39977e5ee0dafc92778b9707ce266df0ba621e33a32f433f52
    16a2475b96684a0de828fa66345c38fc565bcea037849ce30fec1269ca0f7fac
    c5c14584ef309cff7985dde1ca97418e463b9242e1c4645e002c8c69887cc271
    fbd52f71d3eac8b363584649b7b498177b46f66f91d4787a34dba26b256ceb20

## Seam and geometry checks

For the ninth metric and both pieces' new geometry reports use the corrected shoulder evaluations of [run 49093221683](https://github.com/Rogerhu12/math-research-public/actions/runs/49093221683), [source](https://github.com/Rogerhu12/math-research-public/commit/cc96909b26fb25b2dae95e59de31bc879d1072f6), on the last cells only. In those original verification scripts a lower-case letter had replaced the upper-case $B$ in the endpoint matrix. With the notation there its last row must be $(C,-(B+C),B)$, as in R2546. This error affects neither the solved coefficients nor any disk evaluation. Discard the affected shoulder tests and their position bounds. The late metric and active-cell scripts already have the correct row throughout.

Indeed on a shoulder knot list $K$ of $n+1$ entries only controls $n+2,n+3,n+4$ are computed from this matrix. Cell $i$ uses just controls $i,\ldots,i+5$. It suffices to repeat from the earliest $K[-4]$ among the actual fields, counting indices from zero and using $K[-1]$ for the last knot. The new calculation starts at that common partition index for the geometry and at or before it for the metric. For the latter use the running maximum through the preceding index and the full repeated tail maximum. Take the position bound from the corrected controls, and use the larger jet bounds of the two tests. Only the signs and stretch on retained cells of each test are used.

On 9 the original running maximum through cell 850 is below $.461720$, the corrected one from 851 on below $.067641$. For the geometry on 9 use cells $0,\dots,860$ then 188 corrected cells. On 13 use cells $0,\dots,879$ then 176 corrected cells. The first failures recorded in the original tests are at 1043 on 9 and 1047 on 13, beyond both retained prefixes. Both corrected tails pass with signed margins above $.00000237,.0030184$ respectively. Here are the resulting bounds, with derivatives in the R3179 scaled frames.

Piece | Chart | Cells | Price | Polynomial stretch above | Added position | Tangent | Hessian
---:|---|---:|---:|---:|---:|---:|---:
9 | Shoulder | 1049 | .461720 | .20829 | $1.897\cdot10^{-7}$ | $2.135\cdot10^{-6}$ | .000800
9 | Disk | 672 | .291989 | .81763 | $8.862\cdot10^{-8}$ | $6.730\cdot10^{-7}$ | .002529
13 | Shoulder | 1056 | .753051 | .21231 | $1.111\cdot10^{-6}$ | $.000155754$ | .452255
13 | Disk | 692 | .264 | .81764 | $1.723\cdot10^{-7}$ | $1.791\cdot10^{-6}$ | .006001

Corrected tail report SHA-256 for the metric of 9 and geometry of 9 and 13

    45fbdbe20ccd22d6d4a299e0eaadbcc554982eab91ef4968143cc3c3089a88e9
    89176ac40a345a166a26379545987f4960d3fb7d1abc34d1b3c4a0d8388358d8
    c8eb53858d4c0128a77b30253303eead2eea8ab195e8c1fcf658271259d5be02

All curvature signs pass at $3.02378$. The rational perturbations are below $.000025,.043$ in first and second jets on both charts, including the original rational hull. The added field bounds in this table give the R3179 global tube criterion, multiplying the disk derivatives by $17/16$ and $(17/16)^2$ as there. The matching exterior maps and the unchanged remaining pieces give spatial $C^2$ continuity of the whole movie. All other prices satisfy the preceding unchanged-piece estimates.

## Sixteen common positions

Include $U,V$ in the maximum of the R3363 cutoff differences. None of the fifteen supports there intersects the changed ninth interval. At $.622$ the frozen center is unchanged, so the R3306 support price on the last level is unchanged as an upper bound. At $5/8$ the common old price is below $.196$ by R3359. The differential difference between its third and second positions has regular Frobenius bounds $4.856,.814$ in millionths on shoulder and disk respectively by the last column in the same FIXED_TOTAL lines. Adding the live change and dividing by $.22477,.85$ gives a variance cost below $.47$ ppb. Thus the transition to the live second position costs below $.231+.47/4<.35$. The inner transition is identical to R3363.

The R3179 interpolation proof between the two frozen positions applies with $p=.00000486$, $q=.454$, $H=401$ and $\sigma=.199$ by the geometry table and R3363. Here the small first difference uses the direct FIXED_TOTAL comparison, while the second may use $.452255+.001147$ on the shoulder, and $(.006001+.003852)(17/16)^2$ on the disk. With $r=p/\sigma$ and $k=3.02378$ the signed loss including the live allowance is at most $(2kp^2+2rq+3Hr^2)/8+3\cdot10^{-8}<.0000030$. This costs less than $.00010$ in the curvature bound. Therefore all fifteen insertions preserve the full reach and displacement estimates of R3363. Before and after insertion all fifteen supports cost below $.56156$ ppb. In view of the lower bound $.625$ the true global maximum is exactly the same.

Add also the R3310 insertion at the stored $19/48$. Its entire support lies inside the unchanged eighth piece. Thus the six earlier decreases of R3310 and the new two price intervals all hold together. The lower witnesses on 9 and 13 persist. Indeed for $U$ all supports including this one cost below $.707$, so its true maximum stays exactly the same. For $V$ the live chord on this additional support costs at most
$$
 (1-a)M(V)+.009904a+.146a(1-a)\le M(V).
$$
Even if a maximizing time lies inside the new support, move the witness to a boundary of its component as in R3246. Through the center the regular differential changes by at most $2\cdot10^{-16}$, so this final insertion costs less than $.000004$ ppb in the lower bound on the former maximum. The lower witness above $.625$ already lies on 13 and needs no such allowance. All sixteen common laws use the same material labels and no local similarities.

## A positive step on the ninth piece

Use any continuous weight $0\le s(t)\le1$ on $V$ in the chord between $U$ and $V$. Only piece 9 changes. By R3227 and the table, on the shoulder the differential of the step is bounded by $2.83\cdot10^{-6}$ in ordinary coordinates. The disk uses the table plus $1.044\cdot10^{-6}$ and the regular factor $17/16$. With $p=.00000283$, $q=.009$, $H=400$ and $\sigma=.199$, R3179 gives the full reach comparison also on the chord. Dividing the respective differential bounds by $.22477,.85$ gives a variance below $.160$ ppb. For any constant $0<s\le1$ this implies
$$
 M(U)-M((1-s)U+sV)>\min\{.048,\ s(.222+.160s)\}.
$$
Indeed away from 9 the unchanged cost is below $.796$, and on 9 the new price is below $.462$ while the old maximum is above $.844$. This works equally with the sixteen insertions. Continuity supplies all the intermediate prices.


**The later common interval.** One may keep the R3334 replacement on the stored interval $[.697,.703125]$, including its adjoining transitions, also on both new levels. Use there exactly the formula at the last level of R3334, since the present two changes are supported on 9 and 13 and the old maps on this later region are identical. This retains its $.00973$ ppb bound on the interval. The same earlier bounds apply on its transitions. Neither the witnesses on 9 and 13 nor the positive step estimate changes.
