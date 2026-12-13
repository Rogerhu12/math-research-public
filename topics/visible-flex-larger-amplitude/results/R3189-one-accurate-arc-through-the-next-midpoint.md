# R3189. One accurate arc up to the R2645 sphere

Keep the R2698 initial map, its metric $g'$, the eighteen R3169 positive maps, the R3173 map at $.73546875$, the R3181 position and both R3082 endpoint separation bounds. In the notation of R3165 let $d=.7084375$ and let $m$ be the binary64 value of $b+(c-b)/2$ as in R2645. The entire interval
$$
 [.6968020049151551,m+2^{-34}]
$$
passes $.01$ ppb for every material point and direction. The two fixed opposite marks have strictly decreasing half-distance throughout this interval. The R3185 arc beyond $.735$ remains unchanged. The continuous path in spatial $C^2$ stays embedded with reach $>.3307>.1D'_0$ throughout $[0,1]$. Its maximum error outside the accurate arc stays below $20.18$ ppb. This covers both $.71109375$ and $.715078125$ with the new physical interpolation. Their two isolated R3173 positions need not be the same maps. A uniform solver-tolerance bound on the remaining intervals is still open.

## One position polynomial over the rational background

Use $P,D_a,D_b,D_c,A,r$ from R3165. Let $Q_k$ be its three exact right-end Lagrange derivative combinations divided by $k!$, including the physical fields $AZ_i$. Let $T_k$ be the corresponding combinations of R2645 with the frozen binary64 multipliers. Put
$$
 \begin{aligned}
 v&=(t-d)/(m-d),\qquad s=(1-v)(d-b)/(c-b)+v/2,\\
 h&=r(s-s^4),\qquad L_k(s)=(sr)^k-s^4r^k .
 \end{aligned}
$$
The body $P$ uses the exact clock $t$. The displacement uses $s$ with its exact terminal value $1/2$. Write $V_4$ for the correction at $d$ in R3165 and $z_m$ for the R2645 correction. For the nine entries of the archive's vector of nodes use the exact dyadic values and let $H_i$ denote their Lagrange polynomials. With the seven stored fields $U_i$ define
$$
 \begin{aligned}
 F(t)={}&P(t)-hD_a+(1+h-s^4)D_b+s^4D_c\\
 &+\sum_{k=1}^3\left(L_k(s)Q_k+vL_k(1/2)(T_k-Q_k)\right)\\
 &+A\left((1-v)V_4+v z_m+\sum_{i=1}^7 H_i(v)U_i\right).
 \end{aligned}
$$
All seven $H_i$ vanish at both ends. The derivative correction vanishes at the left and restores the exact R2645 rows at the right. Thus the two full endpoint surfaces agree without any rounding allowance. The interior fields were fitted independently in three-dimensional position space against $g'$.

[Position solves and two held tests](https://github.com/Rogerhu12/math-research-public/actions/runs/49047432133). The two independent grids of 3063836 labels, with phases $.317,.863$, gave upper screens of $.004582,.004605$ ppb for the degree-eight displacement and an interpolated body. Both state archives have SHA-256

    a30b857357afdc04bdfff6aad740fbdc996563d8ca8d29dc27f986f3c225722d

The ZIP and report SHA-256 pairs for artifacts 16655718396 and 16654884716 are

    953912d06bf859ea4e205c59720734090e09465f59b7e33d6cab2a99e264ea89
    76811669371096cd4186a7aa7c5e48f5d2bbaaa23d74794faa8e10c794fb7e6b
    adadf72ca4c98d09b0a78382eac50afc20e598126b5837123454c63eff39a35a
    18eeb26a1737da9a91f3458b7de62f3b16a0e8e9270d0e884d4e12ac99e721cc

## The true continuous maximum

Proceed as in R3165 for the exact rational body on the full interval $[d,m]$. Interpolation of its scalar weights at $j/n$, $n=16$, costs below $1.82957\cdot10^{-13}$ in the norm on $g'$-unit directions by the same Bernstein residual division. The whole displacement is retained exactly. Apply the two signs of the $115\cdot10^9$ Gram test to the degree-$2n$ products. In the integer product use angular stride 367 and time stride $(2q+1)367$ where $q$ bounds the retained radial degree of a tangent. The maximum angular index of a product including the axial shift is 366. Hence there are no carries into adjacent powers. The first cell of each part also checks all product coefficients by explicit ordered pairs.

Use R2698's tangent truncation below $5\cdot10^{-20}$, rounding within $2^{-84}$ and the same $2\cdot10^{-5}$ reserve after spatial interpolation costs. The time product weights are positive with sum one. Midpoint subdivision preserves this property. The closed leaves cover every time and the common radial grids cover $1278+834$ cells. Both signs on every leaf have positive margins above $.0000023793$. For $\epsilon=(115\cdot10^9)^{-1}$ and the stated tangent error $\eta$ the true error is bounded by $\epsilon+2\sqrt{1+\epsilon}\eta+\eta^2<9.06157\cdot10^{-12}$.

For the R2778 two-jet test use time degree $40$ and keep the original rational weights with summed residuals below $10^{-45}$ as in R3165. For the 15 displacement columns let $r_j$ be the absolute sum of the time cosine coefficients of column $j$, and $e_{j,h}$ the absolute spatial coefficient sum for component $h$ on the current cell. Use the larger $r_j$ with or without subtraction of the fixed displacement for the relative check. These spatial terms are quintics, with exact polar cancellations before export. The estimates are
$$
 \max e_{j,h}<100,\qquad \sum_j r_j<10^{12}+1,\qquad
 \max_h\sum_j r_j e_{j,h}<50000
$$
for the positions and each derivative row. The last sum is checked before any signed contraction, with at least ten units reserved for its own outward rounding. With the export allowance $2^{-52}$ relative plus $2^{-130}$ absolute, the R2654 length-15 dot bound therefore costs below $2\cdot10^{-10}$ per component in total coefficient mass. The absolute export term is harmless even with the separate time mass bound since each quintic has at most $6\cdot184$ entries per component. The position and differential fee calculations add $10^{-9}$ per norm plus the relative allowance. R2850 conversion through radial power 30 before disk scaling leaves less than $5\cdot10^{-13}$ discarded. Keep the $6\cdot10^{-6}$ reserve. The chartwise stretch and signed margins at $3.02378$ exceed $.21508,.001757$ on the $1234$ shoulder cells and $.81765,.2831057$ on the $812$ disk cells. Position, shoulder differential and disk differential changes from $P(t)$ are below $.000102,.00110,.00281$ respectively. For the latter two use the Euclidean norm of column bounds $(.00024125,.00106983)$ and $(.00097525,.00262325)$. R2694 gives the required nonlocal support. Bernstein division of the actual rational derivative at the fixed marks on eight subintervals encloses their half-distance speed of decrease in $(.6540978,.6629517)$. The endpoints lie in $.89418976$ to $.89418977$ and $.88719266$ to $.88719267$ respectively.

[Metric verifier](https://github.com/Rogerhu12/math-research-public/commit/210b3bd4e0f1c39e6fb115f8807aca6dfeeb5aa5) and [run 49066456539](https://github.com/Rogerhu12/math-research-public/actions/runs/49066456539). The order is shoulder then disk and even then odd cells in each chart.

    5e25e0c4c6a60ae5bf58947a1b8bcb4a8d3368e108176be88180e4618872c642
    76c1081b2ec87840ba8423d0c16a65ca02d33c6f207db85eb6acbad0e52c30ac
    147d4d3007faffc4a1119c817404e86cf9368207c024a4f22cabe18aad619632
    b961e0f05679a2682378b88a75a9ae03b2f65b5b5bdf1355bebf8ace9c6b4466

The [first attempt](https://github.com/Rogerhu12/math-research-public/actions/runs/49066484045) stopped on a separate time coefficient bound before the two-jet check. The paired absolute products above retain the original contraction budget. [Tube verifier](https://github.com/Rogerhu12/math-research-public/commit/ac34f73bf0880488574f8aa5ec1c63dc37d55506) and [run 49073284447](https://github.com/Rogerhu12/math-research-public/actions/runs/49073284447). Report SHA-256 in shoulder and disk order

    b73eec825fb24469b86881497a928df10c32881d2305442365439d9d9666b5d3
    b8fa6a716ec5e19f1f3cc2e4022908a8d1295f1b5144b7f6d73968fab0456ed3

## Right attachment

Keep the R3161 chord on $[m,f]$ with $f=m+2^{-18}$, using R3198 relabeling. Outside $[d,f]$ keep R3185 including R3181. This removes the former chord at $d$ and leaves all twenty prescribed positions listed above unchanged.

For $D=F(m)-Y_R(f)$ use the R3165 difference test with B piece 16. The unscaled position, first derivative and Hessian changes, including both copies of the mixed entry, are bounded above as follows.

Chart | Cells | Position | Differential | Hessian | Multiplier
---|---:|---:|---:|---:|---:
Shoulder | 1234 | $.000004292$ | $.000016760$ | $.0007446$ | $2\cdot10^9$
Disk | 812 | $.000001095$ | $.000008112$ | $.003744$ | $2\cdot10^9$

This is exactly the right segment of R3161. Use its proof of the tube and marked speed. For the full price take R3161's $s$ increasing toward the accurate end and $r=\min(1,s/(1-2^{-16}))$. The R3166 and R3198 bounds give the pretransport price in ppb below
$$
 \frac{12.19(1-s)+.006s+.501s(1-s)+168s/(2^{16}-1)}{1-1/6000000-10^{-14}}
 <12.191.
$$
With the R3198 transport charge below $7.9825$ ppb and the product term this stays below $20.18$ ppb. Its central neighborhood is now part of the accurate arc on the left of $m$, and is unchanged on the right.

[Shoulder verifier](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726) and [run 49064691217](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691217), part 2. [Disk verifier](https://github.com/Rogerhu12/math-research-public/commit/b4662a3d95405af4bcbe14bf761d045ed20391c1) and [run 49056386914](https://github.com/Rogerhu12/math-research-public/actions/runs/49056386914), part 3. Report SHA-256 in that order

    e12af7cc71e1c74787060e97e1533ab787d10723c18b0e0a60033c1e8d1a56e6
    14786cbc0313014231bc7b37e0f6580062b8d1c032b1cc56bad94cb4f7adc0b8

## Joint refinements

Apply the replacement on $[d,m]$ also to all three R3173 joint motions, keeping their respective exterior chords at $m$. Both endpoint maps agree there on all levels. All new positions cost below $.01$ ppb. The former inner clocks $.71109375,.715078125$ use the same new positions on all levels. The two strict drops on every comparison set of R3178 persist with the last set extended to the whole new accurate arc. This follows from the unchanged two core witnesses and the unchanged prices elsewhere. The right terminal stretch of the chord retains the R3161 estimate with its respective label field.

The final R3218 motion can also serve as a further joint fine level with this same replacement. Its whole-time cost is below $20.18$ ppb, and the lower witness above $25.82$ ppb on the preceding fine level is unchanged on the strip just beyond $2/3$. This preserves the additional strict global drop above $5.64$ ppb.

Keep the additional R3181 position and the R3185 continuous extension at every level because their supports are disjoint from $[d,m]$. This keeps twenty exact R3181 positions and replaces the remaining two by the common new positions at their original times. The R3177 continuous comparison extends to the new accurate interval. Indeed its core and exterior bound are unchanged and the new octic and terminal fraction are accurate and common on every level.
