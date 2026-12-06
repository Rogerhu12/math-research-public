# R477. Sixteen genuine frozen circular rows and a quantitative full-profile gap

Use the R422 positive metric, complete R407 rim primitive $Q_*$ and its frozen negative circular row $C_*$. Write $D=C_{g_{t,s}}[Q_*]-C_*$, $d_j=\langle D\cos(2j\theta)\rangle$ and $\langle u\rangle=\pi^{-1}\int_0^\pi u\,d\theta$. On the actual [R455 high disk](R455-two-negative-true-cosine-moments-on-the-same-high-double-pulse-disk.md), $(t,s)=(1,0)$, the complete profile satisfies
$$
 \|D\|_\infty>.00191049696,\qquad \langle |D|^2\rangle^{1/2}>.00120876603 .
$$
The same supremum lower bound survives subtraction of any function supported on Fourier modes other than the five physical frequencies $8,14,20,26,32$. In particular it survives arbitrary changes solely to the mean and first three nonconstant cosine coefficients of the *returned row*. This last statement concerns approximation of that row in function space. A change to the positive metric can also change its higher coefficients.

## The pressure observed at the genuine boundary

[R458](R458-a-genuine-first-moment-zero-on-a-strip-of-strictly-negative-fourth-moment-defect.md) pays the two true Hamilton--Jacobi roots, each joined to an all-angle annular barrier and the regular pole. Its pointwise comparison for the corrected R427 primitive traps $a_*C$ between the selected pressure $P$ and its offsets of $\pm.0000746$ on the rim. Consequently the cost for any normalized nonconstant cosine moment is at most $2(.0000746)/(\pi a_*)$. This comparison holds simultaneously for the entire angular row. The oscillation of the difference to $Q_*$ is at most $\Delta=.00000010920409$.

For every even physical frequency $n\ge2$ the genuine input transfer is bounded by
$$
 [42.744+.257(n^2-4)]\Delta .
$$
Indeed the [interior latitude calculation](../notes/2026-12-06-e68bc6c3-matching-full-sides/interior-latitude-prices.md) gives the unrounded multiplier below $42.744$ for $n=2$. In the R414/R471 transport proof the only term changing with $n$ is the angular second derivative. Its coefficient is $I/(\pi a_*)$, with $I<.918255$ and $a_*>1.14$, hence below $.257$. The fixed negative moments are the sixteen [R407 donor intervals](../notes/2026-12-05-a95a6ced-negative-rim-circular-moments.md).

The [rim selector](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/rim-modes-only.mjs) uses the R431 Gaussian selection and the R458 extra root subdivision at the high face, on the pinned Node 24.22.3. In the Gauss code the last argument only allocates and writes the arrays Urows and Vrows and decides whether to serialize them at exit. It never enters the factor recurrence, stage nonlinearity, updates, polar scalar, or output uv0. On the final iteration and radial index zero, Vrows[0][j] and uv0[1][j] both receive the same binary64 variable $v$. The R431 physical-jet code multiplies $v$ by the same stored $a$ to obtain its nonconstant pressure coefficient. Hermite resampling at the first radius has interpolation parameter exactly zero. The selector takes this identical coefficient directly. It calls the original 288-mode numerical selection with all 57 updates. These finite binary coefficients define the pressure already used in the two certified barriers. No convergence assumption on the numerical Gauss iteration is used to replace a true-disk estimate.

At each high anchor the [rational checker](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/rim-modes-sum.py) also checks the first two pressure coefficients against their previously certified intervals of scale $10^{-30}$. It divides the exact binary64 pressure by the interval for $2a_*$, charges both errors above, and subtracts the donor interval. All sixteen resulting enclosures are simultaneous at the asserted parameter. At $(1,0)$ the [short selection and numerical bound](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/center-high-sixteen.json) use the complete rim-pressure vector with SHA-256 1bb2d1232d3f3bd5865016b035e0c945b3cfd8688a793658e4d7449bae3d5a34.

| Physical frequency $n$ | Lower bound for $10^6\langle D\cos(n\theta)\rangle$ | Upper bound |
|---:|---:|---:|
| 8 | $-407.020039$ | $-310.556940$ |
| 14 | $-538.547533$ | $-434.671712$ |
| 20 | $-528.610522$ | $-413.279300$ |
| 26 | $-465.589095$ | $-334.759792$ |
| 32 | $-389.137669$ | $-238.767606$ |

## Detecting the complete mismatch with five rows

Set $c=11/10$ and use the real material test
$$
 \psi(\theta)=\cos(20\theta)|1+c e^{6i\theta}+e^{12i\theta}|^2 .
$$
The five nonzero coefficients of $\psi$, in ascending positive physical frequency, are $1,2c,2+c^2,2c,1$. Since the square is nonnegative and contains only frequencies $0,6,12$, while $|\cos20\theta|$ has only multiples of $40$, one has the exact identity $\langle|\psi|\rangle=2(2+c^2)/\pi$. The sum of the five tabulated upper bounds weighted by these coefficients is $-.0035687004078$. In those sixteen component enclosures the common pressure allowance $B=2(.0000746)/(3.14159265\inf a_*)$ was charged for each row. Before adding the common pressure error back, its contribution to this five-row upper bound was $(2+c)^2B$. Applied once to $\psi$, the same pointwise error costs at most $(2+c^2)B$. Subtracting $6.4B$ therefore proves $\langle D\psi\rangle<-.003833046023$. Duality against $\psi$ proves the supremum lower bound, using $\pi>3.14159265$. Every function omitting those five frequencies pairs to zero with $\psi$. Bessel's inequality gives $\langle |D|^2\rangle\ge2\sum_{j=1}^{16}d_j^2$. The lower bounds on the individual squared distances of the sixteen certified intervals from zero sum to a normalized square of at least $1268531749883558664\cdot10^{-24}$ after the factor two. The coherent bound uses the projections of $U=P/a_*-C_*+(C[Q_*]-C[Q_{192}])$. Removing the individually charged $B$ from each interval gives lower and upper bounds $l_j+B,u_j-B$ on the corresponding projection of $U$. The one remaining angular function $D-U$ has normalized $L^2$ norm at most $.0000746/\inf a_*$. Thus $\|D\|_2\ge[2\sum_j\operatorname{dist}(0,[l_j+B,u_j-B])^2]^{1/2}-.0000746/\inf a_*$. The checker rounds the rational squared sum and its integer square root outwards.

For another admissible primitive on the same high disk the R471 transfer bound applied to the five weighted rows has coefficient $1503.52356$. Thus cancelling these five differences relative to $C_*$ by changing only the primitive on this disk would require an oscillation change greater than $.00000254937$ from $Q_*$. All bounds here refer to the stated genuine positive metric. A simultaneous first- and fourth-cosine zero elsewhere in the family, and a positive metric matching all rows, remain open.

## The complete primitive tested once against the same polynomial

On every R422 metric the R471 energy proof also applies to $\psi$ directly. In that proof the interior-flux term with one bounded test costs at most $42.744\|\psi\|_\infty\Delta$ after division by $a_*$. Indeed for a cosine the energy contribution alone is bounded by the old $42.744$ estimate before its nonnegative transport costs. The same calculation with an arbitrary test inserts its supremum in the dual flux term. The two endpoint/transport drift contributions combined are bounded by $(.5+1/.752)\|\psi\|_1\Delta/1.14$, with the normalized material $L^1$ norm. The angular transport contribution, after two angular integrations by parts, is at most $.918255\|\psi''\|_1\Delta/(2\cdot1.14)$. These use the R471 metric bounds and the centered potential bound $\Delta/2$.

Here $\|\psi\|_\infty=9.61$, $\|\psi\|_1=6.42/\pi$ and $\|\psi''\|_1<1086.406$. For the last inequality the [integer checker](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/five-row-transfer.mjs) uses $N=32768$ material midpoint cells. It forms the sine and cosine of size $\pi/N$ from the alternating Taylor polynomials through degrees five and four with the displayed rational bounds on $\pi$. At scale $10^{24}$ the rounded complex step differs from the exact step by less than $3\cdot10^{-24}$. The propagated error at the $k$th rounded complex product is below $6k\cdot10^{-24}$ for $k\le2N$, by the triangle inequality including the two final coordinate roundings. This gives a rational bound on every second derivative at a midpoint. Since $\|\psi'''\|_\infty\le103664$, the remaining mean absolute quadrature error is at most $103664\pi/(4N)$. Hence the actual positive input transfer on $\psi$ is less than $852\Delta$ throughout the family.

The componentwise calculation at $(1,0)$ used $1503.52356\Delta$ for this transfer. Charging the five rows together saves at least $(1503.52356-852)\Delta$ in that calculation, where here $\Delta$ is the upper budget $.00000010920409$ that had been charged. With the [outward scalar receipt](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/five-row-transfer.json), the same genuine high disk therefore satisfies
$$
 -\langle D\psi\rangle>.003904195060,\qquad \|D\|_\infty>.00191049696 .
$$
This sharper supremum bound still survives subtracting every function omitting those five frequencies. A complete change of admissible primitive on this disk that cancels those five frozen differences must have oscillation exceeding $.00000458238$ relative to $Q_*$.

## A genuine eighth-cosine crossing on an explicit parameter path

On the R422 low-frequency edge, two additional all-angle comparisons use the physical pressure width $.00045-.0014y$, the same corrected primitive and the same frozen negative data. Each checks the true root, the two signed crossings to the annular barriers and compatibility with the regular pole. On $-3/4\le s\le-5/8$ the two closed halves leave both actual radial crossing surpluses above $12.47687\cdot10^{-6}$. On $5/8\le s\le3/4$ both surpluses exceed $11.40442\cdot10^{-6}$. The [early](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/edge-job-145938136388.json) and [late](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/edge-job-145938136392.json) genuine 16-row enclosures give
$$
 d_4(0,s)>.00042298612282\quad(-3/4\le s\le-5/8),\qquad
 d_4(0,s)>.00016858920022\quad(5/8\le s\le3/4).
$$
These are normalized projections on $\cos8\theta$. In particular $d_4$ is positive at $(0,5/8)$ and negative at $(1,0)$ by the high-center enclosure above. Its continuity on the same R422 family therefore gives an actual $0<t_8<1$ satisfying
$$d_4\big(t_8,(1-t_8)5/8\big)=0.$$
The entire straight path uses the one prescribed $Q_*$ and the R422 shape and length budgets. This crossing does not assert that $d_1$ or $d_2$ vanishes there.

On the high face a third [sixteen-row comparison](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/edge-job-145938136395.json) gives
$$
 d_4(1,s)<-.00020453239923,\qquad 5/8\le s\le3/4 .
$$
Both signed root-to-annulus surpluses exceed $1.81522\cdot10^{-6}$ on the two closed halves. Apply the planar level-set lemma of [R467](R467-a-continuum-of-genuine-first-moment-zeros-crosses-a-frequency-band.md) on the entire rectangle $[0,1]\times[5/8,3/4]$, with the roles of its two coordinates exchanged. For each fixed
$$
 -.0002045323992\le\xi\le.0001685892002
$$
the genuine function $d_4-\xi$ is strictly positive on the entire $t=0$ edge and strictly negative on the entire $t=1$ edge. Consequently a compact connected subset of $d_4^{-1}(\xi)$ meets both $s=5/8$ and $s=3/4$. This includes the zero level. It does not require a continuous selection of a frequency root as the material parameter varies.

## Sixteen frozen rows at every parameter in the two first-root strips

On the whole closed low strip $t=0,\ 0\le s\le1/16$, R445 pays the pointwise two-sided pressure width $.000066$. On the whole closed high strip $t=1,\ -1/16\le s\le0$, R458 pays $.0000746$. In the exact rational rim summation the low pressure is the R445 quadratic polynomial through physical $s=-1/8,0,1/8$, restricted to $x=8s\in[0,1/2]$. The high pressure uses $s=-1/16,-1/32,0$, with the full normalized material variable in $[-1,1]$. Jobs 145950563364 and 145950563514 of run 47607884605 selected the five previously unobserved finite pressures by the same 57 updates described above. The high endpoint $s=0$ uses the prior center selection. The rational checker compares the old certified pressure coefficients at each selected knot, encloses the polynomial on the indicated closed interval by Bernstein coefficients, then charges the simultaneous all-angle pressure, the true input transfer and the frozen negative donor errors. Its [sixteen-row enclosures, source inputs and five new pressure hashes](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/paid-sixteen-strips.json) bind the observations to the original barrier selections.

The two strip-wide full-row bounds are
$$
\|D(0,s)\|_2>.00081963907,\qquad
\|D(1,s)\|_2>.00119345020 .
$$
The coherent five-frequency estimate established above recovers more than $.000071149037$ from the componentwise input charge on each strip. It gives $\langle D(0,s)\psi\rangle>.000340302995$, $-\langle D(1,s)\psi\rangle>.003862159080$, and hence $\|D(1,s)\|_\infty>.00188992688$. On these same strips the eighth and fourteenth physical frequencies obey

| Frozen row | Low strip | High strip |
|---|---:|---:|
| $d_4=\langle D\cos8\theta\rangle$ | $[.000507484519,.000605996087]$ | $[-.000407020039,-.000300281224]$ |
| $d_7=\langle D\cos14\theta\rangle$ | $[.000091559514,.000193184074]$ | $[-.000538547533,-.000428853122]$ |

Take $\phi=\cos8\theta-\frac32\cos14\theta$. The table gives $\langle D\phi\rangle\ge.000217708408$ everywhere on the low strip and $\langle D\phi\rangle\ge.000236259644$ everywhere on the high strip. This one functional separates from zero the closed convex hull in $L^2$ of all the returned defects on the two strips. Its normalized $L^2$ norm is $\sqrt{13/8}$, so every element of the hull has $L^2$ norm greater than $.00017078452$. The [integer checks](../notes/2026-12-06-e68bc6c3-matching-horizontal-faces/paid-sixteen-strips.mjs) verify these rounded inequalities.

In particular take the genuine first-row roots supplied by R457 and R458. Their second rows have opposite signs. The convex combination of those two output defects cancelling the second row also has vanishing first row, yet its full-profile distance obeys the same strictly positive lower bound. Along any continuous path of actual R422 metrics connecting the roots, $d_4$ and $d_7$ each vanish somewhere by the table. These two crossings can occur at different parameters. The separator proved here controls the endpoint output hull. The outputs attained by the interior metrics on that path require their own comparison.
