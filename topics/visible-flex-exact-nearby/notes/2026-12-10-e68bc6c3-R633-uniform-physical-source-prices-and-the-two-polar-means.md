# Uniform mixed material loads for the original physical equations

Fix the R607 material annulus and measure the perturbing scalar in its orthonormal frame. For an increment \(h\) write \(x=(h,h_\tau/w,h_\theta/w,H_{11},H_{12},H_{22})\) and \(s=(\gamma,\gamma'/w,\gamma''/w^2)\). These material coordinates include any prescribed held scalar \(d_1A_3\,\delta\xi\), and \(\gamma=g\,\delta\eta+d_1\,\delta\xi\) with the original scaling \(16\delta\eta\) on the parameter coordinate. The last two of the usual eight physical scalar entries can be retained in the state norm, in particular near the cuts. Consider states with \(|x_i|\le r,\ |s_i|\le t\). Two unit scalar directions have all six scalar bounds one and zero metric direction. Two unit metric directions have the three metric bounds one and zero scalar direction. By bilinearity the three computed pairs serve arbitrary independent directions with their actual component amplitudes. Neither the input amplitude nor the source is the specific R628 Newton vector in this calculation.

## Original strong density

Use the unprojected raw physical output \(N=w^2 W^{-3/2} F\), \(F=XC-M^2-KW\), with normalized angular integral and the complete physical cut rows. The auxiliary column is the fixed signed \(b_b\) from R594. An affine multiple of this frozen column has zero second derivative. Its value and its actual normal and transpose actions remain part of the augmented linear equations, and removal of the multiplier is a separate requirement of the unaugmented geometric problem.

For this formula let \(p=v_\tau/w,\ a=v_\theta/w\) refer to the anchor. At a perturbed state write \(E=\exp(-2s_0)\) and \(P=p+x_1,\ A=a+x_2\). The exact physical substitutions, including the effect of the varying orthonormal frame, are
\[
 X'=E(1+X+x_3-s_1P)-1,\quad
 M'=E(M+x_4-s_1A),\quad C'=E(1+C+x_5+s_1P)-1,
\]
\[
 K'=E(K-s_2),\quad W'=2(v+x_0)-E(P^2+A^2),\quad
 N'=w^2 E^{-1}(W')^{-3/2}(X'C'-(M')^2-K'W').
\]
The primes here denote states rather than time derivatives. These follow from \(u=(\log w)_\tau\), \(K=-u_\tau/w^2\). The fixed-metric polarized Hessian contains \(H_{11}(h)H_{22}(k)+H_{22}(h)H_{11}(k)-2H_{12}(h)H_{12}(k)\). Use its strong value with all inverse powers of \(W'\) and the additional terms above. In particular the mixed and pure metric sources involve the changes of \(w^2\), of the conformal connection and of \(K\). Each cell uses its own positive \(W_{\min}\) after the explicit squared-gradient debit. A loss of positivity stops the calculation.

The body computation propagates four nonnegative bounds for \(f,D_h f,D_k f,D_hD_k f\). The mixed entry for a product is bounded by \(f_{hk}g_0+f_hg_k+f_kg_h+f_0g_{hk}\). For \(x^{-p}\) use the two majorants \(p x_{\min}^{-p-1},p(p+1)x_{\min}^{-p-2}\). The state-value bounds for \(X',M',C',W',K',F'\) are taken by differences from the original state, retaining the measured complete \(F\) peak of each element. The elementary exponential bound sums its first fifteen positive Taylor terms and bounds the remaining tail geometrically for \(2t\le .02\). The annular calculation includes every one of the 4,119 physical cells, both turning cells and the whole compact shell. Higher angular modes are admitted in the input jet bounds without truncating the product.

## A weak representation of the same source

At a fixed state put \(J=W^{-3/2}\), \(B=\nabla^2_gv-g\). For scalar direction \(h\), the first variation tested on \(z\) has interior terms
\[
 -J\,\operatorname{cof}(B)(\nabla h,\nabla z)
 -(2KJ+3FW^{-5/2})h z
\]
in physical area, and the oriented cut flux \(zJ(\operatorname{cof}(B)\nabla h)\cdot n\). This is the original R628 Darboux identity using \(\nabla W=-2B\nabla v\) and \(\operatorname{div}\operatorname{cof}(B)=-K\nabla v\). In fixed \(d\tau\,d\theta/(2\pi)\), the two gradient rows are \(-J(C h_\tau-Mh_\theta),J(Mh_\tau-Xh_\theta)\). Differentiate these rows and their full value and oriented boundary term along \(k\). The test is held fixed. This avoids a product of two uncontrolled second derivatives in the weak volume.

For a pure metric first direction \(\gamma_h\) use the raw specialization of R608. The radial test coefficient is \(-\gamma_h'/\sqrt W\), the angular coefficient is zero, and the value coefficient is
\[
 -\gamma_h'J(v_\tau C-v_\theta M)
 -2\gamma_h w^2J(X+C+2Kv)
 +\gamma_h N(1-6v/W).
\]
The endpoint flux from the radial integration is \(+\gamma_h'z/\sqrt W\) with opposite outward signs. The original two affine metric directions have \(\gamma_h'=0\) at the outer cuts. Differentiate this representation along a second metric direction. For a scalar/metric pair first differentiate along the scalar, and then along the metric. This uses a single ordered weak representation throughout. The identity and its boundary remain valid on the regular physical cells by smooth approximation, with the usual cancellation of oriented interior fluxes only where the underlying fields and tests genuinely match. Any remaining physical jump is an additional trace functional. Converting the strong value to weak rows never removes the original nonlinear polar equations; the same boundary flux from integration by parts appears only once.

Let \(v_i,a_i,b_i,c_i\) bound on a whole cell the strong mixed source, and the weak radial, angular and value rows, respectively. All include the physical area factors. The weak body dual norm is at most \((\sum_i h_i(a_i^2+b_i^2+c_i^2))^{1/2}\) for the flat material \(H^1\) norm. The true two cut fluxes or any internal jumps are charged by their actual trace duals, separately. One may instead use the strong value \(L^2\) norm \((\sum_i h_i v_i^2)^{1/2}\) for the same volume distribution, with its corresponding boundary accounting. The retained \(W\) weights use \(a_i^2/W_{\tau,i}+b_i^2/W_{\theta,i}+c_i^2/W_{v,i}\) integrated over the whole physical cell. For the strong value alone this is \(v_i^2/W_{v,i}\). A minimum is taken between complete estimates of the same functional.

For a P6 shape \(L_s\) in a cell, the full normalized angular \(L^2\) row of its value-source action has norm bounded by \(h_i v_i\int_0^1 |L_s(t)|\,dt\). The weak-row alternative integrates the signed radial derivative against \(a_i\), the value shape against \(c_i\), and its angular derivative against \(b_i\), using the original angular mass and all retained modes. Compute the seven covectors on the identical original basis before applying a certified P6 Riesz matrix; retain shared endpoint rows once. A continuous complementary test has zero endpoints and its derivative orthogonal to \(P_5\) on each cell. In the strong-value representation the exact derivative-dual vector is \((I-\Pi_5)\int_\tau^{r_i} f(s)\,ds\), for the normalized angular coefficients with the true mass. Subtracting its value at the cell midpoint yields the strictly usable bound
\[
 Z^2\le \tfrac1{12}\sum_i h_i^3 v_i^2.
\]
This equality of representatives concerns the derivative Hilbert complement. The resulting number is an upper bound for the original full \(H^1\) dual. In the weak representation the corresponding vector is \((I-\Pi_5)[f_\tau+\int_\tau^{r_i}(f_0-\partial_\theta f_\theta)]\); the angular derivative transfers to the true retained test, at most 1062 for the original material block. No bound on omitted high rows follows from that finite 1062.

The weak seven-moment and weak zero-end alternatives use angular orders \(0,\ldots,354\) and \(\|\partial_\theta\|\le1062\). For an unrestricted angular test the strong-value seven rows \(h_i v_i\|L_s\|_1\) and the strong-value zero-end estimate above apply directly. The three actual choices of the latter estimate were .345728386399, 2.091310342090 and 4.823573718855 for scalar–scalar, scalar–metric and metric–metric respectively. The corresponding retained weak alternatives were 271.239496, 291.451877 and 7.881276. The all-angle strong density and these strong-value zero-end bounds require no angular cutoff. Any test in the omitted high sector must use its own angular norm when evaluated through the weak angular row.

`r633_check_uniform_source_enclosures.py` independently verifies the quantitative enclosures at the two radii .001. The verifier stores upper bounds as integers times \(2^{-112}\), with upward integer multiplication and division. Every square root uses the integer floor square root of the scaled integer, followed by a one-unit correction when the upper root is inexact. Reciprocal half-integer powers use lower integer square roots in their positive denominators. Negative-exponent derivatives retain their positive derivative majorants. Each decimal input is enclosed together with its parsed binary64 value. The perturbed positive reserve uses a lower bound for the original reserve and an upper bound for its change. The exponential uses fourteen terms plus twice the next term, valid on the asserted interval. The positivity of every majorant then gives directed propagation without a floating power library. Across all three direction pairs the check compared 49,428 local value and weak coefficients and 86,499 retained seven-moment entries, all published aggregate bounds and both boundary fluxes against the original floating results. For the unrestricted zero-end norm it checked the strong-value price separately in every pair. The coefficient archive used in that comparison has SHA-256 `68ad933602a420074d1bd9c2745505073c02ca5a2d412165f3e0abe75fe05188`.



## Uniform real-body measurement on a radius .001 box

With each of the six orthonormal scalar slots and each of the three metric entries bounded by .001, the lower bound for the perturbed \(W\) exceeds .62573117 on all 4119 original intervals. The numbers below are per unit direction, before multiplication by the direction sizes. Each cell retains its own majorants for the physical value density, all three weak coefficients and each of the seven original height tests.

| Directions | Pointwise density | Flat weak body | Real value L² | Continuous radial-derivative dual | Maximum of the seven moment radii |
|---|---:|---:|---:|---:|---:|
| Scalar, scalar | 2427.264 | 378.614 | 1236.070 | .345729 | 2.936566 |
| Scalar, metric | 18418.490 | 2567.449 | 8967.298 | 2.091311 | 11.170756 |
| Metric, metric | 39013.590 | 13252.279 | 19686.726 | 4.823574 | 24.334308 |

The outward weak scalar boundary fluxes have two independent bounds, respectively less than 1.723001/.120280 and 1.833747/.151045 in the scalar–scalar and scalar–metric cases. The metric–metric general-direction bound is .106347/.024210; the prescribed bump derivatives vanish at the outer cuts. These are computed against fixed conformal-coordinate tests with normalized angular integration. The complete strong-density option keeps the bulk value formulation up to each genuine cut. It does not append the integration-by-parts boundary fee to an undecomposed value load. The table of all cellwise majorants has SHA-256 `68ad933602a420074d1bd9c2745505073c02ca5a2d412165f3e0abe75fe05188`, from the original full material table `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`. The scalar–metric and metric–scalar mixed source actions coincide on complete tests by symmetry of the Fréchet derivative. Choosing the single scalar-first weak representation therefore produces the same functional for both orders.

## Closing the full operator

Use the same strong state space \(X\) in which the full inverse and the original forcing and reconstruction are asserted. These annular numbers give the real-body source rows. If \(X\) also controls a fixed analytic strip, carry the same formulas on that contour with its own positive lower bound on \(\Re W\), coefficient norms and physical data. Angle evaluation, products and derivatives there must use the available strip margin. The two affine gauges are the physical cut-mean difference and the fixed amplitude functional at \(\tau=5.244888502563817\); both have zero second difference. Their original source and feedback gains remain in the linear inverse.

### Quantitative whole polar graph, including the free mean

The R484 Banach algebra is the threefold Wiener algebra with weight \(e^{\mu j}\), in which multiplication and mean projection are bounded. Fix a signed reference center \(d_*\ne0\), \(l=\log(d_0/d_*)\), and the independent mean-free coordinate
\[
 t=\frac{(1+u|D|^{-1})^{-1}(\partial_\theta^2+u^2)v^\circ}{w\rho d_*}.
\]
Choose a physical tube \(\|t\|\le t_0,\ |l|\le l_0\) and positive radii \(r_t,r_l\). The original complex contraction applies on its enlarged product neighborhood if
\[
 (t_0+r_t)e^{l_0+r_l}\le .00296745,\qquad
 (w/|d_*|) e^{l_0+r_l}\le .02.
\]
Indeed its curvature input is \(e^{-l}t\). The R478/R484 power products and inverse Neumann maps are holomorphic with their original absolute majorants. With \(d^+=|d_*|e^{l_0+r_l}\), the full outward derivative \(p=w d_0 h\) and the actual mean \(m\) have bounds
\[
 S_p=.040044\,w d^+,\qquad S_m=.500803(d^+)^2.
\]
For the second number use the original mean formula, \(\|h\|<.040044,\ \rho\|\phi'\|<.02(3\cdot .004033/8),\|D\|<.0000012,\ \langle D\rangle=0\). These estimates retain the zero modes. On the real tube \(m_l>.99919 d_*^2e^{-2l_0}=:d_-\), with the derivative at fixed \(t\) as in R484. The prescribed physical mean is assumed in the interval of the two actual endpoint outputs for every input in the tube.

For a physical trace direction \(h\), compute \(t_h\) by the displayed fixed linear transformation. Write
\[
 A_h=\|t_h\|/r_t,\qquad L_h=(|\langle h\rangle|+S_m A_h)/d_-,\qquad B_h=L_h/r_l .
\]
The true mean constraint gives \(|l_h|\le L_h\). For two independent linear trace directions define
\[
 C_{hk}=4A_hA_k+A_hB_k+B_hA_k+2B_hB_k.
\]
Cauchy on the two independent disks of radius \(r_t/2\) for a pair of \(t\)-directions gives the factor four. One \(t\)-direction and one \(l\)-direction use different input variables and may take both full radii. Two \(l\)-directions use the scalar second derivative and hence factor two. At fixed affine physical trace, differentiating \(m(t,l)=\langle v\rangle\) twice now gives
\[
 |l_{hk}|\le S_m C_{hk}/d_-,\quad
 \|DP[h]\|\le S_p(A_h+B_h),\quad
 \|D^2P[h,k]\|\le S_p C_{hk}\left(1+S_m/(r_l d_-)\right).
\]
Opposite clock sign at the north changes the signed response and leaves these inequalities valid.

The northern homothety enters separately. Write \(V=e^{-2a}v\), with \(a=\log(w/w_*)\) affine in the allowed parameter. For two state directions \((h,a_h),(k,a_k)\), use
\[
 V_h=e^{-2a}(h-2a_h v),\quad V_k=e^{-2a}(k-2a_k v),\quad
 V_{hk}=e^{-2a}(-2a_h k-2a_k h+4a_ha_k v).
\]
The full second derivative is \(e^{2a}\) times
\[
 D^2P[V_h,V_k]+DP[V_{hk}]+2a_h DP[V_k]+2a_k DP[V_h]+4a_h a_k P .
\]
Thus all trace and log-scale mixed terms admit prices by the preceding first and second estimates. The final conormal multiplier times any nonzero slope gap requires its own product derivatives. The real eight-jet ball by itself does not imply membership in these Wiener trace neighborhoods. The output here is in the same Wiener norm as R484, to be carried to the selected boundary source norm with its actual normalizations.

The phase is in cycles, in the common physical foot coordinates. In charts flattening both true moving roots, one sufficient way to bound the second response of the two flows is to integrate their first variations \(\dot z_h=c_x z_h+c_h\) and then the mixed variation
\[
 \dot z_{hk}=c_x z_{hk}+c_{xx}z_hz_k+c_{xh}z_k+c_{xk}z_h+c_{hk}.
\]
Initial, terminal, inverse-label and chart derivatives of both feet enter the true conjugated mean before the original radians-to-cycles conversion. Use the uniform speed, chart and label derivative bounds on the proposed tube. Differentiating the unshifted \(\sqrt{-K}\) twice at a merely fixed root is not such an estimate. A uniform two-point phase remainder in place of a second derivative suffices. A bound on the conjugated mean alone does not enforce the other Fourier matching equations.

Let \(M\) be a nonnegative certified *full* inverse gain matrix from these richer source components (strong local values, weak/P6/continuous complement, polar/trace, phase and all remaining matching components) to state components. Let \(b\) bound the response to the center residual including both receiving collar forcings, uniformly over their prescribed ball when using R473. Let \(D\) be the source gain of the difference between the derivative at the center and the linearization actually inverted. In particular the compact type-fixed material row differs from raw at the R607 nonzero by the signed angular coefficient \(\chi JF/C\) and the original R608 metric multiplier. In strong-source units differentiate this coefficient times \(h_\theta\) in angle; its derivative needs the actual analytic anchor bounds. The weaker test representation retains the same term against \(z_\theta\) without a third derivative. The calibrated five bordered columns cannot absorb this first-order debt automatically.

Suppose \(T_{\alpha ij}(r)\) bounds the true mixed source of type \(\alpha\) in two directions of sizes \(i,j\) throughout the convex box with positive radii \(r\), including the unmeasured cap, phase and matching pieces. Let \(Q(r)_{\alpha j}=\sum_i T_{\alpha ij}(r)r_i\). Then
\[
 b+M(D+\tfrac12 Q(r))r\ \le r,\qquad
 M(D+Q(r))r\ \le q r,\quad q<1
\]
give an invariant box and a contraction in the weighted maximum norm. Either strictness in the first inequality or a separately proved strict boundary condition supplies the required interior margin. Both follow from the integral Taylor formula and the mean-value formula along line segments, using one complete linear operator in one norm. The simpler sufficient gate is \(b+qr<r\) together with the second inequality. This produces a continuous forced solution branch when the reconstructions and collar dependence are continuous in the weaker topology required by R473. Its alternative degree formulation still needs no zeros at the finite boundary and a nonzero unforced degree, followed by simultaneous grip insertion. The present annular rows do not provide the remaining inverse matrix, the strip cap/phase bounds, multiplier removal, or that finite or nonlinear conclusion.
