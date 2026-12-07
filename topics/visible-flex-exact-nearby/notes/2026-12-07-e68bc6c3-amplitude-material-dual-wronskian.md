# Material Cauchy data and a two-residual bound for a finite Wronskian

Use the R516 locked negative band of state `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, with $|c_*|<8.96\,10^{-11}$. The southern positive perturbation is supported outside this band. All statements here concern the R518 self-adjoint central equation. The true polar scattering forms enter separately.

## Physical Cauchy data of the optical comparison line

Let $e$ denote either true root, $t=\epsilon(\tau-\tau_e)$ its inward time, $\epsilon=+1$ at the south and $-1$ at the north. Set $\mu=-k/t$, $z=\sqrt{-k}$, $C=B_{22}$, $A=-C/W^{3/2}$, $D=-1/(w^2 C\sqrt W)$ and $D_0=\partial_\tau+c_0\partial_\theta$. Use $H_e$ as a lift in $x=3\theta$, with $H'_e=dH_e/dx>0$. The optical dependent variable is $Y=f y$, $f^2=z/(wW)$. Put
$$
 a_0={2\sqrt{\mu_0}H_e'\over3Q_e},\quad P_0={\mu_0^{1/4}\over\sqrt{w_eW_e}},\qquad
 h_e=\epsilon\left({u+D_0\log W\over2}-{\mathcal H\over10}\right)-{\mu_t\over5\mu_0},
 \quad\mathcal H={uB_{11}\over C}+{Fv_\tau\over CW}.
$$
Here $\mu_0=-\epsilon k'_e$, $\mu_t/\mu_0=k''_e/(2\epsilon k'_e)$ and $D_0\log W=-2v_\tau(K+F/W)/C$. For either inward R523 reference line of frequency $n=3j>0$, define $\omega=\pi/S$, $\lambda=n/\omega$, and
$$
 r_j=3\,2^{-2/3}{\Gamma(2/3)\Gamma(\lambda+5/6)\over\Gamma(1/3)\Gamma(\lambda+1/6)},
 \qquad d_j=\omega^{1/6}\sqrt{\sqrt3/(4\omega r_j)} .
$$
Its material height and momentum $p=A D_0 y$ are
$$
 y_e=d_j\,{a_0^{1/6}\over P_0}\sqrt2\cos(jH_e),\qquad
 p_e=\epsilon A_e y_e(h_e+r_j\omega^{2/3}a_0^{2/3}).
$$
The same formulas apply to the sine sector with sine in the height. Indeed, the two Frobenius coefficients of the R523 line at $X=\omega s_e$ have ratio $r_j$; their product in this normalization is $\sqrt3/(4\omega)$. For an independent check, the determinant of the slow and fast powers is $(2/3)\omega$, and the two Airy-sector columns used in R523 have prescribed symplectic product. Along the common flow the endpoint labels have equal derivatives $H'_e$. Their mean density after division by $Q$ has inward logarithmic derivative $-\epsilon\mathcal H$ at the root, by the R516 density identity. The transport speeds differ from the common speed by $O(\sqrt t)$. Their difference in transported smooth angle derivatives is $O(t^{3/2})$. Thus the common angular motion of the optical label is $O(t^2)$ and the angle factor has zero inward first derivative. Integration of the optical speed gives
$$
 s_e/t^{3/2}=a_0\left[1+{3\over5}\left({\mu_t\over2\mu_0}-\epsilon\mathcal H\right)t+o(t)\right],
 \qquad f/t^{1/4}=\mu^{1/4}/\sqrt{wW}.
$$
Expanding $s_e^{1/6}/f$ gives $h_e$. The fast power contributes the remaining term in $p_e$. In particular $A_e a_0/P_0^2=(2/3)H_e'$, which independently checks the physical angular measure. This derivation fixes the end data of the reference lines for propagation through the physical equation. A true cap adds the R519–R530 end operators.

## Signed identity on the unprojected equation

Write $\kappa=-k$, $V=(-2\kappa+3w^2F/W)/W^{3/2}$. For an arbitrary pair $Z=(y,p)$ define its two **material** residuals by
$$
 s=D_0y-p/A,\qquad r=p_\tau+\partial_\theta(c_0p-\kappa D y_\theta)+Vy.
$$
Define $W(Z_1,Z_2)=\langle y_1p_2-p_1y_2\rangle$, with material average $d\theta/(2\pi)$. Let $L,R$ be exact solutions with prescribed left and right data and let $\widetilde L,\widetilde R$ agree with their respective data. Then
$$
 W(L,R)=W(\widetilde L,\widetilde R)|_N+
 \int_S^N\!\langle\widetilde y_R r_L-\widetilde p_R s_L\rangle\,d\tau+\mathcal E,\qquad
 \mathcal E=\int_S^N\!\langle(y_L-\widetilde y_L)r_R-(p_L-\widetilde p_L)s_R\rangle\,d\tau .
$$
This follows by differentiating $W(L-\widetilde L,\widetilde R)$ and integrating by parts on the material circle. It holds for full angular functions and keeps every intermediate order, independently of the subspace used to construct the trials. A finite clock or a projected endpoint is another boundary datum. For unequal data also add
$W(L-\widetilde L,\widetilde R)|_S+W(\widetilde L,R-\widetilde R)|_N+W(L-\widetilde L,R-\widetilde R)|_N$ and charge the incoming discrepancy in the bound on $L-\widetilde L$.

Put $B_i=\sup_\tau(\|r_i/\sqrt A\|_2^2+\|\sqrt D\,\partial_\theta s_i\|_2^2+.65\|s_i\|_2^2)^{1/2}$. Then $|\mathcal E|<1239756 B_L B_R$ when the product is positive; for $s_L=s_R=0$ the coefficient improves to $794903$. The inequalities with non-strict upper bounds include zero. Only the signed first integral and the two trial residuals require new physical evaluations to use these constants.

To transfer R500's nonnegative cell gains to the locked $c_*$, $\Delta W=2c_*$, $\Delta F=\kappa\Delta W/w^2$. The coefficients $u,w,B_{11},B_{12},C,c_0,\kappa$ and both endpoint locations stay fixed. Use $W>.63$, $W<7.002$, $b=-C>.388$, $|v_\tau|<3.63$, $|F_0|<1.885\,10^{-9}$ and the remaining strict R500 data. In its arrow-matrix notation the changes in $|g_1|,h$ together cost $|\Delta W|100(\kappa+|F_0|)$, since only $F/W$ changes in the two densities. The two off-diagonal changes cost respectively $|\Delta W|(40\sqrt\kappa+120|F_0|/\sqrt\kappa)$ and $10|\Delta W|$, by differentiating the displayed powers of $W$ in R500 and using $|\Delta|F||\le|\Delta F|$. The row-sum perturbation bound, $\int\kappa<.346$, $\int\sqrt\kappa<.662$, $\int\kappa^{-1/2}<5.14$ give a total additional log-squared-energy gain below $1.381\,10^{-8}$. The optional R499 drift in the old upper bound is nonnegative and is unnecessary here. The two new log gains are below $8.129,9.865$. The old cell verifier took each rate's maximum with zero, so each complete-half gain also bounds every one-way subinterval of that half.

Use the two zero-data energies $E_S,E_N$ of R500. An independent displacement equation error $s_L$ enters their norm-level forcing through $\|s_L\|_H$ and $\sqrt\kappa\|s_L\|_H$, respectively, with $\|s\|_H^2=\langle D s_\theta^2+.65s^2\rangle$. This follows by differentiating the gradient and mass parts of the squared energy. The momentum source enters through $\|r_L/\sqrt A\|_2/\sqrt\kappa$ and $\|r_L/\sqrt A\|_2$. The switch factor is below $.395$. The southern/northern interval lengths are below $.781,.780$; the northern $\int\sqrt\kappa<.198$. At every northern time the displacement is bounded by the R500 switch, drift and velocity estimate with factor $<27.334$, plus the direct position source $\int_N\|s_L\|_2$. The last term contributes at most $3.89\cdot .780^2 B_LB_R/\sqrt{.65}<2.94 B_LB_R$ to the signed product. This corrects the earlier double-residual constant 1239753. For the momentum error, integrate its upper norm bound $\sqrt A_{\max}\sqrt\kappa\sup\sqrt{E_S}$ on the south and $\sqrt A_{\max}\sup\sqrt{E_N}$ on the north. Apply Cauchy–Schwarz in material angle to each term of $\mathcal E$. The accompanying rational calculator evaluates all scalar products and directed square roots and exponentials. No local Cauchy-trace inverse was used here.

[Reference waves](../results/R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md) · [Whole negative-band energy](2026-12-06-e68bc6c3-R500-negative-arrow-prices.mjs) · [Directed calculator](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.py) · [Receipt](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian-receipt.json)

## Finite material propagation

The design integrates each comparison line from its actual root to the arithmetic mean of the two root times. The first-order material equations are the zero-residual equations above. The numerical Fourier projection is taken after each coefficient product. In the 576-angle run all intermediate material indices through 184 enter the complete temporal evolution. For the 18 retained incoming and outgoing orders $7,\ldots,24$, the diagonals $-W_{10,10}$ and $-W_{13,13}$ are $.61232653$ and $.24112724$. The 384-angle, 120-material-index run gives $.61232229$ and $.24102249$. Multiplying the 18-square entries by $2\sqrt{mn}$ gives smallest numerical singular value $5.86931$. Neither grid tests a uniform inverse on the omitted input orders. Both use a floating metric clock, a finite southern foot and the uncorrected northern $H_0$. Applying the quantitative identity above to the actual locked lines requires the endpoint discrepancies and unprojected continuous residuals.

For reproduction take the two verified material scalar files from the R515 optical-input extractor, the six-subpanel clock from `directional_clock.mjs` and the finite sections in the midpoint-clock receipt. Use the root SHA256s in the design receipt. The southern section in the retained Actions run 47712306600 is also reproducible from that run's deterministic physical recorder. With the section JSONs in `SECTIONS`, the numerical commands are

```bash
OPENBLAS_NUM_THREADS=1 python notes/r508_physical_material_integral/material_middle_columns.py INPUT notes INPUT/metric6.json OUT120.json --sections SECTIONS --angles 384 --cut 120 --modes 7 8 10 13 16
OPENBLAS_NUM_THREADS=1 python notes/r508_physical_material_integral/material_middle_columns.py INPUT notes INPUT/metric6.json OUT184.json --sections SECTIONS --angles 576 --cut 184 --modes $(seq 7 24)
```

[Numerical material integrator](r508_physical_material_integral/material_middle_columns.py) · [Short numerical observation](2026-12-07-e68bc6c3-amplitude-material-middle-columns-observation.json) · [Finite clock identity](2026-12-07-e68bc6c3-amplitude-midpoint-clock-receipt.json)

[Three finite polynomial defect rows and an independent full-band midpoint experiment](2026-12-07-e68bc6c3-amplitude-material-hamilton-numerators.md)
