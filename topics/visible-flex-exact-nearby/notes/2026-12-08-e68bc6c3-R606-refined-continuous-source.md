# Refined continuous reference loads under the R596 material inverse

At the Cauchy-matched field of [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md), let \(u_i\) be the augmented inverse response to the original continuous signed reference functional at the left, middle and right Bernstein coefficients. The positive unshifted reference trials \(t_i\) retain both cut heights and both parameter entries. Their respective errors in the complete material \(H^1\) and parameter norm satisfy
\[
 \|u_i-t_i\| < (2.542678\,10^{-7},\ 6.074062\,10^{-8},\ 2.552314\,10^{-7})_i .
\]
Here \(t_i\) denotes the retained piecewise degree-six trial. The shared-derivative \(C^2\) version costs at most another \(2.890\,10^{-15}\) in this norm. The field of the inverse is R596. The right sides in this statement are the continuous R497 signed affine-model loads. A Newton correction for the full Gauss source additionally involves the nonlinear material, parameter and boundary remainders. The changes of sign for a negative Newton step apply uniformly to the trial and the corresponding response.

The original force has newly refined enclosures at orders \(47,\ldots,354\). Add its signed difference to all three retained loads and use its new squared material-time radii at these orders. The lower two angular bands keep their original squared radii. For either actual source comparison, let \(W_t,W_a,W_v\) be its three diagonal weights. The positive weight gained from the bank radii and the cross-coefficient Young estimate can be dropped in forming a lower bound for these three denominators. At each of the 4119 cells the resulting weights still contain the three local physical state radii times .05 and the original three positive floors. For squared cosine moment radii \(Q_{ij}\) the weighted dual norm is bounded by
\[
 \left[\sum_{i,j}\frac{Q_{ij}}{m_j(W_{vi}+9j^2W_{ai})}\right]^{1/2},
 \qquad m_0=1,\quad m_{j>0}=\tfrac12.
\]
The retained signed changes at a shared endpoint are added before squaring. Their dual mass is \(m_j\sum_{i\sim n}h_i(W_{vi}+9j^2W_{ai})/56\). The corresponding mass at interior shape \(k=2,\ldots,6\) is \(4m_j W_{ti}/[h_i(2k-1)]\). On the original and posterior physical tables, respectively, the full weighted measurement bounds are below \(1.504627\,10^{-13}\) and \(1.545189\,10^{-13}\). The deterministic signed corrections cost at most \(4.001\,10^{-21}\) and \(8.831\,10^{-21}\). Their common arithmetic allowance is \(3.014\,10^{-28}\) in ordinary dual norm.

Combine these prices with the measured residual of the original reference trials under the actual R596 derivative and the independently bounded retained errors from both caps, all three scalar centers, the control, and both parameter columns. The complete zero-end errors of the underlying reference functionals are included. The original derivative-complement embedding costs \(J=\sqrt{1+(1+1062^2)(h_{\max}/11)^2}\); its shifted mass exceeds .0998. With \(w,n,z\) the weighted retained, ordinary retained, and inverse-energy radial prices, the R606 two-sided estimates give
\[
 \|u_i-t_i\|^2\le
 \frac{34w_i^2+n_i^2/(4.79154175\,10^{-10})+306z_i^2}
      {46957/(2\,10^{14})}.
\]
The signed force radius in this formula is measured once. The radial price uses the original functional on the full zero-end complement. The signed retained correction changes the finite representative.

The same run separately prices the known three-center physical Taylor fluxes against the two weight tables. Their weighted norms are below \(7.724956\,10^{-12}\) and \(1.473627\,10^{-11}\); their derivative-dual radial bound is \(4.953419\,10^{-16}\). These are additional load estimates and were not used in the displayed reference-response theorem.

New consumer run 48030004284, job 147352298690, read main `118c8a460a561fadbd8edcb1294e953fd3801569` at 09:30:11 UTC and verified both rule blobs. Its inputs include the signed temporal change `a8a2c032ad2ed54707dc0619ce092431d7687693b0ca4f8ffe3d19ef99507782`, the replacement squared-radii file `1b9ab1c8900618bf1c0ee4a8307c0dc2ce6cdde5b7cfe541ec7758ab96de2af7`, and the original eight-piece true trial residual. [Reproducible price calculation](r508_physical_material_integral/material_terminal_refined_source.py)
