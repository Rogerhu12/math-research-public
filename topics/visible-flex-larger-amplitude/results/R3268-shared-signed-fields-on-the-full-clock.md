# R3268. Independent signed fields shared across knots in the full polynomial comparison

Use the R3204 arrays, the R3228 proofs of geometry and the unscaled $P$ of R3116. Treat shared endpoint fields as variables in the **joint price of their incident intervals**. Use the three closed time blocks from knot 169 to 181, from 183 to 198, and from 200 to 212. These cover 39 interval tests in three disjoint groups. The two ends of each block have zero fields. Keep the R3228 path unchanged elsewhere.

## Moving the fields to another physical knot

Take as donors all nonzero R3204 words inside a block. For each donor $i$ let $H_i$ be the minimum of its extended R3228 limits over the layers touched by its time hat. Let $w_i,l_i$ be the maxima of the R3228 bounds on label size and derivative in nanounits at the unscaled word. Set
$$
 D_i=\max\left(H_i,2^{-24}\left\lfloor(2^{24}-1)
              \min(8,100/w_i,10^5/l_i)\right\rfloor\right) .
$$
Omit quotients with zero denominators. The program checks $D_iw_i<100$ and $D_il_i<10^5$ using rational conversions. Use donor $i$ at knot $k$ only if **every** time layer touched by the hat at $k$ was tested for $i$. These tests use the whole layer, regardless of the former physical knot. This allows a field from a nearby knot to be used even at the previously zero knot 179.

At any interior knot use the two independent combinations
$$
 h=\sum_i x_i H_i h_i,\qquad V=\sum_i y_i D_i V_i,\qquad
 \|x\|_1\le1,\quad\|y\|_1\le1 .
$$
Use the same coefficients $y_iD_i$ on the three unprojected components of $W$ so that $\Pi_X W=V$. The inequalities remain sufficient for arbitrary signs. The scalar controls and the sums of the two separate neighborhood maxima in R3228 are convex and even as bounds on the combined field using the donor certificates. Each curvature comparison adds the same fixed base term before taking the supremum. The label comparison uses only its two norm bounds. Thus no sum of the two budgets is required. Affine physical interpolation between consecutive knots is a convex combination at each time, with every donor present then certified on that layer. These are therefore admissible motions under the R3228 construction, including partial attenuation of either list. The geometric statement is independent of the proposal procedure.

## A single exchange on all the coefficients of an interval

Take a spatial label and a $g_*$-unit vector. In the notation of R3240 use $P_j$ for the uncorrected Gram control elevated to degree nineteen, and let $B_j$ be the signed scalar slope control of degree eighteen. For a word $X$ write $D(X)$ for the projected label response, and set
$$
 q(X,Y)=\frac{dh_X\,dh_Y-dV_X\cdot dV_Y}{10^9}
$$
with derivatives taken on the specified vector in nanounits. At index $j$ use the weights
$$
 (\ell,r,a,b,c)=
 \left(\frac{19-j}{19},\frac j{19},
 \frac{(19-j)(18-j)}{342},\frac{2j(19-j)}{342},\frac{j(j-1)}{342}\right) .
$$
For left and right endpoint words $X,Y$ the directional price before taking the sign is exactly
$$
 F_j=P_j+\ell(D(X)+B_jh_X)+r(D(Y)+B_{j-1}h_Y)
       +a q(X,X)+b q(X,Y)+c q(Y,Y) .
$$
Ignore the slope index on an end with zero weight. The formula includes both derivative squares and their cross term. The derivative in an increment $U$ to $X$ is
$$
 \ell(D(U)+B_jh_U)+2a q(X,U)+b q(U,Y) .
$$
Use the corresponding right derivative with $2c$ and $b$. Thus each inequality touches only two knot blocks, even though all inequalities contribute to a single maximum.

For a sign $\sigma$, a current coefficient vector $z$ and a proposed new vector $\zeta$, let $Q_j(z)$ be the homogeneous quadratic part. Impose the linearized constraint
$$
 \sigma\,DF_j(z)\zeta - t\le \sigma(Q_j(z)-P_j).
$$
Indeed $DF_j(z)z=F_j(z)-P_j+Q_j(z)$, an identity also checked on the proposed rows. At each iteration recompute **all** retained derivatives. The proposal minimizes $t$ with a $10^{-6}$ penalty on the sum of the split absolute coefficients. Impose both budgets at every knot and exact zeros on unavailable donors.

On the training grid evaluate every matrix index over all intervals. Add a maximizing signed direction at the worst spatial point of each of the twenty controls and at the largest 34 label-index pairs of each interval. Include tests discovered on an unsuccessful proposal. After truncation toward zero on the lattice of denominator $2^{27}$ recheck the two integer budgets and reprice the complete nonlinear expression. If the entire proposal fails to decrease the block maximum, try fractions $1/2,1/4,1/8$ toward it on the same lattice. Keep the current point on failure. At most twelve proposals are used. The stopping conditions in the code specify a finite search and give no dual bound on the nonlinear optimum.

## Two spatial comparisons and a single stored motion

The proposal grid is $(159,78,.673)$ augmented by the coordinates of the largest forty full-strength direct comparisons in each of R3204 and R3228 on the block, removing duplicates. At the first iterate use the two normalized coefficient lists for the old R3228 selection, truncated onto the finer lattice. Retain the **unrounded** R3228 choice separately as the comparison path.

Replay each new candidate at its quarter, half, three-quarter and full amplitude on the two original R3204 grids. On each grid take both the twenty-control maximum and the direct price on the five physical samples over the entire block. A change passes only if **all four** of these finite prices are at most the corresponding R3228 values. Include the option of retaining the old block. Select among the passing choices first by the largest of the four values and then by their sum.

The coefficient integers, donor indices, two sets of scales and selected factor specify the fields, using exact products and sums of the binary inputs. The archive of binary64 coefficients of the combined motion records the numerical replay. On the common boundary times the zero values agree. Recompute the whole comparison with one set of choices across both grids, retaining the same exterior price over the 295 unchanged intervals of R3204. These decisions use both grids, so neither is an independent continuum bound. The smaller Gram prices require a further spatial enclosure, for example by R3256.

## Replayed prices

The [program](https://github.com/Rogerhu12/math-research-public/commit/2192da1d1423c002bd1b75a44532e740154ba24b) in [job 151088361869](https://github.com/Rogerhu12/math-research-public/actions/runs/49116655670/job/151088361869) chose **three quarters on all three blocks**. Here are the twenty-control comparisons in ppb, rounded upward. The training column uses full strength after the twelve proposals. The other columns use the R3204 grids.

Knots | Final training | Full shifted | Full partition | Selected shifted | Selected partition
---|---:|---:|---:|---:|---:
169–181 | .943622 | .986119 | .985171 | .952412 | .963484
183–198 | .817491 | .905385 | 1.072206 | .875654 | .878231
200–212 | .810482 | .918624 | .990625 | .854449 | .887731

For the central block the partition price at full strength **exceeds** the R3228 comparison $1.052866$ ppb rounded up. This happens despite the small training maximum and shifted-grid improvement. The three-quarter step passes all four comparisons on each block. The complete motion uses the same new coefficients on both grids and keeps all 353 intervals outside the three blocks unchanged.

Grid | R3228 controls | New controls | R3228 direct | New direct
---|---:|---:|---:|---:
Shifted | 1.011181 | .952412 | 1.011154 | .952412
Partition | 1.052866 | .963484 | 1.052866 | .952634

The active shifted-grid maximum appears in intervals 175 and 176. On the partition grid interval 174 gives the largest control but its direct samples stay below $.947105$ ppb. The direct maximum there comes from intervals 175 and 176. The unchanged intervals 225 and 226 still contribute a control price above $.91612$ on the partition grid. The common new price across both grids is smaller than the R3240 choice on each grid. This is a comparison of the same finite tests on the same clock. No strict decrease between the two true suprema is inferred.

Artifact 16679350628 contains the integer choices and numerical replays. The SHA-256 values of the coefficient and report files, in that order, are

* 169 — `6cae5533fbf0e35501224c824e5dd150a1a6491fedc05eb2e2a6f5c5bff61bbf` and `8fb580d98c769a7880f322dacdae854682842211fdd19ea551d97752ef35fe9e`
* 183 — `b5cf06f866587bd55ffb184d1f1720aeb2e9dcfd9e457b42225ade9d1ef275ab` and `6f1a52596411acca84997ec35e4f931706fe8be64daef5b851047c262b176858`
* 200 — `67bfe757d6304c38f427ceebaa3c5a1dbdb0e247217896f8b1217c76a1da6c06` and `bb9fbd12c81e2364d60acbad4cb9837c888ed320a1b3cbf94e053e4f20c061ae`
* Combined — `a880795cfbb3c0a9125d83d72ddc142929ff70b02e522525e7ecc84048d7787e` and `ae94a2de6d943f4b9cc712c1e701eae7cd234e0dcce8b1b4091d570d08cbfb3d`
