# The complete constant polar columns from axial translation and the radial complementary source

Fix the genuine R497 curvature data \(A,a_0,B\) on one cut and vary the original signed normal coordinate \(d=d_0<0\). The R484 reconstruction of \(D,\phi,h\) at fixed \(A\) is affine in \(w/d\): the only inhomogeneous parameter appears in the constant part of \(h\), while the small equation for \(D\) is linear after \(A,a_0,B\) have been fixed. Write \(D^0,\Phi,H\) for this same contraction at \(w/d=0\). Consequently the derivative in \(d\) of \((d(1+D),d\phi,dh)\) is \((1+D^0,\Phi,H)\). The finite-center field and this coefficient of \(d\) have the same R484 estimates; setting the forcing \(w/|d|\) to zero preserves all the original upper bounds.

Differentiation of the physical height yields a Jacobi field with boundary datum \(f=\alpha+w\rho\Phi\), and with outward radial derivative \(wH\), where
\[
 \alpha=d\langle(1+D)(1+D^0)+hH+\rho^2\phi'\Phi'\rangle.
\]
Here the angular part is a cosine series of zero mean. Both differentiated caps are the genuine fixed-metric physical Dirichlet problems. Write \(\Lambda\) for the natural Dirichlet-to-conormal map, \(A_c,E_c\) for its boundary coefficients, \(a_*=H_0/d^2\), and \(t=\rho/(wH_0)\). Linearity and the exact natural boundary identity give
\[
 \alpha\Lambda1=A_c wH-a_*|D_\theta|(w\rho\Phi)
 +E_c w\rho\Phi'-(\Lambda-a_*|D_\theta|)(w\rho\Phi).
\]
The last term retains the whole zero-trace elliptic inverse with its angular mean. The published R570 distances of the natural operator from its principal part are .000088308 and .000015945 in \(H^{1/2}\to H^{-1/2}\) on the two complete caps.

For the first two terms put \(U=(1+a)/(1+D)^2\), \(Z=1+a_0+\langle AD^0\rangle\) and \(F=u\Phi+I[B(1+D^0)]\). Then \(A_c=\rho U/(wd^2)\) and \(H=\rho(Z/u+F)\). After division by \(\alpha\) the first two terms equal
\[
 c(1+A+\mathcal R),\qquad c={\rho^2\over u d^2\alpha},
\]
\[
 \mathcal R=U-1-A+U(Z-1)+u(U-1)F+
 u(F-|D_\theta|\Phi)+u(1-t^{-1})|D_\theta|\Phi .
\]
For every \(n=3j>0\), the exact R484 equation gives
\[
 (u+n)(F-|D_\theta|\Phi)_n=
 [A+D^0+(aD^0)^\circ]_n-[B(1+D^0)]_{\sin,n}.
\]
The difference \(B-A\) costs at most \(.0315 x\), where \(x=\|T\|/.989153\). Thus cancellation between the two principal terms is measured in the original physical coordinates. The undetermined nonconstant part \(cA\) costs at most \(.398|c|x\) in \(H^{-1/2}\), since every nonconstant physical cosine has mass \(1/2\) and frequency at least three.

For reproducibility take \(\|D\|,\|D^0\|\le .000343201x\), \(\|B\|\le1.0315x\), \(|a_0|\le .013x\), \(\|\phi'\|,\|\Phi'\|\le1.010847x/(3-u)\), \(\|\phi\|\le\|\phi'\|/3,\ \|\Phi\|\le\|\Phi'\|/3\). Define \(h_{00}=(\rho-w/|d|)/u,\ H_{00}=\rho/u\) and \(\epsilon=\rho(.013x+x\|D^0\|)/u\), using the common upper bound for both \(D\)'s. The absolute errors of the two means from these constants are at most \(\epsilon\). Their oscillations have norm at most \(o=\rho[u\|\Phi\|+\|B\|(1+\|D^0\|)/3]\), again with the common bounds. Hence
\[
 |\alpha/d-1-h_{00}H_{00}|\le
 \|D\|\,\|D^0\|+(|h_{00}|+|H_{00}|)\epsilon+\epsilon^2+
 o^2+\rho^2\|\phi'\|\,\|\Phi'\|.
\]
It is below \(8.153\,10^{-9}\) south and \(8.786\,10^{-11}\) north. Both signed constant centers are compared by interval arithmetic using the original R487 sphere, the signed center intervals and these outward bounds. The mixed coefficient is bounded by \(\rho\|B\|/(w d^2(1-\|D\|)^2)\) in \(L^\infty\). The full physical mixed term is bounded in \(L^2\); the last elliptic term uses \(\|w\rho\Phi\|_{H^{1/2}}\le w\rho(\|\Phi\|+\|\Phi'\|)\). Lastly add the original whole natural-to-raw conversion of \(9.506\,10^{-11}\) or \(2.052\,10^{-12}\). [R484 reconstruction](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Original center intervals](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.mjs) · [Whole natural operator and raw conversion](2026-12-07-e68bc6c3-R570-verified-polar-meridian.md)

Consequently the full raw constant responses differ from the signed constants \(-.000035918233789,-.000004099098897\) south and north by less than \(2.201\,10^{-8},2.730\,10^{-10}\), respectively. This is an estimate on every output order for the constant Dirichlet input. The independent mean-free input column, the full metric derivative of the northern normalized cap, and the signed base conormal all enter the actual three-control cost separately.

The two reserves give the following complete charges for the genuine caps. They include the signed base correction, all original nonconstant field modes, their true Poisson derivative, the normalized northern homothety, both original primitives, the two actual compound Dirichlet-segment bounds, and the coordinate radii. Numbers are in units of \(10^{-15}\).

| Reserve | Left parameter control | Middle | Right |
|---|---:|---:|---:|
| \(4.79154174\,10^{-10}\) | 7.895647 | 8.106158 | 8.316670 |
| \(2.43\,10^{-10}\) | 10.222918 | 10.495568 | 10.768218 |

## The continuous test on an included Hermite interval

Use the same \(e_U\) and trial fraction as the [absorbed physical field](2026-12-09-e68bc6c3-R628-absorbing-the-physical-hermite-stencil-error.md). On an included subset of parent \(i\), the three nonnegative physical slot energies of \(B_b e_U\) are bounded by the three original stencil squares \(f_{ik}^2\) on the whole parent. Those squares came from the pointwise absolute reference matrix on each original common integration piece and the original Hermite slot bounds, before time integration. They majorize any measurable subset of their time support. The four pilot parents have zero \(e_U\) and are omitted. With \(b_i=.061151h_i\), the complete derivative-dual price for this part is at most
\[
 \lambda\left(\sum_i [f_{i0}+b_i(1062f_{i1}+f_{i2})]^2\right)^{1/2}.
\]
Each \(f_{ik}\) is the already integrated angular-time norm, and the test inequality is applied on its *whole* P6 parent.

To add \((B_A-B_b)e_U\), put \(b=\max_i b_i\) and take the Euclidean norm of
\[
 (a+1062b e,\quad e+1062b g,\quad b v),
 \qquad(a,e,g,v)=(.000146334,.000052723,.021612,3.872857).
\]
Multiplying by \(\lambda\|e_U\|_{H^1}\) is valid by the P6 complement inequalities followed by Cauchy–Schwarz on the three input slots. The larger of the three original Bernstein controls supplies a uniform bound at the lock. The complete original complementary source \(5.498117\,10^{-16}\) remains. For the unrestricted R596 stencil the additional positive charge is below \(8.218105\,10^{-19}\); the previous direct bound was \(1.092256\,10^{-16}\). All gauge, phase, trial and scalar products are the ones in the original five-control response.

| Change at \(\lambda=1\), entire original allowance | \(G_r\) | \(|\delta\xi|\) | \(\|u\|_{H^1}\) | Including the held pulse |
|---|---:|---:|---:|---:|
| Constant polar columns only | \(9.245428\,10^{-14}\) | \(5.837384\,10^{-9}\) | \(4.596835\,10^{-9}\) | \(4.617849\,10^{-9}\) |
| Complementary source only | \(9.571155\,10^{-14}\) | \(6.027812\,10^{-9}\) | \(4.745642\,10^{-9}\) | \(4.767342\,10^{-9}\) |
| Both | \(8.888597\,10^{-14}\) | \(5.628777\,10^{-9}\) | \(4.433818\,10^{-9}\) | \(4.454082\,10^{-9}\) |

With binary64 partial pivoting and arbitrary tie order, the full price including the held pulse is below \(4.361727\,10^{-9}\); with the first-maximum convention it is below \(4.360869\,10^{-9}\). Both use \(\lambda=1\). The evaluator repeats the old two caps and old complementary price at every trial fraction and every stencil layer as a control. The nonlinear raw equation, angular exterior and phase relock have separate estimates.

The run verified the six original artifact identities, the signed increment, its meridian weights and the five original field hashes. Job 148310661905, run 48306062577, pulled **9d201803aed64edc6242cd9072d24fca22efff2e** at 12:52:14.086414153 UTC on 9 December 2026 and checked both original rule blobs. Artifact 16285512545 has ZIP SHA-256 **ffc7be09ed3e291a017f140de3b6dfe97b751d5ef8fe0aa0e7b9f642d8ead479** and contains every separate cap and complementary comparison for all three stencil selections and five trial fractions. [Exact rational and weighted calculation](r508_physical_material_integral/r628_axial_constant_columns.py) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48306062577)

## The original unweighted material coefficient error

The R606 reference conversion uses the bare R497 material coefficient error on the three unshifted comparison fields. Its code assigned the single positive number \(\mathsf b_{\rm old}=\max_k\max\texttt{ordinaryVolume}_k\), with \(k\) the two coefficient tables. For either table the material mesh, four bare coefficient radii, underlying field norms and scalar trial are identical. The two rows of each recorded result refer to the P6 and the \(C^2\) fields; each row contains the same three Bernstein controls. At every cell both candidate arrays add four nonnegative state-change bounds to the four bare radii before multiplying by the three nonnegative field norms. Thus **either entire table** majorizes the bare reference contribution in the ordinary \(H^1\) dual. This reasoning only uses the ordinary form. The two weighted outputs have different diagonal weights.

The old maxima and the two positive estimates are verifiable from the printed JSON in [job 147340678337](https://github.com/Rogerhu12/math-research-public/actions/runs/48025282499/job/147340678337). For table \(\mathtt{e1d25e93}\) the six-entry maximum is \(1.4854185235386302\,10^{-19}\). For \(\mathtt{fcca04d5}\) the maximum is \(5.753591456710427\,10^{-20}\). This latter bound includes both the P6 and the \(C^2\) trials. The trace hash was **b7d6d3af015ef008e48d65becfa9345b5457a081b191d17c6e02e9feff89af6d**. [Producer of both tables](r508_physical_material_integral/material_terminal_c2_field_change.py) · [Consumer of the previous maximum](r508_physical_material_integral/material_terminal_explicit_trial.py)

In the existing conversion the sum apart from its frozen-column contribution was bounded by \(1.9817\,10^{-19}\), including the deterministically assigned \(\mathsf b_{\rm old}\). The original code assigned \(\mathsf b_{\rm old}>1.4854185\,10^{-19}\). The *other positive terms* therefore total at most their difference. Insert the new bare bound, retain the independent full column difference \(2\,10^{-5}(8.483\,10^{-19})\), and obtain
\[
 B_{\rm conv}<
 (1.9817-1.4854185)\,10^{-19}+5.753592\,10^{-20}
 +2\,10^{-5}(8.483\,10^{-19})<1.07182\,10^{-19}.
\]
The scaled metric-column error, the baseline raw residual and the additive rounding allowance are all in those other terms. Replace the previous explicit \(1.983\,10^{-19}\) in the ordinary subtotal \(.540785\,10^{-18}\), giving \(.449667\,10^{-18}\). The continuous \(Z\) still uses its old full reference conversion and its additional bank term, followed by the fine \(e_U\) allowance above. The signed trial auxiliary was already returned in R618. [Original positive decomposition](2026-12-08-e68bc6c3-R607-frozen-column-source-comparison.md)

In the entire original R596 allowance the two retained sums are now bounded by \(5.807254\,10^{-14},7.652974\,10^{-14}\). Including the full complementary term in quadrature gives \(6.559012\,10^{-14},8.237988\,10^{-14}\). The field inverse with both physical parameters and both gauge residuals at the second reserve costs less than \(7.455449\,10^{-9}\) before the original control is applied. The complete four-arc phase numerator is below \(2.525035\,10^{-11}\). Substitution in the same original Schur estimate gives
\[
 G_r<8.422551\,10^{-14},\qquad
 |\delta\xi|<5.356319\,10^{-9},\qquad
 \|u\|_{H^1}<4.220908\,10^{-9},\qquad
 \|u+\delta\xi d_1A_3\|_{H^1}<4.240191\,10^{-9}.
\]
These are linear-response estimates at the prescribed R607 rotation lock.
