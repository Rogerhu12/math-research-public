# Five complete positive-wing endpoint comparisons at the R580 rotation lock

Use the R581 material cosine sector \(0\le j\le354\) and its two copies of the scaled trace \(T_j^{-1/2}\), \(T_j=34\langle\cos^2(3j\theta)\rangle\sqrt{144+9j^2}\). On five complete panels of the graded radial grid, subdivide each into eight pieces. For the center cubics solve the degree-six two-end problem on each piece, then solve for all seven common heights, each with 355 real angular coordinates. This produces a polynomial trial for each of the 710 exterior coordinates. The trial is fixed by rounding its interior Bernstein coefficients to binary64, using the same endpoint vector on both sides of every internal seam. Thus its admissibility and the subsequent variational estimates hold independently of the accuracy of the linear solves.

On the whole panel write the weak form evaluated on those trials against a zero-end test as \(\int(P z'+H z)\). Form the single primitive \(P-\int_L^t H\), subtract one constant vector, and bound its norm on the complete partition. This retains all interior flux jumps, including jumps where a new trial piece begins inside one physical coefficient cell. The 577-row physical table and the actual signed common-cell bank enclose every field coefficient. For the continuous coefficient operator and for the center Galerkin operator separately, the squared residual divided by the corresponding full zero-end lower bound gives the energy excess. Sum the four-coefficient direct cost on the eight pieces using the coupled trials. This proves the following Loewner bounds \(-a I\le T^{-1/2}(S_{\rm actual}-S_{\rm refined})T^{-1/2}\le b I\) for the entire exterior trace pair.

| Graded panel | \(a\) | \(b\) |
|---:|---:|---:|
| 0 | 2.73524e-8 | 2.70761e-8 |
| 200 | 5.38663e-7 | 4.72644e-7 |
| 2333 | 1.06354e-6 | 1.03998e-6 |
| 2539 | 4.46625e-7 | 4.13726e-7 |
| 2794 | 1.35661e-7 | 1.35282e-7 |

At panel 2333 the earlier single-polynomial actual energy excess exceeded 0.60 as an upper estimate. Its refined counterpart is below \(1.0160\,10^{-6}\). Each entry above concerns its indicated continuous panel and the associated refined finite center form. Combining panels into the full meridian still requires the internal traces or a full variational comparison.

The previously completed graded calculations have full zero-end derivative lower bounds above .09990270 on every one of the 2795 degree-six and 2258 degree-eight panels. The full 357-dimensional design terminal minima agree to \(1.01\,10^{-12}\) in magnitude. Their matrices differ in norm by less than \(4.126\,10^{-9}\) in the numerical comparison. The resulting \(2.11892\,10^{-5}\) is a design scale. A continuous singular-value enclosure requires factorization, border and radial error control.

## Full coupled field perturbations

For a finite radial reference with symmetric field form \(B\), let \(F\) contain the two parameter columns and \(G\) the two gauge tests. Dilation of \(J=(B,F;G,0)\), followed by a Hadamard transform on its two field copies, yields \(B,-B\). The corresponding couplings to the four remaining coordinates are \(C/\sqrt2\) and \(CD/\sqrt2\), with \(C=[F,G^*]\), \(D=\operatorname{diag}(-1,-1,1,1)\), for the choice of signs that places the trial field first. If \(B_-\le B\le B_+\) and the two endpoints are invertible, set \(H_s=-C^*B_s^{-1}C\). The lower and upper dilations have border Schurs \((H_- - D H_+ D)/2\) and \((H_+ - D H_- D)/2\), respectively. Add the inertias of their field blocks and the four-dimensional Schurs. Equality of the two resulting negative counts, with both dilation endpoints strictly invertible, excludes zero throughout the interval for the same fixed \(F,G\).

The accompanying probe constructs both extrema from the actual four coefficient radii. On a panel where the bounds are \(a,b,c,d\) for the two diagonal principal coefficients, their mixed coefficient (in the table order \(a,b,c\)), and potential, use \((a+b\sqrt{a/c})|u'|^2+(c+b\sqrt{c/a})|u_\theta|^2+d|u|^2\). All 355 angular channels, the two gauges and the signed metric and frozen curvature columns are retained. Interior elimination propagates the source-source Schur term as well as its endpoint traces. The floating-point counts diagnose the finite sensitivity. Directed inertia, the true polar and border changes and the complementary radial space remain separate inputs.

[Five-panel receipts and graded design](2026-12-08-e68bc6c3-R581-refined-wing-receipt.json) · [Coupled polynomial lifts](r508_physical_material_integral/material_terminal_refined_panel.py) · [Full field-envelope probe](r508_physical_material_integral/material_terminal_envelope_inertia.py)

