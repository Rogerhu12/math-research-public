# Strong angular tails of the two forced positive solutions near the turns

Take the positive-wing Poisson solution in the [complete R607 forced shooting problem](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md). Its prescribed height at the turn is the arrival from the true opposite wing and the negative-band Gauss source. The observing wing also carries the full actual Gauss source and the actual regular polar condition. Its conormal at the turn is computed from this positive problem. The adjoining negative propagation has an independent conormal; their difference is the exterior matching load.

In the first .00014 of the observing positive wing **at each physical time**, the eight scalar jets (value, two slopes divided by \(w\), two slopes divided by \(w^2\), and three fixed-metric Hessian components) have the following bounds for their physical angular tails. Both possible directions of the full shooting construction are included.

| physical threshold | physical angular strip | observing south wing | observing north wing |
|---|---:|---:|---:|
| 393216 | real | .000111424 | \(5.891\,10^{-56}\) |
| 524288 | real | \(1.735\,10^{-17}\) | \(1.138\,10^{-85}\) |
| 786432 | .000025 | \(2.124\,10^{-17}\) | \(1.892\,10^{-119}\) |

**Two true Poisson conormals.** At either turn use the actual curvature angle \(x\) before the final conjugacy. At contour width \(s=.0005075\) the [complete two-wing operator](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs), with unit coordinate derivative and the actual full cap price, gives shifted positive coercivity above .691813936 in the south and .363108721 in the north. The deformations have respective physical depths \(l=.005999,.014999\). All real radii up to the far polar cuts remain in the positive form.

The arrival height and its \(x\) derivative on both signed contours are bounded by \(h,h_x\) from the [complete causal strong estimate](2026-12-08-e68bc6c3-R607-analytic-source-strong-traces.md). More precisely \(h=L_e/\lambda_e,\ h_x=BL_e/\rho_e\) at the end in question; the computation uses the separate \(\lambda_e,\rho_e\) lower bounds and the opposite wing's pressure upper bound 192622 or 18845. Use the tent of length \(l\) for this height. Its collar norm is
\[
 E_h=\sqrt{(l^{-1}+l/3)h^2+k_tl^2h_x^2/12}.
\]
For an arbitrary Fourier test on the same contour use the mode-dependent tents \(l_n=\min\{l,(6/(k_t n^2))^{1/3}\}\), including \(l_0=l\), and \(K_n=l_n^{-1}+l_n/3+k_tl_n^2n^2/12\). The full positive bilinear form on the two tent extensions followed by the zero-trace correction costs at most \(M_U E_h(\sum K_n |g_n|^2)^{1/2}\) where \(M_U=\beta+\beta^2 K_0/c\) and \(c\) is the displayed coercivity. This applies also to the two opposite contour signs used in the bilinear pairing. The observing wing's own Gauss load adds \(B_G(\sum K_n |g_n|^2)^{1/2}\) using its far real density and near translated density exactly as in the complete source theorem. The physical conormal density on \(|\Im x|\le r_0=.0005025\) therefore costs
\[
 p_0\le (M_UE_h+B_G)\sqrt{2\sum_n K_n e^{-2(s-r_0)|n|}}.
\]
The sum is finite, including the mean, and uses the explicit \(2/3\)-moment bound of that theorem. Its square-root factor is below 26958 or 30687. Even though the two wings and negative propagation have the same arriving scalar height, this calculation uses the correct outward positive pressure.

**Positive-side continuation.** In inward positive distance \(t\le d=.00014\) the curvature-angle Hamiltonian has the opposite spatial sign from the negative side. The two differentiated products have the same absolute analytic estimates. In the drift-straightened circle, with angular derivative distortion and density change at most \(B=\exp(2dH_*)\), the three entries \((\lambda Y,\rho Y_x,\ell)\) satisfy the same Cauchy–Kowalevski series estimate as in the [two true turning layers](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md). Here \(H_*=[1.003(8.218)+1.726(1.531)(.14)/.612]/.242\), \(q_\pm=q_{e,\pm}e^{\pm dH_*}\), and take \(k_{\max}=25d,60d\) in the two regions. Denote the local upper and lower metric bounds by \(w_\pm,W_\pm\). Use
\[
 x_\theta\le w_+ C_+/(q_-\sqrt{W_-}),\qquad
 |\theta_x|\le q_+\sqrt{W_+}/(w_- C_-).
\]
Here \(C_+=4,1.3,\ C_-=.4541,.4046,\ W_-=.53,.94,\ W_+=2.2\), \(w_-=.995,1.58,\ w_+=1.010,1.61\) using the [full two-sided root disks](2026-12-08-e68bc6c3-R607-wide-joint-feet.md). The entire pulled-back curvature contour \(B(.000503)|\theta_x|\) lies before physical width .0024. Both signs of \(u\) and both root orientations are covered.

In those coordinates take \(A_c=Bw_+W_+/q_-\), \(D_c=B/(q_-w_-W_-)\),
\[
 V_c=B\sup|\theta_x|\,[2k_{\max}+3w_+^2(.14)/W_-]W_-^{-3/2}.
\]
Put \(\lambda=\sqrt{V_c/A_c},\rho=\sqrt{k_{\max}D_c/A_c}\). With \(k_0=\sqrt{A_c V_c}, k_1=\sqrt{A_c k_{\max}D_c}\) the loss is \(\delta=2.718282\,d k_1/(.75-2.718282\,d k_0)\). Source impulses of the actual \(w^2FJ\) add at most \(d B\sup|\theta_x|\,w_+^2(.14)W_-^{-3/2}\) to the initial maximum. The series costs at most 4 and leaves \(r_0/B-B\delta>.0004344781,.0004171202\) in \(x\), throughout the whole .00014 neighborhood. This continuation agrees with the actual positive solution. For example, first take a strictly smaller root circle, use the analytic-in-angle positive variational contour there and the two Cauchy traces above. On the whole first .00014 this positive deformation retains angular ordinate at least \(.0005075[1-(.00014/.005999)^{3/2}]>.0005056\). Restricting first to width .0003 gives angularly holomorphic fields and the necessary locally integrable time norms from the shifted energy and the fundamental theorem in the radial variable. The pressure is obtained from its first-order integral equation on a still smaller strip, using the analytic spatial derivative of the height and its known initial trace. Its distributional equations in the straightened coordinates are the integral evolution of \(Y,\ell\). Successive angular Cauchy estimates on intermediate strips give uniqueness for the difference with zero data: the ordered integrals converge in the smaller strip and tend to zero with zero initial term. This also identifies the real solutions by continuation. Time Taylor series of the piecewise field are not used.

The two physical input widths .000077/.000176 fit these curvature angles at every \(t\). Cauchy from those physical widths to .000075/.000174 and the transverse raw differential in the [strong field estimate](2026-12-08-e68bc6c3-R607-analytic-source-strong-traces.md) give all eight physical jets there. The angular type term on this collar has \(\chi=1\); bound its single angular coefficient derivative on the full .005 actual strip. Use Parseval on both contour signs to pass to the displayed physical high frequencies. The original far real cut may carry a bounded \(H^{-1/2}\) perturbation. The contour tapers to zero there. The pointwise conclusion here is on the near-turn positive collars; the complete positive-wing energy and the two regular cap conditions have already been included in the operator yielding their conormal.

[Directed calculations](2026-12-08-e68bc6c3-R607-strong-positive-forcing-collars.mjs)
