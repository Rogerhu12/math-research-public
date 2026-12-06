# Physical bulk and border variation to the locked point

Use the final-state and parameter box in [R514](../results/R514-two-complete-radial-borders-at-the-physically-locked-point.md). All operator norms pair against $H^1(d\tau\,d\theta/(2\pi))$. Start with the real orthonormal-frame entries $X=B_{11},M=B_{12},C=B_{22}$, $P=v_\tau/w$, $A=v_\theta/w$, $S=P^2+A^2$, $W=2v-S$, $J=W^{-3/2}$ and $F=XC-M^2-KW$. The negative-curvature cutoff $\chi$ is the fixed real radial function of R499 with $0\le\chi\le1$. Write $q=\nu d$, $e=\nu d'/w$, $h=\nu d''/w^2$. Subscripts $*$ denote the simultaneous metric $e^{2q}g$ and scalar $v+c$. In the material clock the exact identities are
$$
\begin{aligned}
W_*&=W+2c+(1-e^{-2q})S, & w_*^2K_*&=w^2(K-h),\\
X_*&=e^{-2q}(X+1-eP)-1, & C_*&=e^{-2q}(C+1+eP)-1,\\
M_*&=e^{-2q}(M-eA).
\end{aligned}
$$
In particular $D_*=e^{2q}F_*$ satisfies
$$
D_*-F=(e^{-2q}-1)(1+X+C+KW+F)+(e^{2q}-1)
 +e^{-2q}\{e[(X-C)P+2MA]-e^2 S\}-K(W_*-W)+hW_* .
$$
This determinant identity retains the $W_*$ multiplying the curvature perturbation. The absolute derivative of $s^{-\alpha}$ on the interval between $W$ and $W_*$ is bounded by $\alpha\,\min(W,W_*)^{-1-\alpha}$. Apply it for $\alpha=1/2,3/2,5/2$.

The normalized principal tensor is $J\bigl(\begin{smallmatrix}C&-M\\-M&X-\chi F/C\end{smallmatrix}\bigr)$ up to the common overall sign of the weak equation. Its difference has spectral norm bounded by the larger diagonal difference plus the off-diagonal difference. The potential is $w^2(2KJ+3F W^{-5/2})$. In its difference the last term of the identity above pays only $3|h|W_*^{-3/2}$ inside the $w^2$ factor. In the corrected angular principal entry it pays $|h|e^{-2q}W_*^{-1/2}/|C_*|$. These estimates cover sign changes of $F$, $K$ and all control parameters.

The code uses $W>.63157593$, $|X|<8.152$, $|M|<1.141$, $|C|<7.525$, $|X|+|C|<15.677$, $|P|<1.511$, $|A|<.512$, $2v<4.425$, $|F|<1.885\,10^{-9}$, $w^2<2.966$, $|K|<2.477$, with material length $<11.970$. These are the whole-field R496/R497/R499/R511 estimates, using the subsequent real $v<2.21212$ correction to R501. On the southern support $K=.998^2$, $-C>.38823342$ and $w^2<1.005$; off the support the code only needs $-C>.05$. In $x=(\tau-T_S+2.5)/2.45$ the 1024 closed intervals of R511 evaluate $d=w^2\exp(4-[x(1-x)]^{-1})$, both normalized derivatives and $w^2$ by the exact southern sphere. At $x\le1/32$ or $x\ge31/32$ the R511 derivative majorants are bounded by the endpoint values of the decaying exponential times its algebraic factors. The exterior is one additional upper-bound calculation with $q=e=h=0$. The resulting principal difference is below $.000053461625$, and the potential difference below $.000042254804$. Their maximum is a weak $H^1$-to-dual bound, since the gradient and zeroth-order energies are distinct components of that norm.

The fixed external multiplier profile in R501 is $l_b b$ where $l_b=(-C_b)^{-\chi}$ and $b=-w^2\sqrt W\,Z/(4v^2)$. Only $Z$ is a fixed supplied function in $b$. At the shifted point divide the equation by its frozen current $l_*=(-C_*)^{-\chi}$, and set $r=l_b/l_*$. The departure of the actual column $rb_*$ from $b_b$ is bounded, even at zeros of $Z$, by multiplying $|b_b|$ by $\exp(L)-1$, where
$$
 L=2|q|+\frac{|W_*-W|}{2W_{\min}}+
       \frac{2|c|}{v-|c|}+\frac{|C_*-C|}{|C|-|C_*-C|}.
$$
Here $|b_b|\le2w^2W_{\min}^{-3/2}$ because $|Z|<2$ and $2v\ge W$. Integrate the squared bound over the same closed cells with normalized angular measure. The entire multiplier-column difference is $<.000008652355$.

## The physical amplitude column

In common time $T=\tau-T_S$, the amplitude derivative has $g=\int_0^T c_1$, $c_1,c'_1$ supported in $[1/64,17/8]$, and $g=0$ at all $T<0$. Thus $g,c_1,c'_1$ identically vanish throughout the support $[-2.5,-.05]$ of $\nu$. Everywhere else $q=e=h=0$. Write $W_c=W+2c$, $F_c=F-2Kc$ and $\dot C=-2g(C+1)+(c_1/w)P$. The exact strong metric column of the normalized Gauss row is
$$
w^2W_c^{-3/2}
\left[H_0-4gKc+F_c\left(-2g-\frac{3gS}{W_c}-\chi\frac{\dot C}{C}\right)\right]
+c'_1 W_c^{-1/2},
$$
$$
H_0=-2g(X+C+2Kv)+(c_1/w)[(X-C)P+2MA].
$$
To derive it differentiate $w^2lF/W^{3/2}$ at fixed scalar, divide by the frozen current $l$, use the determinant identity above for the infinitesimal log deformation, and use $\dot W=2gS$. The $-2gF_c$ contribution includes both the differentiated area and determinant. There are no boundary terms in this strong-to-weak pairing; the separate northern cap column is in R514.

Use $|g|<1.234$, $|c_1|/w<13.261$, $|c'_1|<2499.092$, and support length $<2.11$ for the last term. The amplitude-column difference is divided by $16$, as required by the declared parameter norm. Its regular and curvature contributions are below $.000129090611$ and $.000010825609$. The curvature price uses
$|W_c^{-1/2}-W^{-1/2}|\le |c|W_{\min}^{-3/2}$. [Actual amplitude column and whole-clock support](2026-12-07-e68bc6c3-R487-particular-metric-and-tangential-jets.md)

## Recentered external row at nonzero auxiliary parameter

The displayed Gauss derivative in R501 is exact after freezing its angular output flow and multiplier at the current point. Keep the external factor $l_b$ fixed. At that point the scalar derivative of its auxiliary term is
$$
\kappa r\{D_v b_*[z]+b_*Y_z+[(l_b b_*)_\theta/l_b]X_z\},
$$
where $X_z=-\chi z_\theta/(w_*^2 C_*)$ and $Y_z=\chi u_* z_\tau/(w_*^2 C_*)+\chi(1-\chi) C_{*,\theta} z_\theta/(w_*^2 C_*^2)$. Combining terms gives the angular coefficient inside $r$, before multiplication by $\kappa$,
$$
\frac{\chi}{w_*^2 C_*}
\left((1-\chi)b_*\frac{C_{*,\theta}}{C_*}
  +\chi b_*\frac{C_{b,\theta}}{C_b}-(b_*)_\theta\right).
$$
This uses $(l_b)_\theta/l_b=-\chi C_{b,\theta}/C_b$. The radial coefficient is $\chi b_*u_* /(w_*^2 C_*)$. The derivative $D_vb_*[z]=b_*[(z-\nabla v\cdot\nabla z)/W_*-2z/v_*]$ has material weak norm below $100$. For example $|b_*|/w_*^2<4.01$, $w_*<1.723$, $W_*>.6315$, $v_*>.58$, and the physical gradient bound $\sqrt{1.511^2+.512^2}\,e^{|q|}<1.597$ suffice.

The original full R499/R501 angle certificates apply on $|\operatorname{Im}\theta|\le.005$ since $|\operatorname{Im}(3\theta)|\le.015$ is inside the R496 physical strip. There $|C_b|<7.525$, $\operatorname{Re}(-C_b)>.24325$, $\operatorname{Re}W>.5689$, $\operatorname{Re}v>.5829$, $|W|<7.002$, and $|Z|<2$. The same algebraic formulas as on the real axis preserve $|C_*|<7.526$ and $|b_*|/w_*^2<4.01$ on this smaller strip (use $2\sqrt{7.003}/(4\cdot.5828^2)<3.90$). For the shift of $C$ one may use $|p|/w<1.511$ on the complex strip or even the coarser bound $<30$ from $|v_\tau|/w$ in R496. On the real axis $-C_* >.388$, $r<1.00001$, $|u_*|<1.002$. Cauchy's inequality now gives $|C_{*,\theta}/C_*|,|C_{b,\theta}/C_b|<3900$, $|(b_*)_\theta|/w_*^2<802$. The entire additional first-order block has norm $<.000001156428$. The auxiliary metric derivative of $b$ at fixed scalar contributes only $\kappa r b(2g+gS/W_c)$ at points where the controls are disjoint. Its whole dual price in the normalized amplitude coordinate is $<6.102\,10^{-10}$. There is no differentiated external $l_b$ in this metric column.

[Q160 annular prices](2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.mjs) · [Q160 cap and final composition](2026-12-07-e68bc6c3-R487-locked-physical-border-transfer.mjs)
