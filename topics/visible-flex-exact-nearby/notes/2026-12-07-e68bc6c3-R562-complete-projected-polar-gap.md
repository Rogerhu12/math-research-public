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
