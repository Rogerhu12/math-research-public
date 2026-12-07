# High-frequency impulse on arbitrary material graphs of the full wave

Between any two interior material latitudes \(s,t\) of the R556 meridian let \(\mathcal G(t,s)\) be the actual optical retarded kernel, restricted to the two optical graphs, acting in normalized \(L^2(dx)\). An impulse \(F(x)dx\) on the source graph is prescribed in the weak optical equation. Let \(P_J\) project the *source graph's optical spatial Fourier coordinate* \(3x\) to \(|j|\ge J\). Write \(z_s=\sqrt{-k(s)}\). The following constants \(C\) satisfy
\[
 J\sqrt{z_s z_t}\,\|\mathcal G(t,s)P_J\|\ < C .
\]
Each row also applies to larger \(J\) using the same constant. The columns refer to the two halves containing the source and observation latitudes. Reciprocity gives the reversed columns when imposing the projection at the observation end. All intermediate modes, including zero, propagate in the actual four-mode background.

| Minimum \(J\) | SS | SN | NS | NN |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 730.259 | 230.751 | 239.524 | 75.686 |
| 3072 | 110.795 | 35.010 | 36.341 | 11.484 |
| 4096 | 32.051 | 10.128 | 10.513 | 3.322 |
| 6144 | 13.494 | 4.264 | 4.426 | 1.399 |
| 8192 | 10.352 | 3.271 | 3.396 | 1.073 |
| 16384 | 8.045 | 2.542 | 2.639 | .834 |
| 32768 | 7.418 | 2.344 | 2.433 | .769 |
| 65536 | 7.182 | 2.270 | 2.356 | .745 |

In particular this table applies to a genuine Green factor appearing *inside* a repeated interaction. If an adjacent multiplier acts after the available projection, its low output must also be included.

## Conormal conversion and the exact energy weights

Use the R574 definitions of \(f,Q,r_\pm\), and let \(r=(r_++r_-)/2\). On a material latitude \(x_\theta=Qr\). The optical equation uses \(Y=fy\), with \(y\) the material scalar. For an impulse on this graph the variational identity gives zero height and material conormal \(p=f x_\theta F(x(\theta))\). Indeed transforming the material gradient form to \(s,x\) gives exactly \(f^2(y_s^2-y_x^2)\), and the imposed linear functional is \(\int F fy\,dx\). The same conversion applies to the test wave, so a Wronskian at the common middle section measures \(\mathcal G(t,s)\). A change in orientation of an inward conormal changes only the sign of that Wronskian.

For \(A=Q/(wW)\), \(a=A^{-1}\), \(D=1/(QwW)\), there are two exact identities,
\[
 {f^2\over x_\theta D}={z\over r},\qquad
 a f^2 x_\theta=zr .
\]
Use the [two full half-interval gains and the middle Wronskian](2026-12-07-e68bc6c3-R556-critical-momentum.md). At any interior impulse \(z_t E_1(t)=\|\sqrt a\,p\|_2\) for the strong test. It therefore costs at most \(\sqrt{z_t/.80624}\,\|F_{\rm test}\|_2\). At the weak impulse \(z_s E_0(s)=(\|\varphi/\sqrt D\|_2^2+|\langle p\rangle|^2)^{1/2}\), where \(\partial_\theta\varphi=p-\langle p\rangle\). The additive primitive constant is free at the starting latitude, and subsequently evolves by the primitive equation in R547.

Take \(h=\partial_x^{-1}P_J F\), so \(\|h\|_2\le\|F\|_2/(3J)\). With \(I_\theta\) the mean-zero physical primitive choose
\[
 \varphi=fh(x)-I_\theta(f_\theta h(x)-\langle f_\theta h(x)\rangle),
 \qquad \langle p\rangle=-\langle f_\theta h(x)\rangle .
\]
The leading term costs at most \(\sqrt{1.38518 z_s}\|h\|_2\). Write \(Z=1.724\sqrt{16.012}>\sup D^{-1/2}\). Using \(|(\log W)_\theta/Q|<23\), the unweighted correction satisfies \(\|f_\theta h(x)\|_{L^2_\theta}\le C_1\sqrt{z_s}\|h\|_2\), \(C_1=11.5\sqrt{1.38518(7.61)/(.627)^{3/2}}\). The map \(p\mapsto(I_\theta(p-\langle p\rangle)/\sqrt D,\langle p\rangle)\) has norm at most \(\max(1,Z/3)=Z/3\), by Parseval. This proves the first row using
\[
 { .395062\over 3\sqrt{.80624}}\,
 G_0(\text{source})G_1(\text{test})\,[\sqrt{1.38518}+Z C_1/3].
\]
The gains \(G_0\) are \(6.646966,2.180194\) south and north, and \(G_1\) are \(6.088851,1.923981\). One may carry both physical states to the same middle section even for two points on one half: their Wronskian is conserved. Complex data follow by complex linear extension, with the conjugate test pairing.

## Isolating the actual low material output of the correction

Let \(X=3\theta\) and \(u=3x\). In the finite northern labels put \(v_0=g_\tau^0(u_0)\), \(w_0=(u_0+v_0)/2\), so \(u=[H(u_0)+H(v_0)]/2\) up to real translations. The [five-band bounds](2026-12-07-e68bc6c3-R566-five-current-angular-bands.md) give \(.552<(g_\tau^0)'<1.81\) on the real axis, and a derivative bound of 2.883 on the .038 strip. On \(|\Im u_0|\le.0069\) the real part of the derivative changes by at most \(2.883 q^2/(1-q^2)\), \(q=.0069/.038\), by the even Taylor coefficients. The resulting real-part bounds are .4537 and 1.9083. Thus the midpoint is univalent on this strip and its image contains \(|\Im w_0|\le.005\), by the two boundary heights, positivity of the real derivative and periodicity. Both finite ordinates there have the same sign and magnitudes at most .006879 and .006562, respectively. The true correction satisfies \(|H'-1|<.06821\) on width .00691, giving \(|\Im u|\ge.93179|\Im w_0|\).

The R561 finite launch bound \(3.426294/.86\) places the material Möbius ordinate in \(|\Im y|<.028\). The fixed Möbius parameter is .43; the inverse derivative on this strip costs at most \((1-.43^2)/(1-.43e^{.028})^2\). Hence \(|\Im X|<.074\). There \(|f|<1.36\sqrt z\). To check this last estimate, R496 encloses \(\Re W_b>.56890833\) throughout the entire material .045 strip. On .028 the R566 background jets give \(|p_b|<36,|v_{b,\theta}|<32\) by multiplying the real bounds 2.136 and 1.890 by \(e^{100(.028)}\). The actual low angular perturbations in \(v,p,v_\theta\) cost at most 2.5 times \(1.36\,10^{-8},6.7\,10^{-7},9(1.36\,10^{-8})\) on \(|\Im X|<.074\), by their physical degree nine. The radial ratio change is below \(8.1\,10^{-10}\). Expanding \(W=2v-(p^2+v_\theta^2)/w^2\) gives \(|W-W_b|<.00015\), also on the aligned subintervals. Combined with \(w>.992\) this verifies the stated price without angular derivatives of the evolving phase.

Between input \(|j|\ge J_0\) in \(h\) and output \(|m|\le K\) in material angle, the matrix of \(h\mapsto f_\theta h(x)\) has entries given by the \(w_0\) integral of
\(3(\partial_{w_0}f)\exp(iju-imX)\) in normalized measure. The factor three is from \(f_\theta dX=3df\). Shift onto the contour of height \(.005-1/J_0\) with the sign of \(j\). Cauchy on the remaining radius \(1/J_0\) bounds \(3|f_{w_0}|\le4.08J_0\sqrt z\). Summing the squares of the matrix entries includes both signs and the constant material output. With \(d=.93179(.005-1/J_0)\) it gives
\[
 \|P_{|m|\le K}^{\rm mat}(f_\theta h(x))\|_2
 \le \sqrt z\,\epsilon\|h\|_2,\qquad
 \epsilon=4.08J_0
 \sqrt{\frac{2(2K+1)}{1-e^{-2d}}}\,e^{-dJ_0+.074K}.
\]
The high material output has zero mean and primitive norm at most \(1/[3(K+1)]\). Replace \(Z C_1/3\) in the first-row formula by \(Z C_1/[3(K+1)]+(Z/3)\epsilon\). For the listed minimum cutoffs \(J_0>1\), the successive material \(K\)'s are \(11,37,122,226,695,1688,3715\). The same choice works for any \(J\ge J_0\), and the original primitive \(h\) still supplies \(1/(3J)\). All prices are evaluated by the [144-bit outward calculation](2026-12-07-e68bc6c3-R574-angular-mean-wave-prices.mjs).
