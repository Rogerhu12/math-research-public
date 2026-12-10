# Eight and nine physical directions with both complete optical arms

Let $B$ be the matrix of the true R607 material Wronskians. Its columns are southern incoming physical cosines and its rows northern incoming physical cosines, orthonormal for the original angular measure. The eight inputs are, in order,
$$
 S=(2,4,5,6,7,8,9,11),\qquad N=(2,3,6,9,8,5,11,12).
$$
For nine directions append 3 at the south and 4 at the north. Let $s,n$ be their respective full optical arm upper bounds at 24576 in the original physical normalization. For every simultaneous admissible matrix the following are strict upper bounds.

| Dimension | $\|B^{-1}\|_{2\to2}$ | $\sup_{|u|\le n}\|B^{-1}u\|_2$ | $\sup_{|v|\le s}\|B^{-t}v\|_2$ | $\sup_{|u|\le n,\,|v|\le s}|v^tB^{-1}u|$ |
|---:|---:|---:|---:|---:|
| 8 | .434066 | 80.194401 | 1.619987 | 253.649307 |
| 9 | .790411 | 120.803034 | 2.630457 | 404.783010 |

The cubes are real. The dephased physical equations and arms preserve their real Hilbert spaces, and the resulting full inverse complexifies isometrically as in [the six-coordinate calculation](R634-six-physical-waves-inside-the-complete-exterior.md). Thus the scalar contributions after dividing by $\sqrt3$ are below 146.445 and 233.702 respectively. This concerns the physical subblocks with both exterior arms.

## Propagate the actual pressure

Use the original two turn intervals, 24 coefficient banks, 4119 physical geometry rows and every actual prefix of the original switches of length at most .06. On each bank/geometry intersection the real differences of $D=CJ,\ S=-MJ$ from their literal cubics are bounded by the two original physical difference prices plus the native coefficient compression. In the .005 strip use $10^{10}$ plus the actual cubic strip sum. For real error $\epsilon$, strip bound $M$, $L=\max(2,\log(M/\epsilon))$, interpolation and a Cauchy circle of radius $k(.005)/L$ give $k!\epsilon[eL/(.005k)]^k$ for $k=1,2$. Add the actual cubic derivatives. On the physical Liouville ray put $c=S/D,\ a=-1/D$; all derivative bounds follow from these quotients and the certified lower bound for $|D|$. For the angular flow Jacobian $J_f$,
$$
 (\log J_f)'=c_\theta,\qquad
 \partial_x(a/J_f)=a_\theta-(a/J_f)\int c_{\theta\theta}J_f.
$$
Use both root uncertainty pads and sum the intersected widths, including rounding, before taking the exponential. Retain the previous price whenever it is smaller. These bounds on $a/J_f$, its derivative and the two energy weights give both weak and strong pressure switch prices. The [actual switch calculation](../notes/r508_physical_material_integral/r634_true_density_switch_prices.py) retains the two original complete source legs and all 3933 material cells. When the named wave uses the first 129 pressure coefficients, the mass error includes the measured full norm of the omitted literal pressure coefficients, before taking a minimum with the original complete bound. At orders 0 through 15 those tails are below $4.638\,10^{-11}$ south and $1.576\,10^{-11}$ north.

## Insert signed head moments before taking absolute values

At each end write $H=\Lambda+RI$ for the positive full regular Poisson energy, and $P$ for the literal pressure columns. The residual of column $j$, on every real height $h$, obeys
$$
 |\langle(\Lambda-P)e_j,h\rangle|\le r_j\sqrt{H[h]}+b_j\|h\|_2 .
$$
Here $b_j$ is the whole primitive price for this identity; the literal pressure in any pairing with the original opposite height has exactly its first 129 coefficients. The independently truncated wave defect elsewhere uses the additional literal pressure tail just described. From $x_i^2\le P_{ii}+R+r_i x_i+b_i$ bound $x_i=\sqrt{H_{ii}}$. Intersect the two orientations of all 64-by-64 pressure entries via $|\Lambda_{ij}-P_{ij}|\le r_jx_i+b_j$, and intersect the original true 16-by-16 observed form where available. Both first-order pressure insertions have a minus sign. Pair each signed head interval with the actual 129-component opposite height, taking upper and lower support separately.

For each proposed split of this height into a kept head and a residual $v$, apply the box to the first part and the complete energy/mass price to $v$. Supported heads of lengths 0, 5, 16, 32 and 64 and coordinate-dependent splits are all allowed. For $z=P_{0:63}v,\ g=\sqrt{H[v]}$, positivity and the original whole tent energy bound give
$$
 g^2\le\langle Pz+Rz,v\rangle+(b^t|z|)\|v\|_2+
 [(r^t|z|)+\|v-z\|_{\rm tent}]\,g .
$$
This uses the entire signed low-to-high pairing in the literal 129-component test. Take the positive root or the original tent price. Splits are only candidates, and each selected value is verified using this bound. All old coefficients and volume defects remain. In the inherited 7-by-7 square the complete double-pressure price is recalculated, with both original and measured energy ellipsoids. In the original 3-by-3 square the previously paid first-pressure correction and the three explicitly priced pressure expenses are removed before inserting their replacements. The [signed contraction](../notes/r508_physical_material_integral/r634_signed_pressure_insertions.py) takes the intersection with the complete corrected switch box. All 225 entries tighten.

## Integer orthant proof and reproduction

For componentwise endpoints $L,U$ rounded out to integers in units $10^{-5}$, fix $\sigma=\operatorname{sign} x$, put $d=|x|$, and choose the representative with its last sign positive (the opposite case is its negative). Every $|Bx|\le b$ satisfies $K_\sigma d\le 2\,10^5(b,b)$, with upper and lower blocks
$$
 K^\pm_{ij}=\pm (L_{ij}+U_{ij})\sigma_j-(U_{ij}-L_{ij}).
$$
Given a nonnegative target $c$, any positive dual majorant $K^t\lambda\ge2\,10^5 c,\ \lambda\ge0$, bounds $c^td$ by $\lambda^t(b,b)$. The [checker](../notes/r508_physical_material_integral/r634_signed_physical_ports.mjs) generates a candidate by simplex and verifies every final inequality using integers. It rounds the complete arm bounds up in units $10^{-8}$, and uses denominator $10^{13}$ for every dual coefficient. In particular the strictly positive target $s$ proves a zero kernel for every square in the box, by setting the right hand side to zero in the same inequalities.

For $b=n$, use $c=s$ and each single coordinate. For the transpose interchange the endpoint roles. The squares of the coordinate bounds sum to the two stated Euclidean bounds. With the full unit cube on each side, the coordinate prices also bound the induced infinity norms of $B^{-1}$ and of $B^{-t}$; their product bounds $\|B^{-1}\|_2^2$. All 128 sign representatives for eight and all 256 for nine are included. The exact final bilinear bounds have numerators 253649306521060401417736 and 404783009585944444862154 over $10^{21}$.

Run the checker with the two extracted JSON members in this order. The first is $\texttt{signed-physical-pressure-box.json}$ from run 48609209314, artifact 16435602811, ZIP SHA-256 $\texttt{1681547d3cb132b0dd78264f5549944303b0955ce34972cc7fd27c7705059f07}$. Its predecessor, including every literal pressure tail, is run 48608084139, artifact 16433549113, ZIP $\texttt{961e24b9278296cd228712a5760908cba9bb66e522962fca2e1baa8c2ddd5af6}$. The second member is $\texttt{fifteen-physical-entries.json}$ from run 48574715560, artifact 16420644457, ZIP $\texttt{0a747b6429a297da48bb3d583939c4f9875479be7f9079bf5e9f9ca01844f039}$, member SHA-256 $\texttt{469fd7b391f6451b5a442085af665fcc802d95ed5d27d9eaeee09e04ead06c05}$. The checker calls the existing [true physical arm evaluator](../notes/r508_physical_material_integral/r634_additional_complete_exterior_arms.mjs) on batches of seven columns of that second member; the padding columns in the final batch are discarded.

## Feedback on the entire exterior

Take the eight-dimensional choice. In the [seven-wave argument](R634-seven-physical-waves-with-both-true-pressure-graphs.md) replace the return price 248 by 147. The full real signed bound just proved is sufficient, since $253.649307/\sqrt3<147$. The new physical orders still belong to the same low subspaces and satisfy the same complex and shifted fourth-derivative launch bounds. For the joint 626 first-insertion charge use these eleven cuts on the identical 37380-input roster:

    3658.28995 2271.94303 1689.55067 1486.42503 846.52586 1005.55072 640.45312 472.22569 187.535 53.20484 18.37138

Here are positive integer test vectors for the same directed lower matrix $A$, including the new return $147hh^t$ with the minus sign.

|Group|$u$|$v$|
|---|---:|---:|
|0|23890494|328866247|
|1|30441796|413250552|
|2|32634681|442437537|
|3|31246736|423258897|
|4|46820772|633538459|
|5|20517331|277991384|
|6|26393509|357503010|
|7|100813484|1339354570|
|8|166988711|2109454238|
|9|205839431|2550025854|
|10|160169013|1680140469|
|E|4625261249|36655245839|

With the same rational rounding as in the seven-wave proof they give $(A-.014 I)u>999170\,\mathbf 1$ and $Av-10^{11}h>98210\,\mathbf 1$ componentwise. Thus $\eta<.00335708$, $\|A^{-1}h\|<.368841$ and $r<.247836$. Substituting the displayed bare and two arm norms in the same two-row test gives **45.79** for the full weak inverse and **359,390** for the shifted fourth-order estimates. 

The [same roster reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) on the two inputs of run 48539611437, with the new cuts and expected length 32710, removes $346,221,162,130,215,38,62,707,2475,265,49$ in the eleven groups. The retained and removed LF lists have SHA-256 eb07533ff4f312075667ad46a1b36ae4303b0c2502d37c420eafc98e813119f2 and 662d92cae196f041631eb0be633143037fb36451c94b7d48d3601734b60ca25d. The remaining Schur dimension is $32710+3-8=32705$ with all gauges and controls as before. It still requires its own inverse.
