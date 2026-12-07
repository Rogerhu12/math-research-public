# The signed physical phase at the forty-seven-mode rotation root

At the single genuine R590 solution, its complete physical finite-part phase in the R515 convention satisfies
\[
 \boxed{.69252788056<b<.70718570481}.
\]
Since its actual return has rotation
\(\alpha=(-1114+3\sqrt3)/1693\), the signed diagonal model on this same field obeys
\[
 \inf_{j\ge1}j\left|1+\exp\!\bigl(2\pi i(j\alpha+b/j)\bigr)\right|>.5714555 .
\]
Both actual moving turning circles and every material angle enter the phase. The diagonal estimate is one input to the complete matching problem; the full finite Schur operator, angular remainder and nonlinear Gauss zero are still separate.

## The actual parameter and derivative domain

Use [R590](R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md), with
\[
 v=v_b+\xi d_1A_3+z,\quad
 w=w_b\exp(\xi d_1+g\delta\eta),\quad
 |\xi|<2.307967047\,10^{-7},\quad
 \|(z,16\delta\eta,\delta\kappa)\|<2.989\,10^{-11}.
\]
The six original-frame jets of \(z\), in the order
\((z,z_\tau/w,z_\theta/w,H_{ss},H_{s\theta},H_{\theta\theta})\), are bounded throughout the whole negative band by
\[
 (3.672288\,10^{-10},1.216776\,10^{-8},2.150871\,10^{-9},
  3.833449\,10^{-6},9.742321\,10^{-7},2.127839\,10^{-7}).
\]
The compact \(d_1\) term is included separately, including its metric change, and is identically zero on both root collars. The bound on \(|\delta\eta|\) is \(1.869\,10^{-12}\).

The auxiliary coefficient in the differentiated physical equation is the total frozen multiplier. R590's uniform homotopy speed is below \(9.329\,10^{-12}\). The represented norms in [the two-response certificate](../notes/2026-12-07-e68bc6c3-R581-two-specific-material-responses.md) are less than \(1.684775\,10^{-11}\) and \(1.237\,10^{-5}\). Inserting the already known narrower \(\xi\) gives
\[
 |\kappa_{\rm total}|
 \le 4.36\,10^{-14}+1.684775\,10^{-11}
   +(2.307967047\,10^{-7})(1.237\,10^{-5})+9.329\,10^{-12}
 <2.908\,10^{-11}<2.990\,10^{-11}.
\]
This justifies the total multiplier used by the root calculation without setting it to zero.

The original metric derivative bounds \(|\partial_\eta k|<2.221,4.467\), together with \(|k_\tau|>20,2.25\), give south/north root movements below
\(2.1\,10^{-13},3.8\,10^{-12}\). All root boxes and swept extensions stay in the same regular material cells as in R579.

## Differentiation at the two moving circles

Differentiate the projected equation in the complete 47-mode material space. Its physical angular degree is 138, and the squared point-evaluation norm on the reflection-even, normalized-angular space is 93. Every Bernstein first or second angular derivative in the root and aligned-collar kernels consequently uses 138 or \(138^2=19044\). Invert the compressed mass in angular \(L^2\) before multiplying by \(\sqrt{93}\).

The background, its fixed balanced time primitives and the frozen exterior coefficient are the original R497 ones. The new root calculation gives

| Quantity | South | North |
|---|---:|---:|
| Lower compressed mass | .7665400536 | .3360623139 |
| Upper finite-field/metric change of \(F_\tau\) | .000758739736 | .000195677050 |
| Upper \(|z_{\tau\tau\tau}|\) | .023984146 | .057928054 |

The original smooth-piece centered-difference control of \(F_\tau\) is used with its directed third derivative. No projected residual is substituted for the unprojected physical determinant.

## Complete aligned finite-part calculation

Compare first to the explicit pulse field \(v_b+\xi d_1A_3,w_b e^{\xi d_1}\) at the same \(\xi\). In each moving inward coordinate subtract the constant and linear terms from the singular density before integration, as in [R552](R552-the-signed-phase-of-the-nonlinear-projected-meridian-and-its-finite-diagonal-gaps.md). For \(t\le .00002\) use the new third derivative; continue each aligned collar through \(t=.0009\) with the first-derivative/value bounds. Keep both actual endpoint/cut displacements.

The common interval contains 23,177 closed material panels. All angular means use 512 closed Möbius cells and their true material Jacobian. The common pulse is present in \(u,w,k,k_\tau\); its conformal factor and slope are retained when converting the original-frame unknown Hessian. The complete finite differences of the determinant, its density and both angular-logarithm terms are bounded. The R588/R590 real cofactor and metric container implies the original \(|F|<.0004\), \(-C>.386\), \(W>.629\) and the other R579 bulk containers, so those denominators apply along the whole comparison segment.

| New contribution | Strict upper bound |
|---|---:|
| Southern aligned collar, with the true cut movement | .000128272851 |
| All common material panels | .000561048328 |
| Northern aligned collar, with the true cut movement | .000499464033 |
| Directed sum before display rounding | .001188785212 |

This is a new calculation with 47-mode derivatives and the R590 field domain. Its short raw output has 1682 bytes including one LF and SHA256
5476e09a1e7cf04684a36c15e5075be37467b5f4431eb21ebf4557405a213940.

## The actual phase and every integer

[R549's smooth control column](../notes/2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md) gives
\(|\partial_\xi b_0|<22365.31914\) for the explicit pulse field. Therefore
\[
 |b-b(v_b,w_b)|
 <.001188785212+22365.31914(2.307967047\,10^{-7})
 <.006350627170.
\]
Insert the original R515 interval
\((.6988785077340,.7008350776317)\) to obtain the boxed enclosure. It lies strictly inside the R579 interval
\((.69235791178,.70735567359)\). R579's all-integer discriminant and finite-integer calculation depend only on that interval and the same exact \(\alpha\); they give the displayed chord bound directly. No completed integer test is repeated, and no bound on the full coupled operator follows just from this diagonal estimate.

## Reproduction and retained inputs

[The new source](../notes/r508_physical_material_integral/p46_phase_continuation.py) checks the immutable Git identities of its 14 source/data inputs and both scalar-export SHA256 identities. Run it with the original meta.json/jets.bin directory and an empty local output directory. The [short receipt](../notes/2026-12-07-e68bc6c3-R591-forty-seven-signed-phase-receipt.json) retains the parameters, input identities, both full collar prices, six whole-interval charges and directed scalar enclosure. Intermediate metric rows and angular arrays are reproducible local outputs and are not retained in the repository.

The next obligation is the pair of analytic characteristic coordinates and their full cap/wave operator costs at this same R590 point. The P24 label certificate is not transferred by the phase interval alone.
