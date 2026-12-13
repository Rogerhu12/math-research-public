# R3264. Combining the polar and tensor controls before testing the scalar size

The R3228 geometry calculation at knot 191 allowed only $.05433797$ of the R3204 word rounded down. Its height bound came within $.000088$ nanounits of the full size limit 100. The same bound at knot 208 limited the step to less than $.049$. Yet the largest measured height across all the selected unscaled words in the R3204 size screen was below 50. There is a way to retain the cancellation between a spline and its polar supplement throughout a closed cell.

## A signed size test on the actual coefficients

Use cubic B-splines $N_i,M_j$ clamped at both ends of the meridian and angular partitions. Apply the exact endpoint control rules of R3140 and R3212 first. For the meridian write $a,b,c$ for the three interior knots $x_{i+1},x_{i+2},x_{i+3}$ of the support of $N_i$, with multiplicity. Put
$$
 s_i=(a+b+c)/3,\qquad
 u_i=\big((a-b)^2+(a-c)^2+(b-c)^2\big)/18 .
$$
Define $q_j,v_j$ similarly for the angular B-splines. The cubic reproduction identities are
$$
 \sum_iN_i=1,\qquad \sum_iN_i s_i=s,\qquad
 \sum_iN_i(s_i^2-u_i)=s^2.
$$
Indeed the symmetric multilinear extensions of $1,s,s^2$ on three arguments take the values $1,(a+b+c)/3,(ab+ac+bc)/3$. In de Boor evaluation successive affine interpolation in these arguments replaces them by the common input $s$. In particular $\sum_iN_i(s_i-s)^2=\sum_iN_i u_i$.

Let $p(s,q)$ be the **signed** polar supplement of any field component. Assume $|p_{ss}|\le H$ and $|p_{qq}|\le G$. Then
$$
 \left|p(s,q)-\sum_{ij}N_i(s)M_j(q)p(s_i,q_j)\right|
 \le\frac12\sum_{ij}N_i(s)M_j(q)(H u_i+Gv_j).
$$
Apply Taylor's formula first along the meridian at fixed $q$ and then at fixed $s_i$ along the angular coordinate. The first-order terms cancel separately by linear reproduction. The estimate therefore needs no mixed derivative bound. With tensor controls $A_{ij}$ in the same component, the combined field is bounded in absolute value by the spline with nonnegative controls
$$
 C_{ij}=|A_{ij}+p(s_i,q_j)|+\tfrac12(Hu_i+Gv_j).            \tag{1}
$$
For the vector field take the Euclidean norm of the three such controls at each common index before maximizing over the sixteen active indices on the cell. This follows from the triangle inequality applied with the nonnegative basis weights. Use the smaller of the resulting bound and the old separate estimate, independently for $W$ and $h$. This changes neither their exact coefficients nor the R3212 derivative and Hessian bounds.

## Supplying the remainder

Write $\chi$ for the quintic cutoff of width $w=.83(E-X)$ and $r$ for the exact physical radius of R3140, with $R$ its value at $X$. A term of $p$ is a coefficient times $\chi r^l$ times $1$ for $l=0$, cosine or sine for $l=1$, or their squares for $l=2$. The support of the cutoff lies on the disk. Use
$$
 h_1=1.876/w,\quad h_2=5.78/w^2,\qquad
 U=1.43|a|,\quad V=|b|,
$$
where $a,b$ here are the seam constants in $r'(s)=a+b(s-X)\exp(-(s-X)^2/\ell^2)$. Since $\ell|b/a|\le1$, the maximum of $|z|e^{-z^2}$ is below $.43$ and that of $|1-2z^2|e^{-z^2}$ is 1, we have $|r'|\le U$, $|r''|\le V$. The two $h_j$ bound the first and second cutoff derivatives.

Multiply the following pairs by the absolute term coefficients and add to form $H,G$.

Power | Meridian | Longitude
---:|---|---
0 | $h_2$ | $0$
1 | $h_2R+2h_1 U+V$ | $R$
2 | $h_2R^2+4h_1RU+2U^2+2RV$ | $2R^2$

The R3212 256-bit ball arithmetic applies to the exact binary controls, the exact angular partition and the final radius endpoint enclosed within $10^{-9}$ of its stored value. In (1) evaluate $\chi$ at $t=(E-s_i)/w$ using $(1-t)^3(1+3t+6t^2)$ for $t\le1$, zero beyond, including both alternatives if the argument interval touches 1. The last size calculation uses the same outward conversion and $1+10^{-9}$ factor plus $10^{-6}$ additive reserve as R3212. Every layer, neighborhood and geometric cap of R3228 remains in force.

## Repricing the later parts of the actual motion

Retest only the later words from knot 100 onwards for which R3228 took a partial step. Require agreement of the old certified upper multipliers with the R3228 archive before accepting the replacements. The program checks that no new upper multiplier falls. Keep the earlier geometric bounds for every untested word. Thus the R3228 whole-time construction still works at all the new multipliers, independently selected up to their individual bounds.

For the subsequent time calculation retain each old accepted amplitude as an option in addition to the new choices of R3240. Use the two lists of added contact coordinates from the full and half steps in R3204. Keep the first connected component at the old choice for this stage of the proposal and solve the edge programs on the other components. At the last comparison allow the five factors of R3240 on each component, preserving zero at common ends. The comparison includes both signs of the full gradient-square expression and all 392 physical intervals as in R3240. The size and geometry estimates here are continuous-domain checks. The smaller Gram comparisons still use finite spatial grids.

## Certified changes and the simultaneous choice

The [recalculation](https://github.com/Rogerhu12/math-research-public/commit/67580e0a96101e6a66f32de3e987112afe089b31) in [job 151085837227](https://github.com/Rogerhu12/math-research-public/actions/runs/49115857481/job/151085837227) improves **all 55** tested upper multipliers. For 39 of these the certified limit reaches or exceeds one. The following limits are rounded down from their dyadic values. The two right columns are the first tested layer's bounds on the unscaled scalar size in nanounits, rounded up.

Knot | Old limit | New limit | Separate | Combined
---:|---:|---:|---:|---:
174 | .10179120 | 1.16243165 | 982.403 | 22.958
190 | .11432725 | .96035349 | 874.683 | 29.345
191 | .05433797 | .56510490 | 1840.332 | 51.425
208 | .04806417 | 1.32902795 | 2080.552 | 15.174

At 191 the full step still fails the curvature test. Its upper curvature estimate before reducing the word is $3.025417$ rounded up with **either** size estimate. The new bound at 208 permits even a modest enlargement past the full step. All changes above concern bounds on identical functions.

For the actual control comparison the common proposal uses the new dyadic limits. The additional factors below apply to the selected source on a whole list. The displayed prices are the larger of the two grid maxima, rounded upward in ppb.

Boundary knots | Source | Factor | Controls | Direct
---|---|---:|---:|---:
8–37 | R3228 | 1 | .747908 | .747908
143–158 | New | .5 | .803728 | .803728
169–181 | New | 1 | .960763 | .939628
183–198 | New | 1 | .861732 | .861732
200–212 | New | 1 | .852141 | .852141
218–232 | New | .75 | .757953 | .736598

The 295 exterior intervals still contribute below $.808152$ ppb. Here is the resulting comparison on all 392 intervals.

Grid | R3228 controls | Selected controls | R3228 direct | Selected direct
---|---:|---:|---:|---:
Shifted | 1.011181 | .948330 | 1.011154 | .925469
Partition | 1.052866 | .960763 | 1.052866 | .939628

The shifted-grid maximum is on interval 178. On the partition grid interval 174 is limiting in both columns. In particular the new two-grid control price is below one ppb for the same admissible selection. The whole-domain geometric verification does not establish that smaller metric price at untested spatial points.

Artifact 16679871403 contains the following checksums.

* `greville-geometry.json` — `9f0e960a252d148d6b159aeeac4557439338853c84ec7016a6207787e29d3e55`
* `greville-choice.json` — `af8224da31720ba177b281373c5bfdfed059128e0e36f9d787383eff3f3b2c4b`
* `greville-replay.json` — `3ebff1adb487c16429baea5609b6cc6b6982ad91ec7e11c99211d2be8528dc4e`
