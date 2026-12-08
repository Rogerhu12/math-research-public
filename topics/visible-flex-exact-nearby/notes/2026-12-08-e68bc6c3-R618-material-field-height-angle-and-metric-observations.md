# Three angular observations and the scaled metric in the actual meridional response

Let \(u\) denote the scalar field in the response of the complete [original phase and material system](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) to the unaugmented Gauss source of the explicit R607 lock and zero phase datum. Then
\[
 \|u\|_{H^1_{\rm mat}}<2.05259\,10^{-8},\qquad
 |\delta\eta|<3.51847\,10^{-12}.
\]
The Euclidean coordinates \(16\delta\eta,\delta\kappa\) are separate from this field norm. The row bounds below give \(u,u_\theta,u_{\theta\theta}\) on each of the 4119 original intervals, including both true turning points inside their cells. Every angular projection in the table acts on the solution of the full 355-mode equations.

## The residual and the metric coordinate

Write \(u_{\rm aug}=a+B^{-1}r\), including the two material parameters. The trial \(a\) consists of the complete five unshifted source trials, the projected matched polar correction, the signed unit auxiliary return, and the true control factor times the original pulse trial with both cut-mean calibrations. The residual \(r=e_f-\delta\xi e_g\) retains the angular and radial remainder and the two gauge data. The signs follow the Schur convention. By the [higher polar source](2026-12-08-e68bc6c3-R618-signed-higher-polar-source.md) take \(U=2.62209\,10^{-8}\) for \(|\delta\xi|\). In the notation of the [four-arc source estimate](2026-12-08-e68bc6c3-R618-resolved-real-phase-and-locked-response.md), its full diagonal root and scalar residual satisfy
\[
 G_r\le3.498992\,10^{-13}+U(3.479143\,10^{-6})<4.411256\,10^{-13},
 \qquad c_r\le2.241\,10^{-20}+U(3.074358\,10^{-18})<2.241009\,10^{-20}.
\]
The ordinary retained field error is at most \(1.105\,10^{-17}+U(3.99031\,10^{-10})\). The second coefficient is the sum of the original pulse's unweighted field defect, its separately evaluated regular polar cost, direct forcing errors and the two cut-mean coefficients times the ordinary defects of their respective trials. The corresponding trial norm is below
\[
 3.917\,10^{-17}+1.444\,10^{-19}+7.223\,10^{-20}
 +U(1.236115\,10^{-5}+3.358096\,10^{-11}\,31.433103+
       1.002192\,10^{-11}\,95.329815)<3.24213\,10^{-13}.
\]

For a pure field observation \(y\) use its retained ordinary dual norm \(e_y\), its retained common-weight dual \(w_y\) and its complementary radial derivative dual \(z_y\). Since the observation has no scalar ports, the R618 two-sided inequality gives
\[
 |y(u)|\le |y(a)|+
 G_r\sqrt{w_y^2+306 z_y^2/.0998}
 +4094536292\,c_r(2.533 e_y+z_y).
\]
For an arbitrary field observation of unit ordinary dual one has \(e_y\le1,\ w_y\le1/\sqrt\mu,\ z_y\le1.533\), with \(\mu=4.79154174\,10^{-10}\). This proves the asserted bound on the field alone.

For the coordinate \(16\delta\eta\), let \(q_\eta\) be the retained unit scaled-metric adjoint trial (column 2 of the eight physical trials, indexed from zero). Its full product norm is below 532.702421. The recorded ordinary field error is below .004485442, its derivative-dual complement below .000421891 and its common diagonal root below 123.475515. Its two scalar residuals are bounded by .005100379 and \(2.394974\,10^{-6}\), respectively. The unit coefficient on the left is therefore at least .99489962. Apply \(q_\eta\) to \(r\), use the preceding field pairing on its field residual, then put its scaled-metric residual on the left. Bound the remaining frozen-parameter coordinate of \(B^{-1}r\) by \(5.20832\,10^{-8}+\|a\|\). The four numerator summands are, in order, below \(1.14720\,10^{-14},5.44683\,10^{-11},1.08125\,10^{-12},1.24740\,10^{-13}\). Dividing their sum by .99489962 and adding the trial metric coordinate bounded by \(\|a\|\) gives \(|16\delta\eta|<5.62955\,10^{-11}\). [Eight complete residuals and parameter calibration](r508_physical_material_integral/material_terminal_original_phase_gate.py).

## Point evaluations

For frequency \(n=3j\) and mass \(m=1\) at zero, \(m=1/2\) otherwise, write the common field norm as the sum of \(m\int(a|v'|^2+b|v|^2)\), \(b=W_v+n^2W_\theta,\ a=W_\tau\). At any cut the minimum energies on its two sides with unit cut value are the scalar impedances of the Neumann intervals. With \(s=\sqrt{ab}\), advancing a constant-coefficient subinterval of length \(h\) propagates an incoming impedance \(c\) to
\[
 s\,{c+s t\over s+c t},\qquad t=\tanh(h\sqrt{b/a}).
\]
This formula increases in \(c,s\) for fixed \(t\). It is monotone in \(t\), with either orientation. Use both endpoints of \(z/(1+z)\le t\le\min(1,z)\), \(z=h\sqrt{b/a}\), and round each lower bound downward. Start with zero at each free end. The point evaluation has squared dual at most \(1/[m(c_L+c_R)]\). The computation makes four equal subintervals per material element. For a point between two consecutive endpoints each side's true impedance is at least the smaller of its two certified endpoint values.

On \(|\Im\theta|\le b_0\) the \(k\)-th angular evaluation has coefficient modulus at most \(n^k\cosh(nb_0)\). Sum the squared material estimates with these frequency weights. The ordinary trace formula gives the corresponding bound with \(c_L+c_R\ge\sqrt{1+n^2}/\coth(T\sqrt{1+n^2})\). For the complementary function the cost is zero at a material node. Its squared derivative-dual trace at relative position \(d\) on an element of length \(h\) is at most \(hd(1-d)/m\) by subtracting the mean from the derivative of its trace Riesz representative. These budgets enter separately in the two-sided inequality above. Taking real parts after rotating the complex point observation proves the same modulus bound on the translated circle. The numerical calculation used the preceding, slightly larger complete source and control estimates \(3.516374\,10^{-13}\) and \(2.635\,10^{-8}\).

| Physical angular strip on the negative band | Angular projection | \(\lvert u\rvert\) | \(\lvert u_\theta\rvert\) | \(\lvert u_{\theta\theta}\rvert\) |
|---|---|---:|---:|---:|
| real | all 355 | \(2.48106\,10^{-8}\) | \(7.11757\,10^{-6}\) | .00535412 |
| .0009 | all 355 | \(2.57581\,10^{-8}\) | \(8.89187\,10^{-6}\) | .00711370 |
| .00225 | all 355 | \(3.59052\,10^{-8}\) | \(2.30094\,10^{-5}\) | .0207721 |
| .005 | all 355 | \(3.14133\,10^{-7}\) | .000299680 | .293040 |
| .0009 | \(0,\ldots,46\) | \(2.08382\,10^{-8}\) | \(9.34902\,10^{-7}\) | .0000923828 |
| .005 | \(0,\ldots,46\) | \(2.13786\,10^{-8}\) | \(1.04990\,10^{-6}\) | .000107401 |

The archive gives the separate material-node and entire-cell bounds for four strips and seven angular bands. Its member physical-height-angular-observations.npz has SHA-256 027538cb4aea12442a7d2b2b7e74ba5903b0c5c23c23ddd98f4f87a0d0716b37. The high angular curvature estimate remains too large for the complete nonlinear strong neighborhood. The radial and mixed jets require the true flux equation.

[Physical observation calculation](r508_physical_material_integral/material_terminal_angular_observations.py) · [Run 48137797487, job 147730897509, artifact 16201373793](https://github.com/Rogerhu12/math-research-public/actions/runs/48137797487).


## Full angular force and signed radial complement

The shared-angle calculation on the entire original clock gives the \(0,\ldots,354\) force costs \(3.532610\,10^{-14}\) and \(4.486447\,10^{-14}\) in the two common weights. The source defect \(e'=f-Ba'\) of the five-coefficient trial with its projected polar lift and auxiliary return satisfies \(Z<8.84\,10^{-16}\) on the radial derivative complement. [All angular source cells](2026-12-08-e68bc6c3-R607-complete-angular-force-measurement.md) · [Complete radial source defect](2026-12-08-e68bc6c3-R618-complete-continuous-source-complement.md).

At each reserve \(r=\mu,2.43\,10^{-10}\), add to the corresponding force cost \(2.206065\,10^{-18}/\sqrt r+7.129289\,10^{-15}\sqrt{\mu/r}\) and its genuine two-cut price \(3.104920\,10^{-14},4.021176\,10^{-14}\), respectively. The retained costs are \(<1.742861\,10^{-13},2.366065\,10^{-13}\). Adding \(306Z^2/.0998\) to their squares gives diagonal roots \(<1.810296\,10^{-13},2.416169\,10^{-13}\).

The four-arc comparison then yields \(\|B^{-1}f\|<2.168918\,10^{-8}\). With the original \(600\|P L\|\), both gauge residuals, all signed trial parameters and the calibrated adjoint root \(345.951078\), the phase numerator is \(<6.36266\,10^{-11}\). The pivot has magnitude \(>.0047141229\). Hence \(|\delta\xi|<1.349704\,10^{-8}\), the joint material and parameter response is \(<2.75817\,10^{-8}\), and its Euclidean product with the original control is **below \(3.07071\,10^{-8}\)**. In the first two estimates of this note one can use \(G_r<2.27989\,10^{-13}\), trial norm \(<1.66906\,10^{-13}\) and ordinary retained defect \(1.105\,10^{-17}+|\delta\xi|(3.99031\,10^{-10})\). The field alone satisfies \(\|u\|_{H^1}<1.07888\,10^{-8}\) and the physical parameter satisfies \(|\delta\eta|<1.85153\,10^{-12}\).


## Point traces after the complete source measurement

On one interval of length \(h\) put \(d=(t-t_i)/h\). Let \(P_n\) be the Legendre polynomials with \(P_n(1)=1\). The derivative of a complementary test is orthogonal to degrees zero through five. Squaring the norm of \(1_{[0,d]}\) after subtracting its orthogonal projection gives its exact squared point-evaluation norm in the derivative metric, per unit angular mass,
\[
 hR(d),\qquad R(d)=d-\sum_{n=0}^5(2n+1)\left(\int_0^d P_n(2s-1)\,ds\right)^2 .
\]
For mode \(j\) divide by the physical mass \(m_j\). The integrated Legendre recurrence telescopes to \(R'=-P_5(2d-1)P_6(2d-1)\), hence \(|R''|\le72\). On the 4096 equal subintervals the linear interpolation error is at most \(9/4096^2\). The integer recurrence at denominator \(2^{120}\) gives quarter maxima below \((.021667745,.027993005,.027993005,.021667745)\), including interpolation. Apply these bounds to the same common-weight transfer on each of the 4119 cells.

| Physical angular strip | \(|u|\) | \(|u_\theta|\) | \(|u_{\theta\theta}|\) |
|---|---:|---:|---:|
| real | \(1.301199\,10^{-8}\) | \(3.725766\,10^{-6}\) | .002802368 |
| .0009 | \(1.350675\,10^{-8}\) | \(4.654342\,10^{-6}\) | .003723260 |
| .00225 | \(1.881020\,10^{-8}\) | \(1.204289\,10^{-5}\) | .01087149 |
| .005 | \(1.644090\,10^{-7}\) | .000156840 | .15336342 |

These upper bounds hold at every time in the physical negative interval for the complete R607 response on orders \(0,\ldots,354\). Projecting its output to \(0,\ldots,46\) gives \(|u_{\theta\theta}|<.00004839169\) on the .0009 strip. The signed field, both parameters, both polar maps, both gauges and the original phase contribute to the source budget. [Directed point calculation](r508_physical_material_integral/material_terminal_angular_observations.py) · [Job 147768252763, artifact 16207074575](https://github.com/Rogerhu12/math-research-public/actions/runs/48148314217).
