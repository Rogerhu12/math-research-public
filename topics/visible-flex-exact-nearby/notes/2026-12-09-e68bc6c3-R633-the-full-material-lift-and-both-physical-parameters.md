# The whole material field and the two physical parameters after the two-wave response

At the unshifted [R607 rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), take the original raw Gauss covector, the two original gauge data and zero rotation datum. Solve its represented material, parameter and phase equations with both entire R623 waves adjoined, using the [full physical Schur complement](../results/R633-the-two-physical-waves-after-the-full-meridian-and-phase-elimination.md). The resulting held scalar and physical coordinates satisfy
\[
 \|h_{\rm held}\|_{H^1(\mathrm{material})}<1.062317\,10^{-7},\quad
 |16\delta\eta|<3.683149\,10^{-12},\quad
 |\delta\kappa|<6.103877\,10^{-14},\quad |\delta\eta|<2.301969\,10^{-13}.
\]
The separate [original pulse bound](2026-12-09-e68bc6c3-R633-the-original-pulse-after-the-full-two-wave-linear-response.md) is \( |\delta\xi|<4.322623\,10^{-8}\). The field norm uses the full angular \(L^2(d\theta/(2\pi))\) measure and both physical first derivatives over the whole material annulus. Both polar pieces impose their original genuine Dirichlet-to-Neumann maps, including their means. The physical south-to-north and north-to-south high fields have whole material norms below 4.521937 and 2.478609. These estimates concern the specified linear response. The threshold for a nonlinear second-order chart and its radial gluing require strong estimates.

## A full Fourier tail next to each true turn

Write \(t\ge0\) for distance into the positive wing and \(x=Z/3\) for the optical angular variable. Use the complete [analytic positive Poisson form](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md) with the original natural far form and both signs of the displacement
\[
 \sigma_s(t)=s[1-(t/l)^{3/2}],\quad l=.005999,\quad 0\le s\le .000161 .
\]
The translation is zero past \(l\). Let \(Y_s(t,x)=H(t,\Theta(t,x+i\sigma_s(t)))\), and use \(Y_{-s}\) for the opposite translation. With \(q=\langle Q_e\rangle\), \(Q=-wC/\sqrt{W}\), and \(E=\int H_b(t,x)\,dt\) the logarithmic optical density variation, the full Jacobian is
\[
 J=\Theta_x=q\psi'(3x)e^E/Q,\qquad
 |H_b(t,x)|<(.391\cdot8.218+1.61\cdot1.531\cdot.14/.612)/.242=:b .
\]
The complex collar satisfies \(-\Re C>.242,\ \Re W>.612,\ |C|<12.252,\ |W|<7.278\). On the real collar \(-C>.4723,\ .6443<W<4.427,\ .995<w<1.61\). Thus \(q>.995(.4723)/\sqrt{4.427}\) and \(q<1.61(12.252)/\sqrt{.6443}\). The same R607 comparison gives \(.662<\Re\psi'\), \(|\psi'|<2\), and imaginary variation \(<.054788\) from the real angular center. The physical displacement in this collar is at most .001565. For the half-plane functions \(-C,W\) in \(|\Im\theta|<.005\), Cayley's disk bound from their real values yields \(|\arg F|\le2\arctan(|\Im\theta|/.005)\). Hence
\[
 |\arg J|\le .054788/.662+lb+3(.001565)/.005<1.116.
\]
It follows from the displayed formula that \(\Re J>.0023485>.001\) and \(|J|<604.715<1200\). The two endpoints of the original incoming data (incident and remote, all Fourier modes and the mean) at each local turn have physical angular degrees at most \(3\cdot4096\) and incoming normalized \(L^2\) norms below 2. The measured four norms are below .0009390, .0006730, .0029031 and .0009390; the script reads the full remote traces. The input displacement at the turn costs at most .000957 in physical angle. For \(H_0=2\sqrt{8193}\exp(12288\cdot.000957)\) we obtain suprema \(H_0,12288(1200)H_0\) for the translated value and its \(x\)-derivative by Cauchy–Schwarz on its physical Fourier coefficients. A linear tent of length \(l\) has squared collar norm at most
\[
 (l^{-1}+l/3)H_0^2+(60l^2/12)[12288(1200)H_0]^2.
\]
Here the collar norm \(U\) uses the time derivative, \(\sqrt{k}\partial_x\), and the value. Subtract this lift and apply the quoted complete zero-turn inverse. Its coercivity is \(>.22269\), collar energy embedding \(<10.230\) in the squared norm and collar form norm \(<30.639\). Cauchy–Schwarz therefore bounds \(\|Y_{\pm s}\|_U\) by \(1+10.230(30.639)/.22269\) times the tent norm. The resulting price is \(<6.455\,10^{15}<10^{19}\) for each single incoming column over both choices of sign.

Take \(T=2.0001\,10^{-7}\), \(s=.00004\) on \(0\le t\le T\). By Fourier decomposition into positive and negative orders at the contours \(\pm2\sigma_s\),
\(\|\partial_x Y_{\pm s}\|_{L^2(dt\,dx)}<2\cdot10^{19}/\sigma_s(T)\). The material angular coefficient on the moving contour is the integral of \(Y_{\pm s}J\exp[-3ij\Theta]\). Choose the lower contour for \(j>0\), the upper for \(j<0\). Since \(\Re J>.001\), its exponential contributes a factor at most \(\exp[-3|j|(3.8\,10^{-8})]\). In the radial derivative the two factors replacing \(Y_{\pm s}J\) are
\[
 J\partial_tY_{\pm s}-(\Theta_t\pm i\sigma_s'J)\partial_xY_{\pm s}.
\]
Here \(|\Theta_t|=|M/C|<6.11\), \(|\sigma_s'|<.011\). The \(L^2(dt)\) coefficient bound for either the field or this radial derivative has prefactor \(<10^{26}\). Its angular derivative multiplies the field coefficient by \(3|j|\). Thus all three squared norms past \(K=2^{31}\) cost at most \(6\cdot10^{52}\sum_{j>K}(1+9j^2)e^{-6(3.8\,10^{-8})j}\). Bound the ratio of successive terms by \(e^{-6(3.8\,10^{-8})}[(K+2)/(K+1)]^2<1\). The log of the resulting norm bound is below \(-153.81\). We use \(10^{-40}\) for each single incoming field and \(2\cdot10^{-40}\) for each of the two raw combinations.

## Angular orders through the physical turning surface

Subtract the actual conforming positive trial \(u\) with its constant pad, and write \(e=H-u\). It has zero height at the true turning surface. Use its complete R614 zero-turn energy, including the true polar form. The original-source [two-whole-field measurement](2026-12-09-e68bc6c3-R623-the-original-Gauss-source-on-both-whole-waves.md) supplies the four whole energies \(\|e\|_E\), all three literal \(H^1\) slots and their true far-region multipliers, independently on each wing. It also bounds the true-versus-fixed surface offsets by \(4\,10^{-12}\).

Within \(t<T\) the R614 trace gives \(\|e(t)\|_2\le1.2\sqrt{t/.05}\|e\|_E\). Put \(\beta=1.2T/\sqrt{.10}\). For \(P_K\), the projection onto material orders \(|j|\le K\) including zero, first write \(c\,e_\theta=\partial_\theta(ce)-c_\theta e\). The Euclidean slot multipliers for \((\partial_\tau,\partial_\theta,1)P_K e\) on this interval are at most
\[
 .05^{-1/2}+(|\zeta|+20000+3K\cdot .451/.05)\beta,\qquad
 3K\beta,\qquad\beta .
\]
This uses the **whole** angular \(e\) in the product \(ce\), so every intermediate order is retained. The near piece uses global energy. Add its squared multipliers to the disjoint far bound, just as in the two-whole-field measurement. From \(t_0=2\,10^{-7}-10^{-11}\) to the earlier far gate \(8\,10^{-6}\) use \(\ell_{\min}=(6.4\ {\rm or}\ .63)t_0/36.101\), \(d_{\min}=.05\), \(|c|\le .451/.05,\ |\zeta|\le1.276/3.043,\ m=.00275/.00277\) in the two wings. The full gradient by the ground-state identity has slot costs
\[
 \sqrt{1/d_{\min}+\sup|c|^2/\ell_{\min}+\sup|\zeta|^2/(m d_{\min})},
 \quad 1/\sqrt{\ell_{\min}},\quad 1/\sqrt{m d_{\min}} .
\]
These bounds overlap even after the true/fixed offsets. Take the larger of these and the measured far multipliers in each slot. Only the layer \(t<T\) is truncated angularly; there the discarded actual solution has the complete tail proved above, and the trial has finite angular support. Adding the three trial slots, summing the two positive wings and the complete R623 native negative polynomial norms in squares yields the following material norms.

| Original field or raw combination | South | North | Both wings and full negative band |
|---|---:|---:|---:|
| Forward \(H_F\) | .308651 | 3.905622 | 4.521937 |
| Reverse \(H_R\) | 1.984835 | 1.020786 | 2.478609 |
| \(H_+=(33/64)H_F+H_R\) | 2.134687 | 3.019896 | 4.324366 |
| \(H_-=H_F-(5/8)H_R\) | 1.537562 | 4.531644 | 5.611600 |

## The original low meridian and pulse

Use precisely the normal rays \(w_+=(33/64,1)\), \(w_-=(1,-5/8)\), and choose \(\rho=4.79154174\,10^{-10}\) with the R633 ray-dependent recovered weights. The scalar lift on each ray is \(H_w-U_w-[B_4^{-1}(r_f,\gamma)]_{\rm field}\), with the physical meaning and sign of the normal column as in R633. The original finite comparison field \(U=X+z\) has \(H^1\) bounds 4.496056 and 122.137440. For \(X\) sum its three measured squared physical component arrays. For the two pieces of \(z\), on elements 1216 and 3159 with zero endpoint values, its measured derivative norm costs at most \(\sqrt{1+(1+1062^2)(\max h/\pi)^2}\) in full \(H^1\).

At the two real corners of the same comparison read the genuine normal source \(D=\max_\epsilon U_{\epsilon,rr}\), including the original signed encoded turn, the two actual gauge observations and the remaining scalar debit. For a unit scalar \(H^1\) Riesz observer its zero-centered debit in the transpose copy is \(L^2/2\). Optimization in the test amplitude gives \(\|[B_4^{-1}r]_{\rm field}\|\le\sqrt{2D}L\). Here \(L_+\le\sqrt{1/\rho+306(1.533)^2/.0998}\); for the minus ray the [true installed weight](2026-12-09-e68bc6c3-R628-physical-constraint-covariance-and-controlled-source.md) gives \(L_-<41973.42\). The scaled metric and frozen curvature reads retain the signed centers and genuine covariance bounds of the two original normal probes. The upper norms of each entire lifted direction, in field, \(16\eta\), and \(\kappa\) order, are
\[
 (408.337124,\ .012383833,\ .000160588),\qquad
 (1392.258910,\ .042657288,\ .000553171).
\]
For coefficients \(y\) in original \(F,R\) coordinates set \(V=(w_+,w_-)\) and apply the componentwise bounds to \(|V^{-1}|\,|y|\). The three resulting Euclidean gains are \(<1509.257603,.046138123,.000598307\). The previous original-source calculation gives \(\|y\|_2<6.48860\,10^{-11}\).

The remaining pulse change has magnitude less than \(4.322623\,10^{-8}+1.503783\,10^{-9}\). Its correction is the **original** \(B_4^{-1}g\) with the held field, using the calibrated pulse and its signed meridian residual. The residual has scalar price \(2.983159\,10^{-6}\), gauge price \(3.075\,10^{-18}\); the field observer costs \(41973.42\) and the two-gauge transfer is \(<.068610431\). The parameter observer gains on the scalar residual are \(2.002378/\sqrt 2\) and \(.02596661/\sqrt 2\), and their gauge gains are .538602 and .001303690. Include the original calibrated pulse parameters and both calibrated cut-mean correctors; their absolute amplitudes are \(<3.358096\,10^{-11},1.002192\,10^{-11}\). Include the held .0036 per unit pulse in the field only. The three entire gains are \(<.128825749,1.308536\,10^{-5},5.489942\,10^{-8}\). The original unenriched response contributes at most \(2.538909\,10^{-9},1.0410\,10^{-13},1.9761\,10^{-14}\) respectively by the controlled-source bound and its two independent parameter reads. Combining these three terms gives the opening bounds.

The [reader](r508_physical_material_integral/r633_complete_high_and_meridian_lift.py) is commit 6dd6bea299e55ad14a646b9398710ca02e19e896. [Run 48319278969](https://github.com/Rogerhu12/math-research-public/actions/runs/48319278969), job 148357048289, actually pulled eb17c1b63cf40f2c4bab68f23f288ad6481693d7 at 14:03:41.535308236 UTC on 9 December 2026. It verified root instruction blob b9484a599d60e395cafa7258690df32bca330fc2 and topic instruction blob 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Artifact 16292951970 has ZIP SHA-256 955f6e1c7e8427c0f609c31a5861290079ac63a482fa45cd120442d080f09987 and result-member SHA-256 a6e8866022d7a32568444be367d8d2d6c9d986f0f3442cc0ca25f5e6a2a3d7a3.
