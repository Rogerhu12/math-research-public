# R3359. All fifteen positions without increasing the last B peak

Keep the exact R3306 motion on all seven levels, **including** its $5/8$ insertion on the last pair. Write $A_0,A_1$ for that pair. On the entire support of the $5/8$ insertion the last price before and after modification is below $.711$ ppb. In particular the actual whole-time prices satisfy
$$
 3.10349449<M(A_0)<12.19,\qquad 1.20<M(A_1)=M(Y_*)<1.348765.
$$
Thus all six global decreases persist. The last decrease exceeds $1.754729$ ppb, and for each constant $0<s\le1$,
$$
 M(A_0)-M((1-s)A_0+sA_1)>s(1.697728+.057001s).
$$
All the R3306 geometric and amplitude bounds hold at every time under arbitrary continuous mixing of the pair. On common intervals around the fifteen positive clocks the two motions agree as maps, with the live R2151 increments. Thirteen such intervals can be taken to have whole-sphere error below $.01$ ppb. The last two still fail at their centers.

## Three actual positions at one clock

At $e=5/8$ on piece 13 use the stored endpoint times and $u=(e-a)/(b-a)$. To $Y_R(e)$ add one of the following three Cartesian fields.

1. Take $I_{64}S_{32}[V]$ of R3179, so this first position is $Y_*(e)$.
2. Take $I_{128}(S_{32}[V]+S_{64}[Z])$. Here $Z$ uses the first position increments of [run 49060595962](https://github.com/Rogerhu12/math-research-public/actions/runs/49060595962), artifact 16657377487, on the $(256,164,73)$ space, with zero endpoints.
3. Take the fourth fit of [R3247](../notes/2026-12-13-time-interpolation-on-six-physical-pieces.md) from artifact 16665398600. This uses Lagrange interpolation of the products with the R2686 denominator on the 73 stored abscissae divided by the denominator at $u$.

Each row below is for one **whole chart**, with the denominator given by the original $g_B$. The first three columns give price upper bounds in ppb. The last three bound the Frobenius norms of the regular differential changes from $Y_R(e)$ in millionths. The last two positions are tested here only at $e$.

Chart | First | Second | Third | First change | Second change | Third change
---|---:|---:|---:|---:|---:|---:
Shoulder | .372371 | .230954 | .175824 | 1.226 | 1.928 | 6.067
Disk | .242117 | .199162 | .195872 | 3.073 | 3.809 | 4.392

Use the order ix of the R3247 archive for its 119 fields. Both cubic laws are evaluated on their indicated cosine meshes before the final polynomial interpolation. The three evaluations and the grouping of the fields into two spline arrays per position use 640-bit balls before sewing and differentiation. This grouping is linear, including the pole and seam operations. For each radial cell sum absolute power and angular coefficients per derivative entry on the added terms, then combine in quadrature. The regular disk basis factors are bounded by one, including the canceled polar limit. The relative $10^{-6}$ and absolute $10^{-11}$ inflations in the computation cover all additions and exports since each constituent has absolute mass below $.25$ per component, and export error below $2^{-52}$ relative plus $2^{-142}$ absolute.

## Price over both closed charts

Use the R3179 metric proof on the joint partition of 1056 shoulder and 692 disk cells, with R3203's two spectral approximations. No time extension is needed. The largest frequency is 145, so with the degree-16 preconditioner use degrees $34,322$ with 96 radial cosine intervals and 432 angular intervals per quadrant. The ordinary multiplier is bounded by $\sec(34\pi/192)\sec(322\pi/1728)<1.46$.

The combined spectral entry masses are below $.007624,.021896$ in chart order. The native masses are below $1.79,7.20$ and the preconditioner bounds below $4.67,1.56$. For each of the 24 correcting columns let $b_j$ sum over layers the largest mass in power and mode of any derivative entry. For the clock matrix $U$ the maximum of $\sum_j |U_{ij}| b_j$ over rows is below $.0165$. Thus correcting contractions and exports cost below
$$
 [3(24+6+73)+25]\cdot.0165\,2^{-53}+10^{-24}
$$
per raw entry. The extra 25 covers the additions of at most seven layers, exports of all three tables and rounding of the mass sum. Each angular contraction uses the allowed parity only. On the shoulder the native and spectral entry costs are below $[343(1.79)+18960(.008)]2^{-53}$. Hence including the final additions the raw entry error is below $10^{-13}$, giving transformed tangent error below $1.5\cdot10^{-12}$ by R3179. With transformed operator norms below $1.1$, take grid reserves $d=.015,.055$ ppb in chart order as in R3179, including the changes to the spectral approximations.

Let $m,k$ be the measured transformed difference peak in ppb and initial defect as in R3179. On the shoulder also measure $m_8$ after applying $H_{.31}$ of R3138 in both variables with the R3227 reflections. For $z=s(1-s)$, $0\le s\le1$, the sum of the magnitudes of the negative eight-point weights in one variable is
$$
 z(6+z)(12+z)/80+z(2+z)(6+z)/720.
$$
Thus the tensor Lebesgue bound is below $2.22$ by $z\le1/4$. Apply the original interpolation weights to the measurement errors separately, as in R3275. With $e_j=(35/32768)(d_jh_j)^8$ at the indicated degrees and mesh steps, the reciprocal of $1-e_1-e_2-e_1e_2$ is below $1.009$. Set $b=1.266$ on positive disk cells and $b=1$ otherwise. Use $P=1.46b(m+d)$, taking also the minimum with $1.009(m_8+2.22d)$ on the shoulder. The final price is bounded by
$$
 \frac{P+.002}{1-1.46b(k+2\cdot10^{-7})}.
$$
The measured $k$ is below $.013412,.022334$, respectively. The upper roundings in the table allow at least $10^{-7}$ ppb for the short price arithmetic.

## The actual support

The first position bound and R3246 give $.372374$ ppb for $Y_*(t)$ on the entire support. For cutoff $x$ of R3306 use its common $C=2.016$, the live prescribed price below $.008$, and the R3306 variance coefficient below $4.032$. Thus the new price there is at most
$$
 \frac{.372374(1-x)+.008x+2.016x(1-x)}
 {1-10^{-9}2.016x(1-x)}<.711.
$$
R3306 gives $.56156$ on the other fourteen supports of the last level, also before insertion. Since $M(Y_*)>1.20$ by R3179, these changes leave the actual maximum equal to its former value. Use R3275 for its upper bound, R3306 for the preceding level and the common geometry, and R3302's signed identity with variance below $.057001$ for the asserted step bound.

[Run 49098312362](https://github.com/Rogerhu12/math-research-public/actions/runs/49098312362), [source](https://github.com/Rogerhu12/math-research-public/commit/6d7fc1549e1b9a9751edb79e47389f11ead7ab8f). SHA-256 in chart order

    87df5307b6da082cc28d8694ecd8f86a526d424cb00652f2935458a53e0126b9
    a93f1615edb56f8f2b6d14c7067dbc1c240e553a93328b0128ae6fb34bc0a345
