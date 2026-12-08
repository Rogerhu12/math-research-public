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
