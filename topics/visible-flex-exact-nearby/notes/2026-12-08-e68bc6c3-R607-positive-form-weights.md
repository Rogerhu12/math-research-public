# Complete positive-form weights and cut-map perturbations at R607

All bounds concern the actual [R607](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) annular field and its two complete matching caps. [R614](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) has supplied the whole positive supersolutions, with every narrow C² interval and both polar corrections included.

## New whole-form envelope

The [new Q128 consumer](2026-12-08-e68bc6c3-R607-positive-form-weights.mjs) uses the exact complete-form formulas of R593 with the R614 actual coefficient bounds. On the whole \(L=1/16\) collar take \(W>.6443\), \(b>.5506,.4723\), gradient norm below 1.602, \(|X|<8.155\), and \(|F|<.000278767,.000159047\). The changes in \(X\) are below .000096790,.000113766 and in \(C\) below \(1.182016\,10^{-9},8.089461\,10^{-10}\). The ten original signed diagonal-ratio layers are enlarged by these same changes. No derivative rate from an old scalar is intersected into the new envelope.

The original uniform scalar metric window \(\eta_0\pm1.336\,10^{-10}\) contains the current amplitude. The physical root ranges used by the new consumer are
\[
 [4.67141821484547,4.67141821484578],\quad
 [6.23092033107525,6.23092033108071].
\]
They contain the actual R612 roots. The compact pulse vanishes on the positive pieces. The entire 4,096-cell form, non-divergence correction, positive ground slope and far-collar contribution are recomputed at these new parameters.

| End | \(\alpha_{\rm form}>\) | \(C_a<\) | \(C_d<\) | \(d_{\min}>\) | \(q_{\max}<\) | Non-divergence term |
|---|---:|---:|---:|---:|---:|---:|
| South | .641387078 | 4.448272 | 5.380888 | .788315284 | 4.610560 | <.003036661 |
| North | .703163860 | 6.343963 | 7.123065 | .699593479 | .305664 | <.007314940 |

The separate 600-cell moment calculation retains every proper prefix, with its entire far collar. At length .006 the curvature lower slopes exceed 19.172777219 and 2.167117763. The bounds for \(|tK'-K|/t^2\), in southern/northern order, are
\[
\begin{array}{c|cc}
T& S&N\\\hline
.0002&115.650020&47.859631\\
.0004&115.650020&47.859631\\
.001&115.668808&2772.253576\\
.003&157.642442&9347.280619\\
.006&694.039304&9347.280619 .
\end{array}
\]
The small downward-rounded prefix lengths and all exact Q128 integers are retained in the artifact. The current [positive-collar Taylor remainders](2026-12-08-e68bc6c3-R607-positive-collar-rates.md) are independent inputs to the subsequent full-frequency weights; the very large ordinary second-derivative peaks at narrow joins are not substituted for these integrated Taylor remainders.

Run 48079016666, job 147521641724, used source 54c88e56ef40484a48077906f9550ca9e3c1830b. Artifact 16176081441 contains both whole models, all prefixes and moment cells, with ZIP SHA256 c9b9e8b86388e967f61149e4b7436851a9f8eddb1e1c0a75a924eedba44b22e4. Its actual pull at 14:14:24.630969409 UTC reached bc2e8f3d180d7063606c6038f05626b8b3b67308; both rule blobs were unchanged and were read back.

## Actual zero-turn trace norms

Use the [R519 complete ground-state trace argument](../results/R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md), now with the R614 geometry and no existing raw cut error. For zero-turn \(u\), let \(g\) denote its trace at the original small cut and set \(\|u\|_0^2={\cal E}(u,u)\). Then
\[
 \|g\|_2^2\le U_e\|u\|_0^2,\qquad
 \|g^\circ\|_{H^{1/2}}^2\le V\|u\|_0^2,
\]
where
\[
 U_S<12294.740176,\quad U_N<486367.292887,\qquad
 V<8.108405.                                                \tag{1}
\]
The actual full polar inputs are still within .00125 and .00021; their R606 variation from the matched reference is below \(3\,10^{-13}\), including the north homothety, and the mean-center displacement is below \(2\,10^{-11}\). With zero Cauchy mismatch the exact R519 cut formula has \(t_B=t_W=0\). Use the conservative radius and \(\rho/w\) pairs
\[
 (.01831562,.99799),\qquad (.00973326,.63428).
\]
The northern scale change is below \(1.235\cdot8.449\,10^{-13}\), inside the strict slack of these intervals. The density lower bound is therefore \(w_{\min}(\rho/w)_{\min}(1-1.013 A_e)\), with \(A_e=.00125,.00021\). It gives
\[
 Q_{\rm cut,S}>.018255660066,\qquad
 Q_{\rm cut,N}>.006172298840.                               \tag{2}
\]

For completeness the [new Q160 calculation](2026-12-08-e68bc6c3-R607-zero-turn-cut-perturbations.mjs) uses \(w<1.724,W<4.427,|M|<1.142,|p|/w<1.513,|u|<1.002\); the lower pairs \((W,b)\) are \((.6443,.5506),(1.1245,.4723)\). The separate sidewise \(F\) bounds above give adverse log actions below .017083764 and .008599458. On the north add
\[
 (1.142/.4723)^2\log(1.724/1.54)
 +\frac{4.427(.38956)^2}{2(.4723)^2(1.54)^2}.
\]
The total northern action is below 1.303430442. The current root radius and slope from R612 justify 1.54 and .38956. Insert the whole lengths 4.672,5.75 and the ground lower bounds .402,.232 into
\[
 U_e\le \frac{L_e(1.724)(4.427)e^{\mathrm{action}_e}}
                  {Q_{\rm cut,e} f_{\min,e}^2}.
\]
The true regular cap has principal tensor at least \(.13 I\), so the complete mean-free trace bound is \(V=\sqrt{10}/(3\cdot.13)\). These give (1) with all angular and radial intermediate components retained.

## A complete cut perturbation

Let the new raw cut map, in the same physical normalization, differ from the actual matching map by an operator \(T_e:H^{1/2}\to H^{-1/2}\) of norm at most \(\varepsilon=10^{-8}\). The annular geometry is held fixed in this comparison. The mean is included. Equation (1) gives a whole zero-turn relative form price
\[
 \delta_e\le \varepsilon(U_e+V).
\]
The full Riesz inverse and the R519 mixed Poisson identity consequently give:

| End | Relative zero-turn price \(\delta_e\) | Complete Poisson excess \(\gamma_e=\delta_e/(1-\delta_e)\) |
|---|---:|---:|
| South | <.000123028486 | <.000123043624 |
| North | <.004863754013 | <.004887525736 |

Both are strictly below .01. This applies to arbitrary complete cut-map perturbations of the stated size, including nonsymmetric ones. In particular it supplies the linear operator budget when the R521 small-aperture grip construction has this full cut-map bound at the chosen inputs. The current regular matched caps have \(\delta_e=\gamma_e=0\). The statement does not assert that the gripped nonlinear equations have already been solved, nor does it allow the metric to vary along the final isometric family.

The new Q160 trace and perturbation function was executed in the active JavaScript runtime; it uses the physical inequalities above and retains all integer endpoints in its output. No older physical calculation was replayed.
