# R477. Sixteen genuine frozen circular rows and a quantitative full-profile gap

Use the R422 positive metric, complete R407 rim primitive $Q_*$ and its frozen negative circular row $C_*$. Write $D=C_{g_{t,s}}[Q_*]-C_*$, $d_j=\langle D\cos(2j\theta)\rangle$ and $\langle u\rangle=\pi^{-1}\int_0^\pi u\,d\theta$. On the actual [R455 high disk](R455-two-negative-true-cosine-moments-on-the-same-high-double-pulse-disk.md), $(t,s)=(1,0)$, the complete profile satisfies
$$
 \|D\|_\infty>.00187568056,\qquad \langle |D|^2\rangle^{1/2}>.00120876603 .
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
