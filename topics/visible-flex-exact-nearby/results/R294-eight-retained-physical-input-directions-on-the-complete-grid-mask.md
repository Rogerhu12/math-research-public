# Eight retained physical source directions on the complete 37-job mask

On the same 166912 negative and 105213 positive column cells as R289, the orthogonal complement of eight explicitly retained physical input columns costs less than **.642254 in the full old-angle primitive and .490564 in either characteristic density mean**, on the genuine R242 normalized 96-dimensional low target. Its negative part alone costs $<.001217$ raw and $<.001999$ in either mean. Its positive R156 weak part costs $<.060218$. For comparison the four-column R289 complement on these supports cost $1.067725$ raw. All eight columns have explicit functionals on the same original input; their contributions must still be received in the coupled square.

## Exact orthogonal splitting with the original four terms intact

Use the R283 dyadic $Q$, $Q^+=(Q^TQ)^{-1}Q^T$, $P=QQ^+$. Let $A$ be the [four additional complete $128\times4$ dyadic directions](../notes/astra-fa7bea82-waist-four-additional-directions.json), their integer coordinates divided by $2^{24}$. For reproducibility these came from candidate left physical vectors $[(1-P')TM]z$, with $z$ a trial right singular vector of row-weighted $(1-P')TM$ and $P'$ the preceding trial span. We zeroed the 32 stable entries before rounding. Only the published dyadics enter the certificate. Their largest absolute entries occur at original zero-based root-coordinate rows 86, 69, 79 and 75.

Subtract the original four-coordinate span exactly:
$$
 X=(I-P)A,\qquad X^+=(X^TX)^{-1}X^T,\qquad
 J=XX^+,\\qquad K=I-P-J .
$$
Exact rational arithmetic gives $Q^TX=0$, $X^+X=I$, $P=P^T$, $J=J^T$, $K=K^T=K^2$, $KQ=KX=0$. Strict positive diagonal dominance after an exact rational congruence proves $.9999<\sigma_{\min}(X)\le\|X\|<1.0001$; hence $\|X^+\|<1.00011$. The actual matrix $Q^+A$ is retained with $\|Q^+A\|\le\|Q^+A\|_F<3.051\,10^{-8}$. Both original directions and all four added input sections vanish on the 32 original stable coordinates. Therefore every stable coordinate of the genuine low-target lift remains in $KL$.

For each actual linear response $D$, with all its physical output rows,
$$
 DL=DKL+(DQ)(Q^+L)+(DX)(X^+L),\\qquad DX=DA-(DQ)(Q^+A).
$$
The old rows $Q^+L$ are exactly the ones received in R287 and R291. The new observation rows are $X^+L$; for a unit normalized low input their four norms are bounded by $7036.198,7437.796,3525.927,4431.802$, respectively. A bordered implementation retains $\lambda_0-Q^+Lh=0$ and $\lambda_1-X^+Lh=0$. To compute the new $DX$ via the dyadic sections $A$, the second displayed identity must be enforced, including the full $DQ$ on the same support. In particular taking $DX=DA$ would be a change in the physical operators even though the mixing matrix is small.

## Complete same-input calibration

Take the entire 22812-byte R289 37-job price array SHA256 6a404b557781fa4f1bf506578447c28fa75021f4a7088b13ae7260a8237447e4. For each of its full raw, characteristic mean, negative-only raw and mean, and positive weak rows $v$, use the [exact signed calibration](../notes/astra-fa7bea82-waist-eight-direction-calibration.py). In R283 equation (2) its left input map is $K$ with $\|K\|\le1$; to receive the new observations use $X^+$ and the four single-coordinate rows. The full exact signed matrices are $KT,KTM,KTM P_{90}$ or $X^+T,X^+TM,X^+TM P_{90}$, with the 128-by-120 inverse of the real original finite square and 120-by-96 genuine density push trial. The rational solve residual $<10^{-18}$, whole DFT and aliasing $<2\,10^{-13}$, original true angle errors at 96 and 90, both Fourier signs, whole $Q_{>90}\mathcal T_w I E$ residual $.006214$, and original $b>.73524916$ division are included exactly as in R283. Each $p_v(M)$ is bounded by the full rational $[v^T|MM^T|v]^{1/2}$ with an outward square root. No normality, orthogonality of output states, favorable mean sign or spectral extrapolation is assumed.

The grid terms are precisely those counted by R289. R287 and R291 give additional embedded variants on specified old-four supports, with exact physical macrocell joins. Their isolated uppers do not remove the other four directions or any unmeasured support. Both characteristic mean equations, the true root and both feedback directions, original $\Theta$ constraint, fixed height/exterior and phase/metric ports still enter the same equations. The full matching inverse and connected closed family remain open.

The original $Q$ is 1594 bytes, SHA256 adc3f8ed995eac3a2da7ffc73dc2befc68867e15567086723b878ac5d286b357. The new dyadics are 1703 bytes, SHA256 3165da5e9e3ff55a0ce6f4cf5ced331d242bc5f5d269b739bec5b595a2de98d8. The signed calibration source has SHA256 cac2a7c855cb014d1fddc124b2b5cbb4083dd07f20c6144a3babd1fb4c514aef. It used --repo and --work, the original grids and physical $H$, 192-bit Arb and exact rational congruences. The full 1188-byte result has SHA256 ed65b83519e43433f7b28cbf2255019f4189ebb0029ca0babd00c6506f2309cc.
