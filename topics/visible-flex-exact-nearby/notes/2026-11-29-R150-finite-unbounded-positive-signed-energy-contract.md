# R150 finite. Signed infinite-tail certificate on the complete physical positive body

This is the mathematical contract for the [exact-rational row reader](../scripts/fourfold_codazzi_finite_signed_unbounded_positive_energy.py). Its inputs are the actual degree96 family coefficients on all 4650 positive body cells from [run 43615531666/1](../results/R133-supplement-actual-full-real-delta-outer-and-positive-high.md). It uses the already proved [unbounded signed collar estimate](../results/R150-finite-actual-unbounded-high-signed-root-collar-energy.md). The scientific run number and successful cutoffs are to be recorded after execution. The WVC hybrid low193 energy tests a different operator.

## A continuous physical form from the true root to the exterior

Let $a=r_*$, $t=r-a$, $R=25/8$, $n\ge97$ and $M_j=4j$. Work in the normalized real sine/cosine coefficients, with all angular indices $j\ge n$. For one fixed $\gamma\in\{1/8,1/16,1/32,1/64\}$ put
$$
 b(t)={\gamma t\over \gamma/8+t},\quad
 Q=\bigoplus_{j\ge n}\begin{pmatrix}0&1\\1&b\end{pmatrix},\qquad
 H=Q'+A_{HH}^*Q+QA_{HH}.
$$
Here $A_{HH}$ is the compression of the actual full real-family operator on these modes at each $r$, and the ordinary angular and radial $L^2$ norms are used. The proof concerns the quadratic form on the angular trigonometric core and its a priori estimate on solutions. No inverse is inferred from positivity without its actual boundary and complementary equations.

On $[a,r_b]$ all four profiles satisfy $b\le8t$, $b'\ge8/(1+512h)^2$ with $h=9/10^6$. The original signed collar proof applies unchanged with its same loss $3.2684603122$. Indeed $8/(1+512h)^2-3.2684603122>4.65$. For any $n\ge97$ this gives
$$
 H\ \ge\ \bigoplus_{j\ge n}\operatorname{diag}(1.245\,M_j,\ 4.65(1+M_jt)).
\tag{1}
$$

## Two rigorous simultaneous component estimates on each body cell

Write $\eta>0$ for the complete optical speed. Take original bounds $A,E,L$ for the pointwise suprema of the two diagonal local reactions and the normalized mixed reaction; $D_1$ bounds $\|d_\phi\|_\infty$, and $P$ is the saved \texttt{primitive_raw_L2} product bound. The two multipliers adjacent to the true nonzero primitive have degree at most96. Its first intermediate index satisfies $k\ge n-96$ on these inputs, so the same product proof that used $\|\partial_\phi^{-1}\|\le1/4$ now gives $P/(n-96)$, without interchanging the factors. The independent mean rank has neither high input nor high output in this compression.

Use the complete positive interval $[K_-,K_+]$ on the cell, intersected with $[1/2000,4]$ exactly as in the original \texttt{fourfold_codazzi_repaired_positive_high_Volterra.py::inflated}. Write $b_+$ for the profile upper, $m_b$ for the derivative lower, $\eta_-$ for the speed lower, $q=1+b_+$ and $M=4n$. Define
$$
 c=\eta_-(2K_--b_+^2),\qquad
 P_2={2qP\over n-96}.
$$
If $2K_--b_+^2\le0$ this profile is unpaid. Otherwise the signed principal matrix admits the simultaneous lower pair $\eta_-M_j,\ cM_j$ by completing the $b$ cross term as in the collar proof. The angular scalar drift has exactly the same compressed matrix on both components since $j+k\ge194>192$, so its symmetric remainder is $-P_Hd_\phi P_H$ times $Q$.

One simultaneous pair of lower coefficients for $H$ is
$$
 (\eta_- -D/M) M_j,\qquad m_b-D+cM_j,\qquad
 D=q[2(A+E+(1+K_+)L)+D_1]+P_2 . \tag{2}
$$
This uses only multiplication suprema and the complete signed drift cancellation.

A second pair uses the exact same-signed Fourier structure of the mixed reactions. The local two-by-two operator on the high positive coefficients has the form
$\left(\begin{smallmatrix}A_0&-KC_0\\C_0&E_0\end{smallmatrix}\right)$, where $A_0,E_0$ are self-adjoint and $C_0^*=-C_0$, with norms at most $A,E,L$. For example the opposite-parity Fourier matrix has entries $\ell_{k-j}$ with $\ell_{-\nu}=-\ell_\nu$; every $\ell_{k+j}$ term is zero. These identities also follow directly from \texttt{multiplier_entry} and \texttt{\_local_signed_entry} of the [original coefficient definition](../scripts/fourfold_codazzi_true_collar_signed_packet_math.py). The term $K$ is angularly constant. In $Q A_{\rm loc}+A_{\rm loc}^*Q$ both order-$L$ diagonal terms therefore cancel. The upper left entry is zero, the lower right is $2b E_0$, and the off-diagonal norm is at most $A+E+b_+L$. The drift contributes at most $D_1$ off diagonal and $b_+D_1$ on the lower diagonal. Before estimating the two separate component energies, pay the full off-diagonal product using
$$
 2(A+E+b_+L+D_1)\|u\|\|v\|
 \le {\eta_-M\over4}\|u\|^2+
 {4(A+E+b_+L+D_1)^2\over\eta_-M}\|v\|^2.
$$
This gives the second simultaneous pair
$$
 \left({3\eta_-\over4}-{P_2\over M}\right)M_j,\qquad
 m_b-D_v+cM_j,\qquad
 D_v=b_+(2E+D_1)+P_2+
 {4(A+E+b_+L+D_1)^2\over\eta_-M}. \tag{3}
$$
All low family, nonzero angular and mean couplings remain available as external terms from the complementary equations.

For either pair write the last coefficient as $d+cM_j$. On a cell $t\in[t_-,t_+]$ with $t_->0$, a lower for $(d+cM_j)/(1+tM_j)$ on the entire infinite ray $M_j\ge M$ is the minimum of $c/t_+$ and
$$
 {d+cM\over 1+M T},\quad
 T=\begin{cases}t_+&d+cM\ge0,\\t_-&d+cM<0.\end{cases}
$$
This follows from monotonicity of a linear fractional function on each constant-sign region of the numerator; the switching value is zero. The reader chooses an entire simultaneous pair (2) or (3) on each cell, and takes independent minima of its two guaranteed components only after this selection. A profile with a nonpositive tested principal factor on any cell reports no global pair. All root/cover coordinates use both endpoints of the implicit original $a$.

## Actual interface and outputs

The metadata gate verifies the original signed 4650-cell result, its 11 complete gates, all 13 historical Git objects including exact original chunk SHA, and the complete original 25507783-byte compressed input SHA before loading any scientific coefficient. A streaming parser consumes exactly the original \texttt{inflated_rows} per cell, including all 3594 original interfaces. The scientific bounds use finite exact fractions from the entire printed Arb balls. Decimal radius is paid on both sides and final rational records are rounded outward on the $2^{-40}$ grid. No old Riccati, kernel, coefficient producer, or low193 calculation is called.

A positive reported pair $(c_u,c_v)$ from one whole profile gives
$$
 H\ge\bigoplus_{j\ge n}\operatorname{diag}(c_u M_j,\ c_v(1+M_j(r-a)))
 \qquad(a\le r\le25/8). \tag{4}
$$
The additional raw complement-to-this-high forcing bound is $4(n-1)\|d\|_\infty+A+E+(1+K_+)L+P$ on the body. Here the full primitive norm $P$ is necessary because the complementary input includes the mean and all low modes. Its root-collar counterpart is $4(n-1)(11/500)+1.232276+.359852$. The high mean-rank output is zero by degree96 support. The workflow reports a single whole-interval crossing bound for each $n$ alongside the body-only value. No endpoints have been assigned a zero value.

For any piecewise smooth solution, let $y=P_{\ge n}x$, $f_{\rm eff}=P_{\ge n}f+P_{\ge n}A P_{<n}x$. Integrating the exact energy identity bounds the squared left-hand norm in (4), integrated in $dr$, by the actual outer flux minus the actual root flux, plus $2\sup\|Q\|\|y\|\|f_{\rm eff}\|$. Every independent interior jump contributes its signed before-minus-after flux as well. The original regular data, independent head/mean, jumps, and all seven ports retain their own source and trace maps. The estimate does not identify low/high Schur or the negative-waist point reception with a bulk norm.
