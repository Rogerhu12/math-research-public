# R3177. Two joint spatial and time refinements to solver accuracy on the full R2698 core

Keep the R3173 initial map, its own metric $g'$, all twenty-one prescribed maps and the full time interval. Put $a=.697$, $b=.703125$ using stored binary64 values and let $I=[.6968020049151551,.7084375+2^{-44}]$ be the complete R3165 arc. All three motions coincide outside $(a,b)$, including both core endpoints as material maps. Write $E$ for the maximum relative spectral error in ppb over the material sphere, all directions and all times in the subscript. Then
$$
 \begin{aligned}
 E_I(F_A)&>E_I(F_M)+9.5,\qquad E_I(F_M)>33.7>.01>E_I(F_C),\\
 E_{[0,1]}(F_A)&>E_{[0,1]}(F_M)+9.5,\qquad E_{[0,1]}(F_M)>33.7>20.18>E_{[0,1]}(F_C).
 \end{aligned}
$$
Every motion is continuous in spatial $C^2$ through embeddings of reach above $.3307>.1D'_0$ at all times. All retain $\delta_{\rm mat}>.66289$, $\delta_{\rm E}>.06459$. The first row holds on $[a,b]$ alone as well. The decreases in the full-time peak thus come entirely from the simultaneously refined core. The connecting family below reaches $.01$ ppb on $I$ at a unique threshold, with a strict decrease of the true peak up to that threshold. The remaining time domain still requires a uniform tolerance proof.

## The varying positions

Use the last R2698 motion of R3218 except on the core. On $[a,b]$ keep the same R2151 body $P(t)$ and the displacement secant
$$
 S(t)=P(t)+(1-u)\big(Y_a-P(a)\big)+u\big(Y_b-P(b)\big),\qquad u=(t-a)/(b-a).
$$
The active spatial spaces below are for the interior displacement from $S$. Both endpoint surfaces keep their full resolution.

Put $h=4u(1-u)$, $x=1-2u$, $l=2\min(u,1-u)$. Take the physical R2970 interior fields with archive indices $2,4,6$ in increasing time order. Call them $Z_2,V,Z_6$, respectively. Write
$$
 H=\sqrt2(Z_2-Z_6),\qquad W=2(V-Z_2-Z_6).
$$
Define the following maps on the core
$$
 \begin{aligned}
 F_A&=S+l\Pi_A V,\\
 F_B&=S+h\Pi_B(V-W/4+xH),\\
 F_C&=S+h(V+xH+(h-1)W).
 \end{aligned}
$$
Here $F_C$ is exactly the old quartic by its endpoint values and the three values at $x=1/\sqrt2,0,-1/\sqrt2$. The first law interpolates the projected midpoint piecewise linearly. The auxiliary map $F_B$ is the cubic through the projected corrections at $u=1/4,3/4$. All have zero interior correction at the endpoints. For the actual middle level take a quarter step toward this cubic,
$$
 F_M=(3F_A+F_B)/4.
$$
The quarter step retains some of the coarse error, as quantified below. Taking the entire cubic would already put the error on the core below the global upper bound for the final level. No time differentiability at the midpoint or at an interface is used.

Use strictly nested time spaces and clocks. The three chosen interior laws lie in the tensor products of their respective spatial spaces with
$$
 \langle l\rangle
 \subsetneq \langle l,h,hx\rangle
 \subsetneq \langle l,h,hx,h^2\rangle .
$$
Begin with the midpoint, then add both quarter points, then add $(1-1/\sqrt2)/2$. These clocks determine the respective laws uniquely, with the two endpoints supplied separately by $S$. For the last two levels the quarter-point difference first determines the odd coefficient. Divide the remaining even part by $1-|x|$ at the interior sites. In $v=|x|$ this gives the linear span of $1,1+v$ at the second level, augmented by $1+v-v^2-v^3$ at the third. The last function is strictly concave on $[0,1]$, giving independence at the three distinct abscissas $0,1/2,1/\sqrt2$. Values at old interior sites may change under refinement, as the formulas show at the midpoint.

## Nested spatial projections

The final space uses the actual quintic control rows on both grids of archive 16628415426. In each world component retain the first $46,91,92$ Fourier modes in succession, odd frequencies on the first two components and even ones on the third. Keep the clamping at the waist, pole and common seam. Each modal cutoff commutes with the seam rule, which acts componentwise.

On each chart use its increasing knot vector $K$ before end repetition and set $T$ equal to $K$ with five further copies of each end. At an interior triple knot starting at index $i$ of $K$, set $z_j^0=z_j$ for a scalar control column and
$$
 z_j^m=(6-m)\frac{z_{j+1}^{m-1}-z_j^{m-1}}{T_{j+6}-T_{j+m}},\qquad m=1,2,3 .
$$
All indices start at zero. The third derivative is a quadratic spline with three exterior entries removed at either end of $T$ and full multiplicity at the specified knot. Its two limits are $z_{i+1}^3,z_{i+2}^3$. The jump is thus a row $J$ on $z_{i+1},\ldots,z_{i+5}$. Project these five entries by subtracting $J^T(Jz)/(JJ^T)$. This removes one knot multiplicity since the resulting quintics have matching third derivatives as well as matching two-jets. The affected rows are disjoint and avoid the end controls.

Chart | Ordered list of triple-knot indices
---|---
Shoulder | 957, 942, 951, 936, 924, 918, 930, 912, 906, 900, 894, 963, 885, 879, 873, 1109
Disk | 163, 148, 124, 133, 175, 193, 103, 115, 205, 139, 109, 211, 91, 226, 169, 157

Use all sixteen rows on each chart for $\Pi_A$, the first two for $\Pi_B$, and none for $F_C$. The lists are chosen by increasing sum of absolute jumps of $V,V-W/4,H$ divided by $\|J\|_2(K_{i+3}-K_{i-1})$, greedily excluding overlaps. Only the reported lists matter for the proof. One may store the results on the fine grid by knot insertion. The underlying radial dimensions after the two reductions are smaller by sixteen and by two per chart and retained scalar mode.

## Lower and upper checks

Use the radial midpoint in the common R2698 partition and angles in units of $\pi/32$.

Level | Chart | Cell | Angle unit | Stored time | Lower bound in units of $10^{-15}$
---|---|---:|---:|---:|---:
A | Shoulder | 0 | 9 | $.6985312499999999$ | 48348753
B | Shoulder | 10 | 9 | $.7000625$ | 97811

At these points use ball evaluation of the two tangent columns. If $G=g'$ and $R$ is the actual Gram difference, put $z=\operatorname{tr}(G^{-1}R)/2$. The tested radius is $|z|+\sqrt{z^2-\det(R)/\det(G)}$. If the radicand is not separated from zero the first term suffices. This uses regular frames and the true rational background.

For the upper bounds work separately on each half at A and on the whole core at B. Approximate the R2151 time weights by interpolation at $j/n$, retaining the complete displacement law exactly. For each rational scalar $f/D$ with normalized positive denominator, divide the largest absolute Bernstein coefficient of $f-DI_n(f/D)$ by the least Bernstein coefficient of $D$. Multiply the sum of these errors by the summed tangent gains and $\sqrt2/.20$ as in R2159 and R2798. The native gains use the five quintic derivative controls with the seam conversion. The disk angular bound uses vanishing of each nonconstant mode at zero. The spectral gains use Chebyshev derivative multipliers $j^2$ with the coordinate scales. Disk changes of basis use binomial sums and powers of two. The result bounds the tangent error $\eta$ for every $g'$-unit vector.

Interval | Degree | Tangent error below | Multiplier at least | Signed margin above
---|---:|---:|---:|---:
A left | 10 | $5.731\cdot10^{-12}$ | $5\cdot10^6$ | $.050176$
A right | 10 | $5.906\cdot10^{-12}$ | $5\cdot10^6$ | $.050207$
B | 13 | $7.219\cdot10^{-13}$ | $10^8$ | $.052722$

Convert the interpolant to degree-$n$ Bernstein form by exact rational inversion. Use R2698's integer tangent arrays with radial error sum below $5\cdot10^{-20}$ per time control, rounding within $2^{-84}$ and mass below ten per tangent component. For the signed tests $g'\pm M(G_k-g')$, form the complete product controls
$$
 {2n\choose k}G_k=\sum_{i+j=k}{n\choose i}{n\choose j}U_i^TU_j
$$
of the interpolant differential $U$. The angular stride is $367$. With radial degree at most $d$, spacing the time powers by $(2d+1)367$ retains every product without overlap. The program independently checks all product coefficients by ordered pairs on the first cell of each part. Use the R2698 angular and radial interpolation charges and $2\cdot10^{-5}$ final reserve. The ordered-pair weights after division sum to one, preserving that reserve. Subdivide the signed controls together by exact de Casteljau when necessary. Every leaf is certified on its full time interval by convexity. A larger certified multiplier implies the listed one by convexity with $g'$. All $1278+834$ spatial cells have positive margins. The true error is bounded by $1/M+2\sqrt{1+1/M}\,\eta+\eta^2$.

## Thickness and full-time comparison

Use R2778 with R2850 global conversion on the same three pieces. Convert the displacement weights exactly to cosine coefficients. For the rational terms bound the aggregate scalar residual as above, now using the sum of the absolute Bernstein coefficients and requiring total below $10^{-45}$. The verified native control and spacing bounds give a two-jet multiplier below $10^{30}$ even through the polar divisions. The unweighted spectral two-jet masses are below $10^{25}$. Keep radial powers through 30 for those terms before applying the disk scales. The discarded mass stays below $5\cdot10^{-13}$. The displacement columns have component masses below 100 and their total cosine weight mass is below 50. The R2778 arithmetic allowance $6\cdot10^{-6}$ covers these contractions and the rational errors.

Across all pieces on the common $1234+812$ cells the chartwise stretch and final margins for both curvature signs at $3.02378$ exceed $.21608,.0000407$ on the shoulder and $.81765,.31051$ on the disk. The changes in position, shoulder differential and disk differential relative to R2151 are below $.000102$, $.00122$, $.00361$ respectively. Dividing the differential bounds by $.22777$ and $.86250$ as in R2694 bounds the normal sine by $.0054$. The normal distance is below $.0055$ by the acute-angle comparison, and $.11476-.000102-(1.987947+2\cdot.3308).0055>0$. This gives the claimed tube by the same support reduction. For the two fixed opposite waist marks, Bernstein division of the true rational derivative on eight subintervals of each piece gives speed of decrease of their half-distance in $(.65876,.66371)$. Keep both R3165 exterior portions and joins. Leave the remaining times unchanged.

To verify the quarter step, use the changes from $F_C$. Put
$$
 R_A=(\Pi_A-1)V,\qquad R_B=(\Pi_B-1)(V-W/4),\qquad R_H=(\Pi_B-1)H .
$$
The differences are
$$
 F_A-F_C=(l-h)V-hxH-h(h-1)W+lR_A,\quad
 F_B-F_C=-h(h-3/4)W+hR_B+hxR_H .
$$
Use $|l-h|\le1/4$, $|hx|<.385$, $|h(h-1)|,|h(h-3/4)|\le1/4$ and $0\le h,l\le1$. For each of the six fields sum absolute local powers and angular coefficients per world component on every full knot span. Bound each column in Euclidean norm, use quadrature over the two differential columns and add the three Hessian norms with the mixed one counted twice. The disk calculation uses both polar cancellations at the origin and restores positive-radius columns by at most $c/r_{\min}$ per order from midpoint $c$. Only quintics and their scaled jets enter. The checked $2^{-52}$ relative and $2^{-130}$ absolute exports followed by positive sums of at most $25\cdot184$ terms are covered by the $10^{-14}$ absolute and $10^{-12}$ relative reserves per component. Using the above scalar multipliers gives the following upper bounds from the projection report.

Chart | Difference | Differential | Hessian
---|---|---:|---:
Shoulder | $F_A-F_C$ | $.000001035$ | $.00004320$
Shoulder | $F_B-F_C$ | $.000000001661$ | $.000000690$
Disk | $F_A-F_C$ | $.000000215$ | $.000135$
Disk | $F_B-F_C$ | $.00000006560$ | $.00004133$

Consequently for $D=F_A-F_B$ the two bounds are $p=.0000012$, $q=.00021$. On any straight segment between these maps the stretch exceeds $.20$ by the preceding two-jet checks, even after disk rescaling. The differential of $D$ in the metric of any segment member is thus bounded by $r=.000006$. Both Hessian norms are below 400 by R2778 after rescaling. By R3010 the loss for either curvature sign at $k=3.02378$ is at most
$$
 kp^2+rq+600r^2<3\cdot10^{-8}.
$$
This is smaller than either signed margin even after dividing the disk margin by $(17/16)^2$. The support estimates persist by convexity of the norm bounds relative to the same $P(t)$. The two marks remain on their original opposite rays, so their half-distance and one-sided velocities combine by the same convex weights.

The first comparison also holds at fixed physical progress. Let $w_i(t)$ be the half-distance of those two marks along level $i$ on $I=[c,d]$. It is strictly decreasing by the checks above and R3165. Both end values are independent of the level. Thus
$$
 \rho_i(t)=\frac{w_i(c)-w_i(t)}{w_i(c)-w_i(d)}
$$
is a homeomorphism onto the same $[0,1]$ at every level. At a given $\rho$ the three measured half-distances agree exactly. Taking the true maximum for $F_i(\rho_i^{-1}(\rho))$ preserves each value of $E_I$ by surjectivity. The original polynomial constructions still give the specified refinements in the original time coordinate.

## Quantitative full-time decreases

On $[a,b]$ write $X=E_{[a,b]}(F_A)>48.348753$ and $Y=E_{[a,b]}(F_B)<10.002$. The auxiliary cubic also satisfies $Y>.097811$ by the witness. For any $g'$-unit tangent $v$, $|dD\,v|^2<.04\cdot10^{-9}$ by $p$ and the R2159, R2798 stretch bound $.20$. The signed error of $F_M$ in ppb equals three quarters of that of $F_A$ plus one quarter of that of $F_B$ minus $3\cdot10^9|dD\,v|^2/16$. Hence
$$
 .75X-.25Y-.0075 < E_{[a,b]}(F_M) < .75X+.25Y+.0075.
$$
The lower bound uses a maximizing time, label and direction for $F_A$. The middle peak therefore exceeds $33.7$ and falls more than $9.5$ below $X$. Outside the core the common R3218 motion costs below $20.18$ and below $.01$ on the rest of $I$. This proves both rows. In particular the second global drop exceeds $13.5$ ppb.

## Continuous decrease up to the first accurate member

There is also a continuous family of these thick motions. First take the line segment from $F_A$ to $F_M$, then the line segment from $F_M$ to $F_C$, always with the same exterior. The new parameter varies the entire movie. It is independent of the physical clock. On each segment use a parameter from zero to one. The first segment uses the middle spatial and time spaces and the second uses the final spaces. Every member retains all twenty-one prescribed maps.

For thickness the first segment is contained in the already tested $A,B$ segment. On the second segment use the same $p,q$ for $F_M-F_C$ by convexity of the difference bounds. The stretch on the segment exceeds $.20$ by R3157 and $p$. The Hessian bounds are again below 400. The first segment retains both signed margins above $.00004$ in the regular frames, since its loss is below $3\cdot10^{-8}$. On the other end R3157 gives margins $.00000856,.30762$ before disk restoration. Thus the same $3\cdot10^{-8}$ loss test works on the second segment. The support bounds and the fixed-progress comparison also persist by convexity.

For a general pair $U,V$ on the core, write $P_s$ for the true core peak of $(1-s)U+sV$ in ppb. Suppose $P_1<c$, and $10^9|d(U-V)v|^2<Q$ for every unit direction of the reference metric. For $s<t\le1$ put $z=1-s$ and $\alpha=(t-s)/z$. The signed Gram identity applied between the current and final members yields
$$
 P_t\le (1-\alpha)P_s+\alpha P_1+\alpha(1-\alpha)z^2Q.
$$
Consequently
$$
 \frac{P_s-P_t}{t-s}>\frac{P_s-c}{z}-zQ.
$$
Use $U=F_A,V=F_B$ for $0\le s<t\le1/4$. Here $P_s\ge(1-s)X-sY-s(1-s)Q>33.7$ with $Q=.04$. Taking $c=10.002$ proves decrease faster than $23.65$ ppb per unit of this parameter, hence faster than $5.91$ in the normalized parameter of the first segment.

The same estimate gives a criterion that does not depend on the spline basis. Suppose $P_0>L$, $P_1<c<\tau$ and
$$
 L>\frac{2\tau Q}{\tau-c}.
$$
Then the peak strictly decreases from every starting parameter with $P_s\ge\tau$. In fact $P_s>z(L-Q)-c$ by the reverse triangle estimate. Substituting this bound on $z$ shows that the decrease per unit parameter is greater than
$$
 (L-Q)\frac{\tau-c}{\tau+c}-Q>0 .
$$
When $P_0>\tau$, continuity gives exactly one crossing and all later members stay below threshold.

On the second segment use $U=F_M,V=F_C$, $Q=.04$ and $c=.00870$ from R2994. We have $33.7<P_0<153$. The reverse triangle estimate gives $P_s>z(33.7-Q)-c$. Whenever $P_s\ge .01$ it follows that
$$
 \frac{P_s-P_t}{t-s}>
 (33.7-Q)\frac{P_s-c}{P_s+c}-Q
 \ \ge\ 33.66\,\frac{.00130}{.01870}-.04=2.30 .
$$
At $z=.00056$ the reverse triangle estimate still gives $P_s>.01$. At $z=.000008$ the upper estimate $P_s<153z+c+zQ$ gives $P_s<.01$. The true peak is continuous by compactness. Hence the second segment has a unique parameter in $(.99944,.999992)$ at which the true peak equals $.01$ ppb. At all later parameters the core passes strictly.

The rest of $I$ has fixed peak below $.01$, so the same strict decrease up to threshold and the same threshold parameter hold on $I$. On the entire movie the peak is the maximum of the core peak and one constant exterior peak. It therefore decreases strictly as long as the starting core peak is at least $.01$ and exceeds the exterior peak. This argument compares the true peaks without assuming that their maximizing directions, labels or times agree.

## Three regions refined on the same levels

One may also use the **full** cubic $F_B$ on the middle level. For this separate claim take the first two R3173 joint motions of its final section, replacing their central laws by $F_A,F_B$ respectively. Wherever material transport is required use R3198 with the same fractions. On the third level use the final R2698 motion of R3218 with $F_C$ on the core. This gives the following true peak bounds in ppb.

Set | Coarse | Middle | Fine
---|---:|---:|---:
$[0,1]$ | $(7611,11760)$ | $(313.8,528)$ | $<20.18$
$[1/3,3/8]$ | $>7611$ | $(29.94,89)$ | $<17.85$
$[5/8,2/3]$ | $>3126$ | $(313.8,528)$ | $<8.53$
$I$ | $(48.348753,200.012)$ | $(.097811,10.002)$ | $<.01$

On each of the first two local windows the label fraction is zero. As in R3178, every peak $m$ before transport changes by at most $7.9825(1+m10^{-9})$ in either direction. For the lower bound pull back the witnessing point and vector. Apply this to the R3178 B witnesses $7619.779,3134.692$ on the coarse level and the intervals $(37.9289,81),(321.785,520)$ on the middle level. The latter uses the R3178 bound $520$ also on the exterior strips. The coarse support calculation with $11750$ still fits $11760$ because its transport charge has only decreased. The remaining common portions cost below $20.18$ by R3198, except on the modified core where the preceding estimates apply.

For the fine bounds use R3218, including its new connections to both exterior windows. On $I$ the labels are unchanged and all parts outside the core cost below $.01$. The two witnesses on the core then give the last row. Thus the two simultaneous strict decreases on all four sets include nested angular, radial and time spaces over the entire core. The label maps preserve images and are identities on the twenty-one prescribed positions. All reach and amplitude bounds persist.

One may insert the previous R3173 joint fine motion between the middle and fine levels here. Its upper bounds $44,19.47,10.15,.01$ on the four rows still give two strict drops from the coarse level. Its whole-time peak exceeds $25.82$ by R3218. The last change therefore decreases the whole-time peak by more than $5.64$ ppb while keeping the core unchanged.

## Reusing the comparison on longer accurate arcs

Suppose a later version of the final R3218 motion keeps the core exactly, preserves the same prescribed maps, tube and amplitude, and still has global price below $20.18$ ppb. Let $K$ contain $[a,b]$ and have error below $.01$ ppb. Keep this version off $(a,b)$ at all three levels. The same comparisons apply with $K$ in place of $I$. If the same waist half-distance decreases strictly on the two added parts, the fixed-progress comparison extends to $K$ as well.

[Projection and lower witnesses](https://github.com/Rogerhu12/math-research-public/commit/dfed5599ac983b2cdb2cc2d69033d7885bf04338), [run 49058992211](https://github.com/Rogerhu12/math-research-public/actions/runs/49058992211). Projection and ordered deletion lists are checked again in both full verifiers. Report SHA-256

    c5941d7cfdef1aab3c9ce87d138bff07f4671a400cf05fc2ba9df526fdb02166

[Time Gram verifier](https://github.com/Rogerhu12/math-research-public/commit/a570b51997a99a15b0ecdbf88f1ec0b6eb4d4f9b), [run 49059527921](https://github.com/Rogerhu12/math-research-public/actions/runs/49059527921). Report SHA-256 in part order

    858ed970695f8c17a311020584502fc1e49b3b6c08b62ded2b3d7abdce133336
    f925c53cfae4321e48f33c045c39f705b658765041ea8f75209563d9eb97907c
    af7a6bde8a94962233faa836e19f58264651c17cbb9a9821c6d7757e14a213d5
    d05d2e6afc81b1de3b6ce013441633c7088e6770e5bebba60a024008c599aaaa

[Tube verifier](https://github.com/Rogerhu12/math-research-public/commit/cd7c9eccf3f54e2bec0c3fd5f5940f08ffea6c52), [run 49059516040](https://github.com/Rogerhu12/math-research-public/actions/runs/49059516040). Report SHA-256 in part order

    d44e06313c0a27e23efdee38fbf05366c8f2db95ee5a733a9c41ee61f2d5c72b
    ecd031487c8b3daebef474be0e3b2b056af761a1e7fd7c51e90e7e808cd566ad


