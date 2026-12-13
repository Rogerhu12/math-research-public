# R3307. Two continuous B blocks reduce the peak off piece 13 below .521321 ppb

On the full closed interval from the stored $1/3$ to $1/2$ replace pieces 8 and 9 of $Y_*$ by the motion below. It has the same exterior Cartesian positions and a different common position at $5/12$. Its true peak on this whole interval and the whole sphere in the original $g_B$ is below $.521321$ ppb, a local decrease of more than $.322679$ ppb by R3227. The bound persists after inserting the live R3310 neighborhood of $19/48$. One may attach this pair to the unchanged B pieces in R3231, including its $5/8$ and ordinary insertions, and keep the full reach, endpoint and amplitude bounds.

**One new material point correspondence at the shared clock.** Start on pieces 8 and 9 of $Y_R$ in R2874, using the same $g_B$. Retain both physical exterior maps at the stored $1/3,1/2$. At the stored $5/12$ they meet at a newly solved Cartesian position. On the R2546 band enlarge the R3207 knot lists by adding the midpoints of the cells of index $1\bmod3$, counting from zero, with 84 angular slots per component. Use all the R3207 pole, seam and symmetry rules.

On 8 use order 40 at the phase extrema of R2686 with the first power of the denominator $D$. Thus the phase in the angular coordinate $u=(1-\cos\theta)/2$ is $40\theta-2\arg q(e^{i\theta})$, equally spaced in increments of $\pi$. On 9 use order 24 at ordinary cosine extrema and $D=1$. Treat each stored node $u_i$ as an exact binary64 number.

In the R3099 notation train one position at each of the 65 distinct times, including the two exterior times. Use four midpoint radii per cell and 241 midpoint angles plus boundaries. From the old motion do two consecutive local solves with exponent and damping pairs $(.28,1.3\cdot10^{-11})$, $(.39,4\cdot10^{-13})$, cap 24 and mean addition $10^{-28}$, with the free waist. At each solve take $z=T(r)$ and twice replace $z$ by $T(r+Q(z))$. Among the step sizes $0,.3,.5,.7,.85,.95,1,1.05$ take the one minimizing the peak plus 1.8 times the Frobenius root mean square. Let $Z_i$ be the cumulative actual position increment after the first or second solve as specified.

In either case interpolate $\{D(u_i)Z_i\}$ by a single polynomial and divide by $D$. In the first version zero the exterior value of $Z_i$ before interpolation. In the second use all $Z_i$ but multiply the result by
$$
 1-\frac{x(32x^2-32x+6)^2}{36},
 \qquad x=1-u\ \text{on 8},\quad x=u\ \text{on 9}.
$$
The expression subtracted is $\big(U_5(\sqrt x)/6\big)^2$ in terms of the second-kind Chebyshev polynomial. This taper vanishes at the exterior end and equals one at the shared end. Both versions therefore yield a single continuous motion if the solve number agrees across $5/12$.

For the two spatial checks use $(3,.317,287),(4,.863,307)$ in R3099 notation. In time use the union of twice the fitted order with the same denominator, the ordinary cosine grid at this doubled order, and $(i+\text{shift})/17$, $0\le i<17$.

**Joint fit on 8 and 9.** The numbers below are sampled nonlinear prices in ppb, rounded upward. The columns use the exterior conventions above. Select the first solve with its outside endpoint zeroed on 8 and the first solve with the taper on 9. Both use the same new position at $5/12$. There the observed old peak $.375289$ on the first grid drops below $.075949$ and on the second the old peak $.373893$ drops below $.071171$.

Piece | Shift | Original | Zero 1 | Zero 2 | Taper 1 | Taper 2
---|---:|---:|---:|---:|---:|---:
8 | .317 | 1.191245 | .409453 | 2.886536 | .510919 | 2.426134
8 | .863 | 1.194540 | .406936 | 2.887043 | .513657 | 2.432047
9 | .317 | 1.185744 | .440672 | 1.714057 | .274474 | .588325
9 | .863 | 1.196567 | .440695 | 1.709589 | .273488 | .602530

Reweighting a second time improves the shared position locally, yet worsens every interpolation. For example on 8 the zeroed second update peaks near $.53923$ on both independent checks at more than twice the old error.

[Fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49085867662), [source](https://github.com/Rogerhu12/math-research-public/commit/fe97fe221cd8e387e58f548344d9ebdb641dce3d), artifact 16666641340. State and report SHA-256

    0c36316a5d6960bcc2854a701fa939e524c8707a5aa61913481ff9b90cc4c328
    f016d5b543bd742a7be4e0142bb8ee772cf2d86437f69d198602ddd5d21154c0

**Full metric.** Retain the exact input arrays and rational interpolation law above. Use the R3359 test with numerator degree
$$
 n=2\max(28+\deg D,\ m+b)
$$
for the squared length over $D^2$, where $m=40,24$ in piece order, $b=5$ for the taper and zero otherwise. Thus use $4n$ phase intervals of R3179 with whole-time multiplier below $1.083$ here. The corrected block has at most 59 columns, 84 of each parity in the angular variable and a total contraction length below 150. On both charts use 96 cosine intervals and 480 angular intervals per quadrant for degree $34,366$. The ordinary multiplier is below $1.44$ and the eighth-order multiplier on the shoulder is below $1.009$, by R3359 with these numbers.

**Full geometry.** On 9 the added term is polynomial, so take its exact cosine transform with $24+b$ intervals. On 8 let $A(u)$ be the added rational combination of the 41 physical fields. Interpolate it by a polynomial $P$ on 73 ordinary cosine extrema using the exact rational law above. Add this signed term to the R3179 jet expansion. Evaluate $A-P$ on the R2686 phase grid with numerator degree 88 over $D$ and 212 intervals, testing the phase residual as in R3179 with the first power of $D$. At each time take the sums of absolute coefficients of the resulting Cartesian jet in both spatial variables and then Frobenius norms as in R3179. The maximum of each norm multiplied by $1.262$ bounds the rational perturbation in the corresponding jet, by scalar linear tests and the phase norming inequality. Add these two perturbations to R3179's original rational perturbations before applying the signed curvature tests.


The absolute clock sums on the two pieces are below $28.61,6.01$. For the reserve $.023$ on 8 use R3179 with $59+6+84$ in place of the total length, $28.61$ in place of 49 and the same mass bounds. On 9 the small reserve $.015$ is used only on cells with correcting mass below $.001$, so the R3203 correcting estimates apply as in R3231. The total cosine coefficient masses of the added terms on 8 and 9 in the geometry test are below 55 and 27. Use the contraction bounds of R3363, with final angular length 168 and at most 73 time coefficients in the new component. The original time series has at most 121 entries. These lengths still fit R3179's total error allowances.

**Reports.** Correct the last shoulder cells for both pieces as in R3231, using the same [seam run](https://github.com/Rogerhu12/math-research-public/actions/runs/49093221683) and the corrected position bounds. Discard the original tail results for the affected cells. The disk is unchanged. The two original shoulder metric reports through index 900 have running maxima below $.529118,.347062$.

The corrected metrics starting at cell 901 are below $.082988,.066745$ respectively. For both geometry tests use the first 918 original shoulder cells and replace the remaining 214 cells. The first failure in either initial report is at 1125. Both corrected parts pass, with signed margins above $.00001954,.00000246$. The resulting bounds are in the R3179 scaled frames.

Piece | Chart | Cells | Price | Polynomial stretch above | Added position | Tangent | Hessian
---:|---|---:|---:|---:|---:|---:|---:
8 | Shoulder | 1132 | .529118 | .20850 | $8.099\cdot10^{-8}$ | $3.754\cdot10^{-6}$ | .000921
8 | Disk | 720 | .235233 | .81763 | $4.842\cdot10^{-8}$ | $1.146\cdot10^{-6}$ | .001873
9 | Shoulder | 1132 | .347062 | .20838 | $5.864\cdot10^{-8}$ | $2.208\cdot10^{-6}$ | .000715
9 | Disk | 720 | .278765 | .81763 | $5.379\cdot10^{-8}$ | $1.047\cdot10^{-6}$ | .002266

SHA-256 of the corrected tail reports for metric then geometry, 8 followed by 9

    7c187b385052995faf0e21f75210b5fde2d2238e5e8c3d5e036d25ba3254b1ff
    fa2a1b24de5a3a90a2d9972d8850d00ca277e13787d6efbec139ede51d7f1a71
    f8860b36e8b5e55f9b189ec21b8904a6ce224adfc443606bf8f0c2812db7d8f5
    1d084250970162976f8e80c7aa4ea0b757c19cb46c3f063a06979bd4507a5b1f

**Sharper shoulder price on 8.** The clock sum $28.60783\ldots$ exceeds $13$, so every cell used $.023$. Instead take $.018$. In the R3179 arithmetic the raw entry charge, including all exports and final additions, is below
$$
 [343(1.91)+18960(.008)+3(59+6+84)28.61(.0131)+28.61\cdot7(.251)10]\,2^{-53}
 +5\cdot10^{-15}<1.71\cdot10^{-13}.
$$
The raw Frobenius bound $10$, the preconditioner bound $4.82$ with evaluation cost below $2\cdot10^{-14}$, and two-term products give a transformed tangent charge below $2.4\cdot10^{-12}$. With operator bound $1.11$ the two Grams and short arithmetic cost below $1.2\cdot10^{-11}$ together. This leaves more than $.002$ ppb for the radial truncation. Each shoulder price therefore decreases by at least $1.083(1.44)(.005)$ because both branches have slope at least $1.44$ before division by a number at most one. Thus the new whole-interval bound is below $.521321$.

The signed tests at $3.02378$ and R3179's tube comparison therefore give continuous spatial $C^2$ embeddings and reach above $.3307$ throughout. At $19/48$ the new increment over $Y_R$ costs less than $3.754$ millionths on the shoulder in first derivative. With the R3310 signed estimates, the live variance in ppb for the chord to its prescribed position is bounded by
$$
 \left(\sqrt{.020}+\sqrt{10^9}\frac{3.754\cdot10^{-6}+2\cdot10^{-16}}{.22477}\right)^2<.450.
$$
On disk replace $3.754$ by $1.146(17/16)$ and $.22477$ by $.85$. The new live cost thus stays below $.521321$ because the endpoint term is below $.009904$. For the geometry the table with R3310 gives the same two bounds $.0000124,.0135$ there. The same live insertion preserves reach on the support and fits every earlier live interval since only this one meets the two changed pieces.

[Metric](https://github.com/Rogerhu12/math-research-public/actions/runs/49092034645), [source](https://github.com/Rogerhu12/math-research-public/commit/23e09c25e8d9768a25a9e9d4f80bb83e6902a717), [geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49092329882), [source](https://github.com/Rogerhu12/math-research-public/commit/01f76a6bee5be0ae15ca477306f44d816a7672fc). Original SHA-256 for metric then geometry, shoulder then disk, each in piece order

    2a97f566ec11725236b440265348ada78b4dd6e08796d0aa86e91390d4ac9f6b
    3776e99e9a10b693e808980408d8f0efcde409e2aa3a4d6837b3a8dba04f5aff
    507596fdd052001c697f513124d71add674828bcfc7404f282346553fd171cb7
    1d3aee7cc57c6d2900bcfab780f66d484a8eb6aa9ae5e8d6a13e24d4f9db3ce9
    2c859826ece02e11e543eec04bf21e2c9460228c4663eabafe7408e82f4de69e
    4bacfd16337705da6c1e8792e6cb5ae50058629a22c5da040120b9046eb68397
    860ae3219380706cfd030b8bac00f5dabfde5dccb2104784554d39168a99d813
    4d604a9733bc388f93df178412123e9bb4a966eeea0b4778f04130d56f238703

## Changing the shared clock at one twelfth

On the closed block from $5/256$ to the stored $1/6$ use pieces 3 and 4 of $Y_R$. Apply the same two solves, knot rule, training and independent grids as above. Here $D=1$ and the orders $m$ are both $28$. The 84-slot band has 332 shoulder intervals and 191 disk intervals. Write $A_j,B_j$ for the first and second correction polynomials before endpoint changes.

* On 3 take $B_3$ with the first node zeroed before interpolation.
* On 4 take $(1-u)B_4+uA_4$.

These two maps agree at the shared clock with the second solve there. Denote this candidate pair by $Z$. We will bring the second map back to the old fourth piece near its right endpoint to keep all of R3179's fifth piece. On the two independent tests the selected correction on 3 cost below $.151511$ ppb. On 4 both unblended curves cost below $.306156$, with no assertion here about the blend based on those samples.

**Full tests.** Use the same verification as for piece 9 of this result. The added degrees are $28,29$, the squared degrees after R2618 are $74,68$. Take three times as many cosine intervals and a factor $1.155$ on the nodal maxima after adding $.000201$ ppb, then add the same allowance again. Use 84 cosine intervals per radial cell and 432 per quadrant with spatial factor $1.60$ and eighth-order factor $1.021$. The correcting contraction lengths have sum at most $68+6+84$, and the absolute clock mass is below $6.20$. The smaller $.015$ shoulder reserve is used only with correcting mass below $.001$. In that case the export and contraction charge is below
$$
 (7\cdot7\cdot.251\cdot10+3\cdot158\cdot7\cdot.001)2^{-53}+3\cdot10^{-15}<1.8\cdot10^{-14}.
$$
With the R3203 native and spectral charges the transformed tangent cost is below $1.9\cdot10^{-12}$ as needed. Use the exact polynomial cosine transforms of the new terms for geometry, with the same perturbation allowances as above. All signed tests pass.

Piece | Chart | Cells | Price | Polynomial stretch above | Added position | Tangent | Hessian
---:|---|---:|---:|---:|---:|---:|---:
3 | Shoulder | 1132 | .225687 | .20979 | $6.912\cdot10^{-8}$ | $2.720\cdot10^{-6}$ | .000276
3 | Disk | 720 | .198537 | .81763 | $1.412\cdot10^{-8}$ | $2.632\cdot10^{-7}$ | .000415
4 | Shoulder | 1132 | .324485 | .20873 | $5.060\cdot10^{-8}$ | $2.028\cdot10^{-6}$ | .000231
4 | Disk | 720 | .213054 | .81762 | $1.946\cdot10^{-8}$ | $3.743\cdot10^{-7}$ | .000462

[Physical fits](https://github.com/Rogerhu12/math-research-public/actions/runs/49086609360), [source](https://github.com/Rogerhu12/math-research-public/commit/77574c5f2fffc2a319419d8781a37ab8e5068410), artifact 16669744835. [Combined verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49110722248), [source](https://github.com/Rogerhu12/math-research-public/commit/bd3c846c91c4835624f38d503aba9b236ae51894). This uses [metric](https://github.com/Rogerhu12/math-research-public/commit/3abf1732c61e9bc634104f0b0a148f711393205b) and [geometry](https://github.com/Rogerhu12/math-research-public/commit/0b58a3a1f95279a01c0916e6d20c3203cd94b8d1) with the corrected array identifier. Use only the completed records for 3 and 4 in both charts. The separate fifth-piece metric attempt in this run stopped at a clock assertion and is not used. SHA-256 for the field state and independent report, then metric shoulder, metric disk, geometry shoulder and geometry disk over pieces 3, 4

    7720c0728438164f7c587cc8928a4144bf10f3a10e2584a0ad003012a3ef7519
    75b0b7d4b23b2b99f7d9adace1817eb99329c57d9a64f14fd4f023f7afb17427
    94f580c85921b692d6196307e85b56bb323e644ee0e6e8f94b9766e20043d05f
    93b05306c4f69a8ce8ff3b2bc9c8a77a5de7a130959e9b55b560d51b13b47233
    493f79a064660355cd31c8c2e0c286add890544e9f8432fdbccb4ae30ddad29f
    b765008d92d91ad14994e0c9c7c32c19f5efd377389efff78b52947819b099fa
    70397208dabe2b62b09820d4b3fcb0303b23bbff22ad43a8c033eed9270813cd
    68c38f236fa73612b0549b17ba679fdc0ad7faa15964117b039fbfdd73e75cea
    c53831b688898390d42830484af0366d1e9f0a5b4be265e8c0e763abc3e56b34
    31618e86578d4a2e13bb9daf94c0974d5267b4f5eeb86bf216b2c11aa3753f4d

**A return using the old fifth piece.** In R3227 the shoulder of 5 has all four maxima below $.358594$, initial defect below $.013412$, clock mass below $4.173$ and correcting mass below $.000511$. The R3231 improvement for 4 gives the price at each tested physical clock below
$$
 \frac{(.358594+1.563(.012))/.953+.002}{1-1.32(.013412+2\cdot10^{-7})}<.406.
$$
Hence the whole shoulder costs below $1.262(.406+.000201)+.000201<.513$. The disk costs below $.437$ by R3227. In particular at the common endpoint $e$ at the stored $1/6$, the old piece 4 has price below $.437$ since that clock was tested on 5. Denote the old law by $U$ as in R3231.

The new fourth piece also has $e$ as a tested node. There use the price in the table divided by $1.155$, hence below $.437$. On a left neighborhood of $e$ use the R3306 cutoff $a$ formed with both fourth pieces and $P$, vanishing outside that neighborhood. Take $(1-a)Z(t)+aU(t)$ on piece 4, retaining $Z$ on 3 and $U$ from $e$ onward. At the frozen time use the variance estimate below. The support has price below $.437+.21/4+.000002<.490$ by the R3306 live allowance. Thus the maps meet continuously in spatial $C^2$.

The previous block has true peak above $.5618$ ppb by piece 4 in R3227. Indeed its SURFACE_SLAB line has measured unfiltered peak above $.5813929$ on the shoulder. Use R3231 for the arithmetic reserve there and evaluate $(.5813929-.012)/(1+.013412+2\cdot10^{-7})$. Hence both block changes give strict local decreases on their own closed intervals.

## Global comparison

Starting from $U$ of R3231 replace both blocks as above. Denote this motion by $W$. The change on pieces 3 and 4 misses the seventeen R3342 supports. Outside 13, use R3383 on the fifteen retained intervals and piece 21, R3227 on 14–16 and 25, the preceding improvement on 5 and the new prices on both blocks. The result is below $.521321$ ppb even with all seventeen insertions since the R3306 ordinary supports cost below $.495002$, the R3342 support at $2/3$ costs below $.461002$ and the live $19/48$ bound is below $.521321$. Retain also the common R3334 motion on $[.697,.703125]$. The unmodified version with none of these insertions keeps all five B meshes of R2862. In the version with live positions the law at $1$ is R3294's new endpoint, so the old final mesh is not prescribed. Neither rational endpoint of piece 13 changes from $U$. Its R3231 peak is preserved under insertions and is now the actual full maximum. Thus
$$
 .625<M(W)<.753051,\qquad M(U)-M(W)>.090949\qquad\text{in ppb}.
$$
This gives an alternative ninth decrease after R3279. This comparison uses $U$ as the preceding level, with no claim of a strict decrease from $V$. In particular any further change on 13 with matching exterior positions and price below $.521321$ would strictly decrease the global maximum by more than $.103679$.

**Every positive step.** Mix $U$ and $W$ by a continuous weight $s(t)\in[0,1]$. With or without the live supports their differences vanish outside the two changed blocks. The R3179 shoulder FRESH_JETS bounds for its increment above $Y_R$ on 3, 4, 8, 9 are respectively $.470,.491,.955,.690$ millionths. Adding the new increments in the tables and dividing by $.22477$, and using the disk bounds with factor $(17/16)/.85$, the variance of the step in ppb is bounded by $.21$ on 3 and 4, $.44$ on 8 and $.17$ on 9. On the return near $1/6$ and the live support of $19/48$ this only decreases by the square of the retained fraction. Use R3179 with $p=.00000471,q=.009,H=401,\sigma=.199$ to cover geometry. The signed loss is below $.0000002$. On the return the mixing weight is just $s(t)(1-a)$. On the $19/48$ support first take the frozen mixture, then the R3310 chord with the bounds above, and finally the live change. The total loss is below $.000002$, covered by the same $.00010$ curvature increment.

For any constant $0<s\le1$,
$$
 M(U)-M((1-s)U+sW)>\min\{.048,s(.326+.17s)\}.
$$
Indeed on 8 one has $.707(1-s)+.521321s+.44s(1-s)<.796$. On 3 and 4 the bound $.796(1-s)+.521321s+.21s(1-s)$ is at most $.796$. Only 9 remains, with the new cost below $.348$ and the old maximum above $.844$. The assertion follows by the signed Gram identity.
