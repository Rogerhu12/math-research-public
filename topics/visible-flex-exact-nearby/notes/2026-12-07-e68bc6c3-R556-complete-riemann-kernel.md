# The full Riemann function of the nonlinear four-mode meridian

Let \(G\) be the retarded kernel, with respect to ordinary optical \(ds\,dx\), for the complete R556 wave in its R561 coordinates. At every pair of interior material points, including the one-sided wavefront traces,
\[
 \sqrt{z(s,x)z(t,y)}\,|G(s,x;t,y)|<62,\qquad z=\sqrt{-k}.
\]
This estimate includes the zero, positive and negative intermediate angular modes. It estimates an optical point impulse and does not take a physical conormal trace at a root.

Use the three signed densities \(T_+,T_-,T_0\) in the [full impulse identity](2026-12-07-e68bc6c3-R540-complete-riemann-kernel.md). The column sum in \(L^1\), beyond \(|(\log z)'|/2\), is bounded by the maximum of zero and
\[
 (|g|+z|l|)/2+2.74e^{.015657}z,\qquad
 g/2+e^{.385036}[2z+3w^2|F|/(Wz)]/(2.74 B),
\]
where \(B=-C,\ g=-u+2p(z^2-w^2F/W)/(w^2B)\), \(p=v_\tau,\ l=2(v_\theta-Mp/B)/(w\sqrt W)\). Indeed the R561 true signed \(QJ\) costs .006055 and .256965 bound the corresponding exponential rates, including the common drift since \(\partial_\theta(Qc_\pm)=\partial_\theta(Qc_0)\). The two larger exponents displayed here allow the original closed angular boxes to be reused.

On the fixed trimmed material interval the old 2952-cell calculation covers the unperturbed reference, including the zero increments in each of its interval hulls. Its integrated columns total less than \(1.882200054+.765534753\). Compare the actual R556 fields at the same material time. The full angular field-difference bounds in the [directional calculation](2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md), including the shell when present, give \(|\Delta g|<.0011\). For the two pieces of the \(l\) difference use \(|l|<23,\ |\Delta l|<.00024\): insert \(|\Delta p|<6.23\,10^{-7},|\Delta v_\theta|<3.72\,10^{-8},|\Delta B|<1.3\,10^{-6},|\Delta M|<5.81\,10^{-6},|\Delta W|<3.43\,10^{-6},|\Delta\log w|<8\,10^{-10}\) into the displayed quotient, with \(B>.385,W>.627,w>.992\). The fixed-time radial change satisfies \(|\Delta k|<3.281\,10^{-6}\), since the amplitude change is below \(3\,10^{-8}\) and \(|x d''|\le3.25\,10^{-6}\). Thus \(\int|\Delta z|<3.281\,10^{-6}(5.156)\), using the true two half integrals of \(1/z\) from R556. The actual residual has \(|F|<.00061\) everywhere as in the R556 projected impulse enclosure. Charge its *entire* \(1/z\) term in the second column. The integrated changes of the first and second columns are below .001288 and .063306 respectively. Use their sum as an upper bound on the change of their positive maximum. The extra actual root portions have length below .000102 on each side. There \(z<.05,\ |g|<13.2\) by the aligned root metric and scalar bounds. Their regular contribution is below .001521; their integrable residual term has already been charged. In total the regular exponent is below 2.715.

It remains to bound the singular variation for every subinterval. In inward orientation let \(V_e=\int[-(\log z)']_+\). The original physical [critical-impulse receipt](2026-12-07-e68bc6c3-R547-critical-l2-propagation-receipt.json) integrates the negative part of \((\log(-k))'\) and gives 1.867241 and .695801. Its monotone-cell logarithmic differences use the unperturbed actual metric. Both true current roots are monotone throughout their shifted germ neighborhoods. On the remainder the [actual log-curvature comparison](2026-12-07-e68bc6c3-R556-critical-log-curvature-receipt.json) costs at most .000080 and .004401. Thus \(V_S<.933661,\ V_N<.3501011\), with the factor \(1/2\) for \(z=\sqrt{-k}\). The two switch cuts in these estimates are the same material latitude. On a same-side interval,
\[
 \sqrt{z(t)z(s)}\exp\left({1\over2}\int_t^s|(\log z)'|\right)
 \le z_{\max}e^{V_e}.
\]
Across the switch it is at most \(z_{\rm switch}e^{V_S+V_N}\) by applying the identity separately in the two inward coordinates. The actual .92 curvature bound gives \(z_{\max}<.96\), and the current switch receipt gives \(z_{\rm switch}<.396\). Their maximum is below 2.442052.

The initial momentum impulse for \(Y=\sqrt{z/(wW)}\,y\) gives total three-density mass 2. The physical displacement on a material slice is bounded by half its total variation on the cover. The amplitude ratio on the same slice is below \(\sqrt{7.04/.627}\); the material \(z,w\) are constant on that slice. The characteristic cone has width smaller than the period, so only one lift contributes. Combining these facts as in the full impulse identity gives the kernel bound \(\tfrac12(2.442052)\sqrt{7.04/.627}\exp(2.715)<62\). It may be used between arbitrary angular multipliers in the full retarded identity. A frequency cutoff additionally needs estimates for those multipliers.

[Current complete energy arrows](2026-12-07-e68bc6c3-R556-complete-arrow.md) · [Actual physical impulse data](2026-12-07-e68bc6c3-R556-critical-momentum.md) · [Calculator](2026-12-07-e68bc6c3-R556-complete-riemann-kernel.mjs)


## Restriction of both reference waves to all material latitudes

Use period \(2\pi/3\) in \(x\). At fixed material time write the optical graph \(s=\sigma(x)\). Put \(r_\pm=\partial_\theta(x\pm s)/Q\). These two positive densities lie between \(1/1.89\) and \(1/.59\), by the actual [single-foot continuation](2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md). Thus \(|\sigma'|<.525\). Along either characteristic the optical time increment per unit material time is \(z\) times the other density. Both \(s\) and \(S-s\) lie between these two multiples of the corresponding inward integral of \(z\). For \(d=\min(\inf \sigma,S-\sup\sigma)\), \(s_0=(\inf\sigma+\sup\sigma)/2\) and \(D=\|\sigma-s_0\|_\infty\), this gives \(D/d\le(1.89/.59-1)/2<1.102\).

At the time \(S/2\), normalize each pair of real cosecant waves by the Euclidean data \((Y,Y_s/\lambda_n)\), \(\lambda_n^2=n^2+5\omega^2/36,\ n=3j\). Sonin's identity on either half gives \(|Y|^2+|Y_s|^2/(n^2+V_0)\le1\) for every unit input in this pair, including \(n=0\). Write \(Y_s=\partial_x F+G\) on the flat slice \(s_0\) by the multipliers \(-in/(n^2+V_0)\) and \(V_0/(n^2+V_0)\) applied to \(Y_s\). For a unit vector of Fourier data, \(\|Y\|_2^2+\|F\|_2^2+\|G\|_2^2/V_0(s_0)\le1\). D'Alembert's formula evaluated on the graph involves \(Y+F\) and \(Y-F\) composed with \(x\mapsto x\pm(\sigma(x)-s_0)\). Their summed contribution is bounded by \(\sqrt{(\|Y\|^2+\|F\|^2)/(1-.525)}\) by the parallelogram identity. The primitive of \(G\) costs at most \(D\|G\|_2\) by positive convolution. Throughout this propagation \(V_0\le V_{\max}=5\pi^2/(144d^2)\). The inhomogeneous flat-wave formula with source \(-V_0Y\) costs at most \(D^2 V_{\max}/2\) in either time direction using the Sonin bound on each constant-time source. The two parts of the output have disjoint spatial support according to the sign of \(\sigma-s_0\). Consequently the operator \(B_\tau\) evaluating the full two-component reference data on this graph has
\[
 \|B_\tau\|_{\ell^2\oplus\ell^2\to L^2(dx)}
 \le \sqrt{(1-.525)^{-1}+D^2V_{\max}}+D^2V_{\max}/\sqrt2<1.89 .
\]
Here and below use normalized circle measure for both sides of Fourier transformations.

For two ordered material latitudes the retarded reference kernel may be factored mode by mode using the unrestricted signed-time wave propagator. In fact two causally related points have the same temporal order in \(s\) and material time, since both gradients are future timelike in the open band. The signed propagator vanishes on the remaining spacelike region by finite propagation speed, also after spatial periodization. Thus its factorization between the two material latitudes is \(B_{\tau_2}{\cal J}\lambda^{-1}B_{\tau_1}^*\), with the fixed skew Wronskian matrix \({\cal J}\). Measure factors from a potential insertion are specified below. Keeping only internal reference frequencies \(|j|\ge K\) costs at most \(1.89^2/\lambda_{3K}\). The factorization itself includes the zero frequency.

## Frequency separation on a curved material latitude

Use \(u=3(x+s)\), \(g_\tau(u)=3(x-s)\). It is the partial north-to-north foot map with its leg change on this material latitude, up to real translations. Before the true conjugating correction, the same map \(g^0_\tau\) in the finite \(H_0\) coordinates satisfies \(\| (g^0_\tau)'\|_{.038}<2.883\). Indeed the [R561](../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) estimate for the two successive legs uses integrals of positive and negative parts. The shorter legs have the same bounds and the intermediate density cancels. The physical two-leg bound is 2.174251, the derivative of \(H_0\) is between .86 and 1.14 in modulus on the needed input and output strips, and \(3.765903(.038/.86)<.185\) keeps the legs in their material tube. Its real derivative exceeds \((.8896/1.0881)(.7415/1.115)\exp(-.263020)>.4179\). The quantity \(b_-\) obtained from \(r_-\) by omitting the final derivative of \(h\) is bounded in this same strip by \(1.14\exp(.318646)/.723233<2.168\). On the real line \(.6170<b_-<1.898\). These estimates also apply at every intermediate time along a foot launched from the same end. The change of coordinate at the opposite end is a real translation in the true labels.

The R561 second schedule gives \(|h'-1|<.03886\) on the .005139 strip. On \(|\Im u|\le\eta=.0008\), the inverse input has imaginary part at most \(\delta=\eta/(1-.03886)\); \(2.883\delta<.005139\) keeps the other argument in range. Apply Cauchy on width .038 before composing \(g_\tau=h\circ g^0_\tau\circ h^{-1}\), with real shifts when present. The finite derivative changes by at most \(2.883\delta/(.038-\delta)\) from its value at the real part of its argument. The derivative ratio of the two \(h\) factors differs from 1 by at most \(2(.03886)/(1-.03886)\). These estimates give \(\Re g_\tau'>.31,\ |g_\tau'|<3.12\). In the same calculation the change in \(b_-\) is at most \(2.168\delta/(.038-\delta)\). Multiplying by the final \(h'\) gives \(\Re r_->.5425,\ |\Im r_-|<.1244\). Integrating \(zr_-\) on each portion of the fixed \(u\) characteristic therefore gives
\[
 |\Im s|<.230\min(\Re s,S-\Re s).
\]
This estimate retains the vanishing of the complex optical ordinate at both roots.

For a complex time \(s=\sigma+iv\) continue a Sonin-normalized reference pair vertically. In the state \((Y,Y_s/\sqrt{n^2+V_0(\sigma)})\) the matrix norm on the segment is at most \(\sqrt{n^2+V_0(\sigma)}\), since \(|\sin(\omega(\sigma+iv))|\ge \sin(\omega\sigma)\). Thus its value row has norm at most \(1.145\exp(|n v|)\), also for \(n=0\). Write \(L(\tau,u)=z r_- U\). The volume measure is \(ds\,dx=z r_-d\tau\,du/3\): along the plus leg \(x+s\) is fixed and \(s_\tau=zr_-\). For a matrix entry from \(|j|\ge J\) to \(|k|\le K<J\), translate the normalized \(u\) contour by \(i\,\operatorname{sgn}(j)\eta\), or the opposite sign with the conjugate Fourier convention. For an adjoint value row continue its real reference coefficients without conjugating the complex argument. The difference between \(|\Im(3x)|\) and \(|\Im(3s)|\) is the smaller of \(\eta,|\Im g_\tau|\), and their sum is the larger. Hence the entire entry, in the two normalized phase components, costs at most
\[
 (1.145)^2 \|L(\tau,\cdot)\|_\eta
             \exp\{-\eta(.31|j|-3.12|k|)\}.
\]
Sum the squares of the two geometric tails in \(j\) and in \(K-|k|\) to obtain an operator bound
\[
 2000\|L(\tau,\cdot)\|_\eta\,\exp\{- .0008(.31J-3.12K)\}.
\]
Indeed \(2(1.145)^2/\sqrt{(1-e^{-2\eta(.31)})(1-e^{-2\eta(3.12)})}<2000\). Each matrix entry is the integral of rank-one pairs, for which the same bound holds in Hilbert–Schmidt norm. The real self-adjoint insertion gives the reverse block as well. This applies at every material time where the displayed analytic density norm is finite; integrating it requires the meridional size of that density, with the two turning singularities removed. No smoothness across a meridional knot is required for the contour shift. At \(J=2^{26}\), \(K=\lfloor J/16\rfloor\), the exponential factor is below \(10^{-2680}\).


### The radial potential on the phase-locked \(P_3\) solution

Put \(t\) equal to inward material distance from each true turning circle, \(q=-k=t\mu\), \(z=\sqrt q\) and \(A(t)=\int_0^t z\). The complete radial term \(V_r=-z''/(2z^3)+3(z')^2/(4z^4)\) satisfies
\[
 \int_0^{.780} z\,\left|V_r-\frac5{36 A(t)^2}\right|dt
 <\begin{cases}113.535&\text{south},\\1082.939&\text{north}.\end{cases}
\]
Both bounds hold for the R556 parameter box \(|x|\le3.25001\,10^{-6}\), \(|\delta\eta|\le1.3351\,10^{-10}\) and the actual moving roots. The northern subtotal on the radius group ending at \(t=.040\) is below \(362.045\). The density factors \(r_\pm\), the change from \(A\) to the true optical distance and the field-dependent lower-order terms enter separately.

For \(0\le t\le t_0=.0008\), write \(y=\sqrt\mu,\ l=y'/y,\ T=A/(t^{3/2}y)\) and \(C_2=\sup|y''|/\inf y\). Taylor expansion about the upper integration endpoint gives
\[
 \left|\frac32T-1+\frac25tl\right|\le \frac4{35}t^2 C_2 .
\]
With \(d=\tfrac25\sup|l|+\tfrac4{35}t_0 C_2\), expansion of \((3T/2)^{-2}\) cancels both negative powers in
\[
 -\frac{q''}{4q}+\frac5{16}\Big(\frac{q'}q\Big)^2
 =\frac5{16t^2}+\frac{l}{4t}-\frac{l'}2+\frac{l^2}4 .
\]
The remaining integral is at most
\[
 \frac{2\sqrt{t_0}}{\inf y}
 \left[\frac{\sup|l'|}{2}+\frac{\sup l^2}{4}
 +\frac5{16}\left(\frac{8C_2}{35}+\frac{3d^2}{(1-t_0d)^4}\right)\right].
\]
The directed aligned metric gives values below .165071 and 7.350847. Outside this interval the checker propagates a two-sided enclosure for \(A\) and integrates the absolute difference on 41068 and 60102 closed leaves. It differentiates the real spline charts through the cubic coefficient of \(u\), including the smoothed northern control. For the logistic step with \(0<y\le1/64\), use \(s=1/y\ge64\), \(p\le e^{64/63-s}\) and the monotonicity of \(s^m e^{-s}\) for \(m\le6\) to bound \(|p'''|/6<10^{-15}\). Reflection covers the other edge. At the exponential bump edge \(|t|\ge.995\), the fourth derivative is bounded by differentiating \(e^{1-h},\,h=(1-t^2)^{-1}\), and using the same monotonicity with \(h\ge100\) through degree eight. The normalized bump derivative jet used for \(u\) is below \(10^{-17}\) there. The compact amplitude repair at material offset .02732 lies outside the negative band. The standalone checker [radial optical potential](2026-12-07-e68bc6c3-R556-radial-optical-potential.mjs) uses the frozen metric and the directed physical-root receipt.


### The full real potential on both moving endpoint collars

For the same \(P_3\) solution,
\[
 \int_0^{.0008}\sup_x |\ell U|\,dt<8.474\quad(S),\qquad
 \int_0^{.0008}\sup_x |\ell U|\,dt<11.032\quad(N).
\]
Here \(\ell=2z r_+r_-/(r_++r_-)\) is the true label volume on a material slice. These estimates include all material angles, the actual change of label and the cosecant comparison.

Use inward time, \(D_0=\partial_t+\varepsilon c_0\partial_\theta\), \(h=\varepsilon H,\ g=\varepsilon(2p\det B/(CW)-u)\). Put \(P=\tfrac12\log(z/(wW))\), \(L=(P_{\theta\theta}+P_\theta^2-P_\theta Q_\theta/Q)/Q^2\), \(V=w^3W V_f/Q\). In arbitrary compatible labels, the full potential \(\mathscr V=V_0+U\) satisfies
\[
 z^2 r_+r_-\,\mathscr V
 =-\tfrac12\Gamma'+\tfrac14\Gamma^2-\tfrac12h\Gamma
   -\tfrac12 D_0g-\tfrac14g^2-\tfrac12hg+z^2L+V,\qquad
 \Gamma=\tfrac1{2t}+l .
\]
Indeed conjugation by \(e^P\) differentiates \(D_0P=(\Gamma+g)/2\), with first-derivative coefficient \(h-\Gamma\) in material time. The angular divergence supplies \(z^2L\). This expression accounts for the complete scalar and metric at the moving collars.

First transport the same physical curvature label at each end along both feet. In these temporary coordinates \(r_\pm(0)=1/\bar Q\), \(R=(r_++r_-)/2,\ B=(r_+-r_-)/2\) and \(D_0 s=zR\). The conservation equations give \(D_0 R=-hR\pm(z/Q) B_\theta\) and the corresponding equation for \(B\) with \(R_\theta\). Write \(H_0=\sup |h|,\ H_1=\sup|h_\theta|\). Along either foot, the intermediate Jacobian bounded by \((Q_{\max}/Q_{\min})e^{2H_0t_0}\) gives
\[
 |D_0\log(R\sqrt\mu)-(l-h)|\le e\,t^{3/2},\qquad
 |B/R|\le d_B t^{5/2},\quad
 e=\frac{\sqrt{\mu_{\max}}H_1Q_{\max}e^{2H_0t_0}}{Q_{\min}^2},\
 d_B=\tfrac25 e\,e^{3H_0t_0}.
\]
For \(Y=R\sqrt\mu\) one has \(Y_{\max}/Y_{\min}\le K=(\sqrt{\mu_{\max}/\mu_{\min}})e^{2H_0t_0}\). Put \(b_1=\sup|l|+H_0\) and \(b_2=\sup|l'|+\sup|D_0 h|+b_1(b_1+et_0^{3/2})\). Integrate \(D_0 Y=(l-h)Y+O(Y e t^{3/2})\), differentiating only the displayed first term. The resulting moment satisfies
\[
 d=\frac{3s}{2t^{3/2}Y}-1,\qquad
 |d+\tfrac25 t(l-h)|\le d_2t^2,\quad
 d_2=\tfrac4{35}K b_2+\tfrac25K e\sqrt{t_0}.
\]
Thus the \(5/(16t^2)+(l-h)/(4t)\) from the real physical potential cancels the first two Taylor terms of \(5(1-B^2/R^2)(1+d)^{-2}/(16t^2)\). With \(d_1=2b_1/5+t_0d_2\), the residual in this subtraction is at most
\[
 \tfrac5{16}
 \left(2d_2+\frac{3d_1^2}{(1-t_0d_1)^4}
       +\frac{d_B^2t_0^3}{(1-t_0d_1)^2}\right).
\]
The remaining bounded terms are \( -l'/2+l^2/4-hl/2-(D_0g)/2-g^2/4-hg/2+z^2L+V\).

Let \(a\) be the true endpoint label in physical curvature coordinates, \(m\le a'\le M,\ |a''|\le B_2,\ |a'''|\le B_3\). Both radial null labels undergo this same change. Since \(|[a(x+s)-a(x-s)]/(2s)-a'(x)|\le B_3s^2/6\), the pole remaining from this change costs at most \(5(4MB_3/3+B_2^2)/(36m^4)\). The regular difference between the pole and the full cosecant costs at most \(5(3/|\alpha|)^2/36\) on this short collar. Multiply these two costs by \(\int_0^{t_0} z M R_{\max}\,dt\). Multiply the previous finite material numerator by \(\int_0^{t_0}M R_{\max}/(z m^2R_{\min}^2)\,dt\). Derivatives two and three from the R561 table in normalized angle receive physical factors \(3,9\).

The [actual field observer](r508_physical_material_integral/nonlinear_optical_root_mass.py) uses the verified physical meta/jets and the aligned metric of the preceding calculation. It covers each closed angle cell on each original polynomial piece. Differentiating the actual four projected scalar equations solves for the third material derivative of the total low scalar increment using the positive mass \(-C/W^{3/2}\); the physical \(L^\infty/L^2\) cost in \(E_3\) is \(\sqrt 7\). This is valid on either side of every material knot. Smooth terms of the fixed auxiliary column use the actual \(+q_3\) anchoring. Its raw profile has \(|Z|\le2,\ |Z_\tau|<10^4\): the two root clocks have both cutoffs equal to one, the positive harmonic time convolution preserves the full-grid affine slope bound \(1.118255\), and its normalization is below 2. The program tests the entire normalized frozen column derivative against \(10^6\).

| Direction | \(\sup|H|\) | \(\sup|H_\theta|\) | \(\sup|D_0 H|\) | \(\sup|g|\) | \(\sup|D_0 g|\) | Curvature term | Label and cosecant |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| South | .009282 | .188752 | 5.505 | .119864 | 95.124 | 2.389210 | 6.084562 |
| North | .024094 | .084521 | 1.769 | .394009 | 7.745 | 10.643271 | .387733 |

These two real collar integrals and the radial-only full-band integrals above are separate contributions with overlapping domains. An estimate for the entire material band must use a single partition.


### Integrable full potential on real slices and on complex angular strips

At this same nonlinear four-mode rotation root write \(A=\int\sup_x|\ell U|\,d\tau\). The two complete halves give \(A_S<582.415,\ A_N<1265.427,\ A<1847.842\). In the fixed characteristic coordinate \(u=3(x+s)\), put \(\mathcal L=z r_- U\). The estimate on the complex strip is
\[
 \int\sup_{|\Im u|\le .00016}|\mathcal L|\,d\tau < 10^{41}.
\]
Both statements include the material time seams. The background poles of the full cosecant potential have been subtracted at both turning circles.

For the exterior put \(R=(r_++r_-)/2,\ A_e(t)=\int_0^t z\), and use the material numerator in the preceding section. The pure radial difference on each of its nine groups is multiplied by the maximum of \(1/R\) over the intersecting exterior elements. In the signed material clock the remaining field numerator is
\[
 -Hq_\tau/(4q)-(D_0g)/2-g^2/4-Hg/2+qL+V,\qquad q=-k .
\]
Its per-element contribution is the absolute supremum times \(d\tau/(zR)\). The curvature labels propagated from the chosen end have \(e^{-d}/\bar Q\le r_{\Phi,\pm},s_\Phi/A_e\le e^d/\bar Q\), with the same bounds on both sides of each quantity. Here \(d\) bounds each partial log-density along either leg. The observer uses the smaller of the accumulated integral of \(\sup|H|\) and the directed R561 rate .256966. For a true endpoint label \(a\) in the curvature coordinate, with the real physical derivative bounds \(m,M,B,C\), put
\[
 e_a=\min\{(M/m)^2-1,\ (4MC/3+B^2)s_\Phi^2/m^2,\ 4MBs_\Phi/m^2\}.
\]
Writing the secant slope as the average of \(a'\) gives \(|a'_+a'_- /\operatorname{sec}(a)^2-1|\le e_a\) by the mean value and Taylor bounds. Thus the geometric numerator contributes at most \(5z(e^{4d}(1+e_a)-1)/(36RA_e^2)\). The opposite-end optical distance is at least .098 on the south half and .23 on the north, using both material action lower bounds and \(r_\pm>1/1.89\). This bounds the remaining one-pole versus cosecant difference. When the inward optical distance is at most \(S/2\), the latter difference is bounded by \(5(3/|\alpha|)^2/36\). The switching latitude is 5.45117 in the physical clock.

| Half | Exterior closed elements | Inner full | Exterior weighted radial | Field | Geometric | Regular |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| South | 2750 | 8.473771 | 199.392019 | 24.786253 | 335.923091 | 13.839406 |
| North | 3042 | 11.031004 | 1171.352359 | 4.101002 | 78.210935 | .731171 |

The [exterior metric generator](2026-12-07-e68bc6c3-R556-exterior-metric-slices.mjs) verifies the signed physical metric input and retains the perturbed \(q_\tau\). The [field observer](r508_physical_material_integral/nonlinear_optical_exterior_mass.py) covers 512 closed angular cells on each element. It integrates the balanced central polynomial with both actual bubble powers. The third time derivative of the low increment costs below 24.425 south and 10.496 north by the four projected equations. The raw signed physical \(q_\tau\) in the displayed numerator is distinct from the error bound for the scalar velocity. The domain of the two root estimates overlaps the outer partition at every admissible moving root. Summing before decimal rounding gives the combined bound above.

For the analytic estimate it suffices to use very coarse complex bounds. The .0008 characteristic strip above maps into \(|\Im y|<.004\) by the .060 estimate of R561. In particular \(|W|>.64,\ |B_{\theta\theta}|>.45\). Each original cosine coefficient of all six acceleration powers, the left value and velocity, and the two bubble coefficients has modulus below 3.254 in every panel intersecting \([4.66,6.24]\). The minimum panel length there exceeds .00000104. The observer checks these against the verified physical input. For time derivatives through three the formulas in its field evaluation therefore cost at most \(10^9\) per mode (the derivative of the quintic uses one inverse panel length). On the material strip of width .02, summing the 97 cosines costs at most \(97e^{96(.02)}\). A physical-angle disk of radius .001 maps inside the .02 material strip because \(|\partial_\theta y|<8\) there. Cauchy bounds up to three angular derivatives by \(3!/.001^3\) together. The low increment has physical degree nine and its third time derivative costs less than 25 on the real line, also on the root collars. Consequently \(K=10^{24}\) bounds all the field derivatives used here.

The formula for the field numerator now gives \( |\mathcal L|<10^{175}t^{-5/2}\) on width .0008, where \(t\) is the distance to the nearer material turn. In detail \(1/w<1.02,\ |u_{\rm metric}|<1.1\), the Hessian entries and their first derivatives have size at most \(100K\), and \(W\) and its derivatives through the needed angular second order have size at most \(100K^2\). Thus \(|H|,|g|<10^8 K^3,\ |D_0 g|<10^{13}K^6,\ |qL|+|V|<10^{11}K^6\). The aligned root data and the exterior metric give \(q>.0017t,\ z<6\sqrt t,\ |q'|<22,\ |q''|<36000\). The root inequalities for \(\Re r_-\) and \(g_\tau'=r_-/r_+\) give \(|r_+|>.17,\ |r_-|<3\) and \(\min(\Re s,S-\Re s)>.014t^{3/2}\). Substitution in the two radial derivative terms and the full cosecant gives the asserted bound including the pole.

On the real axis the two positive summands in the preceding inner proof have pointwise envelopes proportional to \(t^{-1/2}\) and \(t^{1/2}\). Their integral prices give \(|\mathcal L|\le5000t^{-1/2}\) there, since \(|\mathcal L/(\ell U)|=(1+r_-/r_+)/2<2.11\). Apply three lines on each half-strip with interpolation fraction \(1/5\). The root exponent becomes \(9/10\), giving a finite integral through the two genuine turns. On the exterior use Hölder on the two boundary norms, with real integral below \(2.11A\) and complex boundary price \(10^{175}(.00079999)^{-5/2}\) over length less than 1.56. This yields the claimed \(10^{41}\). The matrix-entry contour estimate above therefore applies after time integration with prefactor \(10000\cdot 10^{41}\) and exponent \(-.00016(.31J-3.12K_0)\) for any frequency thresholds \(J>K_0\).
