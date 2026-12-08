# Two fixed marked points, exact area registration, and a conformal obstruction on the rescaled torus

The closed, exactly equal-total-area family from the [whole-time area certificate](R940-an-all-time-area-envelope-on-the-certified-rational-torus-tests-a-genuine-equal-area-physical-family-with-both-marked-displacements.md) admits an explicit family of spatial $C^2$ area-preserving material registrations that retain both original marked trajectories. Every registration of these same images still requires common relative metric error greater than $27.1555$ ppm. The certificate includes arbitrary integral changes of the two period generators. A further physical deformation must change the conformal class.

## A periodic area chart across the physical patch boundaries

Write the material torus in the integral coordinates $(u,v)=(x,x+y)$ modulo one. The area density $\rho_t(x,y)>0$ is $C^1$ globally, piecewise smooth, and its piecewise second derivatives are bounded. Every horizontal $x$-line meets each old patch seam transversely at finitely many points. Thus $I_t(x,y)=\int_0^x\rho_t(w,y)\,dw$ has two continuous derivatives even after differentiating twice in $y$. Indeed the weak second derivative of $\rho_t$ has no seam mass because the first derivatives agree. The integrand tends pointwise almost everywhere to its limit as $y$ moves and is uniformly bounded. This argument covers a line through a patch vertex as well as a time at which two temporal pieces meet. The same proof with the explicit polynomial coefficients gives continuity in time in the spatial $C^2$ topology.

Let $m_t(y)=I_t(1,y)$ and let $A$ denote the common total area. The map
$$
 T_t(x,y)=\left(I_t(x,y)/m_t(y),\ A^{-1}\int_0^y m_t(w)\,dw\right)
$$
is a degree-one periodic $C^2$ diffeomorphism with determinant $\rho_t/A$. The two material labels 1160 and 2696 have $(u,v)=(36/96,8/32)$ and $(84/96,8/32)$. Their $y$ coordinates differ by $1/2$. Write $T_t(p_i)=(x_i,y_i)$ in continuous real lifts. The two second coordinates are distinct modulo one by strict monotonicity.

Construct $S_t$ on the flat unit torus from two determinant-one shears. The vertical shear first sends $(1/4,0)$ and $(3/4,0)$ to heights $y_1,y_2$, using the smooth periodic displacement $[y_1+y_2+(y_1-y_2)\sin(2\pi x)]/2$. The horizontal shear then sends those points to $T_t(p_i)$. Its displacement is $(x_1-1/4)L_1(y)+(x_2-3/4)L_2(y)$, where $L_i(y)=[1-\cos(2\pi(y-y_j))]/[1-\cos(2\pi(y_i-y_j))]$ for $j\ne i$. Hence $Q_t=T_t^{-1}S_tS_0^{-1}T_0$ fixes both material labels, $Q_0$ is the identity and $Q_t^*(\rho_t\,dx\,dy)=\rho_0\,dx\,dy$. Composition with $Q_t$ leaves the physical images, all normal tubes and the two marked displacement bounds as previously certified.

## Actual cohomology on the whole surface

On each endpoint use both unit-period closed one-forms from globally continuous tensor quartic trials. The unknown periodic parts have 49,152 nodal entries; one additive constant is fixed. Their finite-element equations are used only to choose the trials. Every periodic nodal value is rounded to a dyadic rational. The ensuing degree-five Bernstein controls for the two trials and the original world surface are exact rational numbers, and all periodic edge equalities are checked before integration.

If $M$ is the $2\times2$ energy Gram of the trials, the true marked harmonic energy $H$ satisfies $M/\det M\preceq H\preceq M$. The upper bound is the Dirichlet principle; the lower follows from it by the two-dimensional adjugate identity and $\det H=1$ for generators of algebraic intersection one. The integral uses the [directed tensor-quintic energy kernel](../scripts/r940_enclose_the_actual_endpoint_marked_dirichlet_energies_of_the_proved_thick_torus_on_every_quintic_cell.py) on each of the actual 3,072 spatial patches per endpoint. The polarisation intervals apply to signed cross terms too.

| Endpoint | $M_{11}$ | $M_{12}$ | $M_{22}$ | $\det M$ upper |
| --- | --- | --- | --- | --- |
| Initial | $[.1758125551,.1758126468]$ | $[-.0008741650,-.0008739557]$ | $[5.6878774537,5.6878801305]$ | $1.000000497$ |
| Terminal | $[.1758222746,.1758223710]$ | $[-.0008739581,-.0008737159]$ | $[5.6875628935,5.6875657242]$ | $1.000000527$ |

The bounds use 8,493 and 8,308 integration leaves, respectively. A true common metric with relative error $\epsilon$ would constrain every registered endpoint energy ratio to at most $(1+\epsilon)/(1-\epsilon)$ because each normalized inverse metric tensor has energy distortion at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$ from the common one. If that ratio is at most $3/2$ and $w_i$ is column $i$ of a permitted integral basis change, the inequality $H_1\succeq I/\operatorname{tr}(M_1)$ forces $|w_i|^2\le(3/2)(M_0)_{ii}\operatorname{tr}(M_1)$. Exactly 120 unimodular matrices satisfy both outer bounds. For each the certificate evaluates rational directional energy ratios with the appropriate upper/lower endpoints for the cross term; all remaining bases already exceed $3/2$. Both the identity and the minimum over all bases force $\epsilon>0.00002715554$. Area normalization and all other phasewise spatial similarities preserve these harmonic energies in dimension two.

Native run 48074114625, job 147504418403, artifact 16173329492, 4,700 bytes, SHA-256 047891958a661c2b014de8630196134584659eba0e702bbe0f38150e057f7522. The actual trial matrices, visited-cell counts, and worst tested direction for each enumerated basis are retained. [Exact trial construction](../scripts/r940_construct_two_degree_one_periodic_quartic_dirichlet_trials_on_all_exact_quintic_patches_of_the_certified_torus.py) · [Full integration and integral-basis comparison](../scripts/r940_bound_the_true_marked_harmonic_metrics_at_the_ends_of_the_certified_rational_torus_for_every_continuous_chart_and_any_integral_change_of_basis.py)
