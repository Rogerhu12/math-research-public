# The smaller saddle, its five junctions, and a moving developable curtain

The complete initial body uses \(q=.8352,\ H=2.0048,\ R=.47,\ r=.4699,\ a=.9416,\ \ell=.9426,\ r_s=.47005,\ c=.05\). The larger \(q=.8353\) occurs only in the covering certificate. The new signed radial slope is raised by \(.16S_7((\rho-.55)/.50)\). The original complete \(C^{1,1}\) body's diameter is at most \(4.649646387697294\), and every phase has reach at least .4699. These statements refer to the same filled five-piece geometry, with its distinguished analytic Enneper and lower material caps. The proof is in [the smaller saddle certificate](R940-all-smooth-core-balls-and-both-edge-fans-against-the-lower-solid-close-for-the-smaller-saddle.md).

## Five finite junctions on this initial body

At each junction the two original surfaces are registered on transverse straight lines. If \(L\) is the smooth continuation of the outgoing surface and \(D(s,u)\) is the incoming surface minus \(L\) in that chart, then \(D=D_s=D_u=0\) along the common tangent seam. The finite formula \(L(s,u)+D(a(s),u)\) uses the same positive radial clock and thin-to-wide cutoff as in [the five-seam construction](../notes/2026-12-06-the-five-thin-lid-seam-images-separate-the-true-positive-transverse-diagrams-from-the-failed-interpolated-axial-clock.md). Thus the position map itself is \(C^2\). All six evaluations use derivatives of that one position expression. The charted neck has \(p_0=.0014999994681507145\) and the new genuine quarter is cut at arclength .7167196836294865. The outer collar ends at material coordinate 4.230185943190396.

The widths relative to the original transverse charts are \(1/8192,1/128,1/128,1/1024,1/8192\), with each outer tail .020 of its corresponding piece width. The new independent peaks are

| Junction | Working maximum of both absolute curvatures | Independent maximum |
| --- | ---: | ---: |
| Upper disk to first fan | 2.12771317 | 2.12796787 |
| First fan to curtain | 2.12765958 | 2.12765958 |
| Curtain to second fan | 2.12784689 | 2.12810762 |
| Second fan to floor | 2.12767569 | 2.12798564 |
| Floor to quarter | 2.12815301 | 2.12903596 |

The two meshes have 23,780 and 74,420 points. Their largest measured position change is \(6.683\,10^{-8}\); the largest inverse-chart residual is \(3.23\,10^{-15}\). The uniform narrow-width theorem applies to this new original body's strictly positive reach surplus, with the bounds for sufficiently small widths. A numerical maximum at the displayed finite widths is a separate assertion. All ten position/two-jet arrays are in run 47645421587, job 146069134067, artifact 15986006914, 24,614,136 bytes, SHA256 76ac376f85e0c2caeeb10b2e3f3571d725c2eaafa53c0e73fcab4a0f2b94ee96. The evaluator is [the smaller five-junction source](../scripts/r940_sew_the_five_actual_spatial_junctions_of_the_smaller_enneper_lobe_under_its_strict_diameter_and_reach_budget.py).

## An exactly isometric finite family of actual curtain surfaces

Write the old planar outer edge as \(\Gamma(l)\), parametrized by arclength and having tangent angle \(\theta\) and signed curvature \(\kappa_0=\theta_l\). The portion of the old curtain used as material has metric \(dl^2+dz^2\) and actual boundaries \(z=z_-(l),z_+(l)\). These are generally nonconstant. A moving tangent field on the direction circle is

\[
 k=A(\cos2\theta-\overline{\cos2\theta})+
     B(\sin2\theta-\overline{\sin2\theta}),\quad
 \phi=\theta+D\sin2\theta+E\cos2\theta,\quad
 T=(\sqrt{1-k^2}\cos\phi,\sqrt{1-k^2}\sin\phi,k).
\]

The averages use \(dl\). The horizontal components change sign at \(l+L/2\); the vertical component integrates to zero by construction. Hence the unit-speed primitive \(b(l)=\int T\,dl\) closes as an actual spatial curve. With \(j=|T_\theta|>0\), put \(n=T_\theta/j,\ B_0=T\times n,\ Q=\det(T,T_\theta,T_{\theta\theta})/j^3\). Direct differentiation of this orthonormal frame gives
\[
 T_l=\kappa_0 j n,\qquad (B_0+QT)_l=Q_l T,\qquad Q_l=Q_\theta\kappa_0.
\]
These identities continue at every planar inflection. No division by \(\kappa_0\) occurs.

Fix \(s=z-z_*\), an arclength shift \(\delta\), and solve \(l+\delta=v+sQ(v)\). If \(1+sQ_v>0\) throughout the full extended height interval and \(|k|<1,\ j>0\), the increasing periodic lift has one root. Define the real surface before any ambient rigid motion by
\[
 Y(l,z)=b(v)+s(B_0(v)+Q(v)T(v))+z_*e_z .
\]
Then \(Y_l=T(v),\ Y_z=B_0(v)\), so the *complete original two-dimensional metric* holds everywhere on the material curtain. The second-derivative vectors \(Y_{ll},Y_{lz},Y_{zz}\) are respectively \(1,-Q,Q^2\) times \(\kappa_0(v)j(v)n(v)/(1+sQ_v)\). In particular the only potentially nonzero signed principal curvature, up to orientation, has magnitude \(|\kappa_0|j(1+Q^2)/(1+sQ_v)\). These give the true six derivatives in the material chart by the chain rule with the two original height graphs. Near the zero parameter all denominator conditions hold uniformly by compactness. Thus this gives continuous nontrivial finite spatial isometries of the entire curtain at arbitrarily small amplitudes. Matching the two adjacent fans at the new rim positions and normals remains necessary to extend these into closed surfaces.

Run 47645672095, job 146069916109, used nine actual curtains and the two nonconstant height traces on each. The arclength period is 9.15784124442 and the complete source strip spans heights 1.0192198962 through 2.6186227765. The independent comparison integrated the same tangent at 2048 and 4096 circle points. The positional difference across those two reconstructions was at most \(8.8\,10^{-8}\); their six-jet difference reached .161 because one used interpolated angular height derivatives. The final reads use the original height position, angular derivative, and angular second derivative from the physical source. Position-only centered differences agree with the analytic material first derivatives to \(1.82\,10^{-8}\). The highest complete algebraic Gram discrepancy is \(2.0\,10^{-15}\) at 90,171 material points. The finite larger bends have observed principal curvatures from 2.34 to 2.73. Although their strips stay locally regular, these larger bends exceed the prescribed curvature allowance. Their nonlocal self-intersection and rolling-ball properties are open. Coefficients, XYZ two-jets, normals, true metric and moving rim targets are archived as artifact 15986455320, 17,555,313 bytes, SHA256 aefff4a12271b59a5b280d00c83b4425cdc19475a3a0fbc9fc3cb861aace536c. [Full moving-curtain source](../scripts/r940_bend_the_complete_vertical_curtain_of_the_smaller_enneper_body_at_fixed_metric_and_measure_both_true_moving_nonhorizontal_rims.py)

A necessary rim condition holds independently of this choice of bending. Write \(h(u)=z_+(u)-z_-(u)\). The marked source segment at fixed \(u\) has intrinsic length \(h(u)\), whereas the two co-rotating old rim targets at \(u+t\) have spatial separation \(h(u+t)\). If both old target rims are moved by at most \(d\), the triangle inequality gives \(2d\ge h(u+t)-h(u)\). Under two-sided common relative squared-metric tolerance \(\epsilon\), replace the last \(h(u)\) by \(\sqrt{(1+\epsilon)/(1-\epsilon)}h(u)\). At the last phase the exact-metric lower bound sampled on the original targets is .53695, and the penultimate sample exceeds .5736. The final two actual rim errors were 1.39817 and .46871. The condition concerns these two particular old fan targets and their material identification. Releasing both neighboring fan shapes or choosing a different initial material surface changes the problem.

## Prior initial-rate solve on the larger reference

The separate \(q=.865766\) finite five-seam body had 216 radial and 81 angular material-rate columns and, in one solve, three groups of 54 spatial columns supported in the original curtain and floor interiors. Four exchanges per solve used the 23,780 and 74,420 original points. With physical rates the final finite LP value was 19.47955626, with full measured infinitesimal strain norms 36.43271 and 66.91554 on the two layouts. The material-only solve gave 19.47976461, 35.66332 and 42.87163. Neither trial realizes an isometric initial rate; this finite family of bases supplies no exclusion of other spatial rates. All directions and rate coefficients were retained in 47644157477, jobs 146065129076 and 146065129305. The two artifact SHA256 values are e7bdead1d60cfb113628dcfcea9335760ebc5ab5c0e6144fdea0d12c9a5a12d0 and e0cb9387bbc0e00df1d993229e4eeafa005b4efa38815c6162ca24961fe6caa5.
