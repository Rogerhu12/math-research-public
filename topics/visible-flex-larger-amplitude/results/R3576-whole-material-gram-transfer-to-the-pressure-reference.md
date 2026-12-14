# R3576. Whole-material Gram transfer to the pressure reference

Take the physical movie of R3532 with its common initial map. Keep the full increments. The whole price in ppb is below
$$
 \frac{10.5+A+B}{1-10^{-9}A}.
$$
Here $A=2.2$ by R3580 and $B=298$. Thus the actual R3532 motion can follow the **first two** R3580 levels in a sequence of strict decreases on one reference. The second costs above $(321.785-2.2)/(1+2.2\cdot10^{-9})>319$ and the new one below $311$ ppb. The time grid on the R3442 base has 62 intervals and further splits for the moving corrections and the frozen joins. The tolerance $.01$ remains open.

Write $P$ for the R2151 background, $Y$ for a base map, $D$ for the addition in nanounits and $T=dP$. Before compressing the clock for the two frozen chords use the base maps' own times, and at a chord use the common endpoint time. On every unit B tangent the unperturbed error is below $10.5$ ppb by R3438, R3719 and the endpoint prices in R3246 and R3342. On the chords at 36 and 38 use the Gram identity with the squared differential gap below $10^9(.000041)^2$ in ppb. For the derivative replacement take $|dY-T|\le b$ with $b=.003001$ initially by R2506, $.003$ on both high arcs by R3719 and $.00771$ elsewhere by R3442 and R2694. For the exterior arcs 34,35 and 38 through 61 use instead
$$
 .003+10^{-6}(\sqrt{203^2+1245^2}+4\sqrt{9.079^2+51.22^2})<.00449
$$
by sets 1 and 2 of R2694 and the actual interiors in R3442. These are shoulder estimates. The increments are zero on the disk.

On a material box suppose $S$ approximates $T$ within $e$, $|dD|\le d$, and $|S^t dD+dD^t S|\le f$. By the initial B stretch in R3522, the added Gram in ppb measured in $g_B$ has norm at most
$$
 \frac{1}{.22^2}\left(f+2d(e+b)+10^{-9}d^2\right).
$$
For the refined exterior tests one may take $.2247$ instead of $.22$ by R2159 and R2506. At the frozen joins on 36 and 38 use the estimate at both ends, since the addition is common and the linear term is affine. At 61 keep the bound from 60 during attenuation and use zero on the last base arc, ignoring its extra test. In arc index order the maxima of these bounds on $0$–$17$, $18$–$33$, $34$–$35$ together with $38$–$48$, $36$–$37$ and $49$–$61$ are below $291.22,297.39,255.70,168.50,271.55$ respectively, including the unused test on 61. Taking the R3580 bound at the initial map gives the stated ratio.

Use one fixed clock convention for all three levels. On $[0,1/128]$ keep the R3580 segment from $X$ to B at the first two levels, and hold $X$ at the third. On the rest use the same continuous nondecreasing, surjective old clock at all levels, with plateaus at the old clocks of the frozen joins at 36, 38 and 61. During each plateau the third level traverses its R3532 join and the first two hold their corresponding old map. Thus every old map is retained at the first two levels and every map used in the transfer bound is retained at the third. The time domain and initial metric are identical, and each join is continuous into spatial $C^2$. The first two peak brackets and the new upper bound therefore apply to these three actual full motions.

## Lower bound on this choice of final arc

In [49213471214](https://github.com/Rogerhu12/math-research-public/actions/runs/49213471214) part 1, use the R3580 samples before cosine transformation. On radial cell 36 the largest computed absolute generalized eigenvalue of $V$ against $G$ exceeds $1.99225$. Thus the true initial change exceeds $1.991$ ppb somewhere. Indeed for the computed matrices use $p=\mathrm{tr}(G^{-1}V)/2$, $r=\det V/\det G$ and $|p|+\sqrt{\max(0,p^2-r)}$. With entries below 3 and 100 respectively for $G,V$, and least eigenvalue of $G$ above $.04$ up to $10^{-12}$, the denominator exceeds $.0015$. The computed $|p|$ is below 2 at the selected sample. If the computed radicand is nonpositive use $|p|$ alone. Otherwise $|r|<5$ in the computation. For these bounds denominator and two numerator errors below $2\cdot10^{-14},2\cdot10^{-12},3\cdot10^{-11}$ give $p$ error below $2\cdot10^{-9}$ and radicand error below $10^{-7}$. Thus the loss before R3580's sign error is below $.0004$, and $5\cdot10^{-6}/.039$ covers the latter by directional comparison. Since the final map is unchanged from R3442, R3454 on 61 gives a true final defect above $(1.991-.493)/(1+2.2\cdot10^{-9})>1.497$ ppb. The frozen return itself therefore needs replacement.

## Material boxes

Use the displacement rectangles of R3516, bisect in angle, and split at every time node of the increment and at the two R2151 slab breaks. Let $S$ be trilinear interpolation of $T$ at the vertices. Use the Euclidean norms on the material coordinates.

For the spatial interpolation allowance convert the quintic native Hermite pieces of R2151 to Bernstein form. On a native interval of width $h$ the first three controls are $a,a+hb/5,a+2hb/5+h^2c/20$ for left jet $(a,b,c)$, with the reversed formula on the right. At each of the 26 temporal controls form the radial derivative differences for the two entries of the differential and their two pure second derivatives. For each Cartesian coordinate sum the absolute Fourier coefficients with frequency powers from the angular derivatives. Bound the resulting matrix by Frobenius norm. Time interpolation of these physical controls with positive rational weights cannot increase their maximum. On a box of widths $u,v$ in radius and angle take $u^2 H_x/8+v^2 H_q/8$ using the maxima over all intersected native intervals for the two pure second derivatives of $T$.

For the temporal remainder only the spatial vertices are needed, since trilinear interpolation uses convex weights in space. Restrict the homogeneous time controls to each time interval by blossom evaluation. With normalized endpoints $a,b$, the row $i$ consists of the coefficients of
$$
 (1-a+az)^{25-i}(1-b+bz)^i .
$$
If $(U_i,w_i)$ are the resulting numerator tangent and denominator rows and $L,R$ the actual end tangents, take for $1\le i\le25$ the norm of
$$
 \frac{(26-i)(U_i-w_i L)+i(U_{i-1}-w_{i-1}R)}{(26-i)w_i+i w_{i-1}}.
$$
These are the normalized degree-26 Bernstein controls of the interpolation discrepancy, with zero ends. Add their maximum to the spatial remainder.

Elevate the derivative controls of $D$ to common bidegree $(6,6)$. Take the maximum Frobenius norm for $d$. Multiply with $S$ in Bernstein form including both orders of the time cross term. The spatial factors at output degree seven are $i/7$ and $1-i/7$ in each direction. Take the maximum absolute eigenvalue over the resulting $(7,7,2)$ controls for $f$.

## Absolute allowances

Use R2151's native quintic endpoint jets only on the shoulder. The minimum knot width exceeds $.0038$ and the largest input jet component is below $1.50$. Every extracted control has absolute mass below 3. With unit roundoff bounded by $2^{-52}$, 100 operations on that mass cost below $10^{-12}$, including the terminal seam formula. For the higher differences propagate this by twice each remaining degree divided by the width as in the run. The same allowance suffices since even 500 roundings on mass 3 before applying these difference factors cost below $10^{-12}$. Enlarge the derivative sums by $1+10^{-8}$ and $10^{-8}$ additively.

For the vertex tangents the $10^{-12}$ allowance multiplied by $10/.0038$ and summed over 26 modes costs below $7\cdot10^{-8}$ per component. The Bernstein basis evaluations use interval coordinates in $[0,1]$. The ratio defining each normalized radius has absolute error below $10^{-14}$ by relative arithmetic. The sum of absolute derivatives of the basis is at most twice its degree. Thus the basis error, including the products and sums of at most six terms and increasing the bound to $2\cdot10^{-13}$ in row sum, contributes below $26\cdot3(10/.0038)2\cdot10^{-13}$. Angular factors differ by less than $10^{-13}$ including the R3516 dilation, using sine and cosine at this accuracy. For the remaining angular contraction use 100 roundings on the same absolute mass. The resulting matrix error is below $5\cdot10^{-7}$ in Frobenius norm. The [Arb check](https://github.com/Rogerhu12/math-research-public/actions/runs/49213471214) compares these same trigonometric tables with the exact angles.

The time endpoints cost below $10^{-13}$ in normalized slab coordinates including binary clock additions, since all parent slabs have length at least $1/4$. Each blossom row changes in absolute sum by at most $2\cdot25\cdot10^{-13}(1+2\cdot10^{-13})^{24}$ by telescoping the affine factors. With 1000 further roundings, the coefficient weights between $.8$ and 4 and the checked component bound 10, this changes normalized tangent matrices by less than $10^{-7}$. Normalized residual controls are differences of two convex averages of the same tangents. The $2\cdot10^{-5}$ allowance therefore covers the temporal remainder, endpoint interpolation and vertex errors together.

For $D$ use R3516's position allowance $e_0$ and derivative allowance $100e_0/.004+.0001$ in nanounits, using the actual minimum width in place of $.004$. This dominates the $\sqrt 6\cdot12$ derivative factor, dilation, degree elevation, angular bisection and interpolation. With derivative hull norms below 2000, all the subsequent positive-weight contractions and two-by-two eigenvalue calculations cost less than $.0001$ in absolute pre-division units, even allowing 1000 roundings on mass $10^6$. The allowance of ten times the derivative error for $f$ suffices since R2159 bounds the vertex operator norm by $1.554$.

[Transfer](https://github.com/Rogerhu12/math-research-public/actions/runs/49212373864) SHA-256 in order 0–18, 18–36, 36–38, 38–62

    e4acaab027fb4cf103892be817ba3f666358652dd3f23b6686090e72e3900352
    00c344974c0fe33814f013a253f58ac60b5fc04b982df079574d4db56a3d3846
    a3335e21fa7dda335801716fe2427ab7d51018379c5c75a1c95e4c44581aabd1
    5094edc9879e2712973702a65cdaeb7830d172123770ecb0963ea06656b710bf

[Refined exterior](https://github.com/Rogerhu12/math-research-public/actions/runs/49215108497) SHA-256 in order 34–35 and 38–48, then 49–61

    e670259a8080392da3d6942fbe3ca852563b463dff5cc82be8139318cba2656c
    4a2fa3adb4df9d4aad541aefb77f81b0c3cf5747ffe5515c48b6d01b8feab2d9
