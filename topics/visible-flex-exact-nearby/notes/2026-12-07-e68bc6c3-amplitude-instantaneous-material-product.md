# Testing a material residual in the instantaneous northern energy

For the complete R500 central wave equation denote the square roots of the southern and northern energy bounds of a zero-incoming-data error by $e_S,e_N$. For either trial let $r,s$ be its two Hamiltonian residuals and put $R=\|r/\sqrt A\|_2$, $T=(\langle D s_\theta^2+\mu s^2\rangle)^{1/2}$, $\mu=.65$. All angular integrals use the physical material angle. Then
$$
 e_S=G_S\int_S(T_L+R_L/\sqrt\kappa),\qquad
 e_N=G_N\left(\sigma e_S+\int_N(\sqrt\kappa T_L+R_L)\right)
$$
are sufficient. On the southern half the energy contains $\mu\|e_y\|^2$ and $\|e_p/\sqrt A\|^2/\kappa$; on the northern half it contains $\kappa\mu\|e_y\|^2$ and $\|e_p/\sqrt A\|^2$. The wave equation with forcing controls both energies even when its first equation has a source. Apply these four inequalities **at the same radial time** as the opposite trial residual. The exact product term of the [signed Green identity](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md) satisfies
$$
 |\mathcal E|\le {e_S\over\sqrt\mu}\int_S a(t)(R_R+\sqrt\kappa T_R)
 +{e_N\over\sqrt\mu}\int_N a(t)(R_R/\sqrt\kappa+T_R),
 \qquad a(t)=\sup_\theta\sqrt{A(t,\theta)} .
$$
The inverse-square-root weight is integrable at a simple turn. First apply the pointwise estimate on the interior, then take limits of the nonnegative integrals at both endpoints. This argument does not integrate the displacement equation a second time. In particular its position source is already charged in $e_S,e_N$. The earlier bound obtained by estimating the supremum of northern displacement separately remains valid with the [direct position-source correction](2026-12-07-e68bc6c3-amplitude-finite-medium-wave-transfer.md).

On the R516 wave band use $a<3.89$, $\sigma<.395$, the two genuine complete arrow gains, and the R500 integrals $\int_S\kappa^{1/2}<.464$, $\int_N\kappa^{-1/2}<3.661$. For $B_i=\sup_t(R_i^2+T_i^2)^{1/2}$ the product costs less than $157683 B_LB_R$ when the product is positive. For $s_L=s_R=0$ it costs less than $85153 B_LB_R$. Use non-strict inequalities when either factor vanishes. These prices use the two norm-energy figures in the existing material receipt, without either of its displacement supremum estimates.

On the two R540 media the analogous full-band bounds follow from the [actual moderate-pulse energy transfer](2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.md). The R540 pulse support lies in $t\in[(1/16)/64,(1/4+4\ell+1/32)/64]$ measured inward from the northern turn. The exact quadratic germ gives $\kappa_0/t>1.408$ there, and $|\Delta\kappa|/t<.00842$, so $\kappa>1.399 t$. Consequently $\int_{\mathrm{pulse}}\kappa^{-1/2}<.176$. On the same union R540's actual $W>1.1492$, $|B_{22}|<1.097$ imply $a(t)<.945$. Both local improvements concern the test of a perturbation supported on that union; the old residual outside it keeps its own full-band price.

[Directed calculation](2026-12-07-e68bc6c3-amplitude-instantaneous-material-product.mjs) · [Receipt](2026-12-07-e68bc6c3-amplitude-instantaneous-material-product-receipt.json)
