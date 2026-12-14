# R3724. Paired pressure transfers through both central arcs

Take R3524's pair unchanged. The two entire-arc prices are below $2.16212,1.07070$ ppb in order. Use [49222164078](https://github.com/Rogerhu12/math-research-public/actions/runs/49222164078) for 36 even and odd strips then 37 even and odd. For the true R3719 differential $Y=Y_l+H$ separate the high term, retaining the initial and degree-eight low correction in $Y_l$. Apply R3664 with $Y_l$ in the mixed product and ten time nodes on each affine increment interval (degree nine). Keep the R3719 whole base bound $.444445$ including its high field. The low product uses the same error allowances, with tails below $6.783\cdot10^{-12}$ and pressure norms by R3524. Use $1.58$ for the low tangent in the arithmetic (high below $.00026$). The four maxima of $C$ before adding the high mixed term are below $.50869,.50227,.43310,.44773$.

## High controls

On each clamped quintic harmonic with controls $P_i$ use $5(P_{i+1}-P_i)/(k_{i+6}-k_{i+1})$ and signed frequency times $P_i$ for the two derivatives. Keep only controls with support meeting the strip (tolerance $10^{-13}$), all before the seam. Take cosine coefficients in time at degrees 32 and 16. For each control sum absolute harmonic and temporal coefficients by component and combine in quadrature. Take the largest of these for each derivative column and combine the two bounds in quadrature to bound $|H|$ by $A$. For the pressure take the largest R3516 derivative control norms in each column over both time endpoints in a fitted rectangle and combine in quadrature with $.00001$ added, giving $d$. The high mixed term then costs at most $2Ad$ on a chart unit direction. The runs record per strip and time cell the maximum $C_b$ of the low estimate over angles and the maximum $C_a$ after adding $2Ad$ in its numerator.

[49223695449](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695449) reduces $A$ on the same controls. For each derivative control use 576 equal quadrant intervals and $6n$ equal time phase intervals at degree $n$. On scalar projections the trigonometric inequality R2558 gives a product factor
$$
 \sec(183\pi/2304)\sec(\pi/12)<1.071
$$
by the mirror parities. Keep the smaller of this global bound and the absolute one for each control. On one angular interval of the increment use the largest sampled norm over the corresponding nine angular nodes and all time phases times $1.036$ (time only), plus $.032$ times the global bound. Indeed the second derivative interpolation cost factor is at most $(183\pi/1152)^2/8$ by Bernstein on scalar projections, and common dilation moves the interval ends by less than $2\cdot10^{-14}$. Keep the better bound and form the local $A_q$ as before.

Each high control conversion costs below $10^{-8}$ including the two cosine contractions and angular evaluation. Indeed the radial differences use divisor above $10^{-6}$ and exact stored inputs below $.0001$, with the first two controls affected by the parity prescription only. Their radial ratio construction costs at most $10^{-19}$ per entry before taking differences, so even after the factor $10^7$ and $33\cdot92$ entries with cosine mass at most two per input the cost stays below $7\cdot10^{-9}$. The remaining absolute evaluation mass per component is checked below one before the last trigonometric contractions. Even 5000 roundings there and Arb trigonometric tables rounded to binary64 fit the surplus.

## Reuse

For each strip and time cell the new numerator price in B units is bounded by
$$
 10^{-8}+\min\big((1-r)C_b+rC_a,\ C_b+2\max_q(A_qd_q)/.2247^2\big),
 \qquad r=\min(1,10^{-10}+\max_q A_q/A).
$$
Indeed the first follows by convexity of the recorded angular maximum in the added numerator, retaining $A$ as an alternative. The second uses R2159 stretch directly, maximizing $d_q$ over all overlapping radial intervals in the $10^{-12}$ tolerance. Final slack covers scalar rounding. The maxima are below $1.71767,.62626$. Add the base bound and use the R3580 denominator.

SHA-256 in part order then tightened report

    7cbb39bfec9e6d44d3d6c9f0f15d3cb32dd7c7e302a28cbc2afe54578fe04ccc
    5086937e4f7d1405f83c4c373cd060aae087de33198a1c659e2bf240eee1f183
    67a753dcfc2fdc45f8934fd6ec4e4a185b1106f01e93caaaa5e4475c19370c56
    243046b1f268ed294ea87e8b7902550373cc710404e825ab90025978ba7afa8e
    3cc1b70a4fa359e323b033006dcaee20eb0768f24a800fd3e6b817523ff76553
