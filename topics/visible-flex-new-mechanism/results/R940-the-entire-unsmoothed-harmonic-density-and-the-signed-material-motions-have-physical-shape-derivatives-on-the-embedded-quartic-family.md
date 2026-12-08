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
