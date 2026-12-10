# A strong analytic receiver on the entire forced negative band

At the original locked R607 material field, consider the full type-fixed wave with an additional scalar density \(f(\tau,\theta)\) in its physical pressure equation, with either orientation. Its Cauchy data may be supplied on either true turn. Distributed forcing at any intermediate material latitude is allowed. For each row of the table let \(\sigma\) be the physical input half-width and \(s\) the physical observation half-width. Let \(E_0\) be the maximum of the three original Hardy norms of \(P,\max(r,z)Y,Mu\) on the stated input curvature radius, with \(r=.024495,\ M=1.3\). Define
\[
 D=E_0+6.847\int_{\rm band}\sup_{|\Im\theta|\le\sigma}|f(t,\theta)|\,dt .
\]
For any subset between the launch and the observation one can integrate only that directed interval. On the entire band, up to both physical turns, the eight material slots are bounded by \(C D\); add \(83\sup_{|\Im\theta|\le s}|f(\tau,\theta)|\) to the radial Hessian at the time of observation. The JSON gives the eight distinct constants; their largest is shown here.

| \(\sigma\) | Initial normalized curvature width | \(s\) | \(C\) |
|---:|---:|---:|---:|
| .000021 | .000030 | 0 | \(8.216\,10^{25}\) |
| .000021 | .000030 | .0000003 | \(3.882\,10^{26}\) |
| .00114 | .00160 | .000021 | \(1.524\,10^{22}\) |
| .005 | .00236 | .000045 | \(4.858\,10^{22}\) |

This is the original inhomogeneous propagation across the full mixed material wave, with every angular frequency, both temporal branches and its mean. A full material boundary inverse still has to supply its two-ended data and both regular exterior regions in compatible norms. In particular a finite Cauchy launch gain does not estimate an unknown boundary vector.

## Input and output coordinates

Write \(X=3\theta,\ \Phi=3\phi,\ t=\Phi_X=Q/q,\ H=wW,\ P=\sqrt H\,p/t,\ u=y/\sqrt H,\ Y=y_\phi/\sqrt H\). Put \(x=\min(3\sigma,.0054)\). On the true negative band \(|1/Q|<1.977,\ q<1.017,\ |\arg Q|\le50\pi|\Im X|\). Vertical integration and univalence show that the image of the input physical strip contains the curvature strip of width
\[
 \frac{x}{1.977(1.017)}\left(1-\frac{(50\pi x)^2}{6}\right).
\]
Every listed initial curvature radius \(A\) is strictly inside that image. A physical zero-height pressure impulse \(f\,d\tau\) therefore has incoming canonical Hardy norm at most \(\sqrt{1.593(7.278)}(1.017)(1.977)\sup|f|\,d\tau<6.847\sup|f|\,d\tau\). This transformation is on the momentum density at the actual material time.

At any insertion the original full-clock comparison with normalized reserve \(\delta=.000005\) bounds the propagated Hardy norms of \(Mu,P\) by \(28\,000\,000\) times the incoming maximum. The comparison applies to every partial interval, with the same multiplicative bound. A source entering in the starting collar uses the constant derivative weight up to its exit; a later source uses the two wave variables immediately. Their change costs at most two. The positive log variation is bounded by 703 in exponential units, the other integrated costs by 8.956332 in logarithmic units, and the incoming collar cost is at most \(1/(1-.600)\). These bounds remain valid for any of the displayed initial widths, since the reserve is unchanged and all contour rates are charged on the original containing strip. Duhamel gives the simultaneous estimates on final curvature width \(a=.7654(A-\delta)\). [Full clock and both Hardy contours](2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md) · [Uniform gain for a source inserted at any time](2026-12-09-e68bc6c3-R634-original-borders-in-the-optical-head-feedback.md)

A curvature Hardy function of width \(a\) has supremum at width \(a/2\) at most \(L=\sqrt{1+4/a}\) times its norm. Indeed Cauchy–Schwarz on its Fourier coefficients costs \(\sqrt{1+4/(e^a-1)}\). Since \(|t|<5.74\), the physical strip of width \(s_0=a/(6\cdot5.74)\) maps into this half strip. On it the height and pressure suprema divided by \(D\) are at most
\[
 h=28\,000\,000\,L\,\sqrt{1.593(7.278)}/1.3,\qquad
 p=28\,000\,000\,L\,5.74/\sqrt{1.0019(.612)} .
\]
Set \(d=s_0-s>0,\ d_c=.005-s\). On the target strip, the first two angular derivatives of \(y\) cost \(Y_1=h/d,\ Y_2=2h/d^2\). The original first Hamiltonian equation is \(y_\tau=c y_\theta+A p,\ c=-M_{\rm Hess}/C,\ A=W^{3/2}/(-C)\). The true coefficient bounds \(|c|<6.10,\ |A|<82\) on \(|\Im\theta|\le.005\) include both roots. Thus the time and mixed coordinate derivatives cost
\[
 T=6.10Y_1+82p,\qquad T_1=6.10Y_2+6.10Y_1/d_c+82p/d+82p/d_c .
\]
The physical \(H_{s\theta},H_{\theta\theta}\) cost \(S=T_1+.390Y_1,\ U=Y_2+.390T\), since \(w>1.0019,\ |w_\tau/w|<.390\). The four normalized gradient slots are bounded by \(T,Y_1\).

Use the original strong scalar equation for the last normal derivative. At fixed metric, \(\delta W=2y-2[(v_A)_\tau y_\tau+(v_A)_\theta y_\theta]/w^2\); the raw Hessian row is \(C H_{ss}+XH_{\theta\theta}-2M_{\rm Hess}H_{s\theta}-(K+3F/(2W))\delta W\), multiplied by \(w^2J\). The type adjustment contributes an angular divergence of \(\chi J F y_\theta/C\) with its original orientation. Throughout the physical basic strip \(|X|<8.217,\ |M_{\rm Hess}|<1.476,\ |1/C|<1/.242,\ |1/J|<20,\ |N_A|<.79,\ |K|<1\). Also \(|(v_A)_\tau|/w<1.6,\ |(v_A)_\theta|/w<.75\). Consequently a valid radial-Hessian coefficient of \(D\) is
\[
 \frac{1}{.242}\left[8.217\,U+2(1.476)S+
 \left(2+3(.79)20/.612\right)(h+1.6T+.75Y_1)
 +\frac{20(.79)}{.242}(Y_2+Y_1/d_c)\right].
\]
The remaining instantaneous density costs \(20/.242<83\). Only angular derivatives of analytic physical multipliers enter this step. There is no division by a vanishing turning speed, no temporal derivative of a narrow radial Hessian, and no interpolation of data using a finite set of angular modes. For discontinuous body densities the radial conclusion holds almost everywhere and at one-sided physical limits where these exist.

## Arbitrarily narrow source strips

For \(n\ge0\) take physical source radii \(\sigma_n=.000021/64^n\), initial normalized curvature radius \(A_n=.000030/64^n\), reserve \(\delta_n=.000005/64^n\), and incoming collar length \(\ell_n=.00002/16^n\). In the root collar use \(r_n=.024495/4^n\). The true inequalities \(2.19t\le\kappa(t)\le30t\) ensure \(r_n\ge\sup\sqrt\kappa\) there. In (4) of the full-clock proof, \(r_n\ell_n/\delta_n\) is unchanged, hence the comparison ratio is still below .600. From its exit \(\sqrt{\kappa(\ell_n)}>.006617/4^n\), so the full positive variation in exponential units is at most \(703\cdot4^n\) by the same two measured Perron gains. The other integrals do not increase. The original curvature Hardy gain becomes \(28\,000\,000\cdot4^n\). The actual point evaluation costs at most \(8^n\) times its initial cost, and each angular derivative incurs at most \(64^n\) times its initial cost. Take the output width \(\sigma_{n+1}\). The curvature-to-physical inclusion above has positive spare room already for \(n=0\), and scales exactly with \(64^{-n}\). Thus all eight propagated prices grow by at most \(131072^n\) times their values for \(n=0\) with observation width \(.000021/64\). The additional instantaneous density price 83 is unchanged. This gives a quantitative shrinking-strip bound down to arbitrarily small positive widths. A nonlinear iteration using these rows would additionally need the whole boundary inverse and consistent inverse estimates along its iterates.

The [rational reducer](r508_physical_material_integral/r634_forced_material_strong_response.py) checks both strip inclusions and all four lists of distinct slot constants. The complete original inputs are the published clock estimate, its any-time insertion estimate and the R608 complex material coefficients. [Physical coefficient bounds](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)
