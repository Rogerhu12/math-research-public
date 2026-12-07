# All angular modes of the remaining physical slope mismatch at the two projected solutions

At each projected nonlinear solution let $H=p_{\rm ann,out}-P_{\rm cap,out}$ on an original polar cut. Both quantities use the same physical cap-outward clock. In the table $\mathcal A_s$ is the coefficient Wiener norm with weight $e^{s|j|}$ at physical frequency $3j$, and $s=\log(1.01)$. The weak mismatch is the actual nonlinear slope primitive $\mathcal D H=\int_{P_{\rm cap}}^{p_{\rm ann}}(-B_{22})W^{-3/2}\,dp$, with the sign selected by the end. Its low coefficients vanish at the solution. The table bounds its complete angular function.

| Projected solution | Cut | $\|H\|_{\mathcal A_s}/w^2$ | $\|H_\theta\|_{\mathcal A_{.005}}/w^2$ | $\|\mathcal D H\|_{\mathcal A_s}$ |
|---|---|---:|---:|---:|
| R556 ($m=3$) | South | $1.351742\,10^{-8}$ | $2.527224\,10^{-6}$ | $1.024412\,10^{-12}$ |
| R556 ($m=3$) | North | $6.034701\,10^{-9}$ | $8.243011\,10^{-7}$ | $8.205169\,10^{-14}$ |
| R562 ($m=7$) | South | $1.511145\,10^{-8}$ | $2.593141\,10^{-6}$ | $1.145217\,10^{-12}$ |
| R562 ($m=7$) | North | $8.246854\,10^{-9}$ | $9.070351\,10^{-7}$ | $1.121299\,10^{-13}$ |

The wavenumber cutoff applies to the solved equations. Both the test recovery and the tail estimates here use the entire genuine Dirichlet-to-Neumann map. The two states are the respective irrationally locked solutions defined in the corrected shooting coordinates. [R556](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) · [R562](../results/R562-eight-nonlinear-material-modes-on-the-complete-meridian-and-both-true-caps.md) · [Shooting coordinates](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

## Separate the genuinely high output before estimating the low part

At the north scale $(v,p)$ by $\lambda=e^{-2G}$, where $G$ is the constant terminal log-radius change, to use the original polar metric. At the south take $\lambda=1$. The exact identity $P_{e^Gw_b}(v)=e^{2G}P_{w_b}(e^{-2G}v)$ preserves $H/w^2$. In this paragraph hats indicate normalized variables. At a cut the compact shell vanishes, and both the signed quintic and the solved displacement have angular index at most $m$. Put $h=\hat v-v_b$ and $R_b=P_b(v_b)^\circ-|D|v_b^\circ$, where $D$ is the material angular derivative and $P_b$ the genuine fixed-metric cap map. Then the exact high-frequency slope identity is
$$
 P_{>m}\hat H=P_{>m}\{\lambda H_b+(\lambda-1)R_b-
       [P_b(v_b+h)^\circ-P_b(v_b)^\circ-|D|h^\circ]\}.
$$
This uses the actual difference of the complete cap output with the same principal angular term removed at both ends of the segment.

The R506 southern observer bounds the full baseline signed weak Wiener force by $8.46263\,10^{-13}$. The tightened R512 northern observer gives $4.828840\,10^{-14}$. Their source computes $(a_*+\delta a)\,\mathrm{full}$ with a nonnegative multiplier error, where $\mathrm{full}$ directly bounds $\|H_b\|_{\mathcal A_s}$, including its mean and analytic tail. Therefore $\|H_b\|_{\mathcal A_s}\le E_b$ by dividing the two reported force bounds by $.225$ and $.143$, respectively. Both are lower bounds for the observers' constant $a_*$. [Signed full cap evaluator](2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs) · [Northern terminal-radius improvement](2026-12-07-e68bc6c3-R487-final-radius-particular-response.md)

Integrate the genuine R484 tangent estimates along the full trace segment. Use the normalized nonconstant variation
$$ U_h=(\|h_{\theta\theta}\|_{\mathcal A_s}+\|h_\theta\|_{\mathcal A_s})/(w_-\rho_-\,2.09),
 \qquad t_h=|\langle h\rangle|/2.09^2.$$
For the last bracket above its derivative in $\theta$ has norm at most
$R=w_+\rho_+\,2.12(.0431 U_h+.00027t_h)$. Along the baseline trace segment from a constant at the same mean to $v_b$, use $.00297$ for the normalized angular variation, giving $\|\partial_\theta R_b\|_{\mathcal A_s}\le R_0=w_+\rho_+\,2.12(.0431)(.00297)$. The constant has zero oscillatory output. In bounding $R_0$, the input may be taken at any center on the baseline segment: the already paid R559 trace bounds, including the ratio of extremal centers, are smaller than $.00297$. Along the new segment the code also checks $|d_0|>2.1031$ and the full curvature chart bound. The four upper bounds on $U_h$ are $3.013\,10^{-7},5.110\,10^{-7},1.022\,10^{-6},1.938\,10^{-6}$. They follow from the two original cut rows of the R539 outer Green bound with the factor two, the respective product radii $2.135727\,10^{-9},3.465329\,10^{-9}$, the signed quintic jet magnitudes, and the finite Fourier embedding $1.01^m\sqrt{2m}$ on mean-free rows. [Complete R484 graph](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [True polar cut and scale formulas](2026-12-07-e68bc6c3-R556-raw-polar-response.mjs) · [Polar Green rows](2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs)

It follows with $N=3(m+1)$ that
$$ \|P_{>m}\hat H\|_{\mathcal A_s}
   \le |\lambda|E_b+[R+|\lambda-1|R_0]/N. $$
For its first angular derivative in the smaller weight replace $E_b$ by $3E_b/[e(s-.005)]$ and omit the division by $N$. The factor comes from the supremum of $3j e^{-(s-.005)j}$ over nonnegative real $j$.

## Use the solved projection of the actual primitive

The primitive multiplier is the averaged $-CW^{-3/2}$ on the interval of slopes with fixed trace, angular derivatives and metric. In normalized variables put $a_c=\rho/(w_b d_0^2)>0$ at the current cap. On the true cap its value divided by $a_c$ is $(1+a)/(1+D)^2$, where $a,D$ are the full R484 curvature and support-function corrections. The relative angular norm of its deviation from one is at most $(1+\|a\|)/(1-\|D\|)^2-1$. The intermediate slopes change this bound by the R559 relative factor $(1+t_B)(1-t_W)^{-3/2}$, valid on the entire closed segment in the Wiener algebra. Here $t_B$ bounds the relative change of $C$, $t_W$ the relative change of $W$. The preliminary slope-gap bound used to obtain them is independent of projection. It includes the complete R484 mean normal row, the principal part, the complete oscillatory remainder, and the annular slope change. The directed computation gives $\epsilon=\|\hat{\mathcal D}/a_c-1\|_{\mathcal A_s}<.001213$ in either south case and $<.000147$ in either north case. All comparisons include the actual mean and the physical homothety.

The solved end equation is $P_m(\hat{\mathcal D}\hat H)=0$. Since the Fourier projection is contractive and the Wiener norm splits over complementary modes,
$$
 \|P_m\hat H\|_{\mathcal A_s}\le\epsilon\|\hat H\|_{\mathcal A_s},
 \qquad
 \|\hat H\|_{\mathcal A_s}\le\frac{\|P_{>m}\hat H\|_{\mathcal A_s}}{1-\epsilon}.
$$
Differentiating the low part costs at most $3m\epsilon\|\hat H\|_{\mathcal A_s}$. Returning to the physical metric scales the normalized primitive by $e^{-G}$; the source allows $e^{2|G|}$. This proves all table entries.

For arbitrary fields through angular index 15, the two exterior seam terms in the derivative of the primitive have a joint material $H^1$ form norm below $6.692\,10^{-8}$ at R556 and $7.481\,10^{-8}$ at R562. Indeed the two coefficients, in absolute value, are bounded by $J_{\max}|H|/w^2$ on $z_\theta\phi_\theta$ and $3|C|_{\max}(W^{-5/2})_{\max}|H|$ on $z\phi$. On both slope segments $W>4.40$, $J<.11$, $|C|<3.860$ and $W^{-5/2}<.027$. The real bounds follow also from the cut formulas above, $|d_0|>2.1031$, $\|D\|<.0000012$ and the preliminary gap. The tangential test costs $45$ in squared $H^{1/2}$ trace norm, and the two-cut trace pair costs $1.0000161$ in squared material norm. One takes the maximum over the respective cuts. This finite-input estimate treats the two seam terms in addition to the natural cap response. Their tangential order requires a frequency-dependent price. [Exact boundary derivative](2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md) · [160-bit calculation](2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.mjs) · [Directed receipt](2026-12-07-e68bc6c3-R562-complete-projected-polar-gap-receipt.json)

## Natural small-cap derivative on all angles

At the physical cut use the natural conormal of the genuine cap in the original material angle, with its outward normal and normalized angular measure. Its Dirichlet-to-Neumann operator changes from R497 by less than $1.884\,10^{-7}$ south and $1.990\,10^{-7}$ north at R556, or $6.382\,10^{-7}$ south and $7.534\,10^{-7}$ north at R562. These are operator norms $H^{1/2}\to H^{-1/2}$ on the whole cut. The geometry here runs from the pole to the original cut.

First normalize the northern homothety as above. With $\Delta A$ the change of its angular curvature input at the cut, the R478 contraction bounds $\|\delta a\|+\|\delta b\|\le 2\|\Delta A\|e^{t/2}/.909$ on the entire half-cylinder $t\le0$. R484 gives $\|\Delta A\|\le U_h/.989153+.003000411|\Delta\log|d_0||$. The radial curvature coordinate is $s=(c+b^2)/(1+a)$, with $|c|\le1$, $|a|+|b|<.007$. Differentiation shows that each row sum in the difference of the curvature matrix $\left(\begin{smallmatrix}s&b\\b&1+a\end{smallmatrix}\right)$ is at most $L e^{t/2}$, $L=1.016(2/.909)\|\Delta A\|$.

Express the position relative to the axis center in its own moving frame as $(Y_U,Y_V,Y_N)$. Its meridional ODE has common inhomogeneous term $(w,0,0)$ and skew-symmetric coefficient with entries from $\rho s,\rho b$. The difference of those two coefficients has norm at most $\rho L e^{t/2}$. At the cut the three components are $P_b(v)/w$, $v_\theta/w$, $d_0(1+D)$. Their respective variations are bounded by
$$
 d_U=d_V+2.12\rho\bigl[(1.001t_h+.0141U_h)/.9997+
                        (.0431U_h+.00027t_h)/3\bigr],\quad
 d_V=\rho\,2.09 U_h/4,\quad
 d_N=1.0000012|\Delta d_0|+2.104(.000343201\|\Delta A\|+
                           4.128\,10^{-7}|\Delta\log|d_0||).
$$
The factor $1/4$ uses $\|h_{\theta\theta}\|\ge3\|h_\theta\|$ and the definition of $U_h$. The length of an inward meridian is below $.0184$. R484's cut reconstruction yields $|Y|<2.14$ throughout. Since $\rho(t)\le\rho(0)e^{.999t}$, variation of constants gives the full cap bound
$$ |\delta Y_N|\le E_Y=d_U+d_V+d_N+2.14\,\rho(0)L/1.499. $$
The same real frame ODE in each cap gives $|Y_N/d_0-1|<.02$: the cut deviation is at most $.0000012$, and $|\partial_tY_N|\le1.016\rho\,2.14$. Thus $|Y_N|>2.06$ throughout. The variation of the orthonormal second form is at most $(\rho/w)L$. These estimates use real solutions and the entire R478 Volterra histories.

At a genuine cap the Gauss density vanishes pointwise, $B=Y_N\,II$ and $W=Y_N^2$. Write the positive gradient matrix of the natural form as $A=\operatorname{cof}(II)/|Y_N|^2$ with the positive-curvature normal convention. Its potential has absolute value $2k/|Y_N|^3$. We have
$$
 \|\Delta A\|_\infty\le(\rho/w)_{\max}[L/2.06^2+2.032E_Y/2.06^3],
 \qquad |\Delta V|\le6k E_Y/2.06^4.
$$
Moreover $\|A/a_*-I\|_\infty<.061$ for the constant $a_*=(\rho/w)_{\rm cut}/d_0^2$ of each individual cap. Indeed the normalized curvature matrix is within $.016$ of the identity by R478, $|Y_N/d_0-1|<.02$, and the ratio of $\rho/w$ to its cut value lies in $(.999,1.001)$ by the explicit R478 radius. In particular $a_*\ge(\rho/w)_{\min}/2.104^2$.

For any Dirichlet input of unit $H^{1/2}$ norm let $E h$ be the flat harmonic extension, including its constant mode. It has gradient norm at most one and slice $L^2$ norm at most one. For a zero-boundary field $z$, Cauchy–Schwarz along each meridian gives $\int k |z|^2\le k_0\|\nabla z\|^2/\alpha^2$, where $k_0=.0004$, $\alpha=1.998$ and $k(t)\le k_0e^{\alpha t}$. The true solution is $Eh+z$. Test its weak equation on $z$ and subtract the constant-coefficient flat harmonic identity. With $v_0=2/2.06^3$ this gives
$$
 \|\nabla z\|\le Z=
 \frac{.061+v_0k_0/(a_*\alpha^{3/2})}{.939-v_0k_0/(a_*\alpha^2)} .
$$
Thus the true gradient and $\sqrt k$-weighted value norms are bounded by $g=1+Z$ and $b=\sqrt{k_0/\alpha}+Z\sqrt{k_0}/\alpha$. The same coercivity gives uniqueness at zero trace. The analytic-cap derivative for smooth finite data is the finite-energy solution. Density gives the full trace-space map. Applying Green's identity once to each of the two true solutions bounds the natural conormal difference by $g^2\|\Delta A\|_\infty+6b^2 E_Y/2.06^4$. For the northern physical problem the entire canonical form scales by $e^{-3G}$. Its unscaled norm is below $.30$ by the same energy bounds.

The R512 baseline raw cut derivative also has a complete difference from its own natural one. Let $d_b=E_b/w_-^2$. Its slope mismatch costs $d_b$ in $\mathcal A_s$, and its angular derivative costs $224d_b$ in $\mathcal A_{.005}$. In the R519 identity $T_b-\Lambda_b=m_b\Lambda_b+n_b\partial_\theta$, the same relative $C,W$ calculations as above give $\|m_b\|<d_b$ and $\|n_b\|<.112(224+.02)d_b$ in the smaller weight. Here $|Y_N|>2.1030$ at the cut and the mixed curvature ratio is below $.02$. Multiplication on $H^{\pm1/2}$ costs at most $11$ times that Wiener norm, since $\sup_{j\ge0}(1+3j)^{1/2}e^{-.005j}<11$. The baseline raw errors are consequently below $3.132\,10^{-6}$ and $9.956\,10^{-7}$. Combining the baseline change, the true natural difference, and the two seam terms yields a total cut field-derivative difference on angular indices $0,\ldots,15$ of $3.387\,10^{-6}$ at R556 and $3.845\,10^{-6}$ at R562. Adding the annular body change, including $10^{-8}$ for the original angular correction, gives $7.230\,10^{-5}$ and $2.805\,10^{-4}$, respectively. The two parameter columns and the remaining nodal spectral question are separate. [Cap comparison source](2026-12-07-e68bc6c3-R562-natural-polar-transfer.mjs) · [Short receipt](2026-12-07-e68bc6c3-R562-natural-polar-transfer-receipt.json) · [Annular form transfer](2026-12-07-e68bc6c3-R562-whole-material-body-transfer.md)
