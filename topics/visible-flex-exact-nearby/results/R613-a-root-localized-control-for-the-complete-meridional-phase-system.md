# R613. A root-localized metric control makes the complete 355-meridian phase system invertible

At the same explicit locked field as [R607](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), retain the full [R608](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) material operator and both actual [R609 labels](R609-actual-analytic-characteristic-labels-for-the-explicit-locked-two-cap-field.md). Freeze the former shell parameter at its selected value. There is an additional interior radial log-metric direction, specified below, for which the **absolute phase Schur entry exceeds \(5.27\,10^{-10}\) cycles per unit control**. The inverse norm of the bordered system is below \(4.68\,10^{21}\) in the material \(H^1\) product norm, with Euclidean scalar coordinates \(16\dot\eta,\dot\kappa\) and the new control, dual field norm, both gauge rows and the phase mean in cycles. This includes every radial function on physical angular orders \(0,\ldots,354\) and both actual polar maps. The fixed original shell direction has a different Schur entry. The exterior angular feedback and a nonlinear iteration at a fixed final metric remain to be supplied.

## The control in physical time

Let \(R\) be the actual northern turning time of this chosen field. Hold this real number fixed in defining the new column. Put \(\epsilon=2^{-54}\) and \(s=(R-\tau)/\epsilon\). All support estimates use \(s\), so no binary64 subtraction at \(R\) enters. Normalize the smooth nonnegative bump \(m(x)\) proportional to \(\exp(-1/(1-(64x)^2))\) for \(|x|<1/64\), and zero outside, to have mass one. Let \(\beta=16\,{\bf1}_{[1/32,3/32]}*m\). Its support is in \((0,1/8)\), with mass one and supremum at most 16. Set
\[
 \psi''(s)=\beta(s-1)-2\beta(s-4)+\beta(s-7),\qquad
 \gamma(\tau)=\epsilon^2\psi(s),
\]
taking the second primitive zero on the left. Both the zeroth and first moments of \(\psi''\) vanish. Equivalently \(\psi\) is the convolution of \(\beta\) with the triangular function of slopes \(+1,-1\) between 1, 4 and 7. Thus \(\psi\) is smooth and compactly supported, with \(|\psi|,|\psi'|,|\psi''|\le3,1,32\). Its support is fully inside the northern material element: the genuine root has more than .0005436 to the left boundary and .0003307 to the right [as measured on the exact mesh](https://github.com/Rogerhu12/math-research-public/actions/runs/48073984818). The active profile stays at least \(\epsilon\) from the root and remains in the constant-cutoff region. The control keeps both turning times and their local germs, both cap inputs, the two material gauges and the original frozen profile fixed. It is an admissible direction when choosing the metric. Adding a represented scalar increment \(\gamma A_3\) gives the same Schur entry: its column is \(J_e(\gamma A_3,0,0)\) and its phase row is \(\ell(\gamma A_3,0,0)\).

## Direct mean in the true northern angle

Use \(X=3\theta\), the normalized physical angular average, \(n=\sqrt{-k}\), \(k=w^2K\), \(Q=-wC/\sqrt W>0\), \(t=n\sqrt W/w\), and \(c_\sigma=(-M+\sigma t)/C\). Primes on \(H_N\) mean differentiation with respect to physical \(\theta\), so \(\langle H_N'\rangle=3\). At the exact two-foot conjugacy the southern moving coordinate cancels between the two legs. At the north, a common change of the endpoint coordinate contributes the mean of a rotation coboundary and hence zero. In particular the scalar endpoint term in the first-jet identity and the moving-root velocities have no remaining traces in the mean row. This follows by changing variables with \(H_S'=H_N'(f_\sigma)f_\sigma'\); the two root speeds at any one root agree. For the new pure metric pulse all endpoint jets vanish separately.

Let \(y=f_{\tau N,\sigma}(\theta)\). Its derivative is \(f'=Q(\tau,\theta)e^{I_\sigma}/Q_N(y)\), where \(I_\sigma\) is the integral of the R609 density \(H\) along this ray from \(\tau\) to \(R\). Write \(G=H_N\circ f_{\tau N,\sigma}\). Then the density in the exact metric variation transforms as
\[
 G_\theta^2\dot c_\sigma\,d\theta
 = \frac{H_N'(y)^2}{Q_N(y)}\,e^{I_\sigma}\,
       Q(\tau,\theta)\dot c_\sigma\,dy .
\]
With the scalar field held fixed,
\[
 \dot M=-2\gamma M-\gamma'a/w^2,\quad
 \dot C=-2\gamma(C+1)+\gamma'p/w^2,\quad
 \dot t=t[-\gamma+\gamma(p^2+a^2)/(w^2W)]+\gamma''\sqrt W/(2wn).
\]
Consequently \(Q\dot c_\sigma=-\sigma\gamma''/(2n)+E_\sigma\). The real R609 and [R608 column boxes](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) allow \(w<1.73,\ 1/w<1.12,\ .61<W<7.1,\ .4<-C<7.62,\ |M|<1.53,\ |p|<2.64,\ |a|<.9,\ |K|<10,\ |c_\sigma|<25\). Here \(p=v_\tau,a=v_\theta\). Substituting into the preceding three formulas gives \(|E_\sigma|\le110|\gamma'|+2100|\gamma|\). Equation (7) of R609 gives \(|H|<1000\); thus \(|e^{I_\sigma}-1|<10^{-12}\) throughout this support.

The [uniform directed root-clock enclosure](../notes/2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json) gives \(2.259<k'(\tau)<2.288\). On each lobe \(n/\sqrt{\epsilon s}\) is therefore between \(\sqrt{2.259}\) and \(\sqrt{2.288}\). Put \(M_N=\langle H_N'^2/Q_N\rangle\ge9/\langle Q_N\rangle>9\) by Cauchy and the R609 \(q_N\) comparison. The positive and negative masses of \(\psi''\), weighted with their actual locations, give
\[
 (1-10^{-12})\frac{1/\sqrt{1.125}+1/\sqrt{7.125}}{\sqrt{2.288}}
 -(1+10^{-12})\frac{2/\sqrt4}{\sqrt{2.259}}>.20555 .
\]
Indeed the signed mean is \((6\pi)^{-1}\sum_\sigma\sigma \int\langle G_\theta^2\dot c_\sigma\rangle d\tau\); both singular terms have the same sign. Relative to \(M_N/(6\pi)\), their magnitude exceeds \(.20555\sqrt\epsilon\). The regular contribution in the same units is bounded by \(16(1+10^{-12})(110+6300\epsilon)\epsilon^2\). The directed direct lower bound, with orientation chosen positive, exceeds \(.09814\sqrt\epsilon\).

## Complete material feedback and inverse

Let \(g\) be the additional unit material column. The curvature term \(+\gamma''/\sqrt W\) in the unintegrated density gives \(-\gamma'\phi_\tau/\sqrt W\) on integrating by parts. The remaining multiplication term is accounted for in the [weak metric column](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md). In the active region \(\chi=1\), so its value coefficient is
\[
 -\gamma'J(pC-aM)-2\gamma w^2J(X_1+C+2Kv)
   +N\big[\gamma(1-6v/W)+2\gamma(1+1/C)-\gamma'p/(w^2 C)\big],
\]
where \(X_1=H_{ss}(v)-1,\ J=W^{-3/2},\ N=w^2FJ\). The angular test is zero. The boxes above, \(J<2.1,\ |X_1|<8.3,\ |v|<5,\ |N|<.79\), give absolute coefficients below \(1.3\epsilon,0,52\epsilon\). Integration over less than \(8\epsilon\) in time, with angular mass one, yields \(\|g\|<200\epsilon^{3/2}<8.272\,10^{-23}\). The compact support has no polar or gauge row, and no \(\gamma''\) contribution is estimated in the strong norm here.

The exact bounded row \(\ell\) acts also on the two solved physical coordinates. After the endpoint cancellation above, the real body of each foot is covered by the R609 bounds (8)–(10) at order 354. Per unit field \(H^1\) the factor before terminal readout is at most 438.398579; for the unscaled metric amplitude it is at most 285.110024, including the full moving-root integrable singularity. Multiply by \(1.00001\cdot1.003568743\) and by \(1.005902\) for the final analytic label. Converting the two pointwise foot estimates to the mean in cycles costs at most \(2/(2\pi)\) in the actual uniform southern label. The amplitude input is \(16\dot\eta\); the frozen \(\kappa\) has zero direct geometric row. In particular \(\|\ell\|<600\) in the R608 product norm. This uses the exact labels and extends by density to every meridional \(H^1\) field.

Write \(K_0=4094536292\). The R608 estimate \(\|J_e^{-1}\|<K_0\) bounds the entire correction, including both polar maps, both physical parameters and both gauges:
\[
 |\ell J_e^{-1}g|<600K_0\,200\epsilon^{3/2}<.027276\sqrt\epsilon .
\]
The Schur entry \(d-\ell J_e^{-1}g\) therefore exceeds \(5.27\,10^{-10}\) after orienting the control. For a unit mixed right side its control solution has size at most \((1+600K_0)/(5.27\,10^{-10})\). Its material component has norm at most \(K_0(1+\|g\||\delta b|)\). Their sum is below the announced full inverse bound. No eigenmode or complementary radial function is dropped.

For a finite control \(b\) the new log radius is \(\log w+b\gamma\), so \(u\) changes by \(b\gamma'\) and \(k\) by \(-b\gamma''\). In particular \(|b|\le\epsilon/64\) preserves the negative sign everywhere on the support and adds no turning circle. The strong radial costs per unit control include \(\|\gamma''\|_\infty\le32\), \(\|\gamma'''\|_\infty<3000/\epsilon\) and \(\|\gamma^{(4)}\|_\infty<600000/\epsilon^2\). For the latter two, the normalized mollifier has \(\|m\|_\infty<90,\|m'\|_\infty<17000\); the two endpoint translates in \(\beta'\) have disjoint supports. Rescaling the control column by \(1/\sqrt\epsilon\) enlarges these costs by \(2^{27}\). The small allowed physical control and the large inverse are relevant to any subsequent nonlinear construction.

[Exact-decimal scalar reduction](../notes/2026-12-08-e68bc6c3-R613-root-localized-phase-control.mjs)
