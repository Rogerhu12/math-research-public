# The physical return and entire variable-width side with a fixed moving rim

The reference is the [.12 tilted-cylinder cap](R940-an-oblique-transverse-cylinder-closes-the-stronger-stadium-to-a-thick-asymmetric-high-cap-with-small-enough-initial-diameter.md), with the actual nonradial return and the complete flat-side domain $1.34\le v\le1.34+W(s)$. The reference on that side is $X_0(s,v)=\Gamma_0(s)+v e_y$. The two nonzero phases use the same hard data as [the simultaneous return solve](R940-a-full-three-component-boundary-solve-reaches-the-physical-edge-of-the-nonmirror-stadium-return-at-two-nonzero-phases.md).

A single periodic quintic tensor-spline displacement acts across all five return pieces and the whole side. Its first three open radial control rows vanish identically. A spatial boundary lift supplies the genuine hard position, radial velocity and radial acceleration differences, together with their angular derivatives. With $t=v-.30$, its three coefficients are $1$, $t\exp(-(t/.33)^2)$ and $t^2\exp(-(t/.33)^2)/2$. The first two radial derivatives at $t=0$ therefore recover the hard two-jet. Higher angular derivatives in the finite lift are evaluated on the native boundary grids. The ideal smooth boundary lift can use the actual analytic hard traces directly. Numeric reports use their saved spatial samples.

All three Gram entries are compared to the frozen reference in its orthonormal frame. The true two principal curvatures enter the solve and are independently read again on a doubled material grid. For a simple principal value $k$, unit material direction $a$, physical tangent $U=dY(a)$, and $b$ the covariant tangent coefficients of $Y_{aa}$, the variation used is

$$
\delta k=N\cdot(\delta Y_{aa}-\delta Y_i b^i)-2k\, U\cdot\delta Y_i a^i .
$$

At the far edge the two opposite original weak labels are sampled at their actual $v=1.34+W(s)$ and compared to the true initial shortcut upper bound $3.827$. This check now uses the same two material endpoints on the trial and reference. Each seed and each accepted coefficient vector can be reevaluated from the archived inputs.

| Phase | Angular working / independent | Free angular spline functions | Independent maximum spectral Gram defect | Independent RMS over all three entries | Independent $\max|\kappa|$ | Actual outer weak chord |
|---:|---:|---:|---:|---:|---:|---:|
| .025 | 128 / 256 | 32 | .000570427 | .000062186 | 1.051677 | 2.812578 |
| .025 | 256 / 512 | 48 | .000349916 | .000036247 | 1.043990 | 2.822531 |
| .10 | 128 / 256 | 32 | .00184856 | — | 1.051202 | — |

For $.10$ the table keeps accepted step 6, whose actual independent curvature is admissible against the necessary diameter threshold. The final two accepted steps reduce the spectral defect to $.00184720$ but raise the largest curvature to $1.090894$. The saved final field has RMS $.000260992$ and outer chord $3.133477$; these two final-field numbers do not belong to step 6. For $.025$ the finer hard-lift seed had independent defect $.00243734$ with peak curvature $1.052475$. The computed corrections reduce the physical strain substantially and remain above the ppm bound. The domain ends at the start of the positive rounding, so these solves supply no common-metric roof or closed isometry. The curvature and metric readbacks are finite spatial tests; no all-pairs reach certificate is inferred from them.

[Run 47695098966](https://github.com/Rogerhu12/math-research-public/actions/runs/47695098966) used [the complete spatial evaluator](../scripts/r940_correct_the_actual_nonmirror_return_and_its_whole_variable_width_flat_side_in_one_spatial_spline_with_fixed_boundary_two_jet.py), blob `1a2c7c58d5d097ebfb4d3aca234649c3556b6437`. The independent fields include the full six-jet, true normal, two true principal curvatures and all three Gram entries. No initial or moving negative belt was redeveloped.

| Phase and working angles | Artifact | Bytes | SHA-256 |
|---|---:|---:|---|
| .025, 256 | 16007315452 | 11724292 | `335dfc7ade52534419d8938fe202bd8e38f113ad31c13cd777f86cd018097a14` |
| .025, 128 | 16007240350 | 5305604 | `fd3f32bfa5acd2b06e148f2121c1af2d2702acafc816f0f24ad8abb8daecb7f2` |
| .10, 128 | 16006522712 | 5462540 | `dcee84dfe89d5bed7fabfc4bbc290dcc481a12e899a36ec42a32c0d3c11fd45d` |
