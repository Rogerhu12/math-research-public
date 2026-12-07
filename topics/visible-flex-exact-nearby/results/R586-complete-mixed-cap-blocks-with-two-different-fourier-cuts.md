# R586. Complete mixed cap blocks with two different Fourier cuts

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-07.

At the same actual R580 $P_{24}$ solution, original metric, prescribed rotation and actual R582 labels as [R585](R585-sharper-complete-cap-graphs-from-symmetric-jet-boxes.md), define
$$
 B_e=D^{1/2}R_{*,e}^{-1/2}(R_e-R_{*,e})
                        R_{*,e}^{-1/2}D^{1/2},\qquad
 C_e(H,L)=\max\{\|\Pi_HB_e\Pi_L\|,\|\Pi_LB_e\Pi_H\|\}.
$$
Here $R_e$ is the complete physical cap graph; $\Pi_J$ is the actual-label Fourier projection onto $|j|\ge J$. The full raw polar response, every intermediate order including zero, and genuine-grip perturbations $\varepsilon\le10^{-8}$ are included.

The following bounds are strict. The same proof applies to every pair in the short exact receipt; the table highlights cuts used by the current global calculation.

| $H$ | $L$ | South | North | Sum |
|---:|---:|---:|---:|---:|
| $2^{40}$ | $2^{16}$ | 0.290245833 | 0.470357083 | 0.760602915 |
| $2^{40}$ | $2^{18}$ | 0.210988511 | 0.254592270 | 0.465580780 |
| $2^{40}$ | $2^{20}$ | 0.165259789 | 0.191135203 | 0.356394991 |
| $2^{42}$ | $2^{14}$ | 0.459434302 | 1.618789838 | 2.078224139 |
| $2^{42}$ | $2^{15}$ | 0.293974330 | 0.633816059 | 0.927790388 |
| $2^{42}$ | $2^{16}$ | 0.230321316 | 0.373279181 | 0.603600497 |
| $2^{42}$ | $2^{17}$ | 0.192067702 | 0.246562894 | 0.438630595 |
| $2^{42}$ | $2^{18}$ | 0.167417289 | 0.202024550 | 0.369441839 |
| $2^{42}$ | $2^{20}$ | 0.131129174 | 0.151659451 | 0.282788624 |
| $2^{42}$ | $2^{23}$ | 0.090541496 | 0.106062984 | 0.196604480 |
| $2^{42}$ | $2^{26}$ | 0.061694343 | 0.064441091 | 0.126135433 |
| $2^{48}$ | $2^{15}$ | 0.146958514 | 0.316868255 | 0.463826768 |
| $2^{48}$ | $2^{16}$ | 0.115122921 | 0.186589491 | 0.301712411 |
| $2^{48}$ | $2^{18}$ | 0.083670462 | 0.100965440 | 0.184635902 |
| $2^{62}$ | $2^{14}$ | 0.045574121 | 0.160594731 | 0.206168852 |
| $2^{62}$ | $2^{15}$ | 0.029159041 | 0.062873207 | 0.092032248 |
| $2^{62}$ | $2^{16}$ | 0.022842194 | 0.037021590 | 0.059863784 |

## 1. Full factorization for the positive-form and radial pieces

Use the exact full-space decompositions and weights of [R557](../notes/2026-12-07-e68bc6c3-R557-full-form-in-label-fourier.md), with the current constants and rates proved in R585. In Liouville measure the positive-form remainder has the factorization
$$
 E_+=W(K_0+K_1)W,\qquad
 \|K_0\|\le1,\quad\|K_1\|\le\gamma_e.
$$
The second factor is the whole raw/designed Poisson response. It is never replaced by an inverse of a Fourier compression.

Write $U_J=\Pi_JD^{1/6}T_{5/6}W$. The actual Frobenius normalization contributes the common constant $Q_e$ in R557. If $P_e(J)$ is any one of R585's certified positive-form prices, then
$$
 Q_e(1+\gamma_e)\|U_J\|^2\le P_e(J).
$$
Therefore
$$
 C_{+,e}(H,L)\le\sqrt{P_e(H)P_e(L)}.             \tag{1}
$$
The finite Sturm cut used to bound $U_H$ can differ from the one used for $U_L$, since both bound the same whole column. This also proves the reverse block: the adjoint of the middle bounded factor has the same norm. No self-adjointness of the unsymmetrized raw physical graph is assumed.

For the pure radial impedance-to-Airy component, its actual scalar spectral multiplier has the factorization
$|\mathcal R|^{1/2}\operatorname{sgn}(\mathcal R)|\mathcal R|^{1/2}$.
The same reasoning gives
$$
 C_{\mathrm{rad},e}(H,L)\le
           \sqrt{R_e^{\mathrm{bd}}(H)R_e^{\mathrm{bd}}(L)},       \tag{2}
$$
where $R_e^{\mathrm{bd}}$ is a bound for its full weighted column square. Both (1) and (2) follow from explicit factors; a geometric mean of two bounds for the *sum of all cap components* is not used.

## 2. The exact finite-frequency moment

Let $\Delta=I_f(\nu^2)-3/10$ and $M=A_1-D_1$. The moment term is
$\frac12(\Delta M+M\Delta)$. At a fixed Sturm cut $K$, R557 gives finite column bounds
$$
 \ell_W(J)=a_KJ^{-5/6},\qquad
 \ell_{MW}(J)=b_KJ^{-5/6},
$$
and the whole high spectral bound $f_J^2c_K$, with $f_J=L_{1/3}J^{-1/6}$; $c_K$ includes the actual $H^{1/3}$ multiplier norm of $M$.

Apply these column bounds on the two different external Fourier tails. The two halves of the anticommutator give the average
$$
 \frac12\{\ell_W(H)\ell_{MW}(L)+
                 \ell_{MW}(H)\ell_W(L)\}+f_Hf_Lc_K.             \tag{3}
$$
All middle frequencies acted on by $M$ remain present. In particular the finite and infinite products in the original proof have not been omitted.

Put $G=\sqrt{HL}$. Both terms in (3) are precisely the corresponding scalar diagonal-price formula evaluated at $G$. Thus one may minimize that formula over the certified cuts $K\ge1024$ at the real number $G$. This is a bilinear estimate, not an identification of the two different projections with $\Pi_G$.

## 3. All angular cross blocks

Retain the actual whole angular norm $U_a$, the two-sided column constant
$c_e/N$ for $N\ge8192$, and the full dyadic Schur estimate in R583/R585.
With
$$
 a=\frac{5B}{6m^{2/3}},\quad l_1=M_{\mathrm{label}}^{4/3},\quad
 \ell_J=J^{-5/6}\{a+l_1(K^2+2v/9)^{1/2}\},\quad
 f_J=L_{1/3}J^{-1/6},
$$
put
$$
 \beta_2=(1+v/9)^{1/3},\qquad
 s_K=[1+(1+v/9)/(4K^2)]^{1/3},
$$
$$
 X_K=\frac{\sqrt{\beta_2s_K}\,c_e2^{1/3}K^{-2/3}}
                {\sqrt{1-2^{-4/3}}},\qquad
 Y_K=\beta_2s_K(4.5c_e)K^{-1/3}.
$$
The full decomposition into $P_{<K}$ and every dyadic Sturm block above $K$ gives
$$
 C_{a,e}(H,L)\le Q_e\{
 U_a\ell_H\ell_L+
 X_K(\ell_Hf_L+f_H\ell_L)+Y_Kf_Hf_L\}.             \tag{4}
$$
The two cross blocks have distinct products and are both included. This step cannot in general be replaced by evaluating the old angular price at $G$. The source directly evaluates (4) and selects a valid $K$ from
$8192,16384,\ldots,1048576$ for each pair.

Here $c_S=5.20292034$, $c_N=3.41$ and the fractional constants are $2.658779,1.792948$. The root multipliers and exact moment are the same actual R579 intervals used in R585. Their physical-angle derivative is divided by three only when converting to the normalized curvature angle.

## 4. The complete conformal principal term

This part also has a useful exact two-cut formula. Consider one triangular dyadic annulus of the complete, diagonally cancelled R551 kernel. The [whole-kernel proof](R551-current-inverse-label-jets-and-complete-conformal-impedance-remainder.md) bounds its $D^{1/6}$ sandwich in two independent ways:
$$
 Ar,\qquad t_2r^{-2/3}J^{-5/3}.
$$
The first is a whole-space interpolation bound and applies to any pair of projections. The second comes from the mixed derivative in the two kernel variables. With distinct cuts, its two high factors are instead $H^{-5/6}$ and $L^{-5/6}$: write each $D^{1/6}$ as its derivative times $D^{-5/6}$, whose norm on that high tail is at most the displayed power. The derivative phase operators are unitary on the retained nonzero modes. The resulting bound is
$$
 \min\{Ar,\ t_2r^{-2/3}(HL)^{-5/6}\}.              \tag{5}
$$
The far kernel and every cutoff derivative have the same mixed factor. Thus the complete conformal-kernel price is exactly the existing scalar formula at $G=\sqrt{HL}$. It still sums 64 annuli and the entire remaining geometric tail, including all three cutoff atoms and the full far region. The exact cancellation of the original singular kernels precedes this estimate.

For the potential and transformed gamma terms, the [whole-space weighted inequalities of R554](R554-the-current-complete-angular-principal-frobenius-graph.md) have one output-column factor $J^{-1/2}$ on either side. Their mixed prices are therefore the same constants divided by $\sqrt{HL}$. The last reference gamma term is diagonal; its sharper bound is the coefficient divided by $\max(H,L)$, which is at most the coefficient divided by $\sqrt{HL}$. The zero channel inside the conjugated potential and gamma operators is retained.

Consequently the entire principal price may be evaluated at $G$ using the actual R582 quadruples
$$
 (.80508231,1.53943790,14.474538,5642.85294),\qquad
 (.89568699,1.14699146,5.596137,2937.75040),
$$
the actual potential containers $2.520,1.297$, and the exact prescribed $\alpha$.
The 60 candidate annular radii and their validity gates are unchanged from R585. In the source, $G$ is a directed Q160 interval, also when the sum of the two dyadic exponents is odd. No binary floating-point approximation of $\sqrt2$ is substituted.

## 5. Pure radial bounds down to the lower cuts

For $p_0=24,\ldots,28$, retain the separate first-derivative radial prices in R585. With the finite Sturm cut fixed, the terms are nonnegative multiples of $J^{-5/3}$ and $J^{-1/3}$. A move from $2^{p_0}$ to $2^p$ can therefore use the factor $2^{(p_0-p)/3}$ forward and $2^{5(p_0-p)/3}$ backward.

Also use the complete [R578](R578-cell-averaged-complete-radial-impedance-and-parameter-boxes.md) bounds at three cuts:

| $p_0$ | South | North |
|---:|---:|---:|
|15|4.731663850|39.379324282|
|16|1.985422750|7.619451357|
|17|.951490278|2.088698685|

Each nonnegative radial certificate component is at most the corresponding total. For these optimized certificates the finite column may use two derivatives. Freeze that selected column and use the valid forward exponent $1/3$ or backward exponent $11/3$. This accounts for both possible derivative orders and does not give a first-derivative backward exponent to a second-derivative column.

The actual R580 metric, root and pure radial parameters lie in these uniform containers, as already proved in R579/R583. The current real label derivative bounds improve the old ones. Multiply the whole northern radial envelope by $1.155$ for its changed fractional norm, and take the minimum of all the stated containing estimates. In particular the lower-cut bounds above replace a much looser backward continuation of the $2^{17}$ total. These are bounds for the column square required in (2), with no subtraction of separate operator upper bounds.

Adding (1)–(5), (2), and the potential/gamma terms proves the table.

## 6. Reproduction and use

[New two-cut source](../notes/2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs) and [short exact receipt](../notes/2026-12-07-e68bc6c3-R586-mixed-cap-receipt.json) give the current physical identity, exact Q160 upper endpoints for each end and their sum, and selected component prices. The source validates ten published Git blobs before applying the established whole-form kernels. It reconstructs only the small coefficient-price input needed by this new two-cut calculation. It does not repeat a physical envelope producer, a field recovery or an already completed scientific workflow.

The new calculation was executed in the available JavaScript runtime on 2026-12-07. The full reproducible JSON output is 60931 bytes, SHA-256
78383e687bf2b393a34a9c124be5a9d7b989bbf6aacebe85a46d005d04644843.
Only its 19041-byte necessary short receipt is retained. Run the new source with Node in the notes directory to regenerate the complete output.

These are complete mixed exterior blocks in the actual Frobenius coordinates. They can be restricted further to the exceptional set or to any individual ordinary band. The separate change between Cayley coordinates, true central propagation and the finite material Schur complement must still use their proved interfaces. This theorem does not assert invertibility of the remaining finite block or existence of the complete nonlinear closed family.
