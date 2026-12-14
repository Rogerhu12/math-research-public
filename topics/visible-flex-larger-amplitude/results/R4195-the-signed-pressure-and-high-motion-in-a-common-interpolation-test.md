# R4195. The signed pressure and high motion in a common interpolation test

Use the actual R3719 arc 36 and R3524 pressure fields on this arc. Do not include the subsequent patch with weight $1/128$. All prices are in ppb. We estimate the full new relative difference against the R3524 initial metric. In particular we never add a pressure price to the full cost of the old motion.

The whole arc, including its two endpoints, costs below $.430108$. Within the pressure support the bound is $.427730$.

In particular the left endpoint is exactly the right endpoint of the frozen straight segment at base clock 36 of R3532. Both use the high endpoint of R3719 and the same R3524 increment at its first clock. The right endpoint is the common inner endpoint with 37. No part of the frozen segment is included in this arc price.

### Interior and one-sided filters

Use $T,T_0$ for the unperturbed R3719 moving and B initial differentials in the shoulder chart. Write $D,D_0$ in nanounits for the corresponding pressure differentials and $W$ for the R3459 angular preconditioner fitted to $T_0$, constant in radius and time on one test strip. Assemble the two signed matrices
$$
 B=10^9 W^t(T^tT-T_0^tT_0)W,\qquad
 P=W^t\big(J(T,D)-J(T_0,D_0)\big)W,
\quad J(T,D)=T^tD+D^tT+10^{-9}D^tD .
$$
Use the common refined radial partition of the native, correcting and pressure knots. Use cosine angles for the local radius and the global time $u=(1-\cos\theta)/2$ of arc 36. The clock partition for the pressure fields is taken in $\theta$. Use $N$ radial steps per strip, $M$ angular steps per quadrant divided equally among the 72 pressure cells, and uniform $\theta$ steps **separately** on each pressure time interval. Each time step is at most $\pi/L$, and each such interval has at least three steps.

Interpolate $B$ cubically as in R3227 on time and angle. Take an extra clock sample on both sides of each time interval, one local step beyond the end. This is always defined since $B$ extends in $\theta$ by its cosine argument. On $P$ use the same four points except at pressure breaks in angle and time. There use the four points of the current interval, starting at the end in question. In particular, no pressure clock derivative crosses a break.

At the corresponding filter, replace the outside pressure value by the cubic extrapolate
$$
 4P_0-6P_1+4P_2-P_3
$$
in the indicated inward ordering. This leaves each scalar weight of the four-point formula on its two nodes and their filtered values **identical for both matrices**. Indeed the extrapolated value is precisely the value at $-1$ of the interpolant through $0,1,2,3$. Test the angle breaks twice, once using each incident pressure cell. Retain the old reflections of $B$ in longitude, and even radial reflection on both matrices. At each clock and spatial node for each subset of time and angle apply $I-\Delta^2/6$ on that subset to each matrix, with its respective exterior values, then take the norm of the sum after always applying the radial R3138 filter $I-(3/8)\Delta^2$. Take the largest of these as $A$. The radial filter of each angle and time interpolant of the sum is in the convex hull of the matrices tested at that radial node.

The two interpolation norms in the interior and at an end are bounded by $1.25,1.65$ respectively. The only negative weight at a one-sided end, on the first span with argument $0\le s\le1$, has magnitude $s(1-s)(3-s)/2<.325$. The remainder constants for fourth derivatives are $3/128$ and $1/24$ times the fourth power of the step. For the second use $s(s-1)(s-2)(s-3)=(s^2-3s+1)^2-1$.

### Axis costs

Take $N=96,\ L=208$. On each original shoulder strip use $M=2376,1728,1440$ according as the left radius is below $.16$, between $.16$ and $1.3$, or at least $1.3$, with the comparison endpoints read in binary64. Put $K=1.36(k_0+2\cdot10^{-7})$ where $k_0$ is the frame defect at the radial and angular nodes. The enlargement suffices by R3459 and R2558 with degrees $37,398$ and the indicated mesh counts. Write $e(d,n)=(3/128)(\pi d/n)^4$ and $e_r=(63/262144)(37\pi/N)^{10}$. 

Fix the target time and angle, leaving the entire radius free. Apply time interpolation, then angle interpolation of the data at the clock nodes. For $B$ use the uniform bound $.444445(1+K)$ by R3719 and the fourth-derivative charges with degrees $64,398$. In the time estimate first approximate the R2151 part by R2618 at $d_{14}=16$, preserving the degree 32 correction. The approximation in the framed Gram difference costs below $.000023$ at either end of the comparison by R3459. For clarity the time approximant costs at most $.444445(1+K)+.000023$ and the actual fields may be used at time nodes in the angular interpolation. For $P$ write $p_t,p_q$ for the one-sided fourth-derivative charges below. All derivative estimates here apply throughout the radial interval.

The resulting interpolant $Z$ of the sum at this fixed time and angle is a function of radius alone. Replace each of the $B$ terms used at the time and angular nodes by the degree-$37$ radial approximation of R3459. This costs below $.000002$ per term, since the reported spectral mass is below $.03$ at the nodes and $\|U\|_F<30$ in the R3203 notation. The $P$ terms use degree six or lower on the pressure tangent factor. With R3459's degree-25 spectral tangent approximation their degree is at most $31$ and the cost is below $10^{-7}$ including the frame, since either pressure tangent column is below 2100. Thus the approximating $Z$ has degree at most 37 in radial cosine phase.

Take the R3138 ten-point interpolant of that radial polynomial, with its remainder bounded by $e_r$ times the unknown radial maximum. At every radial grid node the radial filter applied to the exact $Z$ is precisely the convex combination of the corresponding angle and time tests described above. For the errors in the samples use the original interpolation weights in all three directions. In particular the angular and temporal remainders themselves are never multiplied by the radial operator norm. With $\delta$ the following nodal arithmetic allowance this gives
$$
 \frac{1}{(1-K)(1-2.2\cdot10^{-9})}
 \left[\frac{A+\delta}{1-e_r}
 +.444445(1+K)\big(e(64,L)+1.25e(398,2M)\big)
 +p_t+1.65p_q+.000051\right].
$$
The denominator uses R3580's initial change bound. This works also at the pressure breaks.

### Fourth derivatives of pressure terms

Form the ordinary derivative bounds up to order four with binomial product rule $\star$. Use Euclidean column bounds for tangents, operator bounds for the frame and its product with the tangent, and set
$$
 X=T\star W,\qquad Y=D\star W,\qquad
 R(T,W,D)=\big[2 X\star Y+10^{-9}Y\star Y\big]_4 .
$$
Here the symbols on the right denote the corresponding nonnegative jet bounds. Use $\min(X_0,1.11)$ by the frame check and R3719. The coefficients of $W$ have angular derivative multipliers $j^k$. For angular estimates take the larger bound between reference and moving for each of $T,D$ before applying $R$, and multiply by twice $(\pi/(2M))^4/24$. For $D$ take the maximum of Bernstein controls at the two ends of the time interval and at reference. For each pressure patch, $k$ angular derivatives use differences of order $k$ multiplied by $m!/(m-k)!$ divided by the angular width to power $k$, with $m=6,5$ for the radial and angular tangents. Include $10^{-5}$ per derivative control before differencing. For $T$ use absolute angular and radial coefficient sums as in R4043 at the actual test clocks, including zero and both extra clocks. Use entries of $W$ from the exact binary64 polynomial.

For time take $W$ constant. The initial contribution has zero derivative. The pressure differential is affine in $u$, so each positive derivative in $\theta$ costs at most half the norm of the endpoint difference divided by the $u$ interval width. Use the Bernstein controls of the difference, with twice the previous control allowance. Take $T$ at 33 Lobatto nodes on the entire 36, and apply a DCT to the three sets of radial and angular coefficients separately. Multiply the absolute time-coefficient sums by the frequency to power $k$ before bounding the tangent jet. Use $R$ times the fourth power of the current step divided by 24. This gives the time cost even at the end steps. In this estimate approximate only the R2151 part by R2618 as above. The change in $P$ itself costs below $10^{-7}$ ppb on both evaluation and return. The estimates need derivatives of the approximant only, as detailed next.

### Arithmetic and return

Apply R3530 and R3979 to $T,T_0$ with the long-double clock contractions, using $235$ for the correcting columns and the fitted absolute row sums of $W$. Call the resulting Gram grid charge $d_0$, including an additional $.0001$ for the final sum order. Form $B$ and $P$ separately in the **same computed frame**. Thus R3459's congruence still applies. Take
$$
 \delta=1.566\big(1.25^2(d_0+.000023)+1.65^2(.0015)\big)+.00003 .
$$
The radial interpolation row sum is below $1.566$ by R3979. The $.000023$ here covers R3459's radial approximation at the nodes. For the time estimate use R3459's $.0000201$ inside the separate short allowance $.000023$. Thus the final $.000051$ covers the time approximation and return $(1+1.25+e(64,L))\cdot.0000201$, the radial return $1.25^2\cdot.000002$ and both small approximation costs of the pressure terms. This keeps the time and radial comparisons separate.

For angular masses from untransformed tangent rows, the absolute entry error in coefficient sums is below $10^{-11}$. This follows by R3459's estimates at the stage before the angular and radial contractions and by R3979's larger allowance on the 43 correction controls. Apply $183^j$ for angular derivatives and combine the six entries by Euclidean norm. For time derivatives the 33 point transform and the sum over input and radial and angular indices give coefficient masses up to the following allowances. At each fixed material point, replacing the R2151 part by its approximant changes each entry by at most $2.51\cdot10^{-14}$. Per output time mode a DCT row has absolute sum at most two, so we can take $8\cdot10^{-11}$ in tensor norm per mode, including rounding. Indeed the absolute masses before this transform are below $5$ per entry, and 100 unit roundoffs per term cover the phase exports and short dot products. Multiplication by $\sum_{k=0}^{32}k^j$ for derivative $j$ fits the additive tests $10^{-7},10^{-7},10^{-6},.0001,.005$ in order, and $10^{-8}$ relative is added to the positive mass results. This estimates the derivative of the approximant from its 33 samples, not the derivative of its error.

The R3524 pressure controls are extracted as in R3728. Each position control has error below $2\cdot10^{-10}$ nanounits per coordinate. Ordinary differentiation of the degree-six Bernstein controls at minimum width $.00399$ multiplies this by at most $12/.00399$, giving error below $7\cdot10^{-7}$ per entry. For the test only, take the pressure angular cells to be exactly equal with values of the differential moved affinely to that grid. The endpoints move less than $2\cdot10^{-14}$, by the knot comparison and the ratio of $\pi/2$ to the final stored knot. In the scaled cell coordinate the change is below $10^{-12}$, so even allowing $2100$ per entry and derivative row sum 12 gives below $3\cdot10^{-8}$ in values, by continuity also across breaks. Use $10^{-5}$ for changes of controls in the derivative bounds and $2\cdot10^{-5}$ on the difference before dividing by twice the time width. This includes the angular rescaling of the derivative itself. The rounded widths have relative errors below $10^{-11}$ and the positive arithmetic uses the same $10^{-8}$ relative enlargement as for the field bounds.

The Bernstein evaluations use normalized coordinates checked by Arb and products of degree at most six, and the pressure time fractions are also checked by Arb. On the used nodes these weights are nonnegative in exact arithmetic. Even $10^{-12}$ absolute error per row term and $2100$ on 49 tensor terms cost below $2\cdot10^{-7}$ per entry. Thus the whole differential error is below $5\cdot10^{-6}$ in tensor norm, charged on each of the pressure and reference matrices. With $|TW|\le1.11$, $|W|<4.81$, this gives below $.00012$ on $P$ including both linear and quadratic terms. The extra cost from evaluating the carrier and frame, using even $10^{-10}$ on each transformed tangent, is below $.00002$ by the same bounds. Hence $.0015$ covers the nodal arithmetic, including the matrix products. On filtered arrays each one-dimensional filter has absolute coefficient sum below five even with cubic extrapolation. The $.00003$ in $\delta$ covers the short final summations and two-dimensional norm evaluations on the measured entries. The scalar bounds use the stated outward slack in the reported conclusions.

### Complete arc

Use [49269230901](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230901). The 892 refined strips through $x=2.64$ end with the portion of original strip 780 from $2.6391536152527904$ to $2.64$, using stored binary64 partition data. The thirteen slab counts including exterior and reference rows are $47,23,20,18,18,18,7,9,11,7,20,23,47$. The maxima of $p_t,p_q$ are below $.000033,.009739$, the arithmetic charge below $.007073$, $K<.018263$ and the filtered maximum below $.403076$. The largest final price in PRESSURE_ALL is below $.427729446$ on original strip 82, clock block 7. Use $.427730$ allowing for the last scalar operations.

Outside the support of both pressure fields, on the shoulder use R3719 with multiplier $2325000000$. Its only exception is in strip 55, entirely within the preceding cover. Thus the price there is below $.430108$. The disk also keeps its R3719 price below $.120332$. This gives the stated bound for the actual motion without the later patch.

### A smaller pressure arithmetic allowance

The printed test allows $.0015$ in $\delta$ for nodal $P$. One can replace this by $.00016$ without altering the interpolant. In fact the preceding $.00012$ for pressure and $.00002$ for the carrier leave $.00002$ for the final matrix products and sums. Before the last contractions the two transformed tangents are below $1.11$ and the two transformed pressure differentials below $4.81\sqrt2\,(2100+.00001)<14300$. All products with $P$ are assembled separately from the $10^9$ scaled background. Each transformed differential entry is a sum of two products and each symmetric entry a sum of three Cartesian terms on each side. Even 200 binary64 roundings against $10^6$ absolute product mass per entry cost below $5\cdot10^{-8}$ spectrally. Use the previous $.00003$ for all filter and scalar computations. Thus the full upper limit decreases by at least $1.566(1.65)^2(.0015-.00016)>.00571$ in the affected region, because $K,e_r\ge0$. No change outside this region is inferred. The improved interior bound is $.422021$.

SHA-256 of the report

    c72b29822fb1fffcb1a740934a694fb0e32542db10c07a899100c1501f674c94
