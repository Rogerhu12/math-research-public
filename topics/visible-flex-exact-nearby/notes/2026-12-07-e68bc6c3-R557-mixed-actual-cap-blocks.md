# Complete actual cap blocks between unequal label Fourier cuts

At the same true R556 $P_3+\alpha$ field, let $E_e$ be either complete raw or designed-grip cap graph in R557's exact Frobenius normalization. Put
$$
 {\cal B}_e(H,L)=\|\Pi_H D^{1/2}E_eD^{1/2}\Pi_L\| .
$$
Here both projections are in the actual R561 label and $D=|D_x|$. The bounds below also hold with $H,L$ interchanged. No internal Sturm or angular frequency is projected out of the true cap response.

For $H=2^{50}$ the complete bounds are:

| $L$ | South $\mathcal B_S(H,L)<$ | North $\mathcal B_N(H,L)<$ |
|---:|---:|---:|
| $2^{18}$ | .008173335176 | .069433716643 |
| $2^{19}$ | .006770835156 | .024417606988 |
| $2^{20}$ | .005830777376 | .014019500080 |
| $2^{21}$ | .005114065152 | .011460402106 |
| $2^{22}$ | .004522245978 | .010073211444 |
| $2^{24}$ | .003543288013 | .007959230543 |

Every row remains valid upon compressing either exterior range further. In particular the high exterior range may be replaced by any set of angular orders above $2^{60}$. The raw northern graph is not assumed self-adjoint: the same prices apply to its adjoint by transposition of the proved two-direction estimate.

## Actual positive-form and radial factors

Use the current full-space decomposition in [R557](../results/R557-complete-cap-forms-at-the-prescribed-nonlinear-rotation.md), with the improved radial oracle of the [wider actual collars](2026-12-07-e68bc6c3-R557-wider-positive-langer.md). For the complete positive remainder the exact factor is
$$
 E_r=W(K_0+K_1)W,\qquad \|K_0+K_1\|\le1+\gamma .
$$
The same actual $W$ occurs on both sides. The full columns
$\Pi_JD^{1/6}TW$ have the finite-plus-high norm bounds already proved. If their squared complete physical price is $p_r(J)$, the mixed block therefore has price
$$
 \sqrt{p_r(H)p_r(L)} .
$$
Each column may choose its own best spectral split; those choices are upper bounds on the same whole column, not new definitions of $W$.

Likewise the actual entire radial remainder factors as
$R_0=|R_0|^{1/2}\operatorname{sgn}(R_0)|R_0|^{1/2}$.
With the complete two-derivative finite leakage and the whole radial high continuation, its mixed price is
$\sqrt{p_0(H)p_0(L)}$. These are genuine factor estimates. No claim that two compressed operator norms control an unexamined off-diagonal block is used.

## The full moment anticommutator

Use the notation of the [complete form proof](2026-12-07-e68bc6c3-R557-full-form-in-label-fourier.md), now with R557's actual current coefficients:
$$
 K_\Delta=\tfrac12(\Delta M+M\Delta),\quad
 W=|\Delta|^{1/2},\quad M=A_1-D_1 .
$$
Thus after the actual change of angle the two terms are the products of $TW$ and $TMW$ with the sign of $\Delta$ between them. Fix one admissible Sturm cutoff $K$. Let $\ell_W(J),\ell_{MW}(J)$ be their two complete finite-input column bounds from that proof. Write
$$
 f_J=J^{-1/6}L_{1/3},\qquad
 h_K^2=\beta_2d_K^{\rm tail}
 [1+(1+v/9)/K^2]^{1/3}.
$$
The complete mixed price is at most
$$
 Q_e\left\{
 \frac{\ell_W(H)\ell_{MW}(L)+\ell_{MW}(H)\ell_W(L)}2
       +f_Hf_Lh_K^2 L_M\right\}.                 \tag{1}
$$
The true sign and $W$ commute with this spectral split. Multiplication by $M$ remains inside its whole column, including every excursion to the opposite part of the spectrum. Equation (1) therefore does not omit a mixed angular or spectral response. The code minimizes this full expression over the already certified admissible $K$.

## All four blocks of the angular kernel remainder

For the self-adjoint natural angular remainder $E_a$, the complete raw column estimates of R557 give the same constants $U_a,X_K,Y_K$ in the actual Liouville scale:
$$
 \|P_{<K}E_aP_{<K}\|\le U_a,\quad
 \|C^{1/3}P_{\ge K}E_aP_{<K}\|,
 \|P_{<K}E_aP_{\ge K}C^{1/3}\|\le X_K,
$$
$$
 \|C^{1/3}P_{\ge K}E_aP_{\ge K}C^{1/3}\|\le Y_K .
$$
These are the full dyadic Schur bounds, with the constant channel included. The transformed finite column has price
$$
 \ell_0(J)=J^{-5/6}\{a+l_1(K^2+2v/9)^{1/2}\}.
$$
Retaining the low block, both cross blocks and the full high block gives
$$
 Q_e\{U_a\ell_0(H)\ell_0(L)
 +X_K[\ell_0(H)f_L+f_H\ell_0(L)]
 +Y_K f_Hf_L\}.                                  \tag{2}
$$
All integer powers of two from $8192$ to $2^{30}$ are legitimate candidates for this bound: the prior column and dyadic estimates hold at every $K\ge8192$. No new physical angular sampling is introduced by selecting among these cutoffs.

## Unequal cuts for the complete conformal kernel

For each triangular annulus of radius $r$, the [R551 full-kernel proof](../results/R551-current-inverse-label-jets-and-complete-conformal-impedance-remainder.md) gives
$$
 \|D^{1/6}K_rD^{1/6}\|\le A r,\qquad
 \|D K_r D\|\le t_2 r^{-2/3}.
$$
The first is the whole-space interpolation estimate. For the second, integrate the mixed derivative against the two independent Fourier factors. Hence at unequal exterior cuts the annulus costs
$$
 \min\{A r,\ t_2r^{-2/3}H^{-5/6}L^{-5/6}\}.
$$
The far region has its same complete mixed-derivative constant times
$(HL)^{-5/6}$. Therefore the original entire conformal price function is valid at the geometric cut $\sqrt{HL}$. The 64 annuli, the infinite smaller-radius tail, all cutoff derivative atoms and the full far kernel are retained. This is a direct bilinear estimate; it does not interpolate the previously tabulated high/high prices.

The true potential and transformed gamma terms each already have a factorization through a bounded whole-space weighted operator, as proved in [R554](../results/R554-the-current-complete-angular-principal-frobenius-graph.md) and priced with the new R557 coefficients. Their two exterior factors cost $H^{-1/2}$ and $L^{-1/2}$. Thus their old coefficient of $1/J$ is divided by $\sqrt{HL}$. The diagonal reference-gamma term obeys the same conservative bound; on separated finite angular sets it vanishes outright.

## Full assembly and reproducibility

Add the positive-form and radial geometric products, (1), (2), the whole conformal price at $\sqrt{HL}$, and the two remaining weighted terms. The true Frobenius outer multipliers commute with both label projections and have precisely the same $Q_e$ or principal upper factors as in R557. The exact order-zero root shifts still cancel on the full space before either projection.

For example at $L=2^{18}$ the northern contributions are bounded respectively by
$$
 .003725740,\ .065538726,\ .000027746,\ .000140897,\
 .000000609,\ 1.368\,10^{-9},\ 2.867\,10^{-10}.
$$
Their unrounded Q160 sum is below the table entry. The two largest costs are the complete positive and radial factors, not a missing cap intermediate term.

The [new Q160 source](2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.mjs) uses the existing current whole-form and moving-root short inputs, the established inverse-label jets, and the newly proved wider radial oracle. Run it with Node. Its default parameters are $H=2^{50}$ and the six lower cuts in the table. The same exact modules were evaluated in this session at 2026-12-07 14:03 UTC. The one-line JSON output including its newline has SHA256 **8189ed15da1bb6b26c96ddb5f10b27a6e9e3b209d5b2a10a087bd6ff17fe3f00**. The existing two-derivative module only exports its already defined component calculators; its mathematical formulas and default calculation are unchanged.

These cross-block estimates may now enter the same-point full matching Schur complement, with its actual wave terms. They do not by themselves invert the remaining finite angular boundary or produce the nonlinear zero.
