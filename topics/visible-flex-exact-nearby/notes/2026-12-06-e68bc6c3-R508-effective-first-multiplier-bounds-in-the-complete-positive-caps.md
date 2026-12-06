# Effective complete polar bounds after the common first angular correction

Use the final physical degree-96 reference, the R495 complete caps, and the notation of the [whole-angle multiplier proof](2026-12-06-e68bc6c3-R508-first-polar-multiplier-on-the-whole-curvature-angle.md). Define $\Delta(s)=I_f(\sqrt{s})-3/10=1/5-I_g(\sqrt{s})$. Besides $M_{C_1}$ one can retain the explicit bounded self-adjoint term
$$
 K_\Delta=\tfrac12\{\Delta(L_0/q_0^2),M_{A_1-D_1}\}.
$$
This uses one genuine one-dimensional Sturm response and an angular multiplication. Let $J\ge978$ and project **both** sides to the whole subspace $\Pi_J$ of orders at least $J$. The table bounds the norm of $T^{-1/2}(\widehat\Lambda-D_0-M_{C_1})T^{-1/2}$ on this subspace by the indicated **limiting** coefficient times $J^{-4/3}$. The **retained** columns use $\widehat\Lambda-D_0-M_{C_1}-K_\Delta$ instead. The row with threshold $N$ applies at every $J\ge N$ with the same coefficient.

| $N$ | South, retained | South, limiting | North, retained | North, limiting |
|---:|---:|---:|---:|---:|
| 2048 | 2.858 | 2.874 | 316.735 | 326.723 |
| 4096 | 2.764 | 2.771 | 10.629 | 15.475 |
| 8192 | 2.741 | 2.745 | 4.355 | 8.880 |
| 16384 | 2.717 | 2.718 | 4.323 | 8.841 |
| 65536 | 2.560 | 2.561 | 4.282 | 8.800 |
| 262144 | 2.557 | 2.558 | 1.191 | 2.531 |
| 1048576 | 2.499 | 2.500 | 1.190 | 1.213 |

These are estimates for the full compressed forms, including all angular mixing and the response of the distant regular poles. The table concerns raw cap conormals after the indicated critical normalization. A central transfer calculation must use the same boundary variables.

### Root coefficients and radial remainder

The complete angular observer covers the true southern and northern turning brackets. It works with the exact finite Fourier representation in the Möbius angle and applies the actual material differentiation rule. Every angular interval encloses its endpoints and the full linear-interpolation error of every original jet. Normalized Taylor arithmetic then applies $\partial_\phi=(q_0\sqrt W/(wb))\partial_\theta$ four times at each root. For the complete positive-direction $A_1,D_1$, respectively, the norms of the second derivatives are both below $.802$ south and $.613$ north. The third derivatives are below $17.711,5.555$ and the fourth below $519.309,46.475$ on the respective sides. Using the full first-layer quadratic identity and R497 gives $\|A_1-D_1\|_\infty<.0188,.0482$.

To bound the Taylor remainder in $t$, use $X=B_{11}$, $Y=B_{12}$, $b=-B_{22}$, $p=v_\tau$, $B_*=\det B$. The increasing-$\tau$ rates are
$$
 g=-u-\frac{2pB_*}{Wb},\qquad
 h=-\frac{uX}{b}-\frac{pB_*}{Wb}+\frac{pk}{w^2b}.
$$
The rates of the two log coefficients along the common flow $D_c=\partial_\tau+(Y/b)\partial_\theta$ are $g\pm h$. Hence $(a/a_0)_{tt}/(a/a_0)$ and $(d/d_0)_{tt}/(d/d_0)$ equal $(g\pm h)^2+D_c(g\pm h)$, irrespective of which cap points forward in $\tau$. The observer differentiates these two-jet expressions once, with $D_cu=-k$ and $D_ck=k_\tau$. The derivative of the original acceleration follows from its original Bernstein controls *before* restriction to narrow root windows. The full-field prices include 43 positive-side time pieces south and 144 north to distance $.006$, with 256 closed half-angle cells each. On this distance the two relative second derivatives are below $102.203,98.372$ south and $52.532,76.472$ north. The inner $.001$ northern rates are below $13.754,20.079$. The adjacent logistic blends use their genuine second derivatives, with the normalized edge bound $10^{-7}$ for $x\le1/32$ or $1-x\le1/32$ obtained by twice differentiating their defining exponential.

On an initial interval $[0,a]$ write $G_\pm$ for the enclosed supremum of $|g\pm h|$ and $R_\pm$ for the corresponding relative second-derivative bound. For $aG_\pm<1$, Taylor's formula gives $|A-1-tA_1|,|D-1-tD_1|\le C_2t^2$, where
$$
 C_2=\tfrac12\max_{\pm}R_\pm/(1-aG_\pm).
$$
Outside this initial interval use $C_{\rm far}t$ with $C_{\rm far}=\max(C_A+\|A_1\|,C_D+\|D_1\|)$ from the whole-collar relative Lipschitz bounds. The potential contributes its existing $q_a,q_L$ bounds on the two parts. [Root and collar verifier](2026-12-06-e68bc6c3-R508-full-angle-principal-cap.mjs) · [Physical root and collar receipt](2026-12-06-e68bc6c3-R508-full-angle-principal-cap-receipt.json)

### A positive Airy majorant for the whole high tail

If $k(t)\ge c t$ on $[0,a]$, let $\lambda=(c\nu^2)^{1/3}$ and $X=\lambda a$. The mixed scalar maximum principle bounds $Y_{\nu^2}$ there by $Z_X(\lambda t)$, where $Z_X''=xZ_X$, $Z_X(0)=1$ and $Z_X'(X)=0$. The variational bound from $e^{-x}$ gives $0\le-Z_X'(0)\le3/4$. Since $(xZ_X^2-Z_X'^2)'=Z_X^2$,
$$
 \int_0^X Z_X^2\le 9/16+X Z_X(X)^2 .
$$
The unit-Wronskian sine solution of $S''=xS$ gives $Z_X(X)=1/S'(X)$ and $Z_X(X/2)\le1/S'(X/2)$. Its derivative has positive series $S'(x)=\sum_{j\ge0}b_j x^{3j}$, $b_0=1$, $b_j=b_{j-1}/[(3j)(3j-2)]$. Write $P$ for the partial sum to 38. For $X\ge X_0=a(8cN^2)^{1/3}\ge1$, directed lower evaluations of $P(X_0),P(X_0/2)$ give the upper bounds
$$
 E=\frac{X_0}{aP(X_0)(P(X_0)-1)},\quad
 G=\frac{X_0}{a(P(X_0)-1)P(X_0/2)}
$$
for $\lambda Y(a)^2$ and $\lambda Y(a)Y(a/2)$, respectively. Deleting the constant term in one denominator ensures the quotient is decreasing for $X\ge X_0$ by positivity of the coefficients. Thus the previous Poisson comparison uses
$$
 N_0=9/16+LE,\qquad B=(L+a)E+2aG
$$
as bounds for $\lambda\int Y^2$ and $\lambda\int_a^L t^2(Y'^2+\nu^2 kY^2)$. The full Taylor and potential contribution in raw units is at most
$$
 \lambda^{-1}\{(C_2+q_a)N_0+(C_{\rm far}/a)B+q_L(L-a)E\}.
$$
The same sharper $N_0,B$ are used in the exact-to-Poisson second-variation bound. The angular Schur fees are those of the whole-angle proof. For the retained estimator the discrepancy of the odd derivative-basis multiplier from the even multiplication is multiplied by $\sup I_g\le1/2$; the entire remaining diagonal-moment error is exactly $K_\Delta$.

For the limiting estimator localize the earlier virial identity to $[0,a]$. Put $D_k=\sup_{0<t<a}|tk'-k|/t^2$. In addition to $D_k N_0/c$ the bound for $\lambda|2I_f-3I_g|$ includes $3B/a$ for the exterior part, and the boundary cost
$$
 a^2\lambda\big(|Y'(a)|^2+\nu^2k(a)Y(a)^2\big)
 \le \frac{4X_0}{aP(X_0/2)(P(X_0/2)-1)}
 +\frac{k(a)}{ca^2}\frac{X_0^4}{(P(X_0)-1)^2}.
$$
Use the supremum of $k$ up to $a$ in the numerator. This uses convexity $|Y'(a)|\le2Y(a/2)/a$. Removing both constant terms in the last denominator bounds every $X\ge X_0$, since each surviving monomial in the denominator has degree at least six. The cost of discarding $K_\Delta$ is the resulting bound divided by $5\lambda$ times $\|A_1-D_1\|$.

The metric verifier uses actual root-centered Q160 Taylor models with no flat cutoff error to bound $k''/2$ from the root as long as the exact analytic expressions apply. On subsequent cells it divides the signed interval for $tk'(t)-k(t)$ by the true positive lower endpoint squared, using the genuine blend derivative. The resulting radial estimates and the first correction prices are combined in outward arithmetic. The angular constants decrease as the cutoff increases. After extracting $J^{-4/3}$, the angular factors $J^{2/3}/(2J-1)$ and $J^{-4/3}$ also decrease, so each listed threshold pays every larger cutoff. The scalar and clocks are unchanged throughout. [Directed whole-tail source](2026-12-06-e68bc6c3-R508-whole-polar-first-correction-prices.mjs) · [Output checksum and representative directed bounds](2026-12-06-e68bc6c3-R508-whole-polar-first-correction-receipt.json)

With outer conormals of the two adjoining regions, the seam equation is $p_{\rm middle}+\widehat\Lambda h=0$. Simultaneously setting $\widehat p_{\rm middle}=p_{\rm middle}+C_1h$ and $\widehat\Lambda_{\rm cap}=\widehat\Lambda-C_1$ preserves the equation and the symplectic boundary flux. The same statement holds with the additional bounded self-adjoint $K_\Delta$. In unweighted material measure the multiplier form also carries the Jacobian $a_0\phi_\theta$. A central scattering calculation must implement the matching shift on both sides; estimating the compressed forms alone does not supply the high-to-low feedback or the inverse of the closed return.
