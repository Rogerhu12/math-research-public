# The complete signed SN transport on a strip and the ordinary-input coupled return

For the original ordinary input $|k|\ge21504$, the complete genuine positive coupled return on the joint physical receiver costs **less than $.154731$**. At $|k|\ge24576$ the bound is $.000379$. These bounds include every natural label and apply to the WPL primitive and each characteristic mean. The ordinary inputs $97\le |k|<21504$ remain. The separate WUA baseline and negative-source terms retain their original costs. On the selected background the complete raw incoming coefficient $t$ of AS.4 is analytic on $|\Im y|<1/512$ with modulus $<57.921$. Its nonanalytic error estimate in the original $H^3$ window is sufficient for other uses but is not needed for the present Fourier tail.

| Original ordinary input $|k|\ge J$ | Complete joint CG upper | Natural splitting label $K$ | Primitive split $N$ | Raw split $L$ |
|---:|---:|---:|---:|---:|
| 21504 | .154731 | 7296 | 9792 | 14121 |
| 22528 | .021950 | 7680 | 10368 | 14896 |
| 24576 | .000379 | 8448 | 11328 | 16309 |
| 28672 | $1.829\,10^{-7}$ | 10240 | 13696 | 19458 |
| 32768 | $9.977\,10^{-11}$ | 12032 | 15872 | 22469 |
| 40960 | $7.907\,10^{-17}$ | 15872 | 20672 | 28812 |
| 49152 | $1.401\,10^{-22}$ | 19968 | 25536 | 35201 |

## Recover two integrals from the original nonnegative recurrence

Use the complete [SN.8–18 calculation](../results/R133-supplement-actual-complete-signed-nonmean-density-H3-validation.md) and its original [source](../scripts/fourfold_codazzi_signed_nonmean_density_H3.py) and [Gram arithmetic](../scripts/fourfold_codazzi_signed_density_transport_arithmetic.py). The true density $V_+$ has zero initial value and solves $\partial_t V_++\partial_\phi(aV_+)=F$. The inward variable $t$ uses $s=\sqrt\rho$ on the root collar and $|dr|$ on the subsequent strict cells. Its velocity consists of a real, angle-independent optical translation and a real trigonometric drift of degree $192$. Its derivative is $2s d_\phi$ or $d_\phi$, respectively, with its genuine sign. The full forcing has degree at most $384$ by SN.9. The finite reference $\widehat V_+$ has degree $128$ and is taken zero on the root collar. The source of $e=V_+-\widehat V_+$, including the exact true mean and parameter corrections of SN.10 and of the original two-branch validation, has degree at most $\max(384,192+128)=384$. The reference jumps have degree $128$. The true solution has its full infinite Fourier space.

In the original strict cell of length $h_i$, let $A_i$ be its saved arithmetic upper for $\|\partial_\phi a\|_{\mathcal A}$, $f_i$ its admitted complete zeroth source upper and $j_i$ the norm upper for its complete reference jump. These are nonnegative. In the original code the drift entry is the full signed Laurent polynomial's absolute derivative Wiener sum, not solely its spatial supremum. In the four-state majorant the largest diagonal is $7A_i/2$, and every strictly lower triangular power of positive order has first row zero. Thus its actual first computed upper satisfies
$$
 Z_{i+1}\ \ge\ e^{(7/2)h_i A_i}(Z_i+h_i f_i)+j_i.
$$
This statement is about the evaluated scalar upper in the original program, using precisely its outward endpoint convention. The initial strict scalar $Z_0$ is the nonzero output of the original root Gram step. The root step starts from zero, and that first output is at least the complete root-cell ordinary source mass $h_* f_*$. The earlier 314-interval prefix used the same four-state positive recurrence and was inserted with its original full saved error bounds. The restored endpoint reference for that prefix uses the same frozen dyadic recurrence. Its recorded scalar at the joined prefix is $>.00499239$, and the final positive branch upper is $<.005648578$. No new source maximum over the lost prefix is needed. The exact root scalar sent to the first strict step is greater than $.0049829921$ by its recorded lower endpoint.

On the root cell the saved first diagonal is $A_*/2$, and its width is the original upper $h_*$ for the ordinary $s$ length. Applying the displayed monotonic relations once to the full input chain gives
$$
 \int\|\partial_\phi a\|_{\mathcal A}\,dt
 \le I=h_* A_*+\tfrac27\log(Z_{\rm final,upper}/Z_{0,\rm lower})<.035822,
 \qquad
 \int\|F_e\|_2\,dt+\sum\|[e]\|_2\le Z_{\rm final,upper}.
$$
Here $F_e$ is the true differential residual of the finite reference, not the true full source $F$. The root-specific factor $2s$ and all ordinary lengths are included. The bound on the integral of the drift uses the positive lower for the *computed root scalar*. It does not infer growth from a mathematical solution norm or divide two independent solution-norm bounds.

## Complex characteristics of the true signed transport

Set $b=3/1024$ and $a_0=1/512$ in physical-angle units. Throughout $|\Im z|\le b$ the angular velocity derivative is bounded by $e^{768b}\|\partial_\phi a\|_{\mathcal A}$. On a characteristic the imaginary part of the real optical translation is zero. The imaginary part of the remaining velocity is bounded by $|\Im z|e^{768b}\|\partial_\phi a\|_{\mathcal A}$, by integration along a vertical segment from the real axis. With $D=\exp(e^{768b} I)<1.405$ we have $a_0D<b$. Thus the backward characteristic of every terminal point $|\Im z|<a_0$ exists over the complete compact interval inside the wider strip. Standard local analytic ODE dependence follows directly from the Picard iteration of these finite trigonometric fields, with the integrable coefficient bounds above. Real translations can be removed by changing the real origin during each interval. Piecewise radial coefficients and finitely many known interface times admit the same ordered continuation across every interface.

The integrating factor for the divergence term on every segment of this full curve has modulus $\le D$. Every degree-$384$ source has strip supremum $\le\sqrt{769}\,e^{1536b}\|F_e\|_2$ by Parseval on the original real normalized circle. The same larger bound applies to each degree-$128$ impulse. The exact Duhamel expression for the complete signed $e$ therefore gives
$$
 \|e_{\rm final}\|_{|\Im z|<a_0}\le
 D\sqrt{769}\,e^{1536b} Z_{\rm final,upper}.
$$
This proof gives analyticity of the *true* error and its uniform modulus using its original finite-supported differential and jumps. The angular support of the solution is unrestricted.

The signed raw coefficient is $t=V_++\chi_\perp/\sqrt{r_*}-\mu/2$. Its true constant is retained. The raw trial and the complete residual finite polynomial $\widehat V_++\chi_\perp/\sqrt{r_*}-\mu/2-\widehat t$ have degree at most $192$ by [ASR2](../results/R149-supplement-original-alpha-full-source192-and-ended-first-attempt.md). The original WMA source record gives $T_{1/128}$ for the whole finite trial and $\rho_0$ for the two-sign Wiener sum of all its finite coefficient radii including the constant. Consequently
$$
 \|t\|_{|\Im z|<a_0}\le T_{1/128}+e^{768b}\rho_0+
 D\sqrt{769}\,e^{1536b} Z_{\rm final,upper}<57.921.
$$
The original inverse-density coefficient at nonzero index $n$ is the normalized integral of $t(y)e^{-4in\mathcal H(y)}$ on the real circle. On the directed contour at height $-a_0$ or its conjugate the true degree-one lift gives $|e^{-4in\mathcal H(y)}|\le q^{|n|}$, $q=\exp[-4(.983)a_0]$, by the original WMA imaginary lower. Use narrower contours then take their limit. The entire true cohomological coefficient of [AS.3](../results/R149-supplement-original-source-alpha-signed-carrier-and-complete-errors.md) thus has $|\alpha_n|\le136(60)|n|q^{|n|}$. This bound uses the complete selected raw source and both reflected signs.

## Original ordinary inputs and the signed finite rows

Write $P=P_{\ge97}$ and $G_N=\Lambda_+^{-1}T_F^{-1}PC^{-1}A\bar GP$. Keep the complete primitive $C^{-1}$, both opposite sign factors of the true inverse composition, nonbanded $J$ in the root Ai normalization, full $T_F^{-1}$ and two crossings from [the original-input estimate](R267-complete-positive-coupled-return-on-the-original-ordinary-input-tail.md). On $|k|\ge J$ use $g=1.28$. With $u=J-L>0$, the ordinary raw $P_{\le L}A\bar G$ action costs at most
$$
 R=\sqrt L\,g\,(272\cdot60)\,q^u[1+(u-1)(1-q)]/(1-q)^2 .
$$
Indeed the full two-sign coefficient tail's Wiener norm bounds its $L^2$ norm, followed by the same true one-sign Hilbert–Schmidt estimate and its conjugate. The original $I P_{>L} A\bar G$ costs $g(1+.839/4)$. Write $d=[(1-e^{-2/64})(1-e^{-1.8/64})]^{1/2}$. Instead of bounding every same-sign row by the greatest, sum its whole geometric square sequence in the ASQ28 true strip. For $Z=(ICI^{-1})^{-1}$ this yields
$$
 \|P_{\le N}ZP_{>L}\|\le
 U_N=\{e^{-(.9L-N)/64}+.08(1.11)e^{-.9L/64}\}/d .
$$
The second term comes from the exact sign-diagonal extraction $Z=R_s+ZD_0R_a$. Its opposite-sign factor acts on the high input. No physical support preservation is assumed through that density inverse.

For each table row, set $m=\lfloor(N-K)/192\rfloor$, $\rho=185/4096$, $M=4K$, $M_0=6144$, $c=1.1\,10^{10}$. Every power through $m-1$ of the width-$192$ conjugated normalizer perturbation has zero block from above $N$ to below $K$. The natural low and high contributions on the same original input have the following summed upper:
$$
 \begin{split}
 &c\left[10.611(1.048)(1.11)R+
 10.611(4K)\left(1.048U_N+1.11\rho^m/(1-\rho)\right)g(1+.839/4)\right]\\
 &\quad +1.019\,(c/M_0^{7/6})(1+M^{-2})^{2/3}
  M^{5/2}\exp[-.45(\sqrt M-\sqrt{M_0})].
 \end{split}
$$
The last term uses the actual weighted root fee upper $c/M_0^{7/6}$ in R267, before taking its ordinary natural $L^2$ maximum. It applies to the *entire* $G_N$ input on the natural high part. The original right and the $P$ before any separate $D$ in the other ASQ10.6 terms retain their order.

For the finite natural $F\subset[97,100]$, $P_F T_F^{-1}=P_F$ exactly. Replace the preceding low-reception expression by $(1+388^2)^{-2/3}10.611[1.11R+400U_{100}g(1+.839/4)]$. This charges the $H^{-4/3}$ norm of precisely the original constrained $q_F=i_F^*G_N$ on its original ordinary tail. The actual upper bounds at $J=4096,6144,8192,12288,16384$ respectively are $.016115$, $9.358\,10^{-7}$, $4.756\,10^{-11}$, $1.032\,10^{-19}$ and $1.990\,10^{-28}$, using $L=788,1484,2188,3604,5036$ in order. These rows remain in $\lambda-q_Fp=0$ with their actual sign, neighboring ports and physical input. The chosen positive graph and its WPL and mean observations preserve the original scalar Robin, selected height and two physical density means. The conditional finite rank and all other unproved couplings still require their own enclosures.

The [192-bit Arb checker](../notes/astra-fa7bea82-waist-analytic-signed-transport.py) has SHA256 b71af6620c3942b33e5b045dc55180510bfe9e22733a2dff894e841b940b5c80. It consumes the full original 42,242-byte SN execution, its 22,817-byte complete scientific object, both pinned original source implementations, the whole WMA and R267. The whole new 770-byte output has SHA256 7144aa7630771a6da0398a03dafb9d224e31b3c73d02a0e60a765284cef781d7.
