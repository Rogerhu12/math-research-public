# Signed material tests at the Cauchy-matched 47-mode state

Use the actual R596 field and the two fixed degree-six meridians numbered 1 and 3. Keep the original R497 field, metric, field coordinate $\theta$ and Fourier cubics as the reference. The angular index is measured in $3\theta$. The compact type-preserving coefficient is $\widetilde X=(1-\chi)X+\chi Y$ with $Y=(M^2+KW)/C$, $K=k/w^2$ and $J=W^{-3/2}$. Here $X,M,C$ are the radial, mixed and angular Hessian coefficients. The two unit linear ramps of width $1/8$, centered at $4.415$ and $6.985$, are convolved with the same even probability density proportional to $\exp[-1/(1-(16t)^2)]$ on $|t|<1/16$. Subtract the second smoothed ramp from the first. This member of the R594 cutoff family has $0\le\chi\le1$ and $|\chi'|\le8$.

For fixed tests $r,s$ write $a=r_\theta s_\theta$, $b=r_\tau s_\theta+r_\theta s_\tau$. At the reference put
\[
 H=-J(Cr_\tau s_\tau-Mb+\widetilde X a+2krs),
 \qquad N=-3H/(2W)-J\chi K a/C.
\]
The three coefficients of the normalized Hessian variation, after including the factor $w^{-2}$ of the conformal coordinates, are
\[
 A=-J(r_\tau s_\tau-\chi Ya/C)/w^2,\quad
 B=J(b-2\chi Ma/C)/w^2,\quad D=(1-\chi)D_0,\qquad D_0=-Ja/w^2 .
\]
These multiply the changes of the angular, mixed and radial Hessians respectively. Integrate the $z_{\tau\tau}$ term once in time. The derivative of $D$ is
\[
 (1-\chi)\{[-2u+3(pX+a_\theta^0 M)/W]D_0
 -J(r_{\tau\theta}s_\theta+r_\theta s_{\tau\theta})/w^2\}
 -\chi'D_0 ,
\]
where $p$ and $a_\theta^0$ denote the two original coordinate first derivatives used in the R497 material source. Both endpoint terms stay in the calculation. The remaining angular derivatives can be integrated exactly in the physical cosine and sine series, giving a functional in $z,z_\tau$ on the 47 physical angular modes. The [typed evaluator](r508_physical_material_integral/material_terminal_typed_hessians.py) uses the frozen complete P6 traces and interiors and the common physical time clock. For the cutoff it bounds the convolution by 2,048 monotone positive bins for the flat density and checks the active portion of each bin in the derivative. The complex angular bounds apply on $|\Im(3\theta)|\le.017$ and use $|1/C|\le50$ on the compact interval. On the two exterior pieces the original raw angular multiplier applies. A prior exterior density is used only if its header, complete size, checksum, original trace pair and time rows all agree. Otherwise the evaluator uses the original absolute-coefficient formula on those rows.

For the remaining principal terms first vary the scalar $z$ with the metric fixed. Write $\Delta W=w_1+w_2$ for its linear and quadratic increments, $c=\Delta C$, $m=\Delta M$. Set
\[
 y_1=(2Mm+Kw_1-Yc)/C,\qquad
 Y_z-Y-y_1=(m^2+Kw_2-cy_1)/(C+c).
\]
The second identity is exact. For $JY$, after its signed linear term is removed, the remainder is bounded by $|Y||\Delta J-DJ[z]|+|\Delta Y||\Delta J|+J|Y_z-Y-y_1|$. Include $J|F_b/C|$ in comparing the original typed coefficient to its raw cubic reference. For the subsequent shell and metric changes use the same quotient identity based at $v_b+z$ with the new change in $K$ as well. On transitions a convex combination costs at most the larger of the raw and typed bounds. For the entire residual potential use the actual R596 potential radius plus the absolute geometric linear term already present in $H$. On the first cell of each positive wing use the complete physical coefficient difference and separately bound the subtracted projected linear test. The true polar extension thereby enters all the costs on its support. Its high angular components do not enter the 47-mode linear test. The [principal evaluator](2026-12-08-e68bc6c3-R596-signed-principal-remainder.mjs) produces 582 closed rows with SHA-256 `fda0dffbb6aed649eb169c19d2d76ae15c5e665dfeb259686325cc6b629f6183`. The four complete suprema are below $(7.872\,10^{-8},6.502\,10^{-8},1.199\,10^{-6},4.702\,10^{-5})$.

The zero-end derivative comparison can retain the original signed reference flux fit. On a panel of length $h$ let $T=h/11$, $q=1062$. With $e_i^o,e_i^n$ the old and new physical coefficient radii for that whole panel, set $\Delta_i=\max(0,e_i^n-e_i^o)$. The bank compression price is the same in both evaluations. Write $t,a,v$ for the three $L^2$ norms of the frozen test's radial derivative, angular derivative and value. If the new zero-end lower bound is still above $.0998$, its squared directional Schur loss is at most
\[
 \left(\sqrt{s_o}+
 {\Delta_Dt+\Delta_S a+
 T\{q(\Delta_S t+\Delta_G a)+\Delta_Vv\}\over\sqrt{.0998}}\right)^2 .
\]
Indeed each of the old norm envelopes for the three fitted polynomial residuals increases by at most its indicated price, regardless of the signed residual within its envelope. For the lower bound on the true zero-end space one can compare the two actual forms directly, using $e_i^n+e_i^o$ in place of $\Delta_i$ and the bound $e_D+2qT e_S+(qT)^2e_G+T^2e_V$. This step requires no identification of the two physical states. The [full-panel consumer](r508_physical_material_integral/material_terminal_matched_radial_transfer.py) also integrates the nonlinear and original bank prices on the three pairs using the exact Legendre masses and derivative Gram. A full R596 bordered comparison additionally requires both caps, all parameter columns and gauges, the scalar signed functional and complete field inertia.


Run 47998905655, job 147251339484, integrated all 4119 panels on the R596 physical tube. The derivative coercivity on the space of zero-end radial functions exceeds \(0.09989084022195\). The summed squared radial Schur corrections for tests 1 and 3 are below \(2.288302\,10^{-10}\) and \(2.156229\,10^{-10}\). The binary tape uses the header `ZTEST001` and four little-endian binary64 entries per panel. Its SHA-256 is `4803043f45da4f3596873e26dcea2c49ad09ee39d129059e1196d4a7953b4308` in artifact 16141330248. The three absolute principal and bank remainders for pairs \((1,1),(1,3),(3,3)\) are below \(3.646368\,10^{-6},3.565987\,10^{-6},3.491246\,10^{-6}\). These three prices precede evaluation of the signed scalar first variation and the final inertia test.

[Physical coefficient tubes](2026-12-08-e68bc6c3-R596-whole-meridian-coefficient-radius.md) · [Original signed radial tests](2026-12-08-e68bc6c3-R581-two-critical-radial-schur-tests.md)


## Physical field tests on the original meridian grid

Run 48006240203, job 147273029914, contracted the squared meridian values and derivatives on all 4119 panels against the actual reference density. For the compact \(JF_b/C\) term it takes the smaller of the old scalar price and the sum of the three signed source-band suprema divided by the actual \(w^2|C|\) and the analytic tail divided by \(|C|\). The signed first-variation integrals and their two boundary terms are still separate. The three remaining principal, potential and compression allowances are below \(5.715958\,10^{-7}\), \(5.583855\,10^{-7}\) and \(5.457842\,10^{-7}\). The artifact ZIP digest is <code>99963aa6a70eaf2464f4cd0e7489d557d813c596c564c9bd5483eb235fcd7370</code>. [Physical reference price](r508_physical_material_integral/material_terminal_actual_reference_price.py)

For the two literal meridional trials \(h_0,h_1\) use the signed values stored at the 19602 physical nodes of the R581 material response. The positive file sign gives the physical increment. Their directed normalized radial Hessians on the R497 sphere are bounded by \(6.779\,10^{-10}\) and \(.0139860\), respectively, and the corresponding first radial derivatives divided by \(w\) by \(1.773\,10^{-11}\) and \(.000056940\). Since \(w<2\) and \(|u|<1.01\), their physical second derivatives are bounded by \(3\,10^{-9}\) and \(.057\). See the signed continuation in R589 and R590.

Let \(\ell\) interpolate the stored values linearly on an original cell of width \(h\). In the angular \(L^2\) norm, \(\|h_i-\ell\|\le h^2\|h_i''\|_\infty/8\) and \(\|h_i'-\ell'\|\le h\|h_i''\|_\infty\). The [signed contraction](r508_physical_material_integral/material_terminal_hessian_on_low_response.py) integrates the density \(f\ell+g\ell'\) as a polynomial after intersecting both actual time grids, keeping the zero cosine at mass one and all other cosines at mass one half. In bounding the derivative interpolation error it subtracts a single constant vector from \(g\) on each whole original cell. The difference \(h_i-\ell\) vanishes at both its endpoints. At the two edges of a partial cell it uses the original unshifted density. This procedure covers the actual mathematical quintics with their certified derivatives without reconstructing a floating slope to identify the central trial.

Write \(C_0\pm e_0\) and \(C_1\pm e_1\) for the two signed interior contractions. If the accumulated directed density has dual norm \(D\), the interior part on the actual low correction lies within
\[
 C_0\ \pm\{e_0+1.8463061\,10^{-7}(|C_1|+e_1)+3.263535\,10^{-12}D\}.
\]
The last radius uses the R596 posterior relative to the same two literal trials. The physical shape and high extension use their own estimates. Both cut derivative terms remain in addition, each bounded by the square root of its endpoint entry in the signed density report times the actual \(L^2_\theta\) cut derivative.

## The three entries on the actual field

All eight consecutive density artifacts from run 47995968058 were integrated in run 48014658909, job 147300670086. The full dual norms of the three interior densities are below \(527.875,522.005,580.102\). After evaluating the two signed trials and including the unresolved continuous low response, the three interior entries have the following enclosures.

| Pair | Signed center | Absolute radius |
|---|---:|---:|
| 1,1 | \(1.29220\,10^{-12}\) | \(1.803509\,10^{-9}\) |
| 1,3 | \(-3.14800\,10^{-13}\) | \(1.780332\,10^{-9}\) |
| 3,3 | \(1.02040\,10^{-12}\) | \(1.978702\,10^{-9}\) |

On the 47 low modes the actual cut bounds on \(\|z_\tau\|_{L^2_\theta}/w^2\) are below \(4.918\,10^{-9}\) and \(6.056\,10^{-9}\). These are the two actual cut rows of the R590 tube retained in the R596 common-anchor inclusions. The additional lift at these cuts lies in the high angular complement. The largest endpoint multipliers on the three pairs are \(7.093\,10^{-31}\) south and \(1.107\,10^{-33}\) north. As \(w<2\), the full two-cut cost is below \(1.41\,10^{-38}\) for each entry. Adding the reference prices above gives the actual three absolute entries of the full retained field perturbation
\[
 |(q_1,E q_1)|<5.73401\,10^{-7},\qquad
 |(q_1,E q_3)|<5.60167\,10^{-7},\qquad
 |(q_3,E q_3)|<5.47765\,10^{-7}.
\]
These simultaneously enclose the quadratic form on the span of the two meridians. The radial complement, the physical ports and all other comparison directions enter the endpoint inertia separately.
