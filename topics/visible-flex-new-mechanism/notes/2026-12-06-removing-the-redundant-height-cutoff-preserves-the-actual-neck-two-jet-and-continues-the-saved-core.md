# Removing the artificial core-height cutoff preserves the actual neck two-jet

The preceding complete inward graph is retained in run **47625332153**, artifact **15978130152**, archive SHA256 **582d76d4383ac91d456f08c71e520968c198303a65a3eb931f4816f83637ee26**. Its coarse grid became regular, but its independent 26,634-point layout still gave positive core curvature \(13.18996686049\) and offset factor \(-8.07962504468\). This is an actual failed complete input, not a tube certificate. Its saved true core third jets permit locating the bad layer without solving any of its original points again.

The original height cutoff changes on \(p-p_0\in[.025,.05]\), while the 17-point radial training grid has spacing about .0536. It therefore does not resolve that entire transition. This observation alone does not prove where the worst curvature occurs. The new job first computes every original core principal curvature from the retained third jets, records its actual material location and radial layer, and continues only if the largest defect lies within .07 of the neck. No inference from a coarse plot substitutes for this audit.

## The physical neck, rather than the singular graph coordinate

Let \(r_s>0\) be the roll radius, \(\tau>0\) its curvature ramp length, and
\[
 L=\pi r_s/2+\tau,\qquad
 \gamma(L-\delta)=\pi/2-\varepsilon(\delta),\qquad
 \varepsilon(\delta)=\frac{\delta^3}{r_s\tau^2}
                  -\frac{\delta^4}{2r_s\tau^3}.
\]
Here \(\delta\ge0\) is actual meridian arclength measured backwards from the vertical endpoint. Write
\(w(l)=\int_0^l\cos\gamma\), \(d(l)=\int_0^l\sin\gamma\), and \(w(L)=d(L)=g\).
The reflected upper core meridian for offset radius \(R\) is
\[
 \rho(l)=a-w(l)-R\sin\gamma(l),\qquad
 z(l)=2g-d(l)+R\cos\gamma(l),\qquad p_0=a-g-R>0.
\]
Consequently
\[
\begin{aligned}
 \rho(L-\delta)-p_0
 &=\int_0^\delta\sin\varepsilon(t)\,dt
     +R(1-\cos\varepsilon(\delta))\\
 &=\frac{\delta^4}{4r_s\tau^2}+O(\delta^5),\\
 z(L-\delta)-g
 &=\int_0^\delta\cos\varepsilon(t)\,dt
     +R\sin\varepsilon(\delta)
 =\delta+O(\delta^3).
\end{aligned}
\]
The graph coordinate therefore has \(p-p_0\asymp\delta^4\); it is not a regular arclength coordinate at the neck. This is why a radial graph derivative which appears singular cannot by itself decide the regularity of the surface.

Retain the previously proved injective planar annulus
\[
 P(p,u)=
 ((p+A(p))\cos u-B(p)\cos3u,\
  (p-A(p))\sin u+B(p)\sin3u),
\]
with its original seventh-degree step. At the inner boundary
\[
 A(p)=O((p-p_0)^5),\qquad B(p)=O((p-p_0)^4).
\]
Let \(f\) be the exact reflected core floor and \(h(u)\) the fixed outer height difference. Replace only the old extra height cutoff by
\[
 Z(p,u)=f(|P(p,u)|)+t^3h(u)
   +\sum c_{ij}\binom5i t^i(1-t)^{5-i}t^4(1-t)m_j(u),
 \qquad t=\frac{p-p_0}{q-p_0},
\]
where the seven angular functions are \(1,\cos2u,\sin2u,\cos4u,\sin4u,\cos6u,\sin6u\).
All 42 previously accepted coefficients remain the starting coefficients.

To compare with the regular rotational neck, substitute
\(p=p_0+\rho(L-\delta)-p_0=\rho(L-\delta)\). The planar perturbation has order \(O(\delta^{16})\). The floor is singular as a function of radius, with \(f'(\rho)=O(\delta^{-3})\), so its height change caused by this planar perturbation has order \(O(\delta^{13})\). The new \(t^3h\) term has order \(O(\delta^{12})\), and all free terms have order \(O(\delta^{16})\). These statements hold with the corresponding differentiated orders through three \(\delta\)-derivatives and all required angular derivatives: the functions are finite polynomial expressions composed with the explicit smooth regular meridian, and \(p_0>0\).

Thus the true core position differs from the original rotational core by \(O(\delta^{12})\), its first derivative by \(O(\delta^{11})\), and its normal by \(O(\delta^{11})\). For the actual offset surface
\[
 F=C+R N_C
\]
the difference is \(O(\delta^{11})\), with first and second regular arclength derivatives \(O(\delta^{10})\) and \(O(\delta^9)\). The position, tangent plane, and full second jet at the neck agree exactly with those of the original rotational neck. Removing this extra height cutoff therefore preserves the physical \(C^2\) neck. It does not prove regularity or curvature bounds elsewhere, and does not resolve the separate outer \(C^1\) canal seams.

## The actual new continuation

Source:
`scripts/r940_continue_the_saved_complete_inward_graph_after_locating_its_true_bad_layer_and_removing_the_artificial_height_cutoff.py`,
blob **b06e041e9998bbc4aa2b5ba5a44d2bd79f02d83d**.

Base source is unchanged at **43676d135239855d535a1c0d4c39c62ad83486bf**. Configuration
`computations/20261206-continue-the-actual-inward-graph-on-the-real-collar-without-a-redundant-height-cutoff.json`,
blob **8160213d6038267ee0b258a62f7393eeec98023e**.
Workflow blob **f38316004ea8258c9ef984151d9650578b74f885**;
unique trigger **b1e7f9061637206dc87e089e7bebd015088853b9**;
actual run **47628352213**.

The original archive and both selected NPZ members are SHA256-checked before use. The retained accepted member is **80184df83a8525bc20b910e0c5fde414b4ecd6c87e295e03d54414999a8462af**; the independent member is **9f322baab87d3b963d3e894d5a235d69260715be67f9f98e4605cd040f34bb61**. The audit computes core geometry from their actual ten third-jet components and saves all bad indices. It does not re-evaluate any old inverse or old nonlinear fit.

If the measured maximum is in the intended neck neighborhood, the new grid includes every previously bad radial location, four Gauss points in each actual collar segment, and the exact segment boundaries. The outer starting field for \(p-p_0\ge .05\), including the outer canal, is unchanged because the removed cutoff was identically one there. The original 42 coefficients are continued against the full core, canal, all signed lower and upper balls, axis balls, self-balls, height inequalities and initial diameter. Every true accepted coefficient vector is saved, followed by a separate 145-by-257/97-by-257 physical layout.

At publication this run is queued. Its numerical outcome is not presumed. The graph topology proof, the exact neck two-jet proof above, the actual offset curvature condition and the still-open full common metric have separate logical roles.


## Actual returned retained-field diagnosis, 08:33 UTC

Run **47628352213**, job **146014885235**, completed its audit in **1.132546592 s** and correctly did not enter the proposed new fit. Among the **14,089** original saved core points, **1,591** violate the positive-curvature threshold. Only **71** are in the old height cutoff and **1,520** are outside it. The actual maximum is
\[
 p=.8061765640980622,\quad u=4.140163342331345,\quad
 \kappa_C^+=13.189966860485294.
\]
The large defect is in the outer graph, far outside the proposed .07 neck diagnosis radius. The removed-cutoff neck-jet theorem above remains valid, but it does not address the dominant defect of this actual field. No fitting budget was spent on that incorrect explanation.

At the old neck-cutoff sample \(p=.055349671733646064\), the actual maximum is only \(1.0079763807434805\). In contrast, the positive peak grows through \(2.02163\) at \(p=.48439\), \(6.40561\) at \(p=.66316\), and \(13.18997\) at \(p=.80618\), along a narrow angular direction missed by the original 48-angle layout. The saved outer edge itself reaches \(2.05305025363\) at this independent angular phase. Any continuation must include the real bad angular locations and full outer radial layer; increasing only neck sampling would be irrelevant.

Artifact **15978178677**, **35,781 bytes**, SHA256 **761b2c1fd703a6d6b0b1fe3d20ca73e9f898c8ef2be682041181676e17760f85**, preserves the exact audit, all original bad indices and the complete radial summary. The original complete geometry and accepted coefficients remain in artifact 15978130152. The next physical input is the wider-core thin eccentric lower body, together with a height construction constrained on the actual bad outer directions.
