# R510. A physical weak price for a full annular Newton direction, including conformal controls and the auxiliary border

Use the R497 scalar $v_b$ and its actual physical metric $g_b$ (state SHA-256 *27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203*). At an anchor $v=v_b+c$, $|c|\le10^{-8}$, start with auxiliary coefficient zero. Let $h$ be the scalar step, $\gamma$ a radial log-radius step and $\delta\kappa$ the proposed auxiliary step. Use the true material norm
$$
 \|\varphi\|_1^2=\int\!(|\varphi_\tau|^2+|\varphi_\theta|^2+|\varphi|^2)\,\frac{d\theta\,d\tau}{2\pi}
$$
on the complete annulus, with $\theta$ the physical material angle. This is the full-field norm before the low nodal reduction in R496. Write $\epsilon\le10^{-5}$ for a common upper bound for $|h|$, both orthonormal components of $\nabla h$, both material first derivatives $|h_i|/w^2$, all three orthonormal entries of $\nabla^2 h$, and $|\gamma|,|\gamma'|/w,|\gamma''|/w^2$. The last three entries apply to the **total** radial variation, including any combination of the actual R487 controls or the positive-annulus control in R507. The separate scalar $|\delta\kappa|$ appears explicitly below.

Let $r$ be the complete normalized linear defect, including the specified scalar, metric and auxiliary columns of R501; it is written explicitly below. The new actual material B2 residual, after exactly undoing its invertible angular output diffeomorphism and dividing by the current nonzero $l$, has dual norm bounded by
$$
 e^{29.593\epsilon}(1+3163.40\epsilon)
 \left[\|w^2r\|_{H^{-1}}+
      777.747\,\epsilon^2+248.956\,\|F\|_\infty\epsilon+
      556.546\,|\delta\kappa|\epsilon\right].                    \tag{1}
$$
For a fixed metric the quadratic coefficient becomes **43.743** and the coefficient of $\|F\|_\infty\epsilon$ becomes **91.273**. The actual $F$ is the raw Gauss residual at the current anchor, bounded there by $1.884828\cdot10^{-9}+4.954|c|$ by R497 and R506. Thus (1) does not differentiate this small forcing. At the finite numerical anchor with its original $\kappa_0=-4.361545677185582\cdot10^{-14}$ rather than zero, an additional $3.59\cdot10^{-8}\epsilon$ inside the brackets suffices for the full B2 linear row, as detailed below.

These are directional estimates for real material fields. The two actual cap DN remainders, the finite gauge/phase residuals and a full inverse from all residuals to the stated jet norm have to be supplied when making a nonlinear existence argument.

## Undoing the output changes and applying the weak divergence once

Write $B=\operatorname{Hess}_g v-g=\left(\begin{smallmatrix}A&M\\M&C\end{smallmatrix}\right)$, $W=2v-|\nabla v|^2$, $N=F/W^{3/2}$, $l=(-C)^{-\chi}$, with the same $\chi$ and fixed material profile $Z$ as in [R501](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md). Here the anchor has $l=l_b$. Let $Q_b=\sqrt W Z/(4v^2)$. With $\dot W_g=2\gamma|\nabla v|^2$, $\dot C_g=-2\gamma(C+1)+\gamma'v_\tau/w^2$, put
$$
 r=N+\widetilde Lh+\dot F_g/W^{3/2}
        +N(2\gamma-3\dot W_g/(2W)-\chi\dot C_g/C)+\delta\kappa Q_b .
$$
The dot means the full derivative at fixed $v$. These signs match the original material row $-w^2N+\kappa b$, $b=-w^2Q_b$, after division by $-w^2$. For the true nonlinear B2 equation the angular pullback and positive output multiplier are invertible. After removing these changes the new scalar forcing is $\kappa' Q'(l_b/l')$ with $Q'=\sqrt{W'}Z/[4(v+h)^2]$. Primes here denote the updated geometry; a radial derivative of $\gamma$ still uses a prime.

First set $\gamma=0$. The exact R476/R501 differential gives
$$
 \frac{F(v+h,g)}{W^{3/2}}
 =N+\widetilde Lh +\frac{3F}{W^{5/2}}(h-\nabla v\cdot\nabla h)
  +\operatorname{div}_g\!\left(\frac{\chi F}{CW^{3/2}}\Pi_\theta\nabla h\right)
  +\frac{h_{ss}^{\rm Hess}h_{\theta\theta}^{\rm Hess}-(h_{s\theta}^{\rm Hess})^2+
                    K|\nabla h|^2}{W^{3/2}}.                     \tag{2}
$$
Superscript Hess denotes an orthonormal Hessian entry. The determinant contains no square of $h^{\rm Hess}_{ss}$. R506 certifies $|K|<2.477$ on the full metric. Consequently the raw quadratic numerator in (2) costs $6.954\epsilon^2$. Multiplying the divergence by $w^2$ gives exactly $\partial_\theta[\chi Fh_\theta/(CW^{3/2})]$. Testing against $\varphi$ and integrating in the periodic material angle once puts this derivative entirely on $\varphi$. There is no contribution from either radial cut.

For the simultaneous conformal step write $q=\gamma''/w^2$, $\delta=e^{2\gamma}-1$, $e_2=\delta-2\gamma$, $W_1=2h-2\nabla v\cdot\nabla h$, $W_2=-|\nabla h|^2$. Let
$$
 D(f)=\frac{\gamma'}{w^2}\begin{pmatrix}-f_\tau&-f_\theta\\-f_\theta&f_\tau\end{pmatrix},
 \qquad T_1=\operatorname{Hess}h+D(v)-2\gamma I,\qquad T_2=D(h)-e_2I .
$$
The [exact joint raw determinant identity](../notes/2026-12-06-e68bc6c3-amplitude-raw-gauss-newton-update.md) gives the quadratic part of $e^{4\gamma}F'$ as
$$
 R_2=\operatorname{cof}B:T_2+\det(T_1+T_2)
       -K(W_2+2ve_2+2h\delta)+q[W_1+W_2+2(v+h)\delta].
$$
With the same divergence and scalar old-residual term as in (2), adding the metric columns to $r$ leaves the extra old-residual term
$$
 N(2\gamma+3\dot W_g/(2W)+\chi\dot C_g/C).
$$
This accounts also for the $4\gamma F$ from differentiating $e^{4\gamma}F'$. The current real bounds are $W>.63154$, $-C>.38821$, $|A|<8.152$, $|M|<1.141$, $|C|<7.525$, $|v_\tau|/w<1.512$, $|v_\theta|/w<.513$, $.58740<v<2.21212$. Using $|\delta|\le2.00003\epsilon$ and $|e_2|\le2.0001\epsilon^2$ gives $|R_2|<123.642\epsilon^2$. The [directed calculator](../notes/2026-12-06-e68bc6c3-amplitude-weak-directional-newton-prices.mjs) shows each contribution separately.

For clarity, let $J_1=\|w\|_2$, $J_2=\|w^2\|_2$ in the material measure. Integrating the genuine support-metric ladder on 1536 full radial subintervals gives $J_1<2.467609$, $J_2<3.156999$. The integration slightly extends both cuts and uses the admissible radius ratio $1.0000201$ from R503, including the corrected northern $\sqrt{\tfrac{167}{400}+\tfrac{233}{400}\cosh(2s)+\tfrac34\sinh(2s)}$ in the denominator. It may enlarge a positive integral. Multiplying the quadratic by $J_2/W_{\min}^{3/2}$ gives the quadratic coefficients of (1). For the old residual let $P=1.512$, $D=.513$, $C_m=.38821$, $W_m=.63154$. The zeroth- and first-order coefficients before taking their Euclidean norm are bounded by
$$
 J_2\,\frac{3(1+P+D)}{W_m^{5/2}},\qquad
 J_1\,\frac1{C_mW_m^{3/2}} .
$$
For a simultaneous metric increment add to the first coefficient
$$
 \frac{J_2}{W_m^{3/2}}\left[2+\frac{3(P^2+D^2)}{W_m}
           +2(1+1/C_m)+P/C_m\right].
$$
Taking the Euclidean norm matches the joint $\|\varphi\|_2,\|\varphi_\theta\|_2$ test in (1), including their distinct radial weights.

## The auxiliary forcing and restoration of the genuine weak norm

Before restoring the final normalized material row, the new auxiliary coefficient is $w^2 Q_b$ times
$$
 L=e^{4\gamma}(W'/W)^2\big(v/(v+h)\big)^2(l_b/l').
$$
Here $(l_b/l')=(C'/C)^\chi$ on the real physical chart. This explicitly retains the actual effective profile of B2 from R501. The ratio is independent of the value of $Z$: the identity extends through every zero of $Z$ and involves no division by $Z$. Bounds $|Q_b|\le\sqrt{4.42428}\,1.99948/(4(.5874)^2)$ and $|L-1|\le|\log L|e^{|\log L|}$ give
$$
 \|w^2 Q_b(L-1)\|_2<556.546\,\epsilon .
$$
For example with $G=\sqrt{P^2+D^2}$, $z=\sqrt2$ and $e_*=10^{-5}$ use
$$
 |\delta W|\le b_W\epsilon,\quad
 b_W=2+2.00003G^2+2e^{2e_*}Gz+2e^{2e_*}e_*.
$$
The source bounds $|\log L|/\epsilon$ by $6+2b_W/(W_m-b_We_*)+2/(v_m-e_*)+d_T/(C_m-d_Te_*)$ with $d_T=P+3+3.0001e_*$. This also ensures the real fractional power is well defined.

If the starting coefficient is the actual finite $\kappa_0$ and the next one is $\kappa_0+\delta\kappa$, include the full B2 scalar and metric derivatives in $r$. In addition to the $\delta\kappa$ payment there is the same $556.546|\kappa_0|\epsilon$ and the linear $\kappa_0$ forcing terms. R501 already bounds the two extra pullback terms on the narrower complex strip by $1.13\cdot10^{-8}\epsilon$ for that $\kappa_0$. For this **real** estimate one can use the same bound directly from its real coefficient estimates for $X_h,Y_h$ in the graph norm and the frozen background angular coefficients. The remaining terms are $\kappa_0Q_b[(h-\nabla v\cdot\nabla h)/W-2h/v+2\gamma+\dot W_g/(2W)]$, bounded by $45|\kappa_0|\epsilon$ pointwise. Multiply the pointwise fees by $J_2$ to obtain the stated $3.59\cdot10^{-8}\epsilon$ extra. At an anchor with the auxiliary coefficient reset to zero this term vanishes. Discarding a newly solved $\delta\kappa$ without its linear source is not implicit in (1).

The estimate so far bounds the dual norm of the material distribution
$$
 E^\#=w^2 e^{4\gamma}W^{-3/2}
      [F'+\kappa' (W')^2Z(l_b/l')/(4(v+h)^2)] .
$$
The new physical normalized material residual is $\rho E^\#$, where $\rho=e^{-2\gamma}(W/W')^{3/2}$. In the flat material gradient norm the actual bounds are
$$
 |\log\rho|\le29.593\epsilon,\qquad
 |\nabla_{\rm flat}\log\rho|<3163.40\epsilon .
$$
To verify the latter estimate, $\|\operatorname{Hess}v\|_{\rm op}<10.294$, $\|\operatorname{Hess}h\|_{\rm op}\le2\epsilon$. Differentiate $W'=2(v+h)-e^{-2\gamma}|\nabla(v+h)|_g^2$ once in the **base** orthonormal frame. With $E=e^{2e_*}$ and $D_H=10.294$ one obtains
$$
 \|\nabla (W'-W)\|/\epsilon\le
  2z+2(2.00003)D_HG+2ED_Hz+4E(G+ze_*)+2E(G+ze_*)^2 .
$$
Also $\|\nabla W\|\le2G(1+D_H)$. Substitute these bounds into $\nabla\log\rho=-2\nabla\gamma+(3/2)(\nabla W/W-\nabla W'/W')$, and multiply by $w<1.722$ to convert to the flat material gradient. Thus on the test space multiplication by $\rho$ has norm at most $e^{29.593\epsilon}(1+3163.40\epsilon)$, by the product rule. Duality gives (1), with no derivative of the linear defect and no third derivative of the Newton step. The [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-weak-directional-newton-prices-receipt.json) gives each coefficient and the two radial integrals.

All statements refer to the indicated anchor at its physical metric. In a further iteration the new base, linear inverse, frozen material weights and trace responses must satisfy their own prices. At $\epsilon=10^{-7}$ the pure quadratic coefficients in (1), conditionally multiplied by a complete inverse norm of $10^3$, would consume less than $.00438$ of the previous step size at fixed metric or $.0778$ with conformal controls. No complete inverse of that size is asserted.
