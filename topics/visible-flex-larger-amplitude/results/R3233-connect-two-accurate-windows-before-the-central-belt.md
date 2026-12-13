# R3233. Two repaired physical intervals ending at the R3181 position

Use $q,a,t_j,P,D_q,D_a,A$ from R3181 and $j=9,10,11$ with exact rational clocks. Use R3229, replacing exactly $[t_{11},t_9]$. All twenty-four prescribed positive positions remain. On
$$
 J=[u,d+2^{-53}]
$$
with $u=.669087146256279$ from R3225 and $d$ from R3229, the relative spectral error against the same R2698 metric $g'$ stays below $.01$ ppb on every direction at every label. The waist half-distance decreases strictly by more than $.04860$, using the endpoint bounds in R3225 and R3229. The whole motion is continuous into spatial $C^2$ through embeddings of reach above $.3307>.1D'_0$ throughout $[0,1]$. It retains both R3082 amplitude bounds, the enlarged accurate interval of R3217, the separate $.409$ ppb bound on the R3126 terminal interval and the $8.572$ ppb full-time estimate on the R3358 exterior or $20.18$ ppb on the R3217 exterior. Solver accuracy over all remaining times is open.

## Position fields

Use the 67 stored displacement rows $B_k$ of the archive below. For $j=9,10$, $0\le x\le1$ put
$$
 v=(j+x)/32,\qquad t=a-(a-q)v,\qquad
 F(t)=P(t)+vD_q+(1-v)D_a+A\sum_{k=0}^{6}L_k(x)B_{6j+k}.
$$
Here $L_k$ are the degree-six cardinal polynomials on $0,1/6,\ldots,1$. Use the stored binary64 coefficients as exact dyadics. The interpolation uses the true rational background throughout. Both verifiers check that $B_{6j}=Z_j$ exactly for $0\le j\le11$, with the fields from R3181. In particular the two pieces share their full surface at $t_{10}$ and retain the R3181 surface at $t_9$. Keep R3229 from $t_9$ onward, and keep R3225 through $t_{11}$. The R3225 cubic starts with exactly $F_{11}$ in its own reversed time, and this equals the position given here by row $B_{66}$. Thus both maps are joined without an intervening label change. Remove the inner chords at $t_9,t_{11}$ and both $t_{10}$ chords.

[Internal position solve](https://github.com/Rogerhu12/math-research-public/commit/db58a93fbd86b0b6b4e56657fe3aa27d7de7efd6), [run 49071597921](https://github.com/Rogerhu12/math-research-public/actions/runs/49071597921), artifact 16665855109. ZIP, report and NPZ SHA-256

    dd281f2075ef952b24e175783f8803d2e590354b87826324d7ba48c6424a1907
    acd8a6a5cfbcc7f417c5051ff4617e19028967fb18860936473b98b2146f638c
    2709584efab81b649aaa4bbc2de715c06c58a88401f4bed33ee70f757f9b1722

The interior solves used a target defined by the two signed errors. In a common $g'$-orthonormal frame write $R_j$ for the Gram residual at the direct position $Z_j$. At each internal clock use the target $(1-x)R_j+xR_{j+1}$ and adjust the interpolated position by three projected linearized solves. The linearization is frozen only for those three solves at this particular clock. The target belongs to the same spectral norm ball as the two endpoint errors by convexity, regardless of where or in which direction each endpoint is worst. Checks use the new full positions and are independent of the quality of the linearization.

Two numerical checks on 2420294 labels each interpolated the predicted residuals in time and converted them to Bernstein controls on both halves of each piece. Using only every second row for a cubic on $[t_{11},t_{10}]$ gave maxima above $.02239,.02266$ ppb on the respective grids. Using all seven rows gave values below $.009149,.009340$ ppb. Neither numerical screen is used as the domain proof.

## Metric and geometry on both charts

Use the R3165 rational interpolation test separately on each piece. At normalized time $i/n$, keep the exact polynomial displacement and interpolate the rational terms. For a scalar weight $f/D$ bound the Bernstein coefficients of $f-DI_n(f/D)$ against a positive Bernstein lower bound for $D$. Use the tangent gains of R3165. Convert the differential controls by exact rational inversion, take all their polarized products and test both signed Gram forms at multiplier $101\cdot10^9$. R2698 supplies the spatial truncation, integer rounding and $2\cdot10^{-5}$ final reserve. Midpoint subdivision of the two forms together gives closed leaves covering every time. The table lists the degree, a tangent error upper bound and the lower margins on the complete 1278 shoulder and 834 disk cells.

$j$ | $n$ | $\eta$ below | Shoulder margin | Disk margin
---|---:|---:|---:|---:
9 | 12 | $5.86155\cdot10^{-17}$ | $.0000023577$ | $.000086209$
10 | 12 | $4.58902\cdot10^{-17}$ | $.00000051701$ | $.00011168$

With $\epsilon=(101\cdot10^9)^{-1}$ the true error is bounded by $\epsilon+2\sqrt{1+\epsilon}\,\eta+\eta^2<10^{-11}$ on both pieces.

[Metric verifier](https://github.com/Rogerhu12/math-research-public/commit/71178225f793a90e56caad0641f6923b406235fa), [run 49088885459](https://github.com/Rogerhu12/math-research-public/actions/runs/49088885459). Report SHA-256 by increasing $j$, shoulder then disk for each

    1a1930c26f8cce2b07746c3a5a3286298dd49582629cda879b3d999543614c4c
    d83011c088a6be129b890b659f3f5e7825870f4070cef240b30231ec573cda37
    f45de6951e010f3a609cd76d838a8b2e2f30328e07c198896a6108c5f5dbf1a6
    027dd6e9bf3c689e6a872cb9a16de04a8418f0a7a8eb34e807071f994451ec13

For the two-jet calculation use R2778 with the R2850 global spectral conversion, retaining radial powers through 30 before disk scaling with discarded mass below $5\cdot10^{-13}$. For the rational part the aggregate coefficient remainder is below $10^{-45}$ before the same derivative gains as R3165. Convert all nine displacement columns to time cosine coefficients exactly before export. With the two R2698 displacement fields and seven physical rows, the time mass is below $10^{12}$ and each component mass below 100. Bound the contraction by the sum of the products of each column's absolute time mass and its own absolute spatial mass. For the displacement comparison also take the time masses with the reference subtracted. The checked weighted bound below $50000$ and the length-nine dot products fit the R2778 allowance after the $2^{-52}$ relative and $2^{-130}$ absolute export bounds. Keep the $6\cdot10^{-6}$ final reserve. Apply both signs at $3.02378$ on 1234 shoulder and 812 disk cells.

$j$ | Time degree | Shoulder stretch, margin | Disk stretch, margin | Forward speed of decrease
---|---:|---:|---:|---:
9 | 28 | $.21698,.0013460$ | $.81765,.35315$ | $(.6648680,.6666448)$
10 | 28 | $.21699,.00007074$ | $.81765,.35649$ | $(.6652614,.6670281)$

The position and two chart differential changes from $P(t)$ are below $.000102,.00096,.00282$ respectively. This gives the nonlocal support bound by R3157. The speeds refer to the same half-distance as in R3181. They follow from the horizontal cosine sum of the full position, taking the derivative of the true rational expression by Bernstein division on eight subintervals. At $t_{11}$ and $t_{10}$ the half-distances lie in $(.91886892137,.91886892138)$ and $(.91730764179,.91730764180)$ respectively.

[Geometry verifier](https://github.com/Rogerhu12/math-research-public/commit/e6eadd3e035ea7f615125267a00cfff0723b6954), [run 49089288288](https://github.com/Rogerhu12/math-research-public/actions/runs/49089288288). Report SHA-256 in the same order

    01932c21f601821c6ad85ae9b0d40ac8dacdd995ac15cd4b46b388624fd366f6
    fdda79392d71aa7be369ecdcba39f6f880ce287580bf82c7a5843342dd654664
    58d762d06184eb357d187fa27720e069fc6895cdd5784d0728fda706c5fc78fd
    3f075f6bfa042b5eef1074c76b082d6b813b4af9dd7d1d4f0f0839ab490d3f42

## Remaining exterior connections

On the R3358 version the two exterior interfaces are now precisely the left connection of R3225 and the right connection of R3229. Their regular differential and Hessian differences from $Y_R(f)$ are bounded by $.000007451,.003247$ and $.000007710,.004653$ respectively, including the shortening on the right. The R3314 hypotheses and the R3221 price at $m=8.572$ therefore apply to both. The entire interval $J$ uses the true maps at unchanged labels. The extra comparison on piece 21 of R3358 and the two R3082 endpoint witnesses are unaffected.

## Joint comparisons

For the R3217 exterior this replacement lies on piece 14 after the entire support of the exterior connection past $2/3$. Use it on all the R3217 joint levels with their own exterior label changes. The R3225 left chord remains valid and the right end meets the direct R3217 law as an exact material map. The new portions are used with the same labels on every level and cost below $.01$ ppb. The R3218 lower witness, both joint windows and the R3177 core are unchanged. The two strict drops and the additional strict global drop therefore survive on the same motions with all twenty-four positions. The continuous threshold comparison in R3177 now applies to the union of its full comparison interval and $J$ since the added portion is common and below $.01$ ppb on all levels.

The R3197 chain may be used instead by the same support separation. The new motions keep the witness just to the left of $5/8$ and all three strict drops globally and on the union of its comparison interval with $J$.
