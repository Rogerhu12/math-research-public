# R3209. Four further left steps on the same thick twenty-four-position motion

Use the exact maps, amplitudes, initial metric $g'$ and right portion from R3205. The new solver-accurate interval begins at $u=.6798893852589063$, when the half-distance of the two marked waist points lies between $.91309759$ and $.91309760$. The path follows four new sextics, all eight earlier cubics in reverse order of their generation and then the remainder of R3205 including the octic of R3189 and the two subsequent quartics. Keep the same closed right end $t_6+2^{-34}$ with $t_6=.72703125$. Thus the half-distance decreases strictly throughout this interval by more than $.03113$, using the R3205 upper bound $.88196013121$ at $t_6$. All labels and times on this interval pass $.01$ ppb. The full motion still has reach $>.3307>.1D'_0$ and error below $20.18$ ppb at every time.

## Positions and material movement

Leave the previous eight cubics at the same times. Write $E$ for their leftmost surface at $e=.6922718674957288$. Let $Y=(Y_{.697},Y_{.622},Y_{.703125})$ be the three complete R2698 surfaces and $A$ the last physical spline operator. With zero-based step numbers $j=0,1,2,3$, take the first four rows of the additional archive. Its columns store only positive powers. For $k=1,\ldots,6$ set
$$
 H_{jk}=\sum_{\nu=1}^3 W_{j,k-1,\nu}Y_\nu + A Z_{j,k-1}.
$$
For $4(e-t)/(e-u)=j+s$ with $0\le s\le1$ use
$$
 E+\sum_{i<j}\sum_{k=1}^6 H_{ik}+\sum_{k=1}^6s^kH_{jk}.
$$
Interpret every stored coefficient as an exact dyadic. Reconstruct $E$ itself by adding the 24 preceding positive-power columns to $Y_{.697}$. Thus adjoining formulas agree as maps at every material point.

Take the components of $W$ in the displayed order of $Y$. The fields were solved at the current physical position. The free increment has vanishing horizontal waist functional during each projected linear solve. A second secant combination preserves that functional while reducing the remaining strain. For higher powers include the quadratic products of all earlier tangent coefficients whose indices sum to the new order. Acceptance below uses the measured half-distance along the final polynomial and does not require exact linear constraints from the floating solve.

[Position search](https://github.com/Rogerhu12/math-research-public/actions/runs/49053062741), artifact 16652734070. ZIP, report and NPZ SHA-256

    974a0533e001064764c2e311167a016b9cde3e90e99b3e060998b9e9244a1a31
    68cf5c00fa63cceea554d41ab905053409e2a18a666cc938e5add139b22774e5
    b9cbd7c123a4aa743e6c3b5081478e49f2da57590c4f878ca8e2419df104b6c2

The held sets at phases $.317,.863$ had 3385607 labels each. Whole-step Gram controls after one midpoint subdivision gave peaks below $.009367,.009413$ ppb for the four selected steps. Report SHA-256 in that order

    8bee23862a3a547c552e47958b3ccef1763a9dec592c1d24e97a19bcd44eeb4c
    2a516441739172946ed547366b7bf4c3cbf43504664ee790ab406de98b9ba002

## Verification on the closed strips

Use R3193's continuum test with degree 6 in place of 3 and degree 12 in place of 6 for its products. The Bernstein coefficient of $s^k$ at slot $i$ is $\binom{i}{k}/\binom{6}{k}$. The two signed forms at multiplier $10^{11}$ have positive margins after both interpolation costs and the $2\cdot10^{-5}$ reserve. The quintic fields keep the seam and clamping conditions. For the two-jet test use the finite cosine expansion of each Bernstein polynomial $B_{i,6}((1-\cos\theta)/2)$. For mode $h$ its coefficient is
$$
 \binom{6}{i}\sum_{\ell=\max(i,h)}^6
 (-1)^{\ell-i+h}\binom{6-i}{\ell-i}
 \binom{2\ell}{\ell-h}(2-[h=0])/4^\ell .
$$
Each is exactly representable as checked in the verifier. Use the same jet and export bounds as in R3193, with the R2778 reserve $6\cdot10^{-6}$. For the two waist marks take six times successive Bernstein differences to enclose the half-distance derivative per local step.

Step | Gram margin | Shoulder stretch, margin | Disk stretch, margin | Mark speed above
---|---:|---:|---:|---:
0 | $.00002846$ | $.21668,.0014223$ | $.70740,.32560$ | $.0011742156$
1 | $.000001942$ | $.21545,.0006763$ | $.70740,.31713$ | $.0031312416$
2 | $.0000009819$ | $.21695,.0005796$ | $.70740,.33706$ | $.0007828104$
3 | $.000007567$ | $.21547,.0009737$ | $.70740,.32557$ | $.0031312416$

For support comparison use $2,4,2,4$ equal substeps respectively. Map each substep midpoint into its row of the archive's stored progress intervals
$$
 [1/16,11/128],\ [11/128,19/128],\ [19/128,21/128],\ [21/128,29/128] .
$$
For a resulting value $r$ compare on the entire closed substep to R2151 at the nearest binary64 time $.697+(.622-.697)r$, using the exact stored decimals in this expression before rounding. Subtract that position from every subdivided control and apply the radial and harmonic sums of R3193. This gives bounds $.00077,.00228,.00268$ respectively for position and the two chart differentials. The normal sine bound follows by division by $.22777$ on the shoulder and $.86250$ on the disk. The resulting distance between unit normals is below $.0101$, so the R2694 support surplus exceeds
$$
 .11476-.00077-(1.987947+2\cdot.3308).0101>0 .
$$

[Strip verifier](https://github.com/Rogerhu12/math-research-public/commit/6cfc0e5751d983a8d0c384c3bf9154de1bbfa15f) and [run 49069109101](https://github.com/Rogerhu12/math-research-public/actions/runs/49069109101). Reports in part order, with three shoulder and three disk groups

    246ff95a85160215b4c81c1b0a781612d7cb5878472686b40f686dda27d538e1
    5edbd3a8b29350399468eef7366a4bb4d398369282022a3c51f22b4287bee263
    157ea84cee851d5d0c6b648ba36383abc330edd6be2059675ca5d489f4f95aae
    d6eaa4c0333f8905a598625729c1bd1f821fc90493e7804e26cc335ad2e04ca5
    2ab2b812acb1a6a3967d68b81f5c5d7b90359f0702b671767c6edc3a0d9aabd4
    7ec29bd26d5909758ac73f429799e37a61c882fb025bf86bea234cea02c23aa3

## New left chord

On $[f,u]$, $f=.6798893629071645$, interpolate affinely between the actual piece-14 B surface at $f$ and the new leftmost surface. Use the R3198 relabeling at the same affine fraction. The stored value $f$ is the last lower iterate of 39 bisections of $[.669,.694]$ against the new endpoint half-distance plus $2^{-26}$. Put $u=f+3\cdot2^{-27}$. Direct ball evaluation gives a drop in half-distance between $1.49011856\cdot10^{-8}$ and $1.49011857\cdot10^{-8}$. The speed of decrease lies in $(.66666775,.66666776)$. R3161 shows the relabeling fixes both marks.

Subtract the B endpoint from the new one as in R3193, writing $D$ for the difference. Test $g-2\cdot10^9(dD)^T dD>0$ on the common partition. For the two-jet test use the jet of the B endpoint plus the jet of $D$ times $(1-\cos\theta)/2$. Both jet arrays have scalar coefficient masses below 300 before this two-term combination. Use R2778 as above, including the $6\cdot10^{-6}$ reserve. Here are upper bounds on differences and lower bounds on the whole chord after deductions.

Chart | Cells | Position | Differential | Hessian | Stretch | Signed margin
---|---:|---:|---:|---:|---:|---:
Shoulder | 1278 | $.000000446$ | $.00001320$ | $.001013$ | $.21746$ | $.0000830$
Disk | 844 | $.00000003031$ | $.000006201$ | $.003583$ | $.81765$ | $.34981$

The first two differences added to R2798 at $f$ fit the R3157 support bounds. Hence the reach estimate holds on the whole joining interval. The same signed differential test as in R3193 gives the same pretransport price below $12.191$ ppb, so the same R3198 total applies.

[Chord verifier](https://github.com/Rogerhu12/math-research-public/commit/b5d1166f1ff72c74f09ec3af871155a8882776df) and [run 49069131062](https://github.com/Rogerhu12/math-research-public/actions/runs/49069131062). Report SHA-256 in shoulder and disk order

    e887930c019613690ad639f34700aa2851e7553b0f079e26acd4d924527bd04e
    401dc036ced4f185b01e4b72c5039d1a2dee90cecef0ba61f145d574da2f08e9

## Compatibility with the R3173 joint motions

For the three joint levels use the same extension on the left of $.697$, now with their own R3162 relabeling on the joining chord. The entire replacement lies on piece 14, after $2/3+10^{-6}$ and hence off the supports of the R3090 exterior joins. The coarse rule changes pieces 8 and 13, so all three B parents agree on this piece. At $.697$ the same full R2698 position is used on all levels. The joining chord costs below $21.80$ ppb by its pretransport estimate and R3162. Every other new position costs below $.01$ ppb. Consequently both strict decreases in each of the first three R3178 rows persist, and the last row holds on the enlarged accurate interval of this result. Indeed the two lower witnesses on the unchanged core remain, and every added part of the enlarged interval is already below $.01$ ppb on all three levels. All twenty-four R3205 prescribed maps and all three full-time reach estimates are retained.

Alternatively use the final R3218 motion as the third level with the R3198 relabeling on the new chord. The fine whole-time bound is then $20.18$ ppb, since the chord fits this price and the two R3218 window changes lie outside the replacement. Keeping the old joint fine level immediately before it preserves R3218's additional strict global drop above $5.64$ ppb. Indeed its lower witness on the strip just beyond $2/3$ is untouched.

The R3181 and R3205 left positions, their attachments and accurate neighborhoods can be retained unchanged at every level because their support is disjoint from the replacement. The R3185 arc beginning at $.735$ and the R3153 neighborhood around $3/4$ are also unchanged. The terminal arc retains its separate $.409$ ppb estimate from R3126. The continuous comparison in R3177 still applies because the common exterior bound and the core laws are unchanged.

The separate R3197 chain also applies. The new left chord and the four sextics lie to the right of its two small strips at $5/8$. Their pretransport prices meet that result, the core law is unchanged, and the full enlarged comparison interval outside the core already passes $.01$ ppb on every level.
