# Physical changes of the full harmonic area density

For each complete physical torus let $T$ have its two material tangents as rows and write $G=TT^T$, $J=\sqrt{\det G}$, $C=JG^{-1}$, $A=\int J$. The unit-period harmonic map $U$ has the two harmonic-coordinate gradients as columns of $D$ in source material coordinates. On an orientation-preserving chart let $d=\det D$. At the target point $z=U(x)+a$, the normalized physical density is $\rho(z)=J(x)/(A\,d(x))$. If the marked conformal classes and areas coincide, the single scalar density in a common harmonic chart determines the entire first fundamental form. The two continuous translations $a$ remain available. Each change of translations also changes the material labels used in the motion inequalities.

## A density pressure on the physical immersion

For fixed reference density $\rho_*$ and smooth scalar $\phi$, use
$$
 E=\int d\,\phi(w),\qquad w=\log(J/(dA))-\log\rho_*(U+a).
$$
Set $b=d\phi'(w)$, $j=b/J-(\int b)/A$, $s=-b\nabla\log\rho_*(U+a)$ and $Q=d(\phi-\phi')D^{-T}$. For the two periodic zero-mean fields $v_i$, solve
$$
  -\operatorname{div}(C\nabla v_i)=s_i-\operatorname{div}Q_i-\int s_i .
$$
Here $Q_i$ is column $i$. The subtracted constant enforces the fixed mean of the true harmonic displacement. Let $V$ have columns $\nabla v_i$ and put $M=-\operatorname{sym}(VD^T)$. Variation of the harmonic equation, followed by integration by parts, gives the tensor load
$$
 \delta E=\int S:\delta G+(\int s)\cdot\delta a,\qquad
 S=\tfrac12(Jj+M:C)G^{-1}-JG^{-1}MG^{-1}.
$$
The physical tangent load is $2ST$. This includes the derivative of the coordinate Jacobian $d$, the mean area $A$, and the motion of $U$ inside the full spatial reference density. The reference in the finite computation used periodic quintic interpolation of the initial harmonic density. Its numerically differentiated curvature is distinct from the certified Gaussian curvature of the true initial world surface. The [physical calculus](../scripts/r940_differentiate_the_unsmoothed_entire_registered_harmonic_density_with_its_true_coordinate_jacobian_and_two_periodic_poisson_adjoint_fields.py) is identified by source blob `dbeaafbe48142e99e3149407bc26d8ccf08a35a4`.

For the proof of the derivative, separate $\delta J$ and $\delta D$. The latter contributes $Q:\delta D$, and the displacement load is $s\cdot\delta U$. Their sum is the right-hand side of the periodic adjoint equation paired with $\delta U$. The energy identity for $\delta U$ introduces $M:\delta C$. Using $\delta C=\tfrac12(\operatorname{tr}G^{-1}\delta G)C-JG^{-1}\delta G\,G^{-1}$ gives the displayed $S$. At a discrete periodic grid the same identity uses the transpose of the actual spectral differentiation operator and quadrature.

## Forty physical shape steps

At five noninitial times the physical unknowns were 80 scalar control coefficients multiplying genuinely three-dimensional normal directions and two harmonic translations. Each change solved again for two affine coordinates of the physical shape to restore $H_{00},H_{01}$, followed by area normalization. The measured derivative included the response of these two affine roots. The geometric rows came from the actual two-jet of the new surface after this correction, including both physical focal signs and point-pair normal-ball constraints. An independent centered perturbation of the full nonlinear density evaluation agreed with the physical adjoint to $4.91\times10^{-9}$ in absolute error.

There were 40 accepted steps. On 42 independent times and refined material grids, the largest integrated density loss fell from $.14787706$ to $.11826235$. The largest absolute pointwise log-density error fell from $1.05913250$ to $1.05751173$. The observed harmonic period residual was below $4.19\times10^{-12}$ and the two signed sampled motion witnesses exceeded $.3098958$ and $.4384106$ times the working initial diameter cap. The independent focal and point-pair ratios reached $1.04555951$ and $1.04303302$. Thus the measured density direction gave actual physical descent, while the candidate exceeded the requested tube constraint away from its work grid. The whole-time embedding and exact marked conformal class available for the parent are recorded [in the separate geometry proof](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md).

[Physical update source](../scripts/r940_move_full_normal_fields_on_the_modulus_correctable_quartic_torus_by_the_unsmoothed_harmonic_density_force_and_all_physical_tube_rows.py), run 48089709888, job 147559683130, artifact 16180504519, 14,685 bytes, SHA-256 `9e877eb66b776962bb16bd84299188664e1727f862ec1a876dbf968515300781`. The new full-density fields and their period corrections do not yet supply a common metric at the requested precision.

## All physical columns at the same harmonic material points

To measure the part of the remaining density discrepancy seen by actual shape directions, fix canonical material points $z$. For each shape let $x(z)$ solve $U(x)+a=z$. A physical increment $h$ includes the derivative of the two affine period corrections. It produces $\dot G$, $\dot J$, and $\dot C$, and each harmonic derivative solves
$$
 -\operatorname{div}(C\nabla\dot U_i)=\operatorname{div}(\dot C\nabla U_i),
 \qquad \int\dot U_i=0.
$$
For $\ell(x)=\log[J/(A\det D)]$, differentiation at the moving preimage gives
$$
 \dot\ell(z)=\dot J/J-\dot A/A-\operatorname{tr}(D^{-1}\dot D)
 -(\nabla_z\ell)\cdot(\dot U(x)+\dot a).
$$
In the discrete calculation the first three terms are interpolated to $x$ through the same periodic quintic prefilter as the reported scalar density. The last term differentiates the actual inverse interpolant. Consequently, forward and transpose operations act on the same finite site values. The [full rectangular Jacobian](../scripts/r940_linearize_every_registered_harmonic_density_value_in_the_actual_world_normal_space_and_its_true_two_period_return.py) solves the scalar periodic systems in blocks with separate residual control for each column.

At times $0,1/2,1$, we used 1,755 common canonical points, 80 normal coefficients, and two translations per phase. Transpose differences in a joint direction had absolute sizes below $5.06\times10^{-13}$. The maximum discrepancy across all site values in the centered differences, using both step lengths, was below $1.25\times10^{-8}$. Removing the common spatial density between the three phases leaves a $3510\times246$ *linearized* operator. All 246 columns were numerically independent at a relative singular threshold of $10^{-5}$. Its unconstrained least-squares residual retained $7.78\%$ of the original Euclidean discrepancy norm, with a maximum component $.11496$ starting from $1.06315$. The linear solution had a physical coefficient with magnitude above $1.887$, so only a subsequent nonlinear step that pays the geometry and motion constraints can establish a physical improvement.

[Independent material-point and transpose audit](../scripts/r940_validate_the_full_rectangular_density_jacobian_and_measure_its_reachable_component_on_actual_opposite_torus_phases.py), run 48097040488, job 147585881004, artifact 16184233144, 3,347,821 bytes, SHA-256 `146275da5bcca13a95212a6ec913dbe1c23ffd6b000340a5db627bb32768a7ac`.

## One physical interpolation over the failing middle times

The next field introduced the seven previously worst separated interior times into its control net. Together with the previous knots and additional terminal knots, this gave 17 coefficient stations and 33 coupled work times. Each new normal coefficient and harmonic translation affects its adjacent intervals by the same time interpolation. The loss includes the unfiltered spatial log-density peak through a normalized sum of both exponentials. It also differentiates the actual signed motion bounds. To differentiate the latter at a fixed lower witness, move the target point $z$ back by the true inverse harmonic chart, differentiate the physical position at that point, and include the variation of the chart through two periodic Poisson adjoints. A small additional positive mass in the dual weights separates the extremal signed rotation where the original reflected witness was nondifferentiable. The poses are still minimized at each evaluation. The fixed-weight motion derivative then agreed with central differences to $1.44\times10^{-8}$ and the density-peak derivative to $5.49\times10^{-7}$.

The [coupled physical step](../scripts/r940_exchange_genuine_middle_time_density_and_tube_constraints_on_one_registered_physical_torus_with_two_moving_harmonic_periods.py) took twelve accepted iterations. On 101 independent times the largest absolute relative-to-initial log-density error fell from $1.06200946$ to $.96416615$ and the largest peak-sensitive loss from $.79263189$ to $.70421148$. The two signed material witnesses in this registered field exceeded $.3070005$ and $.4433494$ times the diameter cap. The period residual was below $3.45\times10^{-12}$. The independent curvature and point-pair ratios reached $1.00829916$ and $1.00780210$. These measured violations prevent a tube conclusion for this updated field. Run 48095057029, job 147578792164, artifact 16184997326, 26,009 bytes, SHA-256 `1a7571a2bb81c99812c7addb0562f512abe6b2aa4d5a7e391f7211e466337073`.

### Actual registered world tangents and the full material tensor

At a fixed harmonic coordinate $z$, solve $x=\widehat U^{-1}(z-a)$ and evaluate both physical tangents at $x$. With $K=d\widehat U$, post-affine tangent matrix $T$ in material rows, and the actual computed area scale $s$, the registered tangents are $V=sK^{-T}T$. Thus $G(z)=VV^T$ includes the shear of the finite harmonic approximation as well as its area. The variation at fixed $z$ includes $dx=-K^{-1}(d\widehat U+da)$, both spatial Hessians, the explicit variation of $K$, and the actual area normalizer. The direct derivatives of the density $\frac12\log\det G(z)$ used batched real Poisson solves. The transpose used two scalar periodic solves per phase.

Run 48100041643, job 147596582277, checked six physical directions on the twelve-step surface above. The smallest of two actual central-difference errors was below $9.1\,10^{-9}$ in each direction and all forward/transpose discrepancies were below $8.61\,10^{-13}$. On 114 times and 4,087 inverse material points per time the generalized eigenvalues of the actual $G$ against one explicit spatial SPD field ranged from 0.5313224373 to 1.4686695331. The actual maximum relative error was 0.468677563 versus 0.468666926 from density alone. The scale-free shape had maximum absolute log eigenvalue 0.000141961, and the previous interpolation of the scalar log-density differed from the actual tangent result by up to 0.000090033. The smallest evaluated chart determinant was 0.79641306. These are finite evaluations on the changed twelve-step family. Its geometric violations above persist.

The full material matrices are in artifact 16186656162 (18,082,484 bytes, SHA-256 `c1bc1d1de9fccb292d5b5e2e87b55a7a9dede9eeaade31dcb01b020cb2fc1a92`). Source commits 53ff9706 and cfd64ee1 and configuration b0363487 reproduce the direct differential and independent audit.

### The initial physical image and spatial density target can both move

Run 48098555299, job 147591251817, released the entire initial normal field along with all later ones and eliminated a common scalar density at every target site. Eleven accepted physical updates lowered the independently measured log-density range from 1.05026086 to 0.93944230 on 152 times. Its scalar common-center relative radius fell from 0.48164998 to 0.43797398. The largest initial control magnitude was 0.005425745. The evaluated initial and terminal chord diameters were 0.9944210 and 1.0628410 times the working cap, respectively, and the two finite signed motion witnesses exceeded 0.3057972 and 0.4494257 times that cap. The largest measured harmonic-period residual was $4.09\,10^{-12}$.

The working focal and normal-ball ratios were 0.998742 and 0.998482. At independent material sites and times they were **1.00637005 and 1.00240350**. Thus this new physical family has a smaller density discrepancy but fails the sampled geometric conditions at the working radius. Its sampled initial diameter alone does not certify a smaller global radius. This field and the strictly thick isoperiodic family are distinct. The released control arrays and evaluated densities are in artifact 16186954080, 11,408,445 bytes, SHA-256 `0c1d3d28c4bc2996dea100bb85bd58e187b1ac749ff09184d40fe69d50764d08`.
