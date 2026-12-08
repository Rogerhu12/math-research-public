# A single physical height history for the 355-mode meridional cut

Use the Cauchy-matched R596 field and compact type-fixed body of [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md). Let \(\Pi\) retain the original material modes \(|j|\le354\), where \(X=3\theta\). The causal reduction below uses the **physical height \(\Pi Y(\tau,\theta)\)** throughout the negative band. In the reflection-even sector there are 355 real height functions. The independent conormal is retained in the initial data and reconstructed in propagation.

**A short-time physical impulse.** Let \(T_{12}(t,t_0)\) be the height produced by zero height and physical momentum \(p_0\) at \(t_0\). In either time order on the same half, including its true turn,
\[
 \|T_{12}(t,t_0)\|_{L^2_\theta\to L^2_\theta}<
 L_e |t-t_0|\quad(t\ne t_0),\qquad L_S=144.363,\quad L_N=47.351 .
 \tag{1}
\]
Use the [matched primitive energy including the mean](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md). Orient time inward and keep its original drift label \(x\) based at the root. Put \(J=\partial_x\Xi\), \(\alpha=a/J,\ a=W^{3/2}/(-C)\), and \(\ell=Jp\circ\Xi\). Lift the initial impulse for the *whole* interval by the state \((0,\ell_L)\), with \(\ell_L=J(t_0)p_0\circ\Xi(t_0)\) independent of time. The exact state minus this lift has zero initial data. Its height equation has the additional source \(\alpha\ell_L\). Its momentum, primitive and independent mean equations are unchanged: the lift has zero height, and its transported density has zero time derivative. In particular even a constant input needs no separate terminal estimate. The inhomogeneous primitive energy gain on every inward subinterval is at most \(6.646967/2.180195\) in south/north order. The norm of the added source at time \(r\) is at most
\[
 \|\sqrt{\alpha(r)}\ell_L\|_{L^2_x}
 \le\sqrt{\sup a(r)J(t_0)/J(r)}\,\|p_0\|_2.
\]
The ratio equals \(w(r)W(r)\exp(-\int_{t_0}^r\mathcal H)/Q(t_0)\) along the drift. It is below \(1.726(4.426)(1.976)(1.292)\), using the signed density bound and the [actual reciprocal-density maximum](2026-12-08-e68bc6c3-R606-reference-curvature-and-foot-energy.md). At the test time the lift still has zero height; \(\|Y(t)\|_2\le\sqrt{\sup a(t)}E_0(t)\), with \(a(t)\le4.426^{3/2}/.385\). These estimates give (1) without a momentum switch or any frequency truncation. The original physical Wronskian gives \(T_{12}(t,t_0)^*=-T_{12}(t_0,t)\). Smooth data and the one-sided limit give the two endpoints.

**Regular finite-rank splitting.** In the notation and sign convention of the [density equations](2026-12-08-e68bc6c3-R596-material-density-reflections.md), \(Y=sU,\ s=\sqrt{wW}\), \(\phi_\theta=r=Q/q,\ q=\langle Q\rangle_\theta\), \(z=\sqrt{-k}\). Define on the full negative interval
\[
 V_*={Q\over s^2}(m_0+f^2),\qquad \mathcal L_*=\mathcal L-V_*\Pi .
 \tag{2}
\]
This is regular through both turns. Indeed \(\mathcal L Y\) enters the \(P\) equation with multiplier \(qs/Q\), obtained by multiplying the original divergence equation by \(s\) and using \(d\theta/d\phi=q/Q\). Thus the homogeneous comparison replaces \(q(m_0+f^2)Y/s\) by \(q(m_0+f^2)(1-\Pi)Y/s\), while the entire \(\pm z f_\phi U\) term and both conservative transports are unchanged. With \(G_*\) the canonical propagator of (2), the exact wave with source \(b\) is the comparison wave with the same two initial data plus the causal integral of \(b-V_*\Pi Y\) through \(G_*\). Reading its physical height with \(\Pi\) gives a Volterra equation whose only interior feedback is this material head. For a dual propagator the transpose of \(V_*\Pi\) is \(\Pi V_*\). Equivalently one may separately propagate both original homogeneous body solutions by the right-hand identity, applying the true adjoint northern cap to its own initial data in the physical Wronskian. All cap output modes, the two exterior columns, gauges and rotation equation remain.

**The true root layers.** On each inward layer of length at most \(.00014000001\), the [moving metric receipt](2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json) bounds \(|k'|\) by \(20.573/2.288\). The real boxes in the density equations give \(Q/s^2<15.159\) and
\[
 |m_0+f^2|<2.1+300z^2+9|zz'| .
\]
For example, in the archived three-term expansion insert \(w\in[1/1.112,1.726]\), \(-C>.385,\ W>.627,\ |u|<.401,\ |v_\tau|/w<1.515,\ |v_\theta|/w<.515\), \(|S|<8.154,\ |M|<1.142,\ |C|<7.526,\ |F|<.00061\). The constant, \(z^2\) and \(|zz'|\) coefficients are below \(1.770,243.272,8.752\). Since \(z^2\le |t-t_e|\sup|k'|\), \(|zz'|\le\sup|k'|/2\), take \(\|V_*\|_\infty<1449/190\) respectively. The height feedback in reconstructing the comparison from the actual Green function has norm \(<.002051/.000089\) on \(L^\infty_t L^2_\theta\), by (1) integrated in time. The same estimate holds with the transposed ordering. More precisely its \(n\)-fold norm is bounded by \((L_e\|V_*\|_\infty d^2)^n/(2n)!\) on a layer of length \(d\), by convolution of the kernel \(L_e\|V_*\|_\infty t\). This prices the change of regular operators on the end layers without taking separate singular halfwave limits. The two original cap graphs are still independent boundary data.

**The central comparison.** On the trimmed middle use the density norm \(\max(\|R_+\|_2,\|R_-\|_2,\omega|C_0|)\), in the equidensity coordinate only for this estimate. Write \(B=C_0+I_\phi(R_+-R_-)\); then \(Y=sB/(2\sqrt z)\). The replaced mass sees
\[
 \|s^{-1}(1-\Pi)(sB)\|_{L^2_\phi}\le
 {\sqrt{r_{\max}}\over 3\cdot355}
 \left[{\|s_\theta\|_\infty\over s_{\min}}
 \left({1\over\omega}+{2\over3\sqrt{r_{\min}}}\right)
       +2{s_{\max}\over s_{\min}}\sqrt{r_{\max}}\right]\|X\| .
 \tag{3}
\]
This follows from the physical Fourier inequality applied to \(sB\) in \(\theta\), followed by \(d\phi=r\,d\theta\). The derivative of the zero-mean primitive is the difference of the densities with its mean removed; the orthogonal mean subtraction costs one. The independent conormal does not need projection. The broad real boxes alone yield \(r_{\max}<23.776,\ r_{\min}>1/3,\ s_{\min}>.7508,\ s_{\max}<2.764,\ |s_\theta|<16.055\), using \(W_\theta=-2(v_\tau M+v_\theta C)\). At \(\omega=3.5\), the factor in (3) is below .307 and the unrestricted \(B\) in the \(f_\phi\) term costs \(1/\omega+2/3\). The entire central generator integral after free transport therefore stays below 99 by the cited density table. Its ordered expansion through 400 terms has operator tail \(<1.2\,10^{-71}\). Every intermediate Fourier mode is allowed. The projected term \(\Pi Y\) now has exactly the angle and normalization of the continuous R606 Galerkin height. The quantitative joint inverse still requires its full feedback with both polar rows, the finite optical ports and the scalar bordering rows.


**The priced material cut and the time inverse.** The [physical-height multiplier consumer](r508_physical_material_integral/matched_physical_height_compression.py) on the original 2952 closed cells gives the following strict bounds at the common scalar weight 2.5:

| Half | Factor (3) | \(\int\|f_\phi\|_\infty/2\) | \(\int z/q\) | Compared generator integral |
|---|---:|---:|---:|---:|
| South | .04875855 | 6.28709148 | .67601600 | 16.19469266 |
| North | .02486388 | 5.46055689 | .29060694 | 10.25323507 |

The last column applies (3) to the \(m_0+f^2\) part and the unrestricted \(1/2.5+2/3\) to the \(f_\phi\) part. It includes the \(\langle R_++R_-\rangle\) equation and all free transports. Through 103 ordered insertions the total middle operator error is below \(1.42\,10^{-18}\). [Run 48046726903, artifact 16160284123](https://github.com/Rogerhu12/math-research-public/actions/runs/48046726903), JSON including LF SHA256 `65c048570705920fba438b69a9678848c4f9af5408631937c65d386acc9573f0`.

For zero initial data let \(G,G_*\) denote the physical retarded height responses of \(\mathcal L,\mathcal L_*\). With \(u=\Pi Y\), the remaining interior history equation has left member \((I+\Pi G_*V_*)u\). The resolvent identity gives the exact two-sided inverse \(I-\Pi G V_*\) on material head histories. In particular an approximate history with uniform residual \(\epsilon\) on one inward half has height error at most \((1+L_e\,|\tau_m-t_e|\int_{\rm half}\|V_*\|_\infty)\epsilon\). This posterior uses (1) and contains every intermediate angle. It does not invert a terminal boundary row.
