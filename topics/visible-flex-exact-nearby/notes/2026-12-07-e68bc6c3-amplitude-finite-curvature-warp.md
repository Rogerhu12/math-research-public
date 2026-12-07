# Changing the signed two-sided Airy coordinate at finite distance from a physical turn

Use the [two-sided equation](2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md) at the actual R516 lock. Put $X>0$ on the negative-curvature side and $X<0$ on the cap. First construct the chart in the curvature angle $z$ of the selected root, in physical radians. The true label on the root is $H(z)=h(3z)/3$, where $h$ is the corresponding map from curvature angle to label in R516. Write $s=2X^{3/2}/3$, using the imaginary branch on the cap. The sign of that imaginary branch has no effect on the following formulas. Define
$$
 B=\frac{H(z+s)-H(z-s)}{2s},\quad P=H'(z+s)H'(z-s),\quad
 \hat z=\frac{H(z+s)+H(z-s)}2,\qquad \hat X=XB^{2/3}.
$$
At $s=0$ take continuous limits. For real $z$, $B,P,\hat z$ are real on both sides and $B,P$ are strictly positive in the windows below. If $\mathcal V$ is the complete potential multiplying $Y$ in $Y_{XX}-XY_{zz}+\mathcal V Y=0$, its value in the true label has the exact expression
$$
 \widehat{\mathcal V}(\hat X,\hat z)
 =\frac{B^{2/3}}{P}\mathcal V(X,z)
  +\frac5{36} XB^{2/3}\frac{B^2-P}{s^2 P B^2}.
$$
Indeed the two characteristic coordinates change by $z\pm s\mapsto H(z\pm s)$. The optical dependent variable $X^{1/4}Y$ is the same differential density in both coordinates. The full optical wave potential is $5/(36s^2)+\mathcal V/X$, and changes by the factor $1/P$ since its principal operator is proportional to the product of the two characteristic derivatives. This gives the formula for $X>0$. It follows for $X<0$ by the same two complex characteristic derivatives (or by substituting the conjugate pair directly). The phase of $X^{1/4}$ is constant on that side. The limit of the term linear in $X$ recovers the Schwarzian in the [common first normal derivative](2026-12-07-e68bc6c3-amplitude-turn-normal-derivative.md).

## Complex angular input in the curvature coordinate

At the actual two turns use the complete R497 scalar and $|c_*|<8.95940\,10^{-11}$. For the normalized material argument $x=3\theta$ the R516 label is holomorphic on the closed widths $.000245$ south and $.0018$ north. Its complex derivative is bounded respectively by $1.028688(2.886991)(2.516368)$ and $1.028688(1.137465)$, using the input and output maps of R509 on their certified strips.

Let $y$ be the Möbius angle used in the original source polynomial. On both strips $|dy/dx|<2.517$. For any root trace $\sum f_j\cos(jy)$ or sine trace, the difference between its value at $x+it$ and its value at $x$ is bounded by $\sum|f_j|j d_y e^{jd_y}$, where $d_y=2.517|t|$. The checker differentiates the actual source in material $\theta$ before applying this bound. With $W=2(v+c_*)-(v_\tau^2+v_\theta^2)/w^2$, $C=(v_{\theta\theta}+uv_\tau)/w^2-1$ and $Q=-wC/\sqrt W$, it bounds the real-to-complex differences in $W$ and $C$. For $d=|\Delta W|$ and real $W\ge W_l$ it uses the principal root, $\Re\sqrt{W+\Delta W}\ge\sqrt{W_l-d}$. Thus $|\Delta\sqrt W|\le d/(\sqrt{W_l}+\sqrt{W_l-d})$. The real bound $W_l=.631575929$ includes the constant shift of the original physical field. The real derivative bounds used for the center values are $|v_\tau|/w<1.511$ and $|v_\theta|/w<.512$. All 96 angular harmonics and the full contribution from the polar balance of the radial trial enter.

For $\Phi'=Q/q_0$ these bounds give $\Re\Phi'>.69480315$ south and $.79065599$ north. The map is univalent on each strip by integrating its derivative along straight segments. The images of the boundary lines stay above and below the lines of heights $\pm d\inf\Re\Phi'$, respectively, by vertical integration. Periodicity gives the entire intermediate strip, for example by the argument principle on a period cylinder. In $\phi=3z$, the genuine $h=H_{\rm material}\circ\Phi^{-1}$ therefore satisfies

| Turn | Curvature half-strip | Supremum of $|h'|$ |
|---|---:|---:|
| South | $.00017022677$ | $10.756$ |
| North | $.00142318078$ | $1.480$ |

## Finite signed prices

Let $V_0(z)=\mathcal V(0,z)$ and $\hat V_0$ its true-label counterpart. If the curvature chart has $|\mathcal V(X,z)-V_0(z)|\le K|X|$ in the window used, then throughout that window
$$
 |\widehat{\mathcal V}(\hat X,\hat z)-\hat V_0(\hat z)|
 \le(LK+D)|\hat X| .
$$
These are explicit conversion prices. Establishing the curvature-chart constant $K$ on a physical radial interval is a separate input. In the table $X_{\max}$ is in the curvature chart. The true normal interval contains at least $.7551 X_{\max}$ south or $.9188 X_{\max}$ north whenever the original signed chart contains the stipulated full window.

| Turn | Side | $X_{\max}$ | $L$ | $D$ |
|---|---|---:|---:|---:|
| South | cap | $.00025$ | $2.321$ | $2741.270$ |
| South | negative curvature | $.00025$ | $2.321$ | $1013.446$ |
| North | cap | $.00025$ | $1.289$ | $219.311$ |
| North | negative curvature | $.00025$ | $1.289$ | $200.278$ |
| South | negative curvature | $.01$ | $2.351$ | $1028.719$ |
| North | negative curvature | $.01$ | $1.291$ | $209.793$ |

For the calculation write $g=h'(\phi)$, $\delta=3s$, $G=(g(\phi+\delta)+g(\phi-\delta))/2$. Then $B$ is the segment average of $g$. If $C_2,C_3$ bound $|h''|,|h'''|$ there,
$$
 |B-g|\le|\delta|^2 C_3/6,\quad |G-B|\le|\delta|^2 C_3/3,\quad
 |3\hat z-h(\phi)|\le|\delta|^2 C_2/2 .
$$
The second inequality is the integral trapezoidal error. The factor $B^2-P$ equals $(B-G)(B+G)+(g(\phi+\delta)-g(\phi-\delta))^2/4$. These identities avoid interval division by a vanishing $\delta^2$. On the negative side use the R516 real derivative bounds. On the cap, for each $|\delta|<r<\rho$ the three-lines theorem applied to $h'''$ bounds it by $C_{\rm real}^{1-|\delta|/r}(2\sup|h'|/(\rho-r)^2)^{|\delta|/r}$. Finite rational minimization over $r$ gives the prices in the receipt. Add $|\delta|C_3$ to the real second derivative bound. The displacement of the comparison point uses the actual derivative of $\hat V_0$ in normalized label, bounded by $(3/2)^{2/3}64.081581$ south and $(3/2)^{2/3}31.11542$ north. For the curvature baseline use $|V_0|\le(3/2)^{2/3}\|U_e\|_\infty\|h'\|_\infty^{4/3}$. The remaining numerator errors divided by $|X|$ are increasing upper bounds because $|\delta|^2=4|X|^3$. Every value in the table is rounded outward from rational arithmetic.

[Root trace and true strip observer](r508_physical_material_integral/turn_curvature_strip.py) · [Signed finite conversion observer](2026-12-07-e68bc6c3-amplitude-finite-curvature-warp.py) · [Combined receipt](2026-12-07-e68bc6c3-amplitude-finite-curvature-warp-receipt.json)
