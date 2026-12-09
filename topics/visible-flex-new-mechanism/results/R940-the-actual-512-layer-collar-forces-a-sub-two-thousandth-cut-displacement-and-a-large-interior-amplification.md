# The finite-amplitude cut on the actual 512-layer installation

Use the [existing tangent material chord theorem](R940-tangent-material-chords-bound-every-finite-tilt-of-a-nearly-flat-annular-collar.md) with its actual metric slope $w$, an outside material circle fixed pointwise up to one rigid pose, radius $R=1.52$, and the whole intermediate circle $c=.985$. Its weighted integral is now enclosed on the actual entry, all 512 physical cells, the final positive germ and the infinite Morse continuation:
$$
1.99132736\,10^{-6}< I=\int_c^R w(r)^2\sqrt{1-c^2/r^2}\,dr <1.99416022\,10^{-6}.
$$
For $d=\sqrt{R^2-c^2}$ the already proved squared-ball bound is $(C-1)d^2+C d I$, with the additional term $2d$ times the absolute tangential displacement on the left. This prices every actual material point on the cut, in the same pose and clock. The bound on the full displacement also holds outward to the fixed circle, since both $d$ and the weighted integral decrease with the selected inner radius.

| Comparison | $C$ | Full displacement on the cut | Tangential component on the cut |
|---|---:|---:|---:|
| Exact radial metric | $1$ | $<.0015193940$ | $<9.970802\,10^{-7}$ |
| One-sided upper error against this fixed metric | $1+10^{-6}$ | $<.0019101664$ | $<1.575911\,10^{-6}$ |
| Both endpoints within one ppm of one common metric | $(1+10^{-6})/(1-10^{-6})$ | $<.0022335881$ | $<2.154743\,10^{-6}$ |

The new code encloses the actual derivative cutoff and initial log fall on 8192 intervals each, every finite blend on 64 intervals and each constant plateau on its whole interval. On the true terminal segment and retained infinite tail, $|w|<10^{-26}$ follows from $1<s_7<2$, $V_n<1.001 A_n$, and the actual monotone endpoint hulls. The integrated terminal contribution is bounded by $(R-r_{513})10^{-52}$. The measured cost is dominated by the first log fall, whose contribution is between $1.96528\,10^{-6}$ and $1.96804\,10^{-6}$.

## What the cut requires of an interior bending mode

For a candidate whose nonaxisymmetric axial height is a pure sum of the two true modes, normalize each radial mode by $|f_j(c)|=1$. Parseval then bounds the Euclidean norm of the two amplitudes by $\sqrt2$ times the full displacement bound above; arbitrary fixed phases are allowed. Let $M_j$ bound the whole vector displacement of its corresponding unit-amplitude mode on the moving part. In a phase movie with rigidly fixed exterior and a rotation-equivariant reference, choosing the aligned exterior pose gives $\delta_{\mathrm{mat}}\le2\sqrt{q_2^2+q_3^2}\sqrt{M_2^2+M_3^2}$. For a closed installation with a true planar circle of radius 1.52 and reach at least one tenth of its initial diameter, the two opposite inward support balls give $D_0\ge2.5R=3.8$. The exact, one-sided and two-sided cases therefore require $\sqrt{M_2^2+M_3^2}$ to exceed 265.2708, 211.0030 and 180.4499, respectively, for a pure two-mode seed to supply $\delta_{\mathrm{mat}}\ge.3D_0$. This implication uses both the specified clock and the stated rigid exterior.

For the actual 13-control regular cap of run 48368603408, the sampled ratios of cut height magnitude to the maximum vector field were .9999962923 for $j=2$ and .7835074539 for $j=3$. Their reciprocal norm is about 1.62. Those sampled maxima diagnose poor interior amplification. They are not directed upper bounds on the true interior fields. A general finite nonlinear solution can carry much of its displacement in other modes or in the higher-order remainder. Its cut must still obey the first table.

[New directed integral](../scripts/r940_enclose_the_actual_tangent_chord_cost_on_the_512_layer_morse_installation.py) and [parameters](../computations/20261209-complete-finite-amplitude-cut-confinement-on-the-512-layer-installation.json), run 48371849457, job 148545899413, artifact 16315948129 (1225 bytes, SHA-256 3da5eda5e14e5d699d525910209b59b477ffb633af2037c96185faaef753c89f). No old annular tilt or modal transfer was recomputed.
