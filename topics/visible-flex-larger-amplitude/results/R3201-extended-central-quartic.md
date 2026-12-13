# R3201. A physical quartic from the R2645 midpoint to the next R3169 sphere

Use R3193 with its twenty-two prescribed positions, unchanged initial metric $g'$ and both R3082 amplitude bounds. Write $t_4=m$ for the R2645 clock, $t_5,t_6,t_7$ for the three R3169 clocks and $t_8=c=.735$. The whole closed interval
$$
 [e,t_5+2^{-34}],\qquad e=.6922718674957288,\quad t_5=.723046875
$$
has error below $.01$ ppb in every material direction. The marked half-distance is strictly decreasing throughout it. Its decrease exceeds $.02030$ in this interval. The R3185, R3153 and R3126 intervals remain. The full motion is continuous into spatial $C^2$ through embeddings of reach $>.3307>.1D'_0$ at all times and with global peak below $20.18$ ppb. The remaining time domain still needs a uniform tolerance proof.

## Actual positions and shared ends

On the new panel $j=4$, for $t_j\le t\le t_{j+1}$ put $v=(t-t_j)/(t_{j+1}-t_j)$ and $u=(j+v)/8$. Use R3169 at this $u$, replacing its background by the actual rational $P(t)$ and its last spline term by
$$
 A\sum_{i=0}^4 L_i(v)U_{j,i},
$$
where $L_i$ are the five cardinal polynomials at $i/4$. For $0<i<4$ use the field at the exact rational clock $t_j+(t_{j+1}-t_j)i/4$ of the new archive. For the two ends use $U_{j,0}=V_j$ and $U_{j,4}=V_{j+1}$ with
$$
 V_4=z_m,\qquad
 V_j=(4(j/8)(1-j/8))^4z_m+z_j\quad (5\le j\le7),\qquad V_8=0.
$$
Treat this last expression as an exact combination from R3169. The rounded sums at the archive endpoints play no role. Hence the material maps at all junctions coincide exactly. The frozen derivative multipliers of R2645 are the same throughout. Their dyadic values appear as rationals in the verifier logs.

Keep R3193 outside $[t_4,t_5]$. On the left this retains the full R3189 octic. On the right keep the R3169 right chord at $t_5$, its speed and its accurate fraction of width $2^{-34}$. The latter uses the unchanged labels. On the remainder of that chord use the R3198 label field with the same fractions, as in R3189. The R3169 signed differential check gives the same $12.191$ ppb upper bound before transport and the same full tube.

[Physical solve and independent grids](https://github.com/Rogerhu12/math-research-public/actions/runs/49063960138), artifact 16660841948. ZIP, report and NPZ SHA-256

    ceabeaaf416a1308338dce063289985ebb85e4940ea99ed67cd2c4f86b4c2dff
    73f16030ed3e7dfe1b2f49a8c0ced48057ee43b3833d34f2acaf62999476fc48
    9e7189d4adc307cfdce8e2466f0ce6d1036b2d89b653f1df00db819c1b97c8eb

Use row 0 of the archive's list of intervals for this panel, with its three new interior fields fitted independently. A held grid at phase $.317$ checked eight subintervals by numerical Bernstein controls and gave a price below $.007350$ ppb on this panel. This is only a search check. Its report SHA-256 is

    f9e151f69c3a8ec6c44bb80c443039d0e1f2ab03c5e9639acd87e54560bd4c42

## Closed-interval verification

Use the signed R3165 test with exact time Bernstein products of the interpolated R2151 body plus the actual quartic correction. The body interpolation uses $i/n$ on each panel with the same positive denominator and tangent gain tests. The displacement conversion is exact. Apply $g'\pm105\cdot10^9(G-g')$ to the Bernstein controls, subdividing both signs by de Casteljau. Form the complete time convolution using the radial and angular strides of R3189, compare all coefficients against ordered pairs in the first cell of every part and use the R2698 radial tail $5\cdot10^{-20}$, rounding $2^{-84}$, mass bound ten and $2\cdot10^{-5}$ final reserve throughout. The table includes both charts, $1278+834$ cells per row. The final bound includes $\epsilon+2\sqrt{1+\epsilon}\,\eta+\eta^2$ for $\epsilon=1/(105\cdot10^9)$ and the tangent error $\eta$.

$j$ | Degree | $\eta$ below | Signed margin above | True price below in ppb
---|---:|---:|---:|---:
4 | 12 | $1.06504\cdot10^{-13}$ | $.000012185$ | $.00973682$

Use R2778 and R2850 with true rational terms and degree 28 for the two-jet checks. As in R3165 the summed Bernstein residual price is below $10^{-45}$ before the $10^{30}$ bound on native two-jets. For the 15 displacement columns use the paired mass bound of R3189. In both the direct and relative contractions the sum of absolute time masses multiplied by the corresponding absolute spatial component masses is below $50000$. The total time mass is below $10^{12}+1$, all spatial components have mass below $100$ and all these displacement jets are quintic after regular scaling. Thus the same $2\cdot10^{-10}$ contraction charge per component and $10^{-9}$ norm charge suffice. Keep the $6\cdot10^{-6}$ reserve after radial, angular and time-angle interpolation and the degree-30 R2850 conversion.

On $1234+812$ cells for the new panel, the lower stretch and signed curvature margins at $3.02378$ exceed $.21651,.0004338$ on the shoulder and $.81765,.28413$ on the disk. Changes in position, shoulder differential and disk differential relative to $P(t)$ are below $.000102,.00103,.00281$ respectively. The R2694 support comparison thus gives the claimed tube. Direct Bernstein division of the derivative of the actual marked half-distance on eight equal subintervals per panel encloses the speed of decrease in $(.6553588,.6587365)$. Its final half-distance lies between $.88457472449$ and $.88457472450$. The initial half-distance at $e$ exceeds $.90487808$ by R3193.

The construction also applies simultaneously to the three joint levels of R3193. All changes lie in B piece 16 with the same old exterior maps on the three levels. Since they stay below $.01$ ppb everywhere on the changed interval, all four comparison rows and the twenty-two prescribed maps of R3193 persist.

[Metric verifier](https://github.com/Rogerhu12/math-research-public/commit/dbcd895d7f8f9a9d16196cce779fd88e0500cf45), [run 49079053634](https://github.com/Rogerhu12/math-research-public/actions/runs/49079053634). Report SHA-256 of parts 0 and 1, shoulder then disk

    a6674ad28a896ae301a53810e70c870821ed86edf818baeb2ea3172d265f57e0
    ec35cefde83dc3fb076e381cf019515280718dd1c4f7c951ccfba6608c126f2c

[Geometry verifier](https://github.com/Rogerhu12/math-research-public/commit/078b8dddb17031ff6a5cd59f43438ecc217454dd), [run 49079065525](https://github.com/Rogerhu12/math-research-public/actions/runs/49079065525). SHA-256 of part 0 in the same chart order

    51fa35b3988b5d506f636ac3a5e19ded7a8d1f798ad1c59e97a3b3facb2a10cd
    cc82b52e232447a2a7e7ee0cb5b9ba5f0edd7e72f0550b88f420961835700253

The final R3218 motion can also serve as a further joint fine level with this same replacement. Its whole-time cost is below $20.18$ ppb, and the lower witness above $25.82$ ppb on the preceding fine level is unchanged on the strip just beyond $2/3$. This preserves the additional strict global drop above $5.64$ ppb.

The R3181 attachment times and the R3185 arc are disjoint from this replacement. The continuous comparison in R3177 still applies because the common exterior bound and the core laws are unchanged.

The R3197 version likewise keeps its independent witness at $5/8$, all twenty-two positions and the three strict drops globally and on the entire enlarged comparison interval. All newly included positions are common and already pass the tolerance there.
