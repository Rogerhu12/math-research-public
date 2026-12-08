# A lower bound for all world affinities of two registered surface images

Fix a material atlas and two immersions of the same compact surface. At material sites $p$ let $T_{jp}$ be the $2\times3$ matrix of physical tangent row vectors in phase $j$, with $j=0,1$. The material frames may differ from site to site but must be the same for the two phases. The data can be the exact derivatives of continuous surfaces. Any affine transformation of a phase, including one with a reflection or a translation, induces the local metric $G_{jp}=T_{jp}P_jT_{jp}^T$ for a positive definite $3\times3$ matrix $P_j$. Each phase may choose its own matrix, including the initial phase. No curvature, diameter or macro constraint enters this bound.

For $\epsilon<1$, the common inequalities $(1-\epsilon)H_p\preceq G_{jp}\preceq (1+\epsilon)H_p$ imply

$$
 -\epsilon(G_{0p}+G_{1p})\preceq G_{0p}-G_{1p}\preceq\epsilon(G_{0p}+G_{1p}).
$$

For any positive definite $A$ and symmetric $-\epsilon A\preceq B\preceq\epsilon A$, write $B=A^{1/2}SA^{1/2}$ with $\|S\|_2\le\epsilon$. The Schatten product inequality gives $\|B\|_F\le\|A^{1/2}\|_4^2\|S\|_2=\epsilon\|A\|_F$. Square and sum these inequalities with any common nonnegative material weights $w_p$.

Let $K_j$ act from symmetric $3\times3$ matrices to the weighted list of symmetric $2\times2$ outputs $T_{jp}P_jT_{jp}^T$. Use the Frobenius norm on each output. With $S_j=\mathrm{im}\,K_j$, any nonzero admissible pair must satisfy

$$
 \epsilon\ \ge\
 \inf_{a\in S_0,\ b\in S_1,\ a+b\ne0}{\|a-b\|\over\|a+b\|}
 =\sqrt{\frac{1-\gamma}{1+\gamma}},
 \qquad
 \gamma=\max_{\|a\|=\|b\|=1,\ a\in S_0,b\in S_1}|\langle a,b\rangle|.
$$

Choosing the better sign and balancing the two norms attains the equality for the vector-space relaxation. The singular values of $Q_0^TQ_1$ for orthonormal range bases give the principal-angle cosines, so this expression is the tangent of half their smallest principal angle. A positive lower bound excludes every choice of two nonsingular world transformations at that accuracy, even when both endpoint diameters are free. It does not exclude a different material map or a nonaffine change of the actual images.

For rational material tangents there is a short independent verification. Stack the Gram maps with weights including the factor of two on each off-diagonal component. Form the $12\times12$ symmetric matrix

$$
 B_\eta=[K_0,-K_1]^T[K_0,-K_1]
              -\eta^2[K_0,K_1]^T[K_0,K_1].
$$

Positive definiteness implies $\epsilon>\eta$ for every possible nonzero pair. Dyadic material-frame changes, integer site weights and rational $\eta$ give an integer matrix after clearing one common denominator. Its twelve leading principal minors certify the assertion. No computed SVD is needed for this last check. Floating singular vectors guide the choice of weights and supply a physical derivative at a simple top singular value. Independent centered differences test that derivative with the weights held fixed.

[Principal-angle and world-tangent response kernel](../scripts/r940_measure_the_complete_affine_gram_response_spaces_of_two_physical_torus_phases_and_differentiate_their_principal_angle.py) · [Integer verification on the fixed cropped torus](../scripts/r940_certify_a_strict_common_metric_error_under_arbitrary_invertible_world_affinities_at_both_ends_of_a_registered_thick_torus.py)

## Exact results on the thick rational torus

The input is the fixed 48-phase spatially biquintic torus with all-time reach at least 0.9482, initial diameter at most 9.4815804 and a common terminal material/image displacement witness. The integer jet table is taken directly from native artifact 16154279425, SHA-256 `54ba5ca65cc79b50d76bc1da3c6dd44b5412e40a538071e53fcaef7ca37f2832`. Each comparison uses all 3,072 registered material nodes. The lower bounds apply to every pair of nonsingular global world affinities, including pairwise unrelated initial and final matrices, and every positive common tensor field. Translations have no effect on the test.

| Phase pair | Certified strict lower bound on relative Gram error | Floating relaxation used to suggest the witness |
|---|---:|---:|
| 0 and 18/80 | 0.077043653 | 0.078615973 |
| 0 and 30/80 | 0.089415948 | 0.091240763 |
| 0 and 47/80 | 0.095499926 | 0.097448904 |

Native run **48065505081**, job **147474371224**, verified all twelve leading principal minors for each of the three rational lower bounds. No lower bound relies on the floating minimizer. Artifact **16167869878** holds three complete integer matrices and their exact minors, together with all material weights and dyadic tangent frames. It has 55,345 bytes and SHA-256 `9af0c7e2c26085d1aae7e4d608a826ea9f355bd2b8bf093cc8038b5a8636ff27`. A common relabeling at all times transports the same witnesses. A change in relative correspondence between the phases requires a new check. These three numbers therefore do not transfer to the separately deformed fourteenth torus.

## A physical variation outside the affine response space

Changing a phase by any invertible affine map only changes the basis of its six-dimensional response space. The principal angles are unchanged. At a simple largest singular value the load $B_p$ returned by differentiation with respect to the actual tangent $T_p$ therefore obeys $\sum_p T_p^T B_p=0$ at each contributing phase. This tests all nine linear ambient variations, including ones that do not themselves preserve the measured surface metric.

A projective denominator supplies three different directions. With fixed origin $o$, $z=x-o$, use $x\mapsto o+z/(1+c\cdot z)$. At $c=0$ its position change is $-(\delta c\cdot z)z$. Each tangent row changes by $-(\delta c\cdot z)T_i-(\delta c\cdot T_i)z$. Contracting these with the actual loads gives a world-space descent candidate independent of the origin to first order. Changing $o$ adds only a linear variation to the tangent response.

The implementation uses a globally defined spatially $C^3$ extension. For $a=|c\cdot z|\le 1/4$ use the exact projective denominator. Beyond $a=7/20$ its odd increment is constant with absolute value $3/10$. In between, its derivative is $1-p^3(10-15p+6p^2)$, $p=10(a-1/4)$. For the odd increment $\chi(v)$ one has $1+\chi(v)\ge 7/10$ and $1+\chi(v)-v\chi'(v)\ge7/20$. The ambient determinant is $(1+\chi-v\chi')/(1+\chi)^4>0$. The map is proper and injective, since each ray keeps its direction and its radial coordinate is strictly increasing to infinity. This guarantees an embedding after composition with an embedded parent. It does not guarantee the working reach or a decreased common-metric residual. Both must be checked for the actual parameters.

An independent centered-difference check exercised the projective slab, both transition intervals and both seams. As the spatial increment went from $0.003$ through $0.001$ to $0.0003$, the largest six-jet second derivative error went from $0.005286$ through $0.000609$ to $0.0000555$; first derivative errors were $0.000140$, $0.0000156$ and $0.00000140$. The clipped extension is used to remove any possible ambient denominator pole. True time and material monitoring remains necessary for curvature, opposite rolling balls and both endpoint displacements.

[Complete denominator six-jet implementation](../scripts/r940_realize_an_entire_family_of_projective_denominator_deformations_of_a_thick_torus_and_its_two_world_derivatives.py)

## A single obstruction and shape load involving every sampled phase

For positive time weights $b_t$ with sum one, let $\Pi_t$ be the Euclidean orthogonal projector onto the weighted Gram response space of phase $t$. Stack all entries of a hypothetical common tensor into $h$ using the same nonnegative spatial weights and orthonormal Frobenius packing at every time. The relative metric bound gives $\operatorname{dist}(h,\operatorname{im}K_t)\le\epsilon\|h\|$. Consequently

$$
 \epsilon^2\ge1-\lambda_{\max}\left(\sum_t b_t\Pi_t\right).
$$

This elimination uses one candidate tensor across all phases. It relaxes its positivity and the positivity of the world matrices, so it gives a necessary lower bound. With $N$ phases, the nonzero eigenvalues come from a matrix of size at most $6N$. Every computed set of nonnegative weights gives a separate valid bound. The program selects new weights using the projection of the top eigenvector onto each phase space, then freezes those weights for the physical derivative.

Write $f=\sqrt{1-\lambda_{\max}}$ and let $h$ be a unit top eigenvector. At a simple top eigenvalue and $f>0$ its variation under independent physical changes is

$$
 df=-\sum_t\frac{b_t}{f}\,
   \left\langle (I-\Pi_t)h,\ \delta K_t K_t^\dagger h\right\rangle .
$$

The formula follows by differentiating the least-squares projection with the residual orthogonal to its fitted six columns. The source returns the actual tangent loads on all material sites and phases, checks the nine exact affine null directions, probes the nonaffine denominator variation, and checks a centered finite difference while keeping the time weights and material frames fixed. A multiple active eigenspace does not give this single Fréchet derivative. This formula does not assert the existence of a common metric or a material map.

[All-phase projector and physical derivative](../scripts/r940_differentiate_the_all_phase_common_tensor_obstruction_after_eliminating_every_global_affinity_of_the_closed_torus.py)

## Leaving the projective class

Within the exact projective slab a surface point with nonzero Gaussian curvature keeps its curvature sign. The second derivative of the ambient projectivity on every pair of surface tangents lies in the transformed tangent plane, so it adds no normal term to the second fundamental form. An invertible affine transformation has the same property. This observation concerns exact metrics, for which Gaussian curvature agrees in material coordinates. A sign difference alone gives no quantitative obstruction to small relative metric error without derivative control.

For a physical direction that can change the second fundamental form, put $z=x-o$ and use the ambient transformation
$$
 B(x)=x+\frac{Q[z,z]}{1+|z|^2/R^2},
$$
where $Q$ is a symmetric bilinear map with values in world space. Its displacement is bounded by $R^2\|Q\|_F$. Its global Lipschitz norm as a displacement is at most $2R\|Q\|_F$, since each of the two derivative terms is bounded by $R\|Q\|_F$. With $2R\|Q\|_F<1$, the full transformation is a proper, globally invertible smooth map and hence preserves embeddedness. Positive convex interpolation of the time controls preserves that sufficient bound. Its second derivative includes the normal projection of $Q[T_i,T_j]$, providing a genuine physical variation outside the first-order projective family.

The actual all-phase loads are contracted with the full tangent derivative, including the derivative of the radial denominator. The three trace-type quadratic numerators arising from projectivities are projected out before selecting the control direction. The source evaluates positions, both tangents and all three second derivatives; it also records the actual signed Gaussian curvatures of the two parent phases where their signs disagree most strongly. These diagnostics do not replace a fresh whole-family reach, marked displacement or common-tensor check.

[Whole-space quadratic transformation and spectral response](../scripts/r940_move_the_torus_outside_the_projective_class_with_a_globally_invertible_quadratic_world_field_and_true_second_derivatives.py)

## A marked change of material correspondence

For a periodic material velocity $v$, the raw tangent changes by
$$
 \delta F_i=\sum_k F_{ik}v^k+\sum_k F_k\,\partial_i v^k .
$$
The numerical load first transforms back through the fixed material-frame whitening, then contracts with these two terms at every time and site. The candidate is a periodic Fourier field multiplied by an analytic scalar that fixes every displacement witness. For a marked label $p_j$ and material period one, set $g_j=\sum_{k=1}^2(1-\cos(2\pi(x_k-p_{jk})))$. The product $\chi=\prod_j(1-e^{-g_j/\ell})$ vanishes at all marks. Since $\sum\sin^2\le 2g_j$, the gradient norm of one factor is at most $2\pi/\sqrt{\ell}$. Thus if a Fourier expansion of a two-component shift uses coefficient vectors $a_k$ at frequencies $k$, then
$$
 \|D(\chi v)\|_\infty\le
 \sum_k |a_k|\left(2\pi|k|+\frac{2\pi\,\#\{p_j\}}{\sqrt{\ell}}\right).
$$
The implementation normalizes this explicit bound to at most $0.07$ at every time control. Positive interpolation preserves it. The resulting map $x\mapsto x+\chi(x)v(x)$ is a degree-one diffeomorphism on the entire parameter torus, fixes all marked material points, and exactly preserves each physical image. Only the quadratic world field and the affine matrices change the images or their reach. The full tensor is evaluated in the new material correspondence, with second derivatives obtained by the complete composition rule.

[Marked global material chart and stress pullback](../scripts/r940_relabel_a_whole_periodic_torus_with_the_all_phase_affine_orthogonal_tangent_stress_and_all_displacement_witnesses_anchored.py)

## Minimum spatial variation of any correcting world stretch

The integer endpoint certificate also sets a scale for nonaffine updates of this same registered rational parent. Suppose an ambient deformation at each endpoint has local stretch tensor $L_j(p)=DB_j(F_j(p))^TDB_j(F_j(p))$. Allow a different constant $P_j\succ0$ at each endpoint and assume
$$
 (1-\delta)P_j\preceq L_j(p)\preceq(1+\delta)P_j
$$
at the certified sites. If the corrected pair has error at most $\epsilon$ to any $H_p$, its two constant-affinity images are bounded between $(1-\epsilon)H_p/(1+\delta)$ and $(1+\epsilon)H_p/(1-\delta)$. Rescaling the common tensor midway between these two factors gives a feasible affine error of at most $(\epsilon+\delta)/(1+\epsilon\delta)$. The strict rational lower bound $e=95499926/10^9$ therefore imposes $\delta>(e-\epsilon)/(1-e\epsilon)$ whenever $\epsilon<e$.

At one part per million this forces $\delta>0.0954989351$. The equivalent ratio of upper to lower length factors exceeds $1.10052886$. This bound charges spatial variation of stretch relative to the best endpoint-specific constant matrices. The associated ambient rotations can vary without restriction. A relative material relabeling must be included in that differential if it is part of the deformation of the registered parent. No corresponding quantitative bound has been inherited by the separate fourteen-step physical torus.
