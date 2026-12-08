# Two closed period forms tested on different physical tori

Take one closed real 1-form on each of two physical images in the five-update torus family. In the fixed global torus angles let their period vectors be `a` and `b`. Write $D=\det(a,b)^2$, and let $E_0,E_1$ be upper bounds on their Dirichlet energies in the respective physical metrics. For any common comparison metric of relative error $\epsilon<1$, the two given forms, transported to the same material torus, satisfy
\[
D=\left|\int\omega_0\wedge\omega_1\right|^2
 \le \|\omega_0\|_g^2\|\omega_1\|_g^2
 \le \frac{1+\epsilon}{1-\epsilon} E_0 E_1.
\]
Thus positive $(D-E_0E_1)/(D+E_0E_1)$ is a lower bound for the complete common-metric error. Every continuous family of re-registrations has one integral action on both periods. Its determinant has absolute value one. Exact and Lipschitz test potentials make identical contributions to the period vectors. Each Dirichlet energy is invariant under an arbitrary positive conformal change on its own surface. The same bound therefore applies to the physical family after any per-time similarity, including its exact area normalization, and also after pointwise conformal changes of the pulled-back metrics.

Both test forms are chosen on the unregistered full Bishop tube before the two physical layers. On each phase choose the lifted closed form $a_1d\alpha/(2\pi)+a_2du/(2\pi)+df$ where $f$ is the actual periodic bilinear function with the saved integer vertex values. The old arc angle $\alpha$ covers all eight physical octants in increasing global order. The angular frame is the proven periodic Bishop frame, so the native tube jets are $X_\alpha=\ell T$, $X_u=E$, $\ell=v-T_\alpha\cdot N>0$ and $E=N_u$. If $T',E'$ are the two directions transformed through the correct physical Jacobians, the squared norm of a test differential $p\,d\alpha+q\,du$, including the area measure, is
\[
  \frac{|pE'-\ell qT'|^2}{\ell\,|T'\times E'|}\,d\alpha\,du.
\]
The common positive physical factor in both directions cancels in this formula. The scaled first-layer position still enters the derivative of the second map. The calculation computes each signed physical octant in world coordinates.

Each integration rectangle lies inside a single polynomial piece of the trial potential. The derivatives of each Bishop frame vector satisfy $U'=-(T'\cdot U)T$ and $U''=-(T''\cdot U)T-(T'\cdot U)T'$. Outward value and two pure second-derivative enclosures give the tensor midpoint remainder. The trial-generation solve only selects rounded integer coefficients. The bound requires the independent positive energy integrals. A close harmonic solve on its own supplies no asserted lower bound.

* [Rounded rational test forms](../scripts/r940_build_two_crossed_closed_period_forms_on_the_complete_five_step_torus_from_its_unregistered_bishop_chart.py)
* [Directed physical integrals](../scripts/r940_integrate_two_crossed_period_forms_for_a_registration_and_scale_independent_obstruction_on_the_actual_physical_torus.py)

## Directed result on the whole five-update images

Native run 48001042737 succeeded at all four stages. Job 147256073142 stored the two rational period vectors and both periodic vertex potentials in artifact 16141317799, 155572 bytes, SHA256 3b186ec17c1fc935fdc06c15d69e9a7bf323c332562ec569599334e6320b6e48. The intended phases are $h=0$ and $h=.525$. The two exposed period vectors are
\[
 a=(-1007,100000)/100000,\qquad b=(-100000,-48)/100000.
\]
Their oriented cup product is $1.0000048336$. At each resolution the intervals below enclose the complete physical surface integrals.

| Arc enclosure, octant arc, full circle subdivisions | Initial energy of $a$ | Later energy of $b$ |
| --- | --- | --- |
| $16384,128,128$ | $[5.628156043762,5.664080317962]$ | $[.173897949647,.174602119960]$ |
| $32768,256,256$ | $[5.637597127533,5.654567377320]$ | $[.174090883789,.174403293296]$ |

The later energy uses the same period basis in the continuously registered physical tube, at its own actual embedding. The exact positive lower bound is
\[
 \epsilon\ ≥\ \frac{21616397585359735177}{3103413812487651792823}
   >0.00696536101.
\]
This excludes a common metric at one part per million for the five-update physical torus even after arbitrary positive time-dependent conformal scaling at every material point and arbitrary continuously varying material registrations. The area-normalized movie and its explicit matched area-form registration are covered. The physical shape changes returned by subsequent world updates change the conformal structures and require their own test.

The initial directed integral came from 147256277146, artifact 16141970609, 326 bytes, SHA256 c9a369e9c01235f5b7b080e55d686e13db60492beaca0ce8697e59746476c328. The later directed integral came from 147256277217, artifact 16142110517, 323 bytes, SHA256 378b18b0a633568d1ae468854d5008b90661d3bae8116ad6bc82779d28e088b8. Each reports zero failed integral layouts.
