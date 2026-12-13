# R3166. Whole-time prices below 12.19 ppb on B and 21.80 ppb on the fourteen-position sphere

**Proved with the original clocks.** On B both $Y_R$ and the eight-position modification R3134 have true spectral peak between $3.10349449$ and $12.19$ ppb. On the R2698 sphere the entire R3162 motion with the longer R3157 arc is below **21.80** ppb. Its last full-time drop from the middle R3082 level therefore exceeds $10.03$ ppb. The same maps, embedding, reach, amplitude, time continuity and fixed metrics from the respective results are used. The upper estimates improve without any refit.

## The original physical rational motion

Use the exact $H,K,W,A,B$ notation of R2706, in which $B$ denotes the correction tangent. Use all time and spatial data of R2874 for its 24 common intervals and R2706 and R2726 for the two rational interiors, with the run numbers, hashes and discarded diagnostic columns there. We refine the analysis of the same measured $H$, never the last diagnostic column. Keep the established $K$ bound $.09$.

**A shorter local approximation for the mixed term.** On a radial cell use the R3203 convex ellipse inclusion with parameter 35. Each spectral derivative entry in $A$ has global radial degree below 120 and mass below **2** by R2654. We do not require the smaller measured spectral masses in R3203 for other times. The degree-21 local Chebyshev approximation has error at most
$$
 \frac{4(1.5)^{120}}{35^{22}(1-1/35)}<7\cdot10^{-13}.
$$
Here $H$ has no pure background square, so there is only the mixed product requiring this approximation. Since $W$ has coefficient mass below $4.8$, this changes $AW$ by less than $9\cdot10^{-12}$ in Frobenius norm. Use $\|BW\|_F<.0042$ on the entire cell at each clock by R2706, valid also for the lower degree interiors by R2874. In $H$ the approximation costs below $.001$ ppb each way including time zero.

**Price at the nodes and between them.** The R2706 transformed tangent arithmetic allowances $4\cdot10^{-9},4\cdot10^{-12}$ use the verified masses and contraction lengths, also covering the shorter R2874 contractions. The two product errors and final kernel arithmetic there sum to at most
$$
 2\left(2(.0021)4\cdot10^{-9}+2(1.61)4\cdot10^{-12}+10^{-16}\right)+10^{-11}.
$$
This fits $.08$ ppb including the approximation at the nodes. Thus start from $3.144+.08$ in both charts.

After multiplying by the radial denominator $D=(r/f)^2$ on positive disk cells, 1 elsewhere, the degrees are at most $21+5+2=28$ radially and 278 in longitude as in R2654. Apply the angular rule first, at **fixed** radial nodes, with factor $\sec(278\pi/1536)<1.188$. At each angle and each unit direction apply (3) of R3162 radially with $b=1$, $A=D$ and $\theta=\sec(28\pi/144)-1<.221$. The cosine grid has 72 subdivisions as required. Since $D^{-1}<1.266$ the radial price is below $1+.221(1.266)<1.280$. This only charges the denominator variation on the error of extension. Including the return to the true $H$ gives relative correction price below
$$
 [1.188(1.280)(3.144+.08)+.001]/.91 < 5.40
$$
in ppb at every test clock. The time extension of R2874, including both background changes and drift, gives
$$
 1.415(5.40+.013)+.013+4.51<12.19 .
$$
This is an all-direction whole-time price. The lower bound is R3107.

**Eight changed positions.** In R3134 the displayed combined differential bounds are at most $23.90,15.60$ in millionths on shoulder and disk. Divide by $.22477,.85430$ using R2159 and R2506.
 Thus $10^9\|dD_i\|^2_{g_B}<11.32$. At the rational level the price throughout each support is below
$$
 12.19(1-s)+.04s+11.32s(1-s)\le12.19.
$$
R3134 retains the same lower witness and all five genuine drops.

## Transport on the fourteen-position input

The sharper R3106 transport used by R3162 costs less than $9.60(1-\rho)+.0025$ ppb at transport fraction $\rho$. Indeed the retained linear term is $(1-\rho)T_Z$, the remainder is uniform and the dilation is one. On the ordinary supports use R3026 and R3082, now with the new $Y_R$ price. Write $\eta=1/6000000+10^{-14}$. In units of ppb the pretransport cost is at most
$$
 \frac{12.19(1-s)+.12s+14.65s(1-s)}{1-\eta}.
$$
This includes $s=0$ off the supports. On the R3157 chords replace $.12,14.65$ by $.011,14.41$, since the parent at the exterior end is $Y_R$. On the R3153 chords use $.011,.501$ and add $168\cdot2^{-28}$ inside the numerator. In all cases $\rho\ge s$.

After multiplying the two comparison factors, including the product and denominator costs, the result is bounded above by
$$
 (12.19+9.60)(1-s)+.12s+14.65s(1-s)+.003<21.80.
$$
The comparison is decreasing in $s$. Use the separate direct bounds of R3157 on its full arc and R3126 on the terminal interval. The middle-level lower witness of R3082 is unchanged as in R3157. The two inputs must still be distinguished and neither whole-movie bound reaches the requested tolerance.
