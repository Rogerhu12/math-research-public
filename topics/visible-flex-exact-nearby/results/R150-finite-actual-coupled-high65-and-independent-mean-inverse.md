# R150 finite. The true positive high65 and independent mean form an invertible coupled physical block

On the complete positive side of the original real family, $Q^0+\delta Z$, $|\delta|\le10^{-8}$, the true physical block on the angular pairs $j\ge65$ **together with the independent even mean** has a bounded mixed-boundary inverse. Its scalar return operator in raw radial $L^2$ has norm below $.003988$. This includes the entire physical terminal mean functional on the infinite high field, its ordinary body feedback and the reverse forcing from the mean back into that same high field. There remain exactly 128 nonmean angular coordinates ($1\le j\le64$) in the positive-side Schur problem. They are radial functions and retain their own root and exterior conditions.

## Same high and mean receivers

Take $H=P_{\ge65}$ on the two nonmean components, $F=P_{1:64}$, and $z=\langle h_2\rangle$. The independent odd mean is absent by the stated parity. Write $G$ for the [true high65 mixed inverse](R150-finite-actual-positive-high65-inverse-and-129-coordinate-complement.md), with its prescribed raw even root coordinates at $65\le j\le96$, original stable root port at $j\ge97$, physical exterior chart and its jumps. On the complete collar and all 4650 closed body cells, the norm of the entire complementary-to-high source is bounded by
$$ C_\times=57293909047889/1099511627776<52.109 . $$
In particular the mean-only body map $A_{H0}:L^2_r\to L^2_{r,\phi}$ has norm at most $C_\times$. This uses its genuine mean-input rank and every lower/primitive multiplier. Use the actual complete nonmean chart $y=P_{\ne0}h_2(R)$; its Robin residual is $\mathcal E y+\rho$ and its independent mean is $\ell_R y+g_R$. Thus the high Robin row already has no separate *trial* $z(R)$ coefficient. The latter independent equation is imposed by the scalar solve below.

Let $Y_z$ be the high field obtained from $A_{H0}z$ with the other inputs set to zero. In this difference problem all root, jump, and inhomogeneous exterior inputs are zero. From the [integrated raw energy](R150-finite-actual-physical-Robin-and-root-signed-flux.md), its positive bulk energy $E$ and exterior value $V_z=P_H h_2(R)$ obey
$$
 \tfrac12 E^2+.080345\|V_z\|^2\le [2(9/8)^2/\sigma]\, C_\times^2\|z\|^2,\qquad
 \sigma\|Y_z\|^2\le E^2,\quad \sigma=3008355313/1099511627776 .
$$
Here and below an unmarked field norm is physical raw radial/angular $L^2$ and a terminal norm is ordinary angular $L^2$. With the exact $C_\times,\sigma$ this proves
$$ \|Y_z\|<42852\|z\|,\qquad \|V_z\|<5592\|z\|. \tag{1} $$
The original weighted source domain of $G$ also accepts this forcing: a mean input has finite angular output support ($\le192$) for the true degree96 coefficients. Equivalently use the established $L^2$-energy extension of the same inverse.

On angular $L^2$, $\|\ell_R\|<1.083805\,10^{-6}$. Indeed the [physical endpoint run](R133-supplement-actual-full-real-delta-outer-and-positive-high.md) computes $\texttt{mean_map}=|m|_{\max}^2 C_0\, .03$ with the true $L^2$ scalar DN row $C_0$ and the inverse of the nonmean chart. The [source identity (S.29)](R133-supplement-final-regular-Hs-and-Riccati-outer-graph.md) is $\ell_R=-m^2D_Zc_0\Psi^{-1}$, and the (S.27) chart bound is valid at every $0\le s\le1$, including $s=0$. The raw $L^2$ constants therefore apply directly without upgrading an $H^{1/6}$ terminal estimate.

Let $V$ denote the [true scalar mean solution](R150-finite-actual-positive-mean-sources-and-selected-trace-weight.md), with its signed Volterra kernel, actual root trace, ordinary source, prescribed jumps and terminal datum. For the high field $Y_z$ use **both** its source $-B_{\rm int}Y_z$ in the physical equation and its terminal mean $\ell_R V_z$. The contribution $Kz$ satisfies
$$
 \|Kz\|
 \le (5.642\,10^{-8})\|Y_z\|+.258970(1.083805\,10^{-6})\|V_z\|
 <.003988\|z\|. \tag{2}
$$
The high-to-mean volume row is small because the background centre has degree32 and the complete family increment is included. The exterior mean is generally nonzero on arbitrarily high modes and receives the separate second term. The original true-root trace of this same return is bounded by
$$ |(Kz)(r_*)|
 \le (8.062\,10^{-8})\|Y_z\|+(6.367\,10^{-12})(1.083805\,10^{-6})\|V_z\|
 <.003455\|z\| . \tag{3} $$

## All affine columns and the exact remaining Schur operator

Fix the actual complementary field $x_F$ at its physical traces, and keep all ordinary, port and jump data. First compute $Y_0$ using $G$ with source $Hf+A_{HF}x_F$, the true stable/root-even inputs, the high projected exterior row from $v_F(R)$ and the independent height, Robin and mean residuals, and the original high angular jumps. Put $V_0=P_H(Y_0)_2(R)$. Form the scalar solution $z_0$ from its actual ordinary source $f_0$, the nonmean feedback $-B_{\rm int}(x_F+Y_0)$, every prescribed scalar jump and the terminal value $\ell_R(v_F(R)+V_0)+g_R$. In particular $g_R$ retains the affine height and independent mean columns of (S.38). The preceding scalar receiver gives explicitly
$$
 \|z_0\|\le .448671\|f_0\|+.164142\|x_F\|+(5.642\,10^{-8})\|Y_0\|
       +.258970\bigl(|g_R|+1.083805\,10^{-6}\|v_F(R)+V_0\|\bigr)
       +.504362\sum_i |[z]_i| .
$$
The same formula for $|z_0(r_*)|$ uses $.623995,.243018,8.062\,10^{-8},6.367\,10^{-12},1.052039$ in that order. Ordinary nonmean, stable root, height, Robin, independent mean and interior affine inputs in $Y_0$ or $g_R$ have not been identified with each other.

Now solve $(I-K)z=z_0$. Equation (2) proves existence and uniqueness, with $\|(I-K)^{-1}\|<1.00401$. The recovered true field is $Y=Y_0+Y_z$ and its actual independent root mean satisfies
$$ |z(r_*)|\le |z_0(r_*)|+.003455(1.00401)\|z_0\| . $$
A fixed point initially found in raw $L^2_r$ is the signed Volterra expression, hence has the original piecewise absolutely continuous representative and required jumps/traces. The high equation and physical exterior chart hold for that same representative. Conversely direct substitution of any solution gives this fixed point and the same unique $Y$. The proof applies uniformly to the selected positive root family; no Fredholm determinant or discretization of the scalar return is needed.

Substitute the recovered pair $(Y,z)$ into $A_{FH}Y+A_{F0}z$ in the actual complementary body, into the finite projection of the full exterior chart, and into all corresponding physical observations. This preserves the 128 raw nonmean radial unknowns, their original finite root-even and exterior Robin rows, every ordinary source/affine jump and the opposite-side matching conditions. Invertibility of those remaining 128 coupled rows, the negative-waist reception and the final nonlinear isometric family are separate open obligations.
