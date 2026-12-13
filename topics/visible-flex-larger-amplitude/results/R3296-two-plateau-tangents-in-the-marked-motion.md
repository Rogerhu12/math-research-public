# R3296. Correcting both ends of a limiting interval by one material field

Keep the R3268 solution, the selected R3276 update on 223–228 and the R3280 addition on 171–179. The two largest control entries after these steps are 174 and 178, outside the R3280 strip. For $k=174,178$ use a new material field $D_k$ at **both** knots $k,k+1$, zero at every other knot. Interpolate linearly in physical time. The new field is therefore constant on the central interval and tapers on both neighboring intervals. Its coefficient in time is called $c$ below. No common endpoint of the two supports has a nonzero new field.

## Geometry and simultaneous support

Use only the ambient field before projection onto $X$ for $D_k$. Thus the graph height and the moving surface as a set are unchanged. The coefficient space consists of three cubic tensor splines on each of two meridian strips
$$
 [ .34,2.32 ],\qquad [ 5.80,7.92 ].
$$
Each uses 56 uniform meridian spans with binary breakpoints and 72 exact angular spans per quadrant. Use the angular reflection rules of R3212 and the first and last three meridian controls zero. The components and their first two derivatives vanish at the two outer meridian edges. Extend by zero. The two strips do not meet one another or the R3280 support. Their three label fields are thus pointwise disjoint, including derivatives. At most one field spends the remaining quarter in the R3280 label budget at any given point. There is no change in the R3280 curvature test involving the height over neighborhoods.

For a strip let $A$ be $\sqrt3$ times the largest absolute coefficient in nanounits before expansion. The reflection factors have magnitude at most one. Let $s_*$ be the shortest meridian span. For the first strip put $B=C=1$. For the second take the R3212 bound $B$ on $|ds/dr|$ in the physical disk and $C=1/r(7.92)$ rounded up, with the last coordinate taken at the stored breakpoint. The bound on the full differential in the flat comparison coordinates is
$$
 d=6A\sqrt{(B/s_*)^2+(144C/\pi)^2}.
$$
Indeed the derivative controls use three times the first differences divided by lengths of overlapping triples of knot spans, including repeated boundary knots. Every nonempty denominator is at least the minimum positive span. In disk coordinates the two derivatives pick up the inverse radial derivative and $1/r$, respectively. It suffices for
$$
                    A<25,\qquad d/.21999+4A<25000 .
$$
The R3212 projection estimate then supplies the remaining quarter for both label size and differential. Test these inequalities on the final binary data by 256-bit ball arithmetic. Any common multiplier in $[0,1]$ remains admissible. All claims of R3228 concerning the original metric, reach, labels and endpoint witnesses therefore still apply.

## The same fit on three consecutive intervals

Fit the two separated strips independently for each $k$. Use each strip's breakpoints together with two shifted samples per span at phase $.41$. Include the coordinates of the R3280 largest temporal control on interval $k$ and each of the five largest direct contacts, taken separately by time on each evaluation grid, when in the strip. Also include the R3264 fixed contact coordinates in the strip.

Let $R$ be the full old signed control array on those three intervals, restricted to the strip. Its old field there is the original R3268 field. Use the 19 controls after the first endpoint on the first interval, all 20 on the central one, and the first 19 on the last. The omitted two are fixed. Counting the common ends twice here affects only the fitting weights. In the linear proposal let $J$ be the R3260 Jacobian at zero restricted to the three label components. The entire new response at control $i$ is $c_i Jx$. The factors $c_i$ in order are $1/19,\ldots,1$, twenty ones and $1,\ldots,1/19$. Consequently the proposal normal matrix divided by $\sum c_i^2$ is just $J^*J$, with off-diagonal entries of the Gram response counted twice. Add $.002$ times the R3260 label penalty and use its diagonal scaling. Apply the common spectral threshold of R3284, using three groups of twenty steps, with mass per input matrix $.00011,.000025,.000006$ and the same relaxation and dual restart.

For a trial $D$, write $L,R'$ for the two old endpoint fields of a physical interval, $u,v$ for its two endpoint coefficients of $c$, and $a,b,e$ for the three degree-two Bernstein weights elevated to index $j$ of degree nineteen,
$$
 (a,b,e)=\frac1{342}\big((19-j)(18-j),2j(19-j),j(j-1)\big).
$$
With $q$ the symmetric polarization of R3268 the extra response used for ranking trial vectors at multiplier $z$ is
$$
 z(2au+bv)q(L,D)+z(bu+2ev)q(R',D)+z^2 c_i^2 q(D,D).
$
This proposal uses the square of an elevated linear weight in its last term. To obtain the exact response one must use the elevated square $au^2+buv+ev^2$ in place of the ordinary square $c_i^2$. They agree on the central interval. On a taper the ordinary square is larger by $(u-v)^2j(19-j)/(19^2\cdot18)$. The discrepancy is confined to this proposal stage, which tests eighths of the admissible increment with thresholds 24 and 24000 in the two geometric inequalities. Every winning binary vector is checked separately against 25 and 25000.

For the final comparison use the actual degree-nineteen responses of the two endpoint fields on each interval, including both gradient squares with their Bernstein weights, and the five direct graph samples of R3280. On each group of three intervals take one multiplier for both strips from the R3280 list including zero. Disallow any increase of either price on either grid. The two groups can take different multipliers. The rest of the R3276 and R3280 records are fixed. These finite grid comparisons leave the continuum price to be enclosed.

## Selected update on the actual clock

The [source](https://github.com/Rogerhu12/math-research-public/commit/237c702aa6ba245ec71e105aea0e882f1669fce9) in [job 151115192766](https://github.com/Rogerhu12/math-research-public/actions/runs/49125178776/job/151115192766) takes one half for the first field and one quarter for the second. At each center the larger steps up to and including one attain the same four displayed maxima. The table gives upper roundings for the two geometric quantities before this last multiplication, in nanounits.

Center | Strip | Size | Projected differential
---:|---|---:|---:
174 | Shoulder | 1.852 | 2727
174 | Disk | .827 | 6891
178 | Shoulder | 2.434 | 3584
178 | Disk | 1.779 | 14830

The largest prices across both grids on each affected group of three physical intervals are as follows, in ppb.

Group | Prior controls | New controls | Prior direct | New direct
---|---:|---:|---:|---:
173–175 | .963484 | .905366 | .947105 | .905366
177–179 | .943120 | .876850 | .922323 | .876850

After keeping all the other intervals, the maxima over the **entire 392-interval list** are

Grid | Prior controls | New controls | Prior direct | New direct
---|---:|---:|---:|---:
Shifted | .951283 | .905291 | .933343 | .905291
Partition | .963484 | .905366 | .947105 | .905366

The new leading pairs are intervals 175 and 176 on both grids. At full strength on the first group the partition control on interval 175 is largest at its right-hand endpoint, at the waist-strip coordinates $(.023134275446070218,.04363323129985824)$. This point sees no change from the two new strips. In particular it has the same price at the selected half strength. On that grid intervals 204 and 205 retain a control above $.88773$. These locate the next material and time supports for improvement. The geometry and the weaker form of the price transfer cover the smooth sphere, while the values in the tables refer to the sampled spatial comparisons.

Artifact 16681382217 contains the four new binary vectors and their hashes in `plateau-393-summary.json`, SHA-256 `ef8860791ce6bda61bc40d30159488d8c52abcd925520108f720b66542468f70`.
