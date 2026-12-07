# Physical source sign and the centers of the projected shooting estimates

The signed R539 estimate controls the shooting error about $v_b-q_m+\Gamma A_m$. Earlier formulas applied that estimate about $v_b+q_m+\Gamma A_m$. The same physical projected equations, genuine cap equations, gauges and irrational rotation have solutions in the corrected tubes below. The external auxiliary profile keeps its original value from the positive-quintic smooth trial for each prescribed control. The root and clock are those of the solved physical metric.

| Material equations and control | Bound for $\|(\hat z,16\delta\eta,\delta\kappa)\|$ from the negative-quintic center | Bound for $\|(z_+,16\delta\eta,\delta\kappa)\|$ from the original positive-quintic center |
|---|---:|---:|
| R549, $m=3$, original two-control rectangle | $3.005667\,10^{-9}$ | $3.253667\,10^{-9}$ |
| R556, $m=3$, whole $\lvert x\rvert\le6\,10^{-6}$ | $3.592606\,10^{-9}$ | $3.840606\,10^{-9}$ |
| R556, $m=3$, $\rho=\alpha_{1693}$ with $\lvert x\rvert<3.25\,10^{-6}$ | $2.135727\,10^{-9}$ | $2.383727\,10^{-9}$ |
| R562, $m=7$, first moderate shell $\lvert x\rvert\le6\,10^{-6}$ | $6.47610\,10^{-9}$ | $6.70150\,10^{-9}$ |
| R562, $m=7$, first moderate shell $\lvert x\rvert\le3.25\,10^{-6}$ | $5.48307\,10^{-9}$ | $5.70847\,10^{-9}$ |
| R562, $m=7$, northern crossing shell $\rho=\alpha_{1693}$ with $\lvert\xi\rvert<3.30\,10^{-6}$ | $3.465329\,10^{-9}$ | $3.690729\,10^{-9}$ |

Every entry uses the complete cut-to-cut material $H^1(d\tau\,d\theta/(2\pi))$ product with the two listed Euclidean coordinates. R556 and the crossing-shell R562 solution have different fields and controls. Each has a common zero of its own projected equations and rotation row.

## Orientation of the full weak load

Write $J=W^{-3/2}$, $F=XC-M^2-KW$, $X=B_{11}$, $M=B_{12}$ and $C=B_{22}<0$. R506's annular load is $+w^2JF$. The R512 bilinear form has meridional-gradient entry $-CJ$ after integration by parts, so its strong second-derivative coefficient is $+CJ$. The constant scalar test direction gives another check. Differentiation of the actual density under $v\mapsto v+c$ gives $-(2k+3w^2F/W)J$, exactly its R512 potential entry. The corrected angular divergence and the small raw versus corrected derivative costs retain their signs and their earlier bounds. [Material field assembly](2026-12-06-e68bc6c3-R487-low-schur-field.mjs)

For the cap slope use the outward clock of the cap, with $\sigma_c=+1$ in the south and $-1$ in the north. Write the slope discrepancy as $\sigma_c p-P_{\rm cap}$. Its source is the signed, negative radial conormal times this discrepancy. The code returns $-a_*(\sigma_c p-P_{\rm cap})$ with the previously enclosed variation of the true multiplier, $a_*>0$. The outward boundary term from the annular second derivative is $-\sigma_c CJ\,\delta p$. The cap primitive contributes $+\sigma_c CJ\,\delta p$ at the common slope. This checks the orientation at both ends; the finite discrepancy in the two multipliers already has its own cap price. The center and amplitude gauge errors enter the validator through the absolute bounds $4.419\,10^{-16}$ and $8.747\,10^{-17}$. The signed left-frame evaluation also adds their absolute values times the moduli of the corresponding left coordinates. [Signed cap source](2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs) · [Full material validator](2026-12-07-e68bc6c3-R487-specific-material-newton-validation.py)

Let $B$ be the original R512 operator, $f$ this complete load, and $q^{\rm full}=(q_m,a,b)$ the selected quintic with both product parameters. The validator subtracts the volume load and both signed boundary loads from the trial response. Thus $Bq^{\rm full}=f+r$. The signed first projection proves
$$
 \|B^{-1}r\|<9.07365\,10^{-10}\quad(m=3),\qquad
 \|B^{-1}r\|<1.720428\,10^{-9}\quad(m=7).
$$
The parameter restoration $e$ in R539 and R556 bounds the two coordinates $(a,b)$ alone. In particular it cannot turn $f+B(q_m,0,0)$ into a small signed residual. [Signed projection and reconstruction](2026-12-07-e68bc6c3-R539-signed-first-projection.md)

## Corrected shooting coordinates

Keep the physical control, the original nonlinear equations and the original external column fixed. Use the affine coordinates
$$
 v=v_b-q_m+\Gamma A_m+\hat z
   =v_b+q_m+\Gamma A_m+z_+,\qquad z_+=\hat z-2q_m.
$$
At zero shell and zero additional parameters, let $\mathcal N$ be the raw weak system, and let $T(-q_m)$ be its nonlinear Taylor remainder from $v_b$. The identity that enters the signed estimate is
$$
 \mathcal N(v_b-q_m)=
 -r+B(0,a,b)+(B-D\mathcal N(v_b))(q_m,0,0)+T(-q_m).
$$
This identity includes the gauge rows. For them the Taylor remainder vanishes. Restoring the discarded parameters in the linear comparison costs $e<1.336288\,10^{-11},1.212665\,10^{-11}$. The bounds on the off-shell derivative, the quadratic term and the two complete cap remainders use absolute jets of $q_m$. At zero shell their combined non-parameter cost in the R539 transfer is $1.176\,10^{-16}+4\,10^{-16}+10^{-15}$ or $1.110\,10^{-16}+4\,10^{-16}+10^{-15}$. The transfer factor $1+\|L^{-1}\|\,\|L-B\|$ consequently multiplies precisely the printed signed estimate.

The compact-column comparisons use $Bh_i+b_i$ for the simultaneous field and metric variation $(A_m d_i,d_i)$. Their sign convention stays fixed. Their changes along the shell are estimated by interval enclosures of the true coefficients. The expanded moderate-shell kernel encloses the original quintic and each of its derivatives by a ball centered at zero. The crossing-shell bounds use the same absolute frame increments. For example the strong shell-free source uses the determinant identity with the sum $(|X_b|+|C_b|+2|M_b|)H+2H^2$ and a bound on $|\delta W|$, with $H=1.0061\,10^{-9}$. The cost $w^2 |F|/W^{3/2}<7.33\,10^{-9}$ on the shell support thus holds for either sign. The genuine caps are evaluated for real traces on a complex disk centered at the original trace with both signs of its parameter allowed. These facts apply the same inverse transfer, strong tube boundary estimates and finite shooting degree to $(\hat z,\delta\eta,\delta\kappa)$. The cut primitives and turning circles are evaluated on the resulting total field. [Strong source](2026-12-07-e68bc6c3-R540-complete-material-residual.md) · [Moderate-shell column](2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) · [Crossing-shell calculation](2026-12-07-e68bc6c3-R562-crossing-turn-lock.md)

In particular the external column $l_b b_b/l_x$ is the original prescribed function of the control. It is used for both choices of shooting coordinates. There is no rescaling of its coefficient in a coordinate translation. Bounds comparing that column to the R512 column continue to use the original positive-quintic $l_x$. If two smooth normalizing factors are compared separately, the quintic changes $C$ by at most $2.013\,10^{-9}$ between its two signs. With $-C>.387$ on the active angular correction, the relative change in $(-C)^{-\chi}$ is less than $5.21\,10^{-9}$ for $0\le\chi\le1$. This comparison is unnecessary for the fixed-column equation.

For the rotation faces the starting comparison uses $\zeta=-q_m-c_*$. Its size is bounded by $|q_m|+|c_*|$ and the derivative bounds use $|(q_m)_\tau|$, $|(q_m)_\theta|$. The endpoint values and conversion to the common northern angle primitive use the same absolute jet bounds. Thus the shell-free errors in the common primitive remain $2.634925\,10^{-10}$ and $2.535\,10^{-10}$. The signed direct physical columns, the later displacement by the full product vector, and both cap and gauge tests in the shooting degree retain their published budgets. In particular the eight-mode face at $|\xi|=3.30\,10^{-6}$ keeps its strict margin $1.6370\,10^{-10}$. [Complete foot comparison](2026-12-07-e68bc6c3-R540-first-order-physical-foot.md) · [Four-mode locked solution](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) · [Eight-mode locked solution](../results/R562-eight-nonlinear-material-modes-on-the-complete-meridian-and-both-true-caps.md)

Finally $\|q^{\rm full}\|<1.240\,10^{-10},1.127\,10^{-10}$ gives the last column of the table by the triangle inequality. The geometric field relative to $v_b+\Gamma A_m$ is $-q_m+\hat z$, so estimates already summing the magnitudes of the quintic and the solved displacement have the same budgets. A comparison to the fixed positive-quintic trial must instead bound $z_+$. Besides the norm increment in the table, the extra allowed values for its scalar, two slopes divided by $w_b$, and each frame-Hessian component are $5.70\,10^{-12},4.096\,10^{-11},4.874\,10^{-12},2.012\,10^{-9}$, respectively. The parameter coordinates stay unchanged. For example the R549 Hessian upper bound relative to the original positive-quintic trial becomes $1.448202\,10^{-5}$.

## Previously selected smooth trials

The R536 and R540 trials designated $v_b+q_m+\Gamma A_m$ are fixed data. Their original rotation and metric definitions are unchanged. For a weak estimate that had used cancellation of $Bq^{\rm full}$ against $f$ at this fixed positive trial, use $f+Bq^{\rm full}=2f+r$ and charge $2\|f\|$ before any amplification or nonlinear reconstruction. R512's full-angular body and the two signed cap rows give a dual bound $2.251637\,10^{-11}$. Adding the two gauge bounds in the product norm gives $2\|f\|<4.503275\,10^{-11}$. Thus an unamplified fixed-trial weak norm obtained by adding other absolute costs to the signed residual increases by at most this amount. For an estimate that lifted an interface source, inverted a derivative, or propagated this residual, the extra source must pass through that same operator. The negative-center shooting proof above avoids that loss. The problem of satisfying every angular equation at one physical state remains open. [Complete forcing norm](2026-12-07-e68bc6c3-R487-final-radius-particular-response.md)


For R536 this gives $4.839147\,10^{-11}$ and $4.827149\,10^{-11}$ at the two original positively signed smooth trials. For the R539 fixed-node construction the extra cost can be separated. On the zero-node test space all cut and gauge evaluations vanish, so the extra dual cost is at most $2s_0(7.608\,10^{-9})$, where $s_0=(1449\cdot3.14)^{-1}$ and the factor $7.608\,10^{-9}$ bounds the complete body in material $L^2$. In the original-grid script, with its unchanged notation, replace the two scalar assignments by
$$
 y'_{\max}=(h_Z\,\mathrm{old}+2s_0\,7.608\,10^{-9})/a_Z,\qquad
 \mathrm{total}=\mathrm{trace}\,(\mathrm{old}+4.503275\,10^{-11}+\mathrm{capShift}
          +\mathrm{cross}\,y'_{\max}+\mathrm{capEnd}).
$$
The exact rational calculation gives $y'_{\max}<6.980841\,10^{-11},7.140191\,10^{-11}$ and the fixed-node locked parameters satisfy $|x_3|<6.008215\,10^{-7}$, $|x_7|<9.883278\,10^{-7}$, both within the original closed $10^{-6}$ window. The two signed interface source bounds become $5.065621\,10^{-11}$ and $5.098829\,10^{-11}$. This calculation retains the original positive-quintic nodal traces. [Original fixed-node kernel](2026-12-07-e68bc6c3-R539-original-grid-phase-and-interface-load.py) · [Body norm](2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md)
