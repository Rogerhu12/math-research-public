# R253. Original transmission corrections on the fixed shared-rim annulus

**Proved.** On the same R246 marked metric, interval $[.018,.2566]$, common-32 angular height traces, and grids of 313 and 626 radial cells, there are finite $C^2$ scalar trials satisfying respectively
$$
 \sup_{r,\theta}|E F_U|<8.28555\,10^{-6},\qquad
 \sup_{r,\theta}|E F_U|<1.225123\,10^{-6}.
$$
Here $F_U=E(\det_g\nabla^2U-K(1-|\nabla U|_g^2))$ in the convex height convention. Both inequalities enclose every real material point. The previous 626-cell bound was $1.147212\,10^{-5}$. This result uses the same angular bandwidth, physical boundary words and free relative translation. The exact zero-period annulus is the one in R246.

## Construction

Start with R246's own finite field at each grid. At every original support endpoint in the interior write $r_0$ for the exact switch. Put $p=rww'$ and $E=1+w^2$. For a smooth angular field denote $s=Z_r$, $T=Z_\theta$, $H=Z_{\theta\theta}$ and $C=Z_{r\theta}$. Rearranging the original equation gives its solved second derivative
$$
 Z_{rr}=\frac{p(rsH+r^2-T^2)+E(rC-T)^2}{r^2(EH+rs)}.
$$
The quotient is odd under $Z\mapsto -Z$, so the same construction works in the physical concave sign. On a branch where the one-sided mixed jets exist and the lower jets agree, the contribution of the coefficient jump to $[Z_{rrrr}]$ is
$$
  [p'']\,\frac{rsH+r^2-T^2}{r^2(EH+rs)},\qquad [p'']=r_0 w(r_0)[w'''] .
$$
This follows by differentiating twice in $r$. All contributions involving only $p,p',E,E',E''$ and the common field derivatives cancel in the jump. For $B=64t^3(1-t)^3$ on a window of width $L$, $[B''']=384/L^3$ at each of its two ends (right-hand value minus left-hand value). For window 1 include its multiplier $-c_1 w_0(r_0)$; all other original multipliers are additive constants. Add the contributions when supports share a switch.

Use the displayed expression evaluated from the previous finite field solely to **select** a finite correction $j(\theta)$. Its accuracy as an asymptotic jump is not an assumption of the bounds below. On every crossing stencil apply the cardinal derivative rule to $Z-j(\theta)(r-r_0)_+^4/24$ and then add the explicit derivative of the subtracted term. On stencils within one physical segment the polynomial is reproduced exactly by the cardinal rule. Explicitly the increment to derivative order $d=1,2$ is the fixed factor $j(\theta)$ times
$$
 \partial_r^d[(r-r_0)_+^4/24]-
 \sum_i w_i^{(d)}(r)\,(r_i-r_0)_+^4/24 .
$$
The nonlinear original rows use $Z_r,Z_{rr}$ with these two fixed increments and take the angular derivative of the corrected first derivative for $Z_{r\theta}$. In the linear rows the additive increments have zero derivative with respect to the nodal unknown. Hold the physical Dirichlet values fixed during each solve.

First use the original five-point radial and fourth-order angular difference rows; take the actual source Newton step, and reconstruct a single set of seven-point corrected first and second radial words at each node. Recompute $j(\theta)$ from that new field. In the second solve use full angular Fourier differentiation at the same 256 nodes per half-period. The odd Nyquist derivative is zero and the even second derivative retains its Nyquist multiplier. Use the angular-average radial preconditioner with the same Fourier multiplier. Retain modes $0,2,\ldots,192$ for the output jets. A single physical-radius quintic per cell uses the common node values and the common pair of corrected derivatives, hence is $C^2$ everywhere. The correction changes the finite representation and discretization; the target metric, continuous equation, and both nonconstant endpoint traces are identical.

The 313- and 626-cell unscaled original adapted nodal residuals in the second solve were $5.318\,10^{-13}$ and $1.141\,10^{-12}$. These are numerical row diagnostics. The continuum conclusion instead follows by direct substitution in the original signed Darboux polynomial.

## Continuum proof and identities

For each exact dyadic output use the whole-cell certificate from R243. With $A=U_{rr}$ and the other derivatives now in the convex sign, the numerator is
$$N=Er^2 A H+r^3 A s-p r s H-E(rC-T)^2-p r^2+p T^2,\qquad EF_U=N/r^4.$$
Every real interval lies in a single original material branch, including its two endpoints. The quintic and original metric make $N$ a radial polynomial of degree at most 40 and a trigonometric polynomial of doubled-angular degree at most 192. R243's 129 radial Chebyshev–Lobatto points and 1024 angular points, interval coefficient construction, numerical roundoff budget, and Bernstein norm factor strictly below 1.5 enclose the continuous supremum. Recompute the complete original polynomial with the final coefficients, including unresolved nonlinear product frequencies. This is independent of the modeled jump, the nonlinear solver's stopping rule, and the numerics used to choose the trial.

| Cells | Relative nodal height words SHA-256 | Final jet words SHA-256 | Continuous cell rows SHA-256 |
|---:|---|---|---|
| 313 | 2d76b492083e5ecc8d0bb73b27b72f8c71b7d041155e2d8bde8a88be591c0c56 | 88899fc5491bec46c0b3e4d2eba5c9839142c74623dfe802ebd450ce16a2d769 | b8885715b4b82ffcda9c85f66fef3328c89e705403b22e7a1cdfecee944f4b46 |
| 626 | 279ef56122563949ebf68c1ec87c6e7fb24cae32efa4a11e128b52aad889acbc | 15fa876c2ea0d025ddaf7f91df615c24a979af7d5b61fb119448e6364b6e7560 | 483defc316c3accaa6cef1eca58b460283e4de690b696f3c903da912b24a37b4 |

The maxima of the outward cell bounds are $.000008285546863968004$ and $.000001225122298532356$. At the fine level the largest intervals are the outermost and innermost cells. The same calculation gives $B_n>.15304702$ and $J_n>.08339766$ on the fine field. Its R243 strict subsolution parameter family satisfies the common gradient bound $.08084362$. At the inner unshifted and outer negatively shifted slopes the respective mean rotation defects lie in $(2.09669,2.09672)\,10^{-10}$ and $(-1.294391,-1.294389)\,10^{-8}$. These facts supply R240's full family and R246's unique zero again on the same boundary data.

## Uniform true boundary slopes

Apply the two inner-circle comparisons of R246 to this fine trial, now with initial slopes $0$, $2.9\,10^{-8}$ and $-4\,10^{-7}$ in its three forward corrections. The original signed inner spin at the physical slope $U_r(a)-2.9\,10^{-8}$ is in $(-5.288,-5.285)\,10^{-12}$. The unshifted inner spin is strictly positive as above. With strict margin $10^{-10}$ the three signed integrals $\int_a^b y\,dr$ before smoothing lie respectively in $(1.20341,1.20343)\,10^{-9}$, $(8.12282,8.12283)\,10^{-9}$ and $(-8.22125,-8.22123)\,10^{-9}$. Smoothing each area to within $10^{-12}$ preserves the strict ordering. The first two terminal slopes are less than $1.66440\,10^{-8}$ and $4.56441\,10^{-8}$. The true solution therefore obeys
$
 -1.205\,10^{-9}<m_*<8.124\,10^{-9},\qquad
 |v_r(a)-U_r(a)|\le4\,10^{-7},\quad
 -4.56441\,10^{-8}<v_r(b)-U_r(b)<1.66440\,10^{-8}.
$
Indeed the first two inner signs bracket the relative height, and the third integral has larger absolute value than either positive area, so the translated third profiles bound both one-sided derivatives at the inner end. The exact absolute cosine-coefficient sums comparing the finite slopes to the two physical ports are below $3.37286\,10^{-8}$ and $2.063061\,10^{-6}$. Thus for the actual zero-period spatial annulus
$
 \|v_r(a)-s_{\rm core}\|_\infty<4.338\,10^{-7},\qquad
 \|v_r(b)-s_{\rm rim}\|_\infty<2.109\,10^{-6}.
$
The outer bound now comes mainly from the specified physical trace pair. Full spatial joining requires the remaining Neumann agreement.

## Direct original-equation collocation of the entire quintic jet

On the same radii, same two fixed Dirichlet traces and the same 97 cosine coefficients, one can improve the **full** signed residual further:
$
  \sup |EF_U|<1.912594\,10^{-8}\quad(313\text{ cells}),\qquad
  \sup |EF_U|<1.352276\,10^{-8}\quad(626\text{ cells}).
$
The input to this refinement is each corresponding transmission witness above. Retain the endpoint heights exactly and allow every other height and both radial derivatives at every node to vary. On each cell the original quintic gives the angular field and its radial jets at both knots and at the two Gauss points $(1\pm1/\sqrt3)/2$. At the $N+1$ knots and $2N$ interior points form the original $EF=N/r^4$, using full Fourier differentiation on the 256 angular nodes in each half-period. Together with the two fixed boundary heights these give $3N+3$ radial rows per Fourier mode for $3N+3$ nodal values and derivatives.

For a finite correction, average the three even linearized coefficients multiplying $\delta U_{rr},\delta U_r,\delta U_{\theta\theta}$ over the angle and use the resulting modewise radial block tridiagonal operator. Its three-point block row only connects neighboring quintic endpoint jets. The mixed and first angular coefficient means vanish by parity. Apply the computed correction to the complete original angular residual with step halving, retaining a positive tangential coefficient. In each accepted iterate the actual boundary values stay fixed. For reproduction request ten iteration slots; the source stops earlier if the full original sampled norm ceases to decrease. The method selects finite scientific words. The certificate does not assume invertibility of the infinite boundary operator or exactness of this preconditioner.

Finally re-evaluate the complete original signed polynomial on every closed material cell by the same directed procedure as above, including all nonlinear product frequencies. The 313-cell jet and cell-row hashes are e8ca44e3bda86b5c32923d29757786d531a155c2d4eea498e956fe776b6a0d5b and 55b6fa811689162a3b6c4f1abea9dc6026e0f644a2453de32fd0ef9287dd2b85. Their upper maximum is $1.9125934695074526\,10^{-8}$ and the tangential lower bound exceeds $.15258303$. At 626 cells the corresponding hashes are f7424636861a40e7ea52b4f9e842caf2b4159b7f4215a62756f347aa922b4944 and 5c1eec6ca26eb58520568bb42a4d806078e2708664588bf3efe2cb94745a6b0d, with upper maximum $1.3522757738192769\,10^{-8}$ and tangential lower bound $.15304702$. This proves the two continuous bounds.

To reproduce, run `node joint_quintic_equation.cjs refine RAW GEOMETRY TRANSMISSION_WITNESS OUTPUT 96 10 256` and `node joint_quintic_equation.cjs verify RAW GEOMETRY OUTPUT RECEIPT`. Here 96 is the highest cosine index in the doubled material angle. The routine explicitly includes the original physical frequency 192.

## Reproduction

Use R246's four unchanged input paths and its factor 1 or 2. Generate the baseline witness as in R246. Run `node joint_original_transmission.cjs RAW GEOMETRY CONTROL SIGNED_WORDS BASE_WITNESS NEW_WITNESS`; the two corrected native solves run in sequence. Then run `node joint_common_positive_annulus.cjs verify RAW GEOMETRY CONTROL SIGNED_WORDS FACTOR NEW_WITNESS RECEIPT`. The table uses the original R246 hosted V8 scientific words. All full fields and receipts are generated outside the repository.
