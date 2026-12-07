# The positive caps admit independent even physical boundary modes while preserving their full round metric

The [registered positive cap](R940-the-joined-sphere-can-vary-both-positive-cap-shapes-and-their-separation-without-changing-either-prescribed-cap-metric.md) has spherical radius $R=11$, material stereographic radius $.64$, and spindle aspect $h_0=.51$. On this same sphere, any finite set of sufficiently small, smooth, even boundary height modes on the slightly larger disk of radius $.80$ gives an actual family of positive cap embeddings preserving precisely the same round metric. In particular the fourth and sixth azimuthal height modes give two independent physical variations beyond the spindle aspect and the height translation. The waist, both entire negative shoulders, the material sphere chart, and the prescribed radial density on both positive caps remain fixed.

## The elliptic cap problem

On $D=\{x^2+z^2<.80^2\}$ write
$$
 g=\bigl(1+(x^2+z^2)/(4R^2)\bigr)^{-2}(dx^2+dz^2),\qquad K=R^{-2}.
$$
Let $f_0$ be the physical upper height of the spindle relative to its old plane. Its graph over its own horizontal development has $|\nabla_g f_0|<1$ and $\nabla^2_g f_0$ negative definite on the closed disk. These facts follow from the two strictly positive principal curvature magnitudes of the spindle, its upward normal at the disk centre, and its positive vertical normal everywhere on this compact disk. Directly, the axial normal turns by at most the maximum principal curvature times the spherical radial arclength, which here is below $.80$. Each principal curvature is smaller than $.19$ throughout $D$.

For a boundary perturbation $\varphi$ solve
$$
 \det(\nabla^2_g f)=K\det(g)\bigl(1-|\nabla_g f|_g^2\bigr),
 \qquad f|_{\partial D}= f_0+\varphi .
$$
On zero boundary values the derivative in $f$ at $f_0$ is, in the displayed Cartesian coordinates,
$$
 L v=\operatorname{cof}(\nabla_g^2 f_0):\nabla_g^2v
      +2K\det(g)\langle\nabla_g f_0,\nabla_gv\rangle_g.
$$
The leading matrix of $-L$ is uniformly positive, and there is no zeroth-order term. The classical Schauder Dirichlet theorem therefore gives a bounded inverse on the zero-trace $C^{2,\alpha}$ space onto $C^{0,\alpha}$, with the usual higher-regularity version on this smooth disk. Extend the boundary data into the disk and apply the Banach implicit function theorem. For sufficiently small $\varphi$ the solution exists, varies smoothly with the data, keeps its strict concavity and has $|\nabla_g f|<1$. Uniqueness near $f_0$ preserves both material reflections for doubly even data. [Gilbarg and Trudinger, *Elliptic Partial Differential Equations of Second Order*, Chapter 6](https://link.springer.com/book/10.1007/978-3-642-61798-0)

The positive metric $\bar g=g-df\otimes df$ is flat. Its curvature is
$$
 K_{\bar g}=\frac{K}{1-|\nabla_g f|^2}
  -\frac{\det(\nabla_g^2 f)}{\det(g)(1-|\nabla_g f|^2)^2}.
$$
For instance this follows by representing $\bar g$ as the graph metric of $f$ in the Lorentzian product $g-dy^2$ and applying Gauss with the unit timelike normal. Since $D$ is simply connected, its parallel orthonormal coframe integrates to a planar development $U=(U_1,U_2)$. Fix the origin and the positive horizontal frame at the centre. Then $B=(U_1,f,U_2)$ induces exactly $g$. The reconstructed map is close to the embedded initial cap in $C^1$ on a slightly smaller closed disk, so the resulting caps remain embedded. Subtracting the centre height fixes the free vertical translation.

## Two new directions

Use boundary data $a_4\cos4\phi+a_6\cos6\phi$. In the two-reflection gauge the vertical speed of an ambient rigid motion can contribute only a constant. Indeed the two tilt terms are multiples of the odd horizontal coordinates of the initial spindle. The two prescribed traces therefore give independent physical speeds modulo rigid motions. If a combination were rigid on the smaller hard disk, analyticity of the linearized elliptic equation in the interior would continue that rigid vertical speed throughout $D$. The boundary traces then give the same independence on the actual hard disk.

For completeness, the spindle aspect direction has a nonzero $\cos2\phi$ coefficient on the very same test circle. Put $\rho=.80$, $t=\rho^2/(4R^2)$ and use the material latitude and longitude of the [aspect formula](R940-the-joined-sphere-can-vary-both-positive-cap-shapes-and-their-separation-without-changing-either-prescribed-cap-metric.md). On that circle $|\alpha-z/R|<.00017$, $|\theta-x/R|<.00023$, $|\alpha|<.073$ and $|\beta|=|\theta/h_0|<.144$. For example $|\arctan u-u|\le |u|^3/3$ and $|\arcsin u-u|\le |u|^3/(6(1-u^2)^{3/2})$ in this range. Expanding
$$
 \partial_h(B_h)_y=R\big[\cos\alpha(\cos\beta+\beta\sin\beta)-1\big]
$$
to second order differs from $(x^2/h_0^2-z^2)/(2R)$ by less than $.004$ uniformly. The constant bound follows from the cosine fourth-order remainder, the sine cubic remainder and the angle errors above. The quadratic's $\cos2\phi$ coefficient is $\rho^2(1+h_0^{-2})/(4R)>.070$. The remainder changes that coefficient by at most $.008$. Thus these two height modes stay independent of the old aspect and centre height columns.

## Attaching the free taper

The two real cap maps act on the same material disk. To extend their difference over the whole old taper, retain the true material polar angle and replace radius $p$ by $\bar p=p$ through $.66$. On $.66<p<.88$ put $z=(p-.66)/.22$ and
$$
 \bar p=.66+.22(z-2.5z^4+3z^5-z^6).
$$
For $p\ge.88$ put $\bar p=.77$. The derivative on the transition is $1-10z^3+15z^4-6z^5$, so radius, derivative and second derivative match at each endpoint. Multiply the developed physical displacement at this material point by the same original two-jet cutoff from $1$ to $0$ between $.64$ and $1.38$. At both poles compute Cartesian derivatives. On the lower cap reflect the vertical coordinate. This gives a true $C^2$ physical variation on the complete original material sphere with the whole positive hard metric and the entire negative hard position field fixed. The previous strict tube and diameter inequalities persist for sufficiently small parameters. The rotational metric equation on the free annuli remains part of the whole-sphere problem.

A numerical construction can recover the planar development without a new world mesh. Let $A>0$, $C>0$ and $B$ satisfy $\bar g_{xx}=A^2$, $\bar g_{xz}=AB$, $\bar g_{zz}=B^2+C^2$. With $e=(\cos\gamma,\sin\gamma)$ and $Je=(-\sin\gamma,\cos\gamma)$,
$$
 U_x=Ae,\quad U_z=Be+CJe,\quad
 \gamma_x=(B_x-A_z)/C,\quad
 \gamma_z=(C_x+B\gamma_x)/A .
$$
Integrating the last two quantities along material rays gives $\gamma$. Integrating the first two along those same rays then gives $U$. Differentiating this coframe gives all three material second derivatives. For an approximate scalar solution, the resulting derivative fields require an independent spatial comparison because the coframe can fail to be closed. [Physical cap solver and independent derivative checks](../scripts/r940_develop_two_independent_even_Dirichlet_modes_of_the_joined_round_material_caps_in_true_spatial_coordinates.py)

## Five finite cap developments

The complete joined reference was restored once. Each signed case was solved separately at polynomial orders 14, 24 and 32 with the actual spindle boundary height plus the specified two modes. All 37,378 affected stations and the associated complete material two-jets were retained. The other stations use the original physical field. Each development used two successively integrated fields along the same material rays. The independent spatial test differentiated the resulting positions at eleven interior points; one derivative error was at most $2.83\cdot10^{-12}$ and the second derivative error at most $2.38\cdot10^{-8}$ over the five cases.

| Boundary coefficients $(a_4,a_6)$ | Independent degree-32 Darboux residual | Largest measured physical displacement |
| --- | ---: | ---: |
| $(.001,0)$ | $2.09\cdot10^{-17}$ | .0010300 |
| $(-.001,0)$ | $2.09\cdot10^{-17}$ | .0009733 |
| $(0,.00055)$ | $6.94\cdot10^{-12}$ | .0004456 |
| $(0,-.00055)$ | $3.62\cdot10^{-11}$ | .0004864 |
| $(.001,.00055)$ | $5.03\cdot10^{-11}$ | .0011107 |

On the independent test sets the largest eigenvalue of the height covariant Hessian stayed below $-.0271$. The coframe hard relative metric errors stayed below $1.78\cdot10^{-15}$; this algebraic coframe check is distinct from comparing derivatives with the ray-integrated physical positions. All 540,930 sampled physical stations gave maximum curvature $1.05351403$, point diameter $9.41292814$, diameter of the inward radius-$.944$ balls $9.41294959$, and minimum inward capsule support $.07843821$. The theorem supplies exact solutions on an open amplitude neighbourhood. These finite amplitude residuals and samplewise geometry controls have not been upgraded to directed uniform bounds on their whole disks. The free annulus still requires its global metric solve. [Native whole cap fields, coefficients at all three orders and checks](https://github.com/Rogerhu12/math-research-public/actions/runs/47884735350/artifacts/16089286240)

## Combining aspect, height and two boundary modes in one solve

The four-parameter evaluator returns the complete physical displacement and four spatial two-jet columns at the current parameter. The nonlinear cap on the original transition uses
$$
 \Delta F_{h,b}+w\,[B_{h,a_4,a_6}(\bar\xi)-B_{h,0,0}(\bar\xi)] .
$$
The first term is the original aspect-height displacement. The second uses the radius map above and has the same Cartesian pole normalization. In particular zero mode amplitudes return the original two-parameter field exactly. The implicit derivatives of its finite coefficient solve use the Hessian of its actual weighted least-squares objective; the terms proportional to the nonzero collocation residual are included. The height fields and all three parameter tangents in $h,a_4,a_6$ are advanced through the complete planar development, with the translation column added explicitly. Repeated material station selections reuse the fields for the same nonlinear parameter state.

Two further mixed cases used $(h,b,a_4,a_6)=(.64,-.009,.00072,-.00028)$ and $(.80,-.014,-.00052,.00031)$. Their independently sampled scalar equation residuals were $6.12\cdot10^{-14}$ and $5.04\cdot10^{-15}$. Centered differences of the actual recomputed physical fields in the joint direction $(.13,-.033,.00063,-.00024)$ at step $.00055$ agreed to $2.52\cdot10^{-9}$ and $1.01\cdot10^{-9}$ over all six spatial quantities. Each combined deformation retained the hard relative metric to $2.11\cdot10^{-15}$ on the grid. The maximum whole-surface displacements were $.011320$ and $.021558$.

At the original complete harmonic coordinates and radial density, the largest absolute log metric eigenvalue on the unaffected material alone is $.6171847094$. The mixed states have whole peaks $.619633$ and $.620371$. Any use of these four cap controls to reduce the whole peak below $.6171847094$ also requires changes in the other soft material, the sphere chart or the radial density. [Importable four-parameter evaluator](../scripts/r940_release_the_two_higher_Darboux_boundary_modes_and_their_full_nonlinear_implicit_spatial_derivatives_on_the_joined_spindle_caps.py) · [Actual mixed fields, all columns and complete metric prices](https://github.com/Rogerhu12/math-research-public/actions/runs/47887062490/artifacts/16089644199)
