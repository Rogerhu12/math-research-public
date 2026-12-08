# The actual output differential on the unresolved low correction at R596

Let \(A\) be the Cauchy-matched R596 field. Write \(y\) for the remaining 47-mode meridian correction to its known center, including both parameter differences. Use \(Y=3.265\,10^{-12}\) for its material \(H^1\times\mathbb R^2\) norm, with metric coordinate \(16\,\delta\eta\). At this same field the difference between the compact type-fixed and raw differentials, applied to \(y\), has material dual norm below **\(1.230041\,10^{-17}\)** against all \(0\le j\le354\) tests. Its absolute pairings with the original full physical comparison waves \(q_1,q_3\) are below **\(2.761904\,10^{-17}\)** and **\(2.731940\,10^{-17}\)** before normalizing the waves. The polar and gauge contributions to this difference vanish.

## Angular integration at the actual anchor

Use positive shooting sign and put \(N=w^2F/W^{3/2}\). On the physical angular circle, write
\[
 X=-\frac{\chi y_\theta}{w^2C},\qquad
 Y_0=\frac{\chi u y_\tau}{w^2C}
       +\frac{\chi(1-\chi)C_\theta y_\theta}{w^2 C^2}.
\]
At the anchor the difference of the volume derivatives, before integration, is \(N(Y_0-\chi\delta C/C-\chi XC_\theta/C)+X N_\theta\). In the final term integrate against a test \(\phi\) around the entire angular circle. Since
\[
 \delta C=\frac{y_{\theta\theta}+u y_\tau}{w^2}
       +\left[-2g(C+1)+p g'/w^2\right]\delta\eta,\qquad p=v_\tau ,
\]
the terms multiplying \(y_{\theta\theta},u y_\tau,C_\theta y_\theta\) cancel. The final difference is exactly the action of \(N\) on
\[
 H\,y_\theta\phi_\theta+M\,\delta\eta\,\phi,\qquad
 H=\frac{\chi}{w^2 C},\quad M=2\chi g(1+C^{-1})-H p g' .
\]
The frozen curvature profile has the same derivative in the two conventions. The multiplier vanishes in neighborhoods of the two exterior cuts and the two gauges are unchanged. The formula extends by continuity to radially \(H^1\) meridian tests of any fixed finite angular degree. [Actual output flow](../results/R595-the-complete-nonlinear-output-flow-at-the-forty-seven-mode-root.md) · [Matched-anchor inclusion](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md)

## Norms in the compact cylinder

Use \(I=[4.29,7.11]\) and physical \(\theta\). The actual real denominator satisfies \(-C>.2431\). On the complex strip of width .07158 in \(3\theta\), \(-C\) has positive real part. The disk-to-half-plane derivative inequality on the real axis gives \(|(C^{-1})_\theta|\le6/(.07158\cdot.2431)\). The real Codazzi identity
\(C_\tau=M_{12,\theta}+u(B_{11}-C)-Kp\) gives \(|C_\tau|<327.631\), using the strip bound 2.815 for \(M_{12}\), the real-time bounds on the entries, \(p\) and curvature, and \(\partial_\theta=3\partial_{3\theta}\). The frozen metric control obeys \(|g|<1.235,\ |g'|<22.87,\ |g''|<2499.093w^2\) on this actual state. The last bound allows the log metric change in evaluating the original \(2499.092w_b^2\). Use \(|p_\tau|\le w^2(1+|B_{11}|)+|up|\) and \(|p_\theta|\le w^2|M_{12}|+|u v_\theta|\). Direct differentiation gives upper triples for \((|H|,|H_\tau|,|H_\theta|)\) and \((|M|,|M_\tau|,|M_\theta|)\) of \((5.087,6941.44,426.368)\) and \((326.860,549770,29344)\). [Real and complex compact coefficients](2026-12-08-e68bc6c3-R596-strong-compact-material-recovery.md) · [Metric control](2026-12-07-e68bc6c3-R539-true-newton-remainder.md)

The supremum of a degree-\(m\) angular derivative on the material annulus is at most \(E_m\|z\|_{H^1}\), where \(E_m=\sqrt{3.000003\,m(m+1)}\). Indeed the squared point evaluation norm of the individual radial amplitude is bounded by \(\coth(L\sqrt{1+9j^2})/\sqrt{1+9j^2}\), with \(L>10\); multiply by the Fourier derivative square and sum with the exact nonzero cosine mass \(1/2\). Also \(\|\nabla z_\theta\|_2\le3m\|z\|_{H^1}\).

For \(v=\|\phi\|_{H^1}\), \(a=\|\phi_\theta\|_\infty\), write \(U=\|y_{\rm field}\|_{H^1}\). Then \(\|y_\theta\phi_\theta\|_2/U\le \min(E_{46}v,a)\) and \(\|\nabla(y_\theta\phi_\theta)\|_2/U\le1062 E_{46}v+138a\). For each of the two specified waves the first summand can additionally be bounded by \(1062\sqrt{\|\phi_\tau\|_\infty^2+a^2}\) using the trigonometric Bernstein inequality on each radial piece. Their existing piecewise suprema on the compact support are \((|\phi|,|\phi_\tau|,|\phi_\theta|)<(.400721,67.56423,241.39436)\) and \((.428808,65.29418,238.94705)\). The continuity of the angular traces across all element nodes suffices.

Apply the actual complete Gauss residual, of dual norm below \(2.639950\,10^{-12}\), to this product test. The contribution of the frozen \(b_*\) needed to recover \(N\) can be evaluated separately in \(L^1\), using \(|b_*|<12.1\) and \(|\kappa_*|<3.307167\,10^{-12}\). In particular \(\|y_\theta\phi_\theta\|_1\le Uv\); no multiplier derivative or full inverse enters this curvature term. Finally optimize the two costs using \(U^2+(16\delta\eta)^2\le Y^2\). The scalar estimates and outward integer-square-root evaluation are given in the [rational price calculator](r508_physical_material_integral/material_terminal_low_type_difference.py). [Physical source after the signed reference](2026-12-08-e68bc6c3-R596-physical-source-after-the-signed-reference.md)
