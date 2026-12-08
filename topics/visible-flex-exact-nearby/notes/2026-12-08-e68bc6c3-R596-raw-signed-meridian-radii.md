# The raw derivative inside the sixth-order material coefficient arrays

The R581 clock gives the R497 raw meridional coefficients with a certifiably smaller radius than the joint comparison radius used in R589. All centers, material time cells, true low meridians and the physical parameter coordinates remain those of the signed R596-centered calculation.

The [original producer](2026-12-07-e68bc6c3-R581-sixth-order-material-coefficients.py), Git blob <code>87459e4660ba8bf60d4fcee0715725d5a20e92e9</code>, builds the seven sampled physical rows
\[
 CJ,\quad-MJ,\quad XJ,\quad2kJ,\quad-W^{-1/2},\quad
 -2w^2J(X+C+2Kv),\quad-J(pC-aM).
\]
Here \(J=W^{-3/2}\), \(k=w^2K\), and the sampled time polynomials have degree six. After computing the raw value enclosure it adds independent constants \(a=2\,10^{-8},7\,10^{-8},7\,10^{-7}\) to the radii of rows 2, 3 and 5, counted from zero. The frozen exterior column comes from the separate R497 tape. The sampled metric functions are physical. Indeed \(u\) is affine in \(\eta\) with its amplitude coefficient given by the difference of the two endpoint values, at 1 and 0. The enclosing clock stores that difference \(c_1\) and its integral \(g\) from the southern zero. It includes both local Taylor errors and the transported constant of integration. Thus the clock evaluates \(c_1=\partial_\tau\partial_\eta\log w,\ g=\partial_\eta\log w\) at the original \(\eta\), including the northern constant.

For the even physical projection weights let \(b_{lj}\) be exactly the binary64 midpoint used by the producer, at the 513 angular samples. Reapply the original Q128 projection to the point dyadic vector supported at \(l\) with value one. The point projector's interval endpoints agree with the original interval projector on that vector: all products are either exact zero or the unchanged weight. Reconstruct the same floating midpoint from its two endpoints. Let \(s_j\) be a downward bound on \(\sum_l|b_{lj}|\), paying \(10^{-12}\) relative roundoff on the 513-term nonnegative sum. At each sampled angle the stored error bounds the physical row error **plus** \(a\). The projection step pays the signed center error, the weight error times the enlarged sample magnitude, and the absolute weight times the enlarged radius. The original final factor \(1+4\,10^{-13}\) absorbs the roundoff of the 513-term nonnegative accumulation. Its separate Fourier alias, coefficient and summation terms therefore leave at least \(a\,s_j\) of the saved final radius expressly for that injected constant. One may deduct a downward bound on that amount for the raw derivative. The [radius conversion](r508_physical_material_integral/r596_raw_meridian_radius.py) rounds the difference up, checks every radius for finiteness and nonnegativity and visits all 11,906 physical rows. This argument uses the known additive contribution inside the stored bound. [Physical weights](2026-12-08-e68bc6c3-R596-raw-column-weight-masses.mjs)

For the positive shooting convention the missing *interior* term on a scalar increment \(h\) and log-metric increment \(\Gamma\) has pure value density
\[
 w_b^2 F_b J_b\{\Gamma(1-6v_b/W_b)-3h/W_b\}.
\]
This follows from the differentiated raw material rows with \(\chi=0\), the formula for \(D_g,G_g\), and the derivative of \(J\). The northern scale primitive, the differential of the genuine polar maps at both cuts and both gauges have their own signed rows. The northern formula includes the measured signed constant in \(2g_ND(P-DP[V])\). Changing the normal multiplier from the annular to the true cap slope costs less than \\(.112(16)|p-P(V)|\\) per unit \\(\\delta\\eta\\) by the R565 bound for the homothety slope. The remaining integrated fixed-slope metric integrand there is bounded by \(50|g_N|\,|p-P(V)|\) per unit \(\delta\eta\). The R570 northern slope gap is below \(6.979\,10^{-19}\). [Physical metric differentiation](2026-12-07-e68bc6c3-R562-whole-material-body-transfer.md) · [Signed northern scale](2026-12-08-e68bc6c3-R596-signed-north-scale.md) · [Reference slope gap](2026-12-07-e68bc6c3-R570-verified-polar-meridian.md)

To bound the missing interior density at \(t=h_0+\xi h_1+c(\xi)\), take \(h=t+\xi d_1A_3,\ \Gamma=\eta_t g+\xi d_1\). Square-integrate the absolute time coefficient sums of the signed weak cosine moments of \(w_b^2F_bJ_b\) for \(0\le j\le46\), divided by their test masses. For orders 47 through 354, the direct complete angular-dual norm \(1.505905\,10^{-14}\) gives an \(L^2\) bound after multiplication by \(\sqrt{1+1062^2}\). Above 354 use the contour estimate \(1.147808\,10^{-12}\) times \(\sqrt{\int w_b^4}\). The sectors are orthogonal in \(L^2\). For the three Bernstein controls, \(\|t\|_\infty\le\sqrt{93}\sup_\tau\|t\|_{L^2_\theta}\), with the actual latter norm bounded by \(2.813187\,10^{-12}\). Use the physical bounds \(W_b>.62,\ |v_b|<5.05,\ |g|<1.235,\ |16\eta_t|<1.351391\,10^{-11}\). The compact support enters with \(|\xi|\le\mathrm{binary64}(2.171\,10^{-7})\) and \(0\le d_1\le(7/2048)^2\). [All-mode source](2026-12-08-e68bc6c3-R596-source-on-the-full-meridian-trial-space.md) · [Actual value norm](r508_physical_material_integral/r596_true_raw_meridian_value.py)


Run 48035192935, job 147370065032, checked all 11,906 cells. The 93 lower weight masses range from .633766000715 to .999999999999. The largest raw radii left in rows 2, 3 and 5 are respectively below \(9.612\,10^{-12},1.255\,10^{-10},2.861\,10^{-10}\). Artifact 16155821935 contains the downward weight array. The 38,408 low source cells and 39,795 intermediate source cells give the full density bound \(\|w_b^2F_bJ_b\|_{L^2}<5.023091\,10^{-11}\). The complete raw interior conversion on the centered three-vertex family consequently costs **less than \(1.699061\,10^{-20}\)** in \(L^2\) and in the material weak dual. On orders \(j\ge47\) divide this value bound by \(\sqrt{1+141^2}\). For a posterior at the actual R596 field, the signed source ranges, genuine polar errors, change of the differential along the continuation and the Cauchy comparison still enter. [Verified calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48035192935)


## The five-quintic center at the matched rotation lock

One can use the physical identity immediately with the three conservative Bernstein rows of [the original centered posterior](2026-12-08-e68bc6c3-R596-centered-meridian-posterior.md). Keep its notation \(r,b,W,H,P,C,G\). Its nodal estimate \(r\) used all three enlarged coefficient intervals, so still bounds the signed raw seven-row array. It already pays the actual north constant and the remainder \(1.71713\,10^{-8}|\eta_t|\), the mean and nonconstant cut terms, accumulated integration errors and the two gauges. The physical clock encloses \(c_1,g\) directly. The pure value comparison above can be charged on the complete test in a single weak norm.

For the cut derivative the R570 slope primitive costs at most \(1.1821\,10^{-10}H\). The small integrated north metric derivative, the change in its slope multiplier and the two reference forcing primitive changes together fit \(10^{-27}\), using the actual two R570 slope gaps and \(|\eta_t|<1.351391\,10^{-11}/16\). Keep the old \(0.000128\) differential change on the zero-node lift plus the full \(1.61\,10^{-7}\) reference conversion for that lift, and \(0.000130C\) for the effect of the new center along the original continuation. With \(B=1.699061\,10^{-20}+1.1821\,10^{-10}H+10^{-27}\), the complete corrected-center estimate is
\[
 W+4.954\,10^{-14}
 +209199[1.000461r+b+.000128161W+.000130C+
 B+G+6.491\,10^{-19}+9.491\,10^{-19}].
\]
This uses the true raw derivative and exact physical amplitude column directly. The historical discrepancy between those operators and a type-fixed comparison column is pertinent to its separate inverse construction. In this residual the complete body and cap conversions have already been paid. The certified bound \(209199\) on the inverse throughout the original continuation is unchanged.

The three corrected-center bounds before restricting \(\xi\) are \(2.592881,2.203624,2.739026\) in units of \(10^{-12}\). Eight applications of the physical phase inequality, with both endpoints and the same signed Bernstein interpolation, give
\[
 \|z-t(\xi_*)\|_{\rm joint}<2.655650\,10^{-12},\qquad
 \|z-h_0-\xi_*h_1\|_{\rm joint}<2.656382\,10^{-12},
\]
\[
 \|z\|_{\rm joint}<2.164752\,10^{-11},\qquad
 |\xi_*|<1.806498\,10^{-7}.
\]
These are estimates at the prescribed full-Cauchy R596 root. The joint norms include the two scaled coordinates. The genuine augmentation, gauges and rotation are those used to select that root. [Directed propagation](2026-12-08-e68bc6c3-R596-raw-physical-centered-posterior.mjs)


## The signed low forcing on the original 19,601 elements

Reassemble the four original \((j=0,\ldots,24)\) time streams from all sixteen signed physical interval refinements of run 48033266594. The [meridian input and posterior](r508_physical_material_integral/r596_centered_low_physical_load.py) checks every old parent, true end time, angular count and radius before replacing those four streams. The 38,408 original low pieces become 40,633 pieces; the SHA-256 of their assembled clocks and polynomial bytes is <code>56ab594fbeecdf86669a7b9632175623b16f3db3a2ff642bafda591cbf333297</code>. Keep the original \(25,\ldots,46\) force, both true polar rows, the physical amplitude clock, all 19,601 radial elements, and the gauges. Apply the raw-radius conversion above on the identical 11,906 physical coefficient cells. Run 48042049480 completed all three Bernstein controls. Their complete signed retained nodal defects are bounded by \(3.220977,1.575051,3.423784\) in units of \(10^{-18}\).

For direct reproduction, pass the following upward-rounded rows, in the established order \(r,b,W,H,P,C,v,d_\tau,d_\theta\), to <code>posterior(rows)</code> in the [directed calculation](2026-12-08-e68bc6c3-R596-raw-physical-centered-posterior.mjs).

```text
3.220976168e-18 7.183596658e-19 2.054012369e-15 1.431266200e-11 9.666697032e-12 7.703752658e-16 1.536990245e-13 7.755659352e-13 4.576598066e-14
1.575050685e-18 3.734639528e-19 1.155526772e-15 1.684830188e-11 1.159030302e-11 7.447465741e-16 1.940363948e-13 3.413598610e-13 5.057817756e-14
3.423783930e-18 7.183850185e-19 2.054777250e-15 1.942399923e-11 1.351390963e-11 7.284980155e-16 2.343122867e-13 6.786315441e-13 5.624048096e-14
```

At the same full-Cauchy rotation lock this gives
\[
 \|z-t(\xi_*)\|_{\rm joint}<1.267372\,10^{-12},\qquad
 \|z-h_0-\xi_*h_1\|_{\rm joint}<1.268104\,10^{-12},\qquad
 \|z\|_{\rm joint}<2.015137\,10^{-11},\qquad |\xi_*|<1.715473\,10^{-7}.
\]
The three artifacts 16157899155, 16159311871 and 16160220529 retain the signed physical nodal arrays, their rounding intervals, the two gauges and separate derivative and value error densities for further adjoint pairings.