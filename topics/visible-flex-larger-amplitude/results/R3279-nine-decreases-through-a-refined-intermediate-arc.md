# R3279. Nine true decreases on B through an additional global intermediate level

Insert $Y_{**}$ after $Y_*$ and before $U$ in R3231. The peak prices in ppb with the same initial metric $g_B$ on the entire clock and closed sphere satisfy
$$
 3.10349449<M(Y_R)<12.19,\qquad
 1.204<M(Y_*)<1.348765,\qquad
 .9559<M(Y_{**})<1.148224.
$$
Thus the two steps through this intermediate level decrease the actual maximum by more than $.055776$ and $.00701$ ppb respectively. With the final step from $U$ to $V$ this gives nine strict decreases. Only piece 13 changes on both sides of the inserted level. On that piece the new upper prices are $1.148224,.340623$ on shoulder and disk, respectively. On 9 the price remains in $(.844,.948890)$ and all other pieces are below $.796$ by R3227, R3299 and R3231. For the new lower bound use the measured shoulder maximum before filtering. By the grid reserve and initial comparison below, at that one material point and clock the true price is at least
$$
 \frac{.983816-.015}{1+.013410+2\cdot10^{-7}}>.9559 .
$$
This proves the comparison using R3166 and R3275. These prices concern the original levels before inserting the fifteen R3363 positions.

**Where the refinement occurs.** On $[.622,2/3]$ in stored times the last layer changes as follows.

Quantity | $Y_*$ | $Y_{**}$
---|---:|---:
Shoulder and disk radial intervals | 180 and 123 | 256 and 164
Angular slots per component | 66 | 73
Largest allowed frequency | 131 | 145
Cosine intervals of the position solve | 32 | 64
Degree of the added time polynomial | 64 | 128

The new radial knots retain every old knot, adding the midpoints of cells numbered $1\bmod 3$ starting at zero, and also of shoulder cells with midpoints in $(.94,1.87)$. The added time field uses every new interior node, keeping the solution on the coarser band as an input. This refinement of the Cartesian maps is separate from the choice of verification meshes. In particular the numbers of points per radial cell and per quadrant in the new metric test need not increase. Both joins remain exact at the stored times. The five R2862 meshes at $i/4$, the initial surface, the two final displacements and all R3179 bounds
$$
 D_0<3.306938,\qquad \operatorname{reach}>.3307>.1D_0,\qquad
 \delta_{\rm mat}>.66289>.2D_0,\qquad \delta_E>.06459
$$
persist.

**Another change of the actual positions.** Keep R3179 exactly off piece 13. On the latter let $V_0$ denote its first increment array and $Z$ the first array of the finer R3159 solve, with archive 16657377487 and mesh $(256,164,73)$. The new trajectory there is
$$
 Y_{**}=Y_R+I_{128}(S_{32}[V_0]+S_{64}[Z]).
$$
Both endpoints remain identical. Each polynomial acts on Cartesian fields before differentiating and forming the metric. The denominator of the rational part remains unchanged.

**Full metric.** Use the R3179 calculation on 1056 shoulder and 692 disk cells. The two cubic interpolants are evaluated at the same 129 cosine abscissae in 640-bit arithmetic. Use the R2686 phase tests with numerator degree 288 and $N=1152,720$ in chart order. Thus the time costs are below $1.083,1.237$. Use $84$ radial cosine intervals, $384$ equal intervals in a quadrant, and the same degree-16 angular preconditioner. The transformed angular degree is now $322$. The ordinary spatial multiplier is below
$$
 \sec(34\pi/168)\sec(322\pi/1536)<1.59.
$$
In actual evaluation use only the allowed frequencies per component, odd for the first two and even for the third, for both columns. The angular contraction lengths are at most 29 and 73. The new correcting term uses at most 98 weights in total, thus its contraction length sum is at most $98+6+73=177$ with absolute clock mass below 49. All R3179 reserves remain sufficient. In shoulder cells with correcting mass below $.001$ and clock mass below 13 use $.015$ ppb. Indeed the native mass is below $1.91$, and for the correcting exports, layers and contractions together use
$$
 (13\cdot7\cdot.251\cdot10+3\cdot177\cdot13\cdot.001)\,2^{-53}+3\cdot10^{-15}
 <3.1\cdot10^{-14}.
$$
The resulting shoulder raw entry cost including addition is below $1.3\cdot10^{-13}$ and the transformed tangent cost below $1.9\cdot10^{-12}$, enough for the smaller reserve.

On the shoulder take also the double $H_{.31}$ filter of R3138. For $z=s(1-s)$ the sum of the magnitudes of the negative eight-node interpolation weights is
$$
 z(6+z)(12+z)/80+z(2+z)(6+z)/720.
$$
Using $z\le1/4$ gives a tensor Lebesgue bound below $2.22$, applied to measurement errors as in R3275. With $e_j=(35/32768)(d_jh_j)^8$ the tensor remainder is bounded by $e_1+e_2+e_1e_2$ times the norm. The reciprocal of one minus this sum is below $1.019$. Thus use the better of $1.59(m+d)$ and $1.019(m_8+2.22d)$ at each clock and cell. Here $m_8$ is the doubly filtered peak and $d$ is the corresponding R3179 grid reserve with the sharper option above. The disk uses the ordinary rule with $1.266$ on cells with denominator clearing.

**Curvature and reach.** R3363 proves the R3179 signed tests for the identical motion on the entire piece 13. In particular the new increment has ordinary shoulder derivative below $2.246\cdot10^{-6}$, and scaled disk derivative below $1.139\cdot10^{-6}$. Use the R3179 tube comparison and curvature interpolation with $p=3.54\cdot10^{-6}$ by R3275, $q=.009$, $H=400$ and $\sigma=.199$ between $Y_*$ and $Y_{**}$. Consequently the same geometric bounds hold along those segments. Continuity in the mixing parameter and compactness imply that every intermediate global price occurs, in particular every value in $[1.148224,1.204]$.

**Every positive step from the previous peak.** On 13 the two different polynomial increments have the same old rational term beneath them. Price their Cartesian difference directly on the shoulder, without forming the rational term at all. On each common radial interval write both derivative columns in powers of the local affine parameter $r\in[0,1]$. Convert the columns to degree-five Bernstein controls by replacing the powers $r^j$ in control $i$ by $\binom{i}{j}/\binom5j$, zero for $j>i$. Interpolate the two clock laws exactly as above on the order-384 cosine grid and subtract their weights before contraction. For each resulting Bernstein control take the entrywise sum in absolute value over Fourier coefficients and then the Frobenius norm. Denote the maximum over controls, times and cells by $p_0$.

The clock weights in a row have absolute sum below 100, and each separately exported field has absolute sum in power and mode below $.01$ per component. These two tables and the Bernstein table are exported from 640-bit balls to relative error $2^{-52}$ plus $2^{-142}$. With contraction lengths 6 and at most 79, even adding all mode errors absolutely per component costs at most $(3(6+79)+12)2^{-53}(100)(.01)+10^{-24}$, leaving $10^{-11}$ for all errors together. Positivity in the radial coordinate and the cosine bound in the time angle therefore give
$$
 \sup\|d(Y_{**}-Y_*)\|_{\rm shoulder}
 \le 1.155(p_0+10^{-11})
$$
since $\sec(128\pi/768)<1.155$. Here the norm is in ordinary shoulder coordinates.

The direct test gives $p_0<5.478\cdot10^{-7}$ on 256 cells. Repeating in the first column of the same calculation for $Y_{**}-Y_R$ gives $7.459\cdot10^{-7}$ in place of that bound. Divide by $.22477$ on the shoulder. On the disk use the R3363 and R3179 jet tables with factor $(17/16)/.85$. Thus
$$
 10^9\|d(Y_{**}-Y_*)\|_{g_B}^2<.0081,\qquad
 10^9\|d(Y_{**}-Y_R)\|_{g_B}^2<.015
$$
on 13. Off 13 the differences cost zero and less than $.057$ ppb respectively.

Writing $M_s(X)=M((1-s)X+sY_{**})$ for $0<s\le1$, the signed Gram identity now gives
$$
 \begin{aligned}
 M(Y_*)-M_s(Y_*)&>s(.047676+.0081s),\\
 M(Y_R)-M_s(Y_R)&>s(1.898270+.057s).
 \end{aligned}
$$
Here $(1.234086-.013)/(1+.013412+2\cdot10^{-7})>1.204$ by R3179. For the second segment use the same curvature argument on 13 and R3179 elsewhere.

[Direct differential bounds](https://github.com/Rogerhu12/math-research-public/actions/runs/49093600177), [source](https://github.com/Rogerhu12/math-research-public/commit/f56a1289dc03a08ece123f483fd683e4d7ed32b4), report SHA-256

    c4d020e4271871ac5e6de03f0805264c4a505fc3d9a8d51bba9cc5c1a6c1574c

## Sixteen common positions on the last five levels

The R3363 insertion applies verbatim to all three parents, including $Y_{**}$ in the maximum defining its common cutoff. Indeed the position $L$ there is exactly $Y_{**}(5/8)$. On the outer transition this new parent's frozen difference from $L$ is zero and on the inner transition all three maps are identical. The same transition costs apply. Include $U,V$ of R3231 in that common maximum as well. At $.622$ the three parents agree at the frozen center, so use R3306 directly including the live allowances. There are no other supports meeting 13.

Call the modified parents $A_0,A_1,A_2$, in order. Thus every one of the fifteen supports costs below $.56156$ ppb both before and after modification on the last two levels. In particular $M(A_1)=M(Y_*)$, $M(A_2)=M(Y_{**})$ and all seven strict decreases hold also for this family. The fifteen live neighborhoods of agreement, including thirteen accurate ones, are shared by all three. Now apply R3310 on piece 8 exactly as in R3231. This adds the sixteenth common neighborhood with its accurate subinterval. It leaves both peaks unchanged since piece 8 remains below $.707$ on the two new parents and the R3107 witness for $Y_R$ survives. At $19/48$ the last two frozen maps are identical, so the same curvature and variance bounds as in R3310 apply to all convex weights of these three parents. R3231 treats the two subsequent insertions on $U,V$.

Every continuous time-dependent convex combination of these three motions preserves these maps and all the geometric bounds. Indeed off 13 use the two-level statement of R3363. On 13 mix $Y_R$ and $Y_*$ first, then combine the result with $Y_{**}$ as in the R3363 outer transition. The same two losses, below $10^{-7}$ per signed test per stage, still suffice throughout, with the live change applied on the two active supports. For any pair of parents the differential of their difference after insertion on a support is the former differential multiplied by a number in $[0,1]$. Hence the variance estimates persist. In particular both displayed positive-step bounds hold also with $A_0,A_1,A_2$ in place of the three unmodified parents. In fact by R3330 the first decrease is above $s(.066447+.0081s)$ in the sixteen-position version, hence above $.074547$ at $s=1$. The later R3334 insertion can be kept exactly as for $Y_*$ on the inserted level since they agree off piece 13. This keeps the nine price comparisons. At the stored $2/3$ both polynomial corrections vanish exactly. Thus also apply R3342, including $Y_{**}$ in the common cutoff. Its frozen position is the same and the same live allowance gives the bound $.461002$ on the additional support, since all parents are continuous into spatial $C^2$. This gives all nine strict decreases with the seventeenth common position on the last five levels, including its accurate neighborhood. The continuous convex-combination statements above concern the sixteen-position version.

## The three unmodified prices at the inserted clock

Even before the insertion at $5/8$, the three consecutive positions in R3359 have strictly decreasing whole-sphere prices. In table order these lie in
$$
 (.311,.368),\qquad (.176,.227),\qquad (.121,.172)\qquad\text{ppb}.
$$
Indeed one can use grid reserves $.012,.020$ in R3359. For the shoulder take R3203's allowance for a transformed tangent error below $1.8\cdot10^{-12}$ and operator norm below $1.11$. On the disk R3359's single-control spectral mass is below $.022$ by the TANGENT_MASS report, hence the R3111 raw entry cost including the corrections and additions is below
$$
 [343(7.20)+18960(.022)]2^{-53}+10^{-14}<3.4\cdot10^{-13}.
$$
With $W$ bounded by $1.56$ and raw Frobenius norm below $19$ this gives transformed tangent error below $2\cdot10^{-12}$. Both changes to the reserves include $.002$ for the radial approximations.

Thus on each cell the R3359 table upper bound decreases by at least $1.46$ times the reduction of the chart reserve, since this holds for each branch before division by a number at most one. For the lower bounds use the measured raw shoulder maxima, above $.327647,.190775,.134723$ respectively. Subtract $.012$ and divide by $1.013413$ as in R3179. These comparisons are at this **one clock**. The separate whole-movie comparison uses R3231.

[Extra field](https://github.com/Rogerhu12/math-research-public/actions/runs/49060595962), [source](https://github.com/Rogerhu12/math-research-public/commit/24be3a610225ca50c0ea6b0b9c45c5d695e12210), [whole metric](https://github.com/Rogerhu12/math-research-public/actions/runs/49082785164), [source](https://github.com/Rogerhu12/math-research-public/commit/9811c79059318e5827c9e9fffc2fbbe685241f24). See R3363 for the geometry reports. SHA-256 of the extra field state, then of the metric reports in chart order

    dff070dd0dd959fc8045826edad993b68bea5f8a7eb71b06c6d2195c9bdaac01
    e162efd8e9d05dc14f1c111db5da56ae29b487cf5cf1c0e916522ff0a9637306
    683fa134246122c4fe968665bcbc22c269a48f912e435a8d923bf584cd4641f7