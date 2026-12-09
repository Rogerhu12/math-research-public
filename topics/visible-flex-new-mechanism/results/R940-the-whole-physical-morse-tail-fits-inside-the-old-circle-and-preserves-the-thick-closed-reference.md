# R940 — The entire physical Morse tail fits inside the old outer circle and preserves the thick closed reference

## Scope and conclusion

Use the exact physical tail and entry bridge certified in [the infinite cut-line result](R940-directed-physical-prefix-transfer-encloses-the-actual-infinite-morse-cut-lines.md), with the complete deep joins fixed in [the uniform cone theorem](R940-the-actual-physical-morse-tail-has-unique-flat-low-mode-lines-with-a-uniform-cone-from-cell-seven.md).

The continuous tail, from r_c=0.9978126519505377 to its finite flat endpoint R_infinity, satisfies

\[
R_\infty<.9981<1,\qquad
L_{\rm tail}<.0003,\qquad
0<w<3\,10^{-6},\qquad
\int_{\rm tail}w\,dr<9\,10^{-10}.
\tag{1}
\]

Its absolute meridian curvature is below 1.8. The wide joins individually have |w_r|<.3; the deep joins have a much smaller bound. The parallel curvature is below 3.01e-6. These statements concern every point of the cells and joins, not a grid.

Consequently the original rigorously enclosed regular-polar reference lid can be continued by this actual infinite flat tail and the remaining flat annulus to the same outer circle r=1. Its old curvature bound remains below 2.428959; its old rigorous height upper bound increases by less than 9e-10. The sharper outward closure with radius .35 therefore still gives a connected closed C² reference with

\[
\operatorname{reach}\ge.35,\qquad D_0<3.462.
\tag{2}
\]

This statement uses the original reference whose whole geometry was already certified. It does not transfer that certificate to the later 89-step or height-corrected profiles. The old reference also has not yet been shown to match the two new infinite-tail lines.

## 1. Reused exact constants

The directed prefix run 48333244819 encloses the actual entry primitive, λ_3, scales and cell data. In particular it proves the deliberately rounded inequalities

\[
.9999\,10^{-6}<w_c<1.0001\,10^{-6},\quad
\lambda_3<.021656,\quad
A_3<1/8000,\quad
\lambda_4/A_4<.01436 .
\tag{3}
\]

Here A_4=d_4^(-1)(1+2d_4^(-4))² with d_4=8886111. The first three printed numerical digits are not being substituted for a proof: the entire first-prefix computation is directed and the wider bounds (3) contain its actual balls.

The estimates below use A≤1/8000 for every n≥3. The scale relations remain exactly those of the certified input; the physical tail is not rescaled to obtain these inequalities.

## 2. Every model cell

The Volterra argument of the infinite-cone theorem extends to this larger A range using

\[
T_R\le9\log(1/A)\le20A^{-1/4}.
\]

The last inequality follows from the global maximum of (-log A)A^(1/4). With M_0=33/16 and M_1=21/8, the same displayed Volterra majorants give

\[
\|r-\phi_1\|_\infty<A^4,\quad
\|r_X-\phi_1'\|_\infty<3A^5,\quad
1-2.1A<r_i<1,\quad .37A<V_i<.38A .
\tag{4}
\]

The long-ramp bounds also remain valid:

\[
1\le r_o\le1+.000151A,\quad
.01A^5\le V_o\le.021A^5.
\tag{5}
\]

The whole radius is positive and V>0. On the initial negative-potential interval, V is increasing and its minimum is V_i; there |ρ|r/V<3. On the positive-potential interval let t=e^(-X) and t_R=e^(-X_R). If t≥10t_R, the next unit X interval stays in the well and

\[
\int_X^{X+1}\rho(s)\,ds
\ge At\left[(1-e^{-1})-\tfrac12(1-e^{-2})-\tfrac1{10}\right].
\]

The bracket is greater than .0997. Since r≥.99, the backward radius equation bounds V below by .99 times this quantity. Thus |ρ|r/V<12 on that region.

If t≤10t_R, then t_R≤2B/A and the positive numerator is at most 20B r. The lower V≥.01A^5 gives |ρ|r/V≤2002 A^4<1. The negative long ramp has the still smaller bound 100.1 A^4<1. Therefore throughout every model cell

\[
|w_r|=\lambda_n|\rho_n|r_n/V_n<12\lambda_n.
\tag{6}
\]

Also V≤1.001A: use V(X_R)=.01A^5 and integrate the positive part of ρ backward, with r<1.001. The tiny long-ramp increase is already bounded in (5).

## 3. Every join, including the entry bridge

For a wide join, the analytic endpoint extensions remain in the domains used in (4)–(6). Their sizes are controlled in the cone proof. The new right germ has w_R≤.4λ_next s_next A_next, and its gap from the old left germ is positive.

The required ordering holds for every n≥3: the endpoint ratio is bounded below by a positive constant times exp(4n²−2n−1−(5/2)(n+1)^(3/2)). This lower exponent is increasing from n=3; even its coarse initial bound makes the ratio greater than 100000. The very short germ extensions preserve the ordering.

Since S'≤5, the actual blend has

\[
|w_r|
\le12\lambda_n+12\lambda_{n+1}
       +2.1\,{\lambda_{n+1}\over A_{n+1}}<.3.
\tag{7}
\]

For the last inequality, λ_n decreases and λ_n/A_n≤1.01λ_4/A_4 for n≥4. The latter follows from d_n between exp(n²) and exp(n²)+2 and the decreasing function n²−n^(5/2). Thus (3) controls the entire finite wide prefix.

The original falling germ on the entry bridge has |w_r|<.041. The certified complex germ disk for cell 3 gives V≥V_i/2≥.185A and |ρ|≤1.5A, with r≤1.01, so its derivative is also bounded by 12λ_3. Both endpoint germs have value w_c at their respective ends. Hence their value difference anywhere in the bridge is at most ell(.041+12λ_3). The actual smooth blend obeys

\[
 |w_r|\le12\lambda_3+5(.041+12\lambda_3)<1.8.
\tag{8}
\]

Both germs stay positive: the worse lower bound is w_c−ell(12λ_3)>0. The bound w≤1.5w_c on the right germ follows from the same certified disk; the original germ is decreasing.

For n≥200, the logarithmic join has positive derivative and stays between its endpoints. The germ log-derivative contributions and its exact middle constant give the coarse bound

\[
 |w_r|
 \le 2000 n^2
 \exp\!\left(12-(n+1)^{5/2}+11(n+1)^2\right).
\tag{9}
\]

Here λ_n≤exp(12−n^(5/2)), and the endpoint log ratio is at most 5n². At n=200 the logarithm of (9) is below −100000. Its derivative is negative thereafter. This proves the bound on all deep joins without sampling an infinite sequence.

Meridian curvature is w_r/(1+w²)^(3/2), so (6)–(9) imply the asserted bound 1.8.

## 4. Physical radius, slope, length and height

The exact scale relations and (4)–(5) imply

\[
\log(s_{n+1}/s_n)\le.001A_n+2.2A_{n+1}.
\]

Moreover sum_(n≥4) A_n≤A_4/(1−2e^(−9)). Since
s_3=(r_c+10^(-6))/r_(i,3), a convenient full bound is

\[
R_\infty\le
 {r_c+10^{-6}\over1-2.1/8000}
 \exp\!\left({.001\over8000}
       +{2.3A_4\over1-2e^{-9}}\right)<.9981.
\tag{10}
\]

This gives R_infinity−r_c<.0003. All cell slopes are bounded by
λ_3 R_infinity(1.001)/8000<3e-6. The entry and wide-germ bounds above are smaller, and the deep log joins are monotone, so the slope bound holds everywhere.

Integrating sqrt(1+w²) over the actual radial interval in (10) gives L_tail<.0003, with strict slack. Integrating w gives the height bound in (1). The parallel curvature satisfies w/(r sqrt(1+w²))<3e-6/r_c<3.01e-6.

All derivatives flatten at the outer radius by the all-order estimates in the infinite-cone theorem. Thus the remaining interval [R_infinity,1] can be the original flat annulus, with all jets matched.

## 5. The closed reference and the amplitude price

The original [whole regular-polar reference and sharper closure class](R940-the-regular-polar-lid-has-a-whole-normal-pipe-and-a-sharper-closure-frees-its-outer-curvature-budget.md) proves height below 2.523364644225 and curvature below 2.428959. Replacing its old outer falling piece by the new tail changes the height by at most the new positive height contribution. This stays far below the class limit 2.55. The platform lower slope and the unchanged rising part retain the sharper diameter estimate.

Applying that already proved full closure argument gives (2). In particular this is a complete reference with an actual smooth flat outer tail, not a positive-cut reference with an unpriced hypothetical continuation.

For any true flat linear field on this tail,

\[
 \sup_{\rm tail}|\partial_s f|
 \ge |f(r_c)|/L_{\rm tail}>|f(r_c)|/.0003.
\tag{11}
\]

If the entire outer flat annulus stays in its fixed plane, any actual embedding with relative Gram error at most ε has cut height at most sqrt(1+ε)L_tail. If only the installation circle r=1 is fixed pointwise, the valid general bound instead is

\[
 |F_z(r_c,\theta)|\le\sqrt{1+\varepsilon}L_{\rm tail}
       +\sqrt\varepsilon\sqrt{1-R_\infty^2}.
\]

To prove the additional term, take the straight material chord tangent to the inner circle r=R_infinity. It stays inside the flat annulus, has midpoint at the chosen inner-circle point and endpoints fixed on r=1. Its original length is 2sqrt(1−R_infinity²); the image curve has length at most sqrt(1+ε) times that. The ellipse inequality for a curve with these fixed endpoints bounds its height above the plane by sqrt(ε)sqrt(1−R_infinity²). Then add the length bound on the actual tail meridian. At ε=0 this argument forces the entire flat annulus to remain planar. The stronger L_tail-only statement is not asserted for a merely approximately isometric, otherwise free outer annulus.

Equation (11) does not prove that every nonlinear continuation is small. It does explain why the latest numerically returned modes, whose cut heights are −1 and about .853 after whole-field normalization, do not by themselves provide a usable macroscopic displacement scale.

## Scalar verification

The analytic inequalities are reduced to explicit upper-endpoint and monotonicity checks in scripts/r940_check_whole_physical_morse_tail_geometry_and_preserve_the_closed_reference.py. Its configuration points to the already completed directed-prefix certificate and uses wider rational bounds from it. No old finite-prefix or optimization run is replayed.

All 21 directed scalar checks passed in run 48338004541, job 148424290095, triggered by 9eb869a72882da70bc1050dd311cd9b7ae7b547c. Their actual majorants give radius<.998076029964, tail arclength<.000263378013401, height<7.124e-10, entry derivative<1.764233 and every finite wide-join derivative<.290309.

Source blob: dde0c87a0140cbe1a94198ff59422758a3a9dd1f. Configuration blob: 3851ef19e962ca10117e0eb565b7702fadf80ff0. Configuration SHA-256: 1427fe169225d23104f47d3bca0eee2f631cf78e03a0c483bd444100b5d36aab. Output SHA-256: e142261f43a70e10fba9773d293bbaa5d747060897be98ac010cf1281b52a4b9. Artifact 16301482011 is 2563 bytes, archive SHA-256 8a8d9479d5044d7f18c5b69469fcbb946ddebb9419431459662c52fdd7db3205. Actual scalar runtime was .000516084 seconds. Source/config bytes are checked against the triggering git tree.

The native calculation checks the scalar endpoints to which the analytic estimates and monotonicity arguments reduce all cells and joins. This reference theorem does not assert a successfully matched full kernel or a completed nonlinear family.
