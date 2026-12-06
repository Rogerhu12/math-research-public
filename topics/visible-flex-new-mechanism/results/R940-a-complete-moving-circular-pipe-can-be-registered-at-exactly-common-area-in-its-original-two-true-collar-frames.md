# A fixed-length bent pipe can be registered at exactly common area on both true end collars

Let the signed planar centerline curvature of a radius-\(a\) pipe be \(\kappa_t(s)\), where \(s\in[0,S]\) is true arclength, \(a|\kappa_t|<1\), and both ends have straight open collars. The pipe has exact metric
\[
 (1-a\kappa_t(s)\cos\phi)^2ds^2+a^2d\phi^2
\]
in a parallel normal frame. Write \(B_t(s)=\int_0^s\kappa_t\), \(\beta_t=B_t(S)\). A compensating material phase at the first collar and an independently chosen phase at the last collar can be prescribed while registering the complete pipe to the same area form at every material point and every time.

Choose a smooth surrogate curvature \(k_t(x)\) supported away from both collars, with integral \(\beta_t\) and \(a|k_t|<1\); write \(K_t(x)=\int_0^x k_t\). Such a common cutoff times \(\beta_t\) exists when the compact family has \(a|\beta_t|<S\), after shortening the free collar neighborhoods if necessary. Let \(\alpha_t(x)\) be smooth, constant with the specified value near each end. For every \((x,u)\) solve in the indicated order
\[
 \phi-a k_t(x)\sin\phi=u+\alpha_t(x),\qquad
 s-a\cos\phi\,B_t(s)=x-a\cos\phi\,K_t(x).
\]
Both scalar maps have strictly positive derivative in the unknown. The second maps its two true endpoints to the same pair as its right-hand side, so both solutions are global. In intermediate coordinates \((x,\phi)\), differentiating the second equation with \(\phi\) fixed gives
\((1-a\kappa_t\cos\phi)ds\wedge d\phi=(1-a k_t\cos\phi)dx\wedge d\phi\).
The first equation gives \((1-ak_t\cos\phi)\phi_u=1\). Therefore the exact area becomes \(a\,dx\wedge du\) through the whole tube. Near either end \(s=x,\phi=u+\alpha_t\), which also proves equality of the full spatial collar jets with the attached material charts. A piecewise smooth \(\kappa_t\) which is \(C^1\) across its joins suffices for a \(C^2\) map because only its primitive \(B_t\) enters the second inversion. The original physical material coordinates are recovered by composing every time with the inverse of the time-zero registration.

## A constraint on changing only the centerline

Suppose an exactly matched or approximately matched material pipe has a true constant radius \(a\) also at the terminal time, but allow its terminal centerline to be any space curve with a parallel normal frame. If the complete surface has reach \(r\), its centerline curvature is at most \(1/(a+r)\): the inner-bearing longitudinal curvature is \(\kappa/(1-a\kappa)\). The embedded tube branch here has \(a\kappa<1\). If its arclength is \(L\le2\pi(a+r)\), the chord of its two true end centers is at least
\[
 2(a+r)\sin\bigl(L/(2(a+r))\bigr).
\]
Project its unit tangents on the midpoint tangent, use turning at most \(|s-L/2|/(a+r)\), and integrate. Area of the complete material piece is \(2\pi a L\), including any torsion. In a symmetric common metric comparison with tolerance \(\varepsilon\), \(L_{\rm end}\) must lie between \(L_{\rm start}(1-\varepsilon)/(1+\varepsilon)\) and \(L_{\rm start}(1+\varepsilon)/(1-\varepsilon)\). Minimizing the displayed sine over that interval gives a necessary condition for all such circular-section repairs with the two centers specified. This condition does not describe arbitrary noncircular re-embeddings.

## Actual registration and the hard checks

Run 47606260163, job 145945416910, used the three [directed initial geometries](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md) and one actual common pipe geometry. Its quarter-turn angle becomes \(\pi/2+t\delta\), and the lower straight length decreases by \(t R_c\delta/(1-.024)\) to keep the entire moving length exact. The terminal straight and closing nose remain real rigid pieces; their center and orientation follow the integrated bent centerline. The original stationary pieces retain their metrics; the construction above gives their attached free pipe exactly common pointwise area at every time.

The selector tested 210 actual terminal choices per static shell, with ten angle changes, seven yaws and three upper material phases. None satisfied the combined sufficient tube screen and the necessary tested hard paths. The best joint shortage occurred at \(\delta=.4\), yaw 1.96 and phase −.4. The initial hard path versus terminal chord has excess +.09285429 and the sufficient tube margin is −.08902229. The retained physical reference did not pass those hard checks. Its full fixed-reference relative Gram error at the middle and final times was 56.78590 and 414.20871 respectively, although the relative determinant residual stayed below \(9.74\,10^{-13}\) in the complete nine-time read. These numerical spectra are finite spatial samples. The three shells shared the same nonrigid pipe so the three repeated pipe arrays are counted as one family. Positive area equality leaves both directional strains to be controlled.

The [Cartesian generator and its two exact inverse-coordinate derivatives](../scripts/r940_redistribute_the_true_turn_of_a_complete_rolling_pipe_at_constant_material_area_and_develop_its_original_metric_on_each_actual_surface.py) is blob `0b7cab93aa7caa451591e2301361323600387c46`. Artifact 15968842818 contains 67516425 bytes, SHA-256 `d5172905055414f829aff716d9450720b0a0e61440352cd10623c48a6998c5ef`, with the 630 hard outcomes and true Cartesian point, both tangents, normal and spectrum at the nine times.
