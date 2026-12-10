# Seven complete physical directions in the R607 exterior

Use the southern orders $2,4,5,6,7,8,10$ and northern orders $2,3,6,9,8,5,12$, each in the orthonormal physical cosine basis for $X=3\theta$. For their true Wronskian block $B$, with the corresponding full optical arm prices $N,S$ at 24576, the following bounds hold simultaneously:
$$
 \|B^{-1}\|<0.513321,\qquad
 \max_{|u|\le N}\|B^{-1}u\|<95.557826,\qquad
 \max_{|v|\le S}\|B^{-t}v\|<2.076713,\qquad
 \max_{|u|\le N,\ |v|\le S}|v^tB^{-1}u|<429.500076 .
$$
The cube maxima are over real vectors. Dephasing the exterior makes both physical arms real on the real Hilbert spaces as in [the six-direction proof](R634-six-physical-waves-inside-the-complete-exterior.md). The joint inverse subsequently complexifies with the same operator norm. The twelve-group feedback can therefore use $248hh^t$, since $429.500076/\sqrt3<247.972$. The exterior and the remaining finite inverse are distinct steps.

## The actual near-turn pressure

On each original integration interval $[l,r]$ in the $10^{-6}$ model or $10^{-5}$ geometric region, the stored nonnegative angular Gram priced the square with weight $(\mathrm{pad}+\max(|l-t_*|,|r-t_*|))/.05$. Let $d$ be a common lower bound for that maximum. Relative to the unweighted constant-trace norm, multiply the square root of the corresponding Gram by $\sqrt{.05/(\mathrm{pad}+d)}$. Use both signs of the original physical clock, all knots of the cap trial and the coefficient bank, every original split inside the relevant region, and its outer endpoint. South also uses the original candidate nodes and real metric group endpoints. The candidate producer copied the nodal array directly. Serializing the recovered little-endian binary64 nodes gives exactly the original NPY SHA-256 83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff. Subtract $10^{-14}$ on the resolved distances. Usable lower bounds are $9.99999990\,10^{-7}$ for both model parts and $9.99999998\,10^{-6}$, $7.98102169\,10^{-6}$ for the southern and northern geometric parts, respectively. The pads are $4\,10^{-13}$ and $4\,10^{-12}$. The model center and error Grams, true geometry radius, omitted thin layer, polar mean and oscillation, and primitive rounding all enter the [near-trace calculation](../notes/r508_physical_material_integral/r634_near_trace_pressure_grams.py). The zero-height energy error retains its entire original price. The true constant-trace bounds at southern orders 8 and 10 are below $0.000044642$ and $0.000053831$. At northern orders 11 and 12 they are below $0.000528310$ and $0.000576433$.

For the positive energy form $H=\Lambda+RI$, use the full regular Poisson map with $R=1.719,1.399$ at the two ends. The measured free pressure columns $P_j$ cover $0\le j<64$. If $r_j,b_j$ are the respective energy and mass dual errors then
$$
 x_j^2\le (P_j)_j+R+r_jx_j+b_j,\qquad x_j=\sqrt{H_{jj}}.
$$
Use the upper quadratic root, both orientations of each off-diagonal estimate $|(P_j)_i|+x_i r_j+b_j$, and the original $16\times16$ enclosed form where available. Symmetric weighted arithmetic-geometric means or block Frobenius and row/column norm bounds then control every combination in the first 64 frequencies. For the remaining test retain every old positive tent through the cutoff and the analytic tail. If $E_L,E_H$ bound the low and high energies, the mixed energy term is at most the smaller of $\sqrt{E_LE_H}$ and the low-to-high action of the actual columns plus their $r_j\sqrt{E_H}$ and $b_j\|x_H\|$ errors. The shift has zero cross term on these disjoint modes. Take the square root of $E_L+E_H+2E_{LH}$ before applying the energy-dual price. At northern input 12 and southern input 8 the far pressure/volume, middle pressure/volume and double-pressure prices are below $0.376209,\ 0.104282,\ 0.263049$. The signed center, the two original volume residuals, the ordered double-volume remainders on all 3933 cells, and the analytic cap tails keep their original charges.

## Explicit allocation of the pressure beyond the literal launch

The literal inward wave keeps pressure through order 128. Write $s=m+g+\mathrm{thin}+\mathrm{polar}+\mathrm{rounding}$ for one of the displayed scalar trace sums in the final artifact. Its stored mass price is $1.00002s+10^{-75}$. For orders two through four the exact original columns have $\|P_{>128}\|_2<2.2\,10^{-11}$. For each selected order from five through fifteen the printed modelBefore, physicalBefore, thin and polar are the terms of the original `zero_and_trace_costs` before its final upper. Therefore, putting $b_0=1.00002(\mathrm{modelBefore}+\mathrm{physicalBefore}+\mathrm{thin}+\mathrm{polar})+10^{-75}$, the original massDual on the literal P4 primitive equals the printed rounding plus $(1-10^{-10})b_0-10^{-14}$. The saved original sourceCosts mass is $1.00001(\mathrm{massDual}+\|P_{>128}\|_2)+10^{-70}$. These identities can be evaluated on the two input JSONs; their only regrouping is $(M+G)\sqrt{.05/\mathrm{pad}}$ versus the sum of the two products. Allow $2\,10^{-15}$ absolute in this subtraction (fewer than 40 binary64 operations on positive inputs and sums smaller than .02). All selected southern tails satisfy $\|P_{>128}\|_2/s<7.001\,10^{-7}$, and the northern ones are below $2.291\,10^{-7}$. Thus even rounding $s$ upward by a further factor $1.000001$ leaves room for the full omitted pressure in $1.00002s$. For orders above fifteen the original truncated-wave massDual is used directly. The energy form axes themselves use the full pressure column.

The reader now adds this tail separately after the old padding for subsequent measurements. The original input box for the integer enumeration below is justified by the preceding allocation in the original run.

## Bare block and full feedback

From the original fifteen-arm input restrict each of the literal middle fields, near forcings and source error arrays to the seven displayed modes at the matching end. Apply the [original full exterior-arm calculation](../notes/r508_physical_material_integral/r634_additional_complete_exterior_arms.mjs), including its original constant-trace bounds. In the displayed order the resulting upper bounds, rounded further up here, are

| End | Complete prices at 24576 |
|---|---|
| South | 1.745234, 1.720807, 1.750688, 1.788426, 1.839339, 1.865991, 1.969471 |
| North | 85.651864, 87.158620, 90.871830, 95.093875, 93.741817, 89.525543, 99.872009 |

All seven modes at either end satisfy the original $j\le15$ physical launch inequalities. The complex strip, the $(1+J)^{1/6}e^{-.00141J}$ law on the endpoint arms, and the fourth-order far tail are the same as in the six-direction proof. The rational checker uses the original arm outputs before the further display rounding.

Round the physical action endpoints outward on the $10^{-5}$ grid. The $2^{13}=8192$ distinct signed determinant vertices have determinants strictly between $-55653313$ and $-7769076$. The multi-affine determinant and vectorwise convex inverse argument in the six-direction proof therefore applies to the full interval box. At each vertex round the exact adjugate quotient coefficientwise away from zero on the $10^{-9}$ grid. Its worst squared Frobenius norm is $263498161449509687/10^{18}$. Check each sign vector of the real right hand side, up to a common reversal, for both orientations. The raw maxima of their squared Euclidean lengths multiplied by $10^{42}$ are respectively $9131297086118588032557403736952588206502552158$ and $4312733025529861754801483589584748714650364$. The vectorwise rounding errors add at most $7\sum N_i/10^9$ and $7\sum S_i/10^9$ to their lengths. Including the scalar rounding allowance $(\sum N_i)(\sum S_i)/10^9$, the largest bilinear upper bound has numerator $429500075730095385049020926680752410$ over $10^{33}$.

For reproduction use run 48598754110, artifact 16430885423, ZIP SHA-256 a50350fce215addf16c9c121f80bd9888ef0e860d499fc0d61995fc49c9edc48, member resolved-cap-pressure-heads.json. Its common signed and full-arm inputs are in run 48574715560, artifact 16420644457, ZIP SHA-256 0a747b6429a297da48bb3d583939c4f9875479be7f9079bf5e9f9ca01844f039, member fifteen-physical-entries.json, SHA-256 469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05. The [integer reader](../notes/r508_physical_material_integral/r634_six_physical_cap_polydisks.mjs) accepts the two paths in that order followed by the option `seven`.

## Simultaneous solution on the twelve exterior groups

Use the [626 bound](R634-the-actual-jost-deviation-on-each-signed-cell.md) on groups 0 through 8. In the [direct separated-arm comparison](R634-two-direct-transmissions-and-the-smaller-finite-equation.md), insert these thresholds in order:

    3658.28995 2271.94303 1695.17198 1486.42503 851.22641 1005.55072 640.45312 472.22569 188.30481 53.20484 18.37138

The lower matrix $A$ uses the same exceptional price and subtracts $248hh^t$ in place of the six-wave $517hh^t$. This follows by applying the real bilinear bound to the two complete arms after dividing out their respective factors $h^tz$ in the quadratic estimate. Here $z$ is the vector of twelve group norms, $h=(1,.01651,.000031,10^{-7},\ldots,10^{-7})^t$. There is no change in the regular pressure tails or in the signed diagonal reductions. The following two positive columns provide a rational test:

| Group | $u$ | $v$ |
|---|---:|---:|
|0|1897949|182363359|
|1|2405951|225376871|
|2|2568871|240054933|
|3|2467840|230249435|
|4|3674377|342138261|
|5|1619907|151198855|
|6|2084317|194435657|
|7|7996218|719880070|
|8|13376189|1096052916|
|9|16769067|1324973533|
|10|14731554|873009298|
|E|490416853|19047190601|

Componentwise $(A-.018 I)u>993900\,\mathbf1$ and $Av-10^{11}h>96890\,\mathbf1$. To calculate these margins use the [previous directed rounding](R634-pricing-the-variable-jost-error-by-its-input.md) at $10^{-14}$ with the new first nine charges, thresholds and feedback displayed above. Since $A$ is symmetric with nonpositive off-diagonals, positive diagonal scaling by $u$ gives strict diagonal dominance after the shift and $A^{-1}$ is entrywise nonnegative. Hence $\lambda=.018$, $\eta=h^t A^{-1}h<.001861$, $\|A^{-1}h\|<.191679$ and $r=(\|A^{-1}h\|+\sqrt{\eta/\lambda})/(2\sqrt3)<.148155$.

In the [two-row reconstruction](R634-the-three-wave-return-inside-the-twelve-group-estimate.md) take $X=95.557826$, $Y=2.076713$. For the two rows
$$
 p=(.513321+XY\eta/\sqrt3,Xr),\qquad
 q=(Yr,1/(\lambda\sqrt3))
$$
the Frobenius bound is below **35.1**. With $q$ replaced by $7.727839 q+(67.710/\sqrt3)((0,1)+10^{-199}p)$ it is below **288**. The reverse orientation exchanges $X,Y$, giving the same weak bound and **308** for the graph bound. All changes in the optical roster are confined below $2^{48}$; as in the six-direction calculation the material basis is chosen on each low side separately.

For [exact enumeration](../notes/r508_physical_material_integral/r634_three_wave_first_return.py), use the same 37380 inputs from run 48539611437 with these eleven thresholds and expected length 32730. The disjoint counts are $346,221,159,130,211,38,62,707,2462,265,49$. Sorted retained and removed lists with final LF have SHA-256 cc38dfdfcc96a387bf6928492262a016d226eef8209a02d97a108b6263f68303 and 9a698cd401a9635466713f83e4277c4c64ab29ab8c5418c87e8ef8c7666f36ab. The full Schur remainder now has dimension $32730+3-7=32726$, including the original control, gauge and phase convention. It still requires its own inverse.
