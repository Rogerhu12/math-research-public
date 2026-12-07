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
