# R150. A true pointwise Newton Hessian for all 97 selected cap rows and its two finite193 receivers

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the original selected moving cut $\bar Q=Q_{\delta_*}(9/10)$, the genuine 96 odd cap rows together with their independent physical C-mean row have an ordinary pointwise Jacobian and a Hessian, with a one-derivative estimate. The same bound holds near this cut on the specified admitted strong domain. For the Taylor remainder based at $\bar Q$, each original successful finite193 comparison receives an explicit quadratic source, including input directions with high cut frequencies. This uses the actual derivative at the base, rather than a chord-dependent choice of linear operator.

Use [the selected cap means and span](R150-nonlinear-cap-independent-means-and-selected-span-Hessian.md) (CS2), [SCAP](R133-supplement-actual-selected-cap-and-complete-height-feedback-absorption.md), [CPA](R133-supplement-actual-weighted-cap-inner-difference-and-finite193-inverse.md) and its [CP estimate](R133-supplement-weighted-actual-cap-Poisson-difference-and-complete-inner-receiver.md), [UH](R144-supplement-uniform-real-physical-boundary-Hessian-near-compact-centres.md), [CH](R133-supplement-real-H1-physical-chart-remainder-and-complete-boundary-error.md), and [AR](R133-supplement-actual-cap-affine-height-and-single-integral-boundary-elimination.md). The intrinsic $\eta_0$ and the true $\delta_*$ are held fixed; all means, weights and periods are those of these papers. Write $E(h)$ and $H(h)$ for the moving component-sum $L^2$ and $H^1$ norms at the cut, and $T(h,k)=E(h)H(k)+H(h)E(k)$.

## 1. A full-domain complex estimate applied only to the existing cap

For a fixed actual $f=f_B(G)$ let $\Gamma(\gamma,f)=(B(L),C_0(L))$. The **full** CPA.5 case gives
$$
 \|(D_\gamma\Gamma(\gamma,f)-K_0)g\|_{L^2\oplus_1\mathbb C}
  <\tfrac1{500}\|g\|_2
$$
also on the complex even ball $\|\gamma\|_{A^0}<r_\gamma$. Here $g$ may first be a real even nonmean direction. We justify the complex usage explicitly. M.3 constructs the holomorphic cap and gives the same unweighted Wiener ball and right trace on that product. I.9 uses the square-zero Hilbert module at a complex Wiener background, with the same reciprocal/mean/long fixed-point Neumann majorants. Its old comparison and complete old inverse are fixed at the real cached centre. On that ball I.12–15 bound the coefficient convolutions by their absolute Fourier majorants and invert by the same norm geometric series. CP.4–6 are identities of complexified linear equations. The positive radial weights, old signed columns, Riccati kernel and finite source coefficients in CP.7–27 are evaluated once at the original real **reference**. The new input appears there only through $\|\gamma\|_{A^0}$, the norm of the actual value (CP.9), the complete norm of its derivative (CP.3), the rational coefficient majorant (CP.10) and the exterior operator bounds (CP.5–6). CP.9 is the weighted posterior of the Wiener cap equations by triangle inequalities at the unweighted cap fixed point; this remains valid for complex coefficients since multiplication there is complex convolution. CP.7b–c use positive modewise majorants on absolute value and then the complex Hilbert norm. The reflection identity for the odd B mean is complex-linear parity. Thus neither positivity of an unknown complex-valued function nor a Hermitian variant of an algebraic physical mean is used in extending this **particular comparison**. This argument does not change any already computed scalar. The full CPA upper endpoint $.001995250213304\ldots$ with its recorded radius is below $1/500$.

Use Cauchy on $\gamma+z v$ with $\|v\|_{A^0}\le1$, $|z|=3r_\gamma/4$, $\|\gamma\|_{A^0}\le r_\gamma/128$. The fixed $f$ is unchanged there and belongs to the legitimate product. For finite $g$ the differentiated cap map is holomorphic along this circle; the full coefficient module of HL.5–7 or the bounded cap resolvent extends the statement by polynomial approximation to Hilbert $g$. The fixed $K_0g$ has zero derivative. Hence the complete fixed-height inner Hessian obeys
$$
 \|D^2_{\gamma\gamma}\Gamma(\gamma,f)[g,v]\|
 \le {4\over 1500 r_\gamma}\|g\|_2\|v\|_{A^0}
 <2700000\,\|g\|_2\|v\|_{A^0}.                                               \tag{1}
$$
The circle lies outside the small tail-input ball in general. Consequently it is essential that only the fixed-height complex cap is evaluated there and that the **full** CPA case was used in (1). The actual selected $f_B(G)$ never moves along this complex circle.

In real physical curvature units CS2.(1) adds at most $\rho r_\gamma^{-2}2^{-8754350}<2^{-8754308}$ to this coefficient, so $\|D^2\Gamma_{\rm sel}[g,v]\|<2700001\|g\|_2\|v\|_{A^0}$. Its first derivative costs $<19$ on physical $L^2$ by SCAP.13–15. The difference between this first derivative and the one at frozen $f$ at the same cap point is $<2^{-31223196}$. Both comparisons retain the full odd field and scalar mean. There is no identification of $K_0$ with the derivative at the selected point.

## 2. Tame physical input bounds on the actual moving cut

Take a real background $Q$ with $\|Q-\bar Q\|_{A^3,\oplus_1}<10^{-6}$ at $L$. The actual selected $\bar Q$ satisfies CH.1–2, so UH.7 holds directly here. For example $|m|>25/8-10^{-6}>3$ and $|v|>(25/8)(63/64)-10^{-6}>3$. The formulas $j-\bar j=(\Delta v-\bar j\Delta m)/m$ and $j'-\bar j'=(\Delta v'-\bar j'\Delta m)/m$ give $31/32<j<33/32$ and $|j'|<1/15$. The two joint derivative suprema are $<.51$ and $<193$ by CH.1–2 and the $A^3$ bound; $|u|<.021$. Thus UH.8–25 apply without appealing to smallness of the difference from a different compact centre.

Write $\gamma(Q)=P_{\perp,\theta}(C_Q-\widehat C)$. The first derivative with $a=1/v$ and $a_h=-h_2/v^2$ is $P_\perp[a_h\circ\Phi+(a'\circ\Phi)\xi_h]$. We need one Hilbert and one Wiener bound in the genuine fixed physical angle. From UH.19 and UH.10,
$$
 \|D\gamma(Q)h\|_2
 \le(\sqrt{33/32}/9+(.51/9)(11/62))\|h_2\|_2<\tfrac18 E(h).
$$
For the derivative of this expression use $\Phi'=1/(j\circ\Phi)$ and $\xi_h=-(\ell_h/j)\circ\Phi$.
UH.7/10 imply $\|\partial_\theta\xi_h\|_\infty<2H(h)$, since its two terms are bounded by $(32/31)^2(33/32)H(h)$ and $(32/31)^3(11/64)H(h)/15$. Further $\|a_h'\|_2\le(1/9+2\cdot .51/27)H(h)<.15H(h)$, $\|a'\|_\infty<.057$, $\|a''\|_\infty<193/9+2(.51)^2/27<22$. The three terms in the derivative are bounded in sum by
$$
 [\sqrt{33/32}(32/31)\,.15+(32/31)22(11/62)+2\cdot .057]H(h)<5H(h).
$$
On the fourfold circle $\|P_\perp f\|_{A^0}\le(\sum_{n\in4\mathbb Z\setminus0}n^{-2})^{1/2}\|f'\|_2=\pi/(4\sqrt3)\|f'\|_2$. Consequently
$$
 \|D\gamma(Q)h\|_{A^0}<3 H(h),\qquad
 \|D^2\gamma(Q)[h,k]\|_2\le2T(h,k),                                      \tag{2}
$$
the second inequality by UH.1. The norm of the projector is one. The mean of $h_2$ remains inside $\ell_h$ in both bounds.

## 3. The full fixed-row Taylor bound and two actual finite receivers

Take the exact SCAP.32 nonlinear residual
$$
 {\cal R}(Q)=T_{\delta_*}\Psi(Q)-J_{\delta_*}\Gamma_{\rm sel}(\gamma(Q)).
$$
SCAP.3 must hold for the actual curvature input. To interpret derivatives, start at strong smooth inputs in its strict interior, or on strong twice differentiable paths whose actual physical input lies there. An open neighborhood of the known smooth base exists in $H^{8196}$ since its true $\gamma(\bar Q)$ is strictly admitted by FHC.1. Indeed inversion of the degree-one lift with positive derivative and composition are twice continuously differentiable into $H^{8193}$ on this higher-order domain: differentiate $\Theta\circ\Phi=\mathrm{id}$ twice as in UH.9–12 and use the one-dimensional Sobolev product and real substitution; the two possible angular derivatives leave at least one angular order for continuity. Approximation by smooth inputs gives the same identities. A small $A^3$ or $H^1$ perturbation by itself does not guarantee this high-domain entry.

AR gives $\|S_{\delta_*}\|<7$, so both fixed norm-sum observation maps $T_{\delta_*},J_{\delta_*}$ into the genuine Euclidean 97 coordinates cost at most 7. The exact Hessian is
$$
 D^2{\cal R}[h,k]=T_{\delta_*}D^2\Psi[h,k]
 -J_{\delta_*}\{D\Gamma_{\rm sel}D^2\gamma[h,k]
       + D^2\Gamma_{\rm sel}[D\gamma\,h,D\gamma\,k]\}.
$$
The first two terms cost $7(1+19)2T=280T$. For the last term combine (1)–(2) with the exchanged Hilbert/Wiener arguments: the product is at most $(3/8)\min(E(h)H(k),E(k)H(h))\le(3/16)T(h,k)$. Hence
$$
 \|D^2{\cal R}(Q)[h,k]\|_{97}
 \le [280+7(3/16)2700001]T(h,k)<2^{22}T(h,k).                              \tag{3}
$$
This extends bilinearly to all moving $H^1$ directions, including the infinite physical image of the constant moving input. Keeping only the difference due to the selected height at this same $Q$ instead gives a coefficient
$$
 14\cdot2^{-31223196}+7(3/16)2^{-8754308}<2^{-8754306}.                    \tag{4}
$$
The physical C-mean in $T_{\delta_*}D^2\Psi$ is $2\langle h_2\rangle\langle k_2\rangle/m^3$. The cap C-mean terms on the right are the different observed scalar, given by CS2. No high input was projected before these physical maps. The first 96 projections occur only after the prescribed moving-angle multiplier $S_{\delta_*}$.

For $\bar Q+h$ on a straight segment for which the low chart and the original strict physical-cap input gates hold at every point, Taylor's integral form yields an **independent right-row input** of norm $<2^{22}H(h)E(h)$ for the actual linearization $D{\cal R}(\bar Q)$. Its matrix is precisely SCAP.17, since the base is the original $Q_{\delta_*}$ and its chosen $K_{\rm sel}$ is evaluated at the actual physical cut. Use one complete row of the following table to transfer this additional quadratic source through the already proved finite193 inverse:
 
| Original complete case | Whole core | Negative window | Actual cut |
|---|---:|---:|---:|
| full | $6074\,2^{22}HE$ | $2897\,2^{22}HE$ | $1726\,2^{22}HE$ |
| tail | $5886\,2^{22}HE$ | $2807\,2^{22}HE$ | $1673\,2^{22}HE$ |

Here $HE=H(h)E(h)$. The transfer uses exactly the independent $p_Y^{\rm sel}$ input of SCAP.25. The $+1$ in its separate high-cut column, the high-body input, waist data, and ordinary body sources retain their original units and are not charged a second time in this table. No new finite numerical inverse calculation was run. Equation (1) is a uniform analytical estimate common to both second sources; neither matrix receiver borrows any transferred gain from the other case. This pointwise Newton-source estimate does not prove that an actual core increment remains inside all entry gates or that the infinite coupled inverse exists.
