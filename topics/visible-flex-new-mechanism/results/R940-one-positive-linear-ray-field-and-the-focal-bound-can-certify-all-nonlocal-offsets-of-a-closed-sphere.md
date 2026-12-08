# A single positive linear flow can certify the entire tube of a closed sphere

Let $F:S^2\to\mathbb R^3$ be an oriented $C^2$ immersion and $N$ its chosen unit normal. Fix $r>0$. Suppose $|\kappa_i|\le1/r$ everywhere, and that there is one symmetric positive definite matrix $A$ and one center $O$ satisfying
$$
 N\cdot A(F-O-rN)>0
$$
everywhere. Then $F$ embeds the sphere and its image has reach at least $r$. Translating $O$ to the origin suffices. The matrix can be fixed before evaluating the continuous inequality. For a surface with the three coordinate mirrors and center zero it is enough to look among positive diagonal matrices: averaging any admissible $A$ over all conjugations by those reflections preserves the strict inequality and positive definiteness. In this observation the normal orientation must transform as the globally consistent outward normal.

The outward flow of $Ax$ is $e^{tA}x$. Every nonzero trajectory meets the ordinary unit sphere exactly once. Its squared Euclidean norm increases strictly from zero to infinity, since the eigenvalues of $A$ are positive. The projection $P_A$ to this cross section is smooth away from the origin, with kernel spanned by $Ax$. At every $-r<t<r$, the offset $F_t=F+tN$ is an immersion with compatible chosen normal $N$. Its flow transversality is
$$
N\cdot AF_t=N\cdot A(F-rN)+(t+r)N\cdot AN>0.
$$
Thus $P_A\circ F_t:S^2\to S^2$ is a local diffeomorphism, proper and onto. The target is simply connected, so this map is one-sheeted. In particular each separate layer is embedded, even if the original immersion was not assumed globally injective. Write its unique intersection with the trajectory through $\omega$ as $e^{\tau_t(\omega)A}\omega$. Differentiate the identity with the moving material foot at fixed $\omega$. Its tangential contribution vanishes under contraction with $N$, and the original normal offset has unit normal velocity. It follows that
$$
\partial_t\tau_t(\omega)=1/[N\cdot AF_t]>0.
$$
All different layers are disjoint. Every point of distance less than $r$ from the compact surface has a minimizing foot along a normal line; injectivity of the whole open normal cylinder gives uniqueness. A finite mesh with positive sampled support still requires continuous bounds on both the scalar transversality and the two principal curvatures.

On an upper horizontal-section core with horizontal support $h(\theta,q)$, normal $N=(n,-h_q)/w$, $w=\sqrt{1+h_q^2}$, and whole height $y_c$, the true $R$-parallel and the choice $A=\operatorname{diag}(1,\epsilon,1)$ give
$$
 N\cdot A(F-rN)=\frac{h-\epsilon y_c h_q}{w}
       +(R-r)\frac{1+\epsilon h_q^2}{w^2}.
$$
The vertical weighting can retain transversality on a side that expands horizontally with height. On the regular polar graph the positive vertical term can control an inward horizontal component of its normal. This test has no nearest-segment derivative or change of horizontal bearing chart at the pole. It concerns the complete bare carrier; the previously proven protected-slab result still handles the moving panel once the bare continuous tube is established.

The [whole-world evaluation](../scripts/r940_test_a_single_physical_anisotropic_ray_field_on_every_offset_of_the_two_released_complete_spheres.py) uses the retained material six-jets of both new [entire-soft physical states](R940-a-single-ambient-direction-reduces-both-whole-Green-costs-after-releasing-the-incompatible-lower-layer-and-every-soft-polar-transition.md). It orients each connected chart from the known end circles before testing the condition, and then solves the three-parameter linear support test at all points. The initial diameter and focal prices belong to each actual physical state, without a new Green solve.
