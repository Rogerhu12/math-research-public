# Three harmonic area coefficients under one translation

On a marked torus let $m_k=A^{-1}\int e^{2\pi i k\cdot U}\,dA$, where $U$ consists of the two degree-one harmonic coordinates. For the three waves $k_1=(1,-1)$, $k_2=(2,0)$ and $k_3=(3,1)$, the attainable changes of argument under one translation of $U$ are exactly $(u,v,2v-u)$ modulo $2\pi$. Indeed $k_3=2k_2-k_1$, and the first two integer rows have determinant $2$. Their map of tori is onto with two preimages per target. This finite ambiguity preserves the full set of attainable triples.

Write $p_i,q_i$ for the two sets of coefficients, $a_i=|p_i|$, $b_i=|q_i|$. Fix three nonnegative tolerances $e_i$. A common translation can put all transformed $p_i$ into the closed disks of radii $e_i$ about $q_i$ precisely under the following conditions.

1. $|a_i-b_i|\le e_i$ for each $i$.
2. When all $a_i b_i>0$, set
   $$\theta_i=\arccos\!\left(\operatorname{clip}_{[-1,1]}\frac{a_i^2+b_i^2-e_i^2}{2a_i b_i}\right),\qquad
   \Delta=\arg\left(\frac{p_1p_3\overline{p_2}^{\,2}}{q_1q_3\overline{q_2}^{\,2}}\right)\in[-\pi,\pi].$$
   Then $|\Delta|\le\theta_1+2\theta_2+\theta_3$.

The residual phase offsets $d_i$ must lie in $[-\theta_i,\theta_i]$ by the cosine law. Their signed sum $d_1-2d_2+d_3$ must be $\Delta$ modulo $2\pi$. All values in the full closed interval with endpoints $\pm(\theta_1+2\theta_2+\theta_3)$ are attainable. Thus the smallest absolute representative of $\Delta$ gives the exact test. If a coefficient at either endpoint vanishes, its angle is free; the two remaining wave rows are independent, so the three radial conditions suffice. These statements concern the three modes and one common translation at the two times. A single registration of the full family also has to act on all other modes and satisfy the geometric material requirements.

For positive scales $s_i$, put $e_i=s_iR$. The smallest feasible $R$ is the quotient of the weighted maximum norm on the three complex coefficients by actual torus translations. Either $R=\max_i|a_i-b_i|/s_i$, or it is the first root of $\sum_i|c_i|\theta_i(R)=|\Delta|$, where $c=(1,-2,1)$. On the nondegenerate angular branch the world derivative is obtained by differentiating that scalar equation. With $x_i=(a_i^2+b_i^2-s_i^2R^2)/(2a_i b_i)$ one gets
$$
dR=\frac{d|\Delta|+\sum_i |c_i|(\partial_a x_i\,da_i+\partial_b x_i\,db_i)/\sin\theta_i}
{\sum_i |c_i|s_i^2 R/(a_i b_i\sin\theta_i)},\qquad
d\Delta=\Im\sum_i c_i(dp_i/p_i-dq_i/q_i).
$$
A repeat extremum or a cut at $\Delta=\pi$ needs the corresponding one-sided branch. For a cotangent $g_i$ of a real objective, differentiating $\Re\sum_i\bar g_i m_i$ requires two scalar periodic Poisson solves altogether. Their right-hand sides collect the $k_{ij}$ times $\rho\Re(2\pi i\bar g_i e^{2\pi i k_i\cdot U})$ for each harmonic coordinate $j$, normalized by the total mass. The explicit area derivative includes subtraction of $m_i$ before normalization. The [implementation](../scripts/r940_compute_the_exact_translation_quotient_of_three_dependent_complex_harmonic_area_modes_and_its_physical_tangent_load.py) returns a realizing translation in phase coordinates, the two endpoint loads and the scalar minimax value. Combined with the [near-isometry bound](R940-the-actual-isoperiodic-thick-quartic-torus-images-exclude-any-common-metric-within-forty-six-ppm-under-continuous-material-registration.md), these disks can test a particular physical family at a stated metric tolerance once its actual coefficients and quadrature errors are enclosed.

## Endpoint surfaces with different marked classes and different total areas

The same linear-in-error registration bound applies before both marked classes or both total areas have been matched. Let $B_i\mathbb Z^2$ be the area-one flat lattice of endpoint $i$, with $B_i$ orientation preserving, and take an orientation-preserving registration homotopic to the marking. In the lifted flat planes it has the form $\Phi(y)=Ly+h(y)$, $L=B_1B_0^{-1}$, where $h$ has source periods. Suppose both true induced metrics lie between $(1-\epsilon)g$ and $(1+\epsilon)g$ after registration. Define $K=(1+\epsilon)/(1-\epsilon)$ and $e=\epsilon/\sqrt{1-\epsilon^2}$. The pointwise ratio of flat singular values is at most $K$, which gives $|\bar\partial\Phi|\le e\sqrt{J\Phi}$. Neither flat metric is required to equal the material metric.

Since both flat fundamental areas are one and the registration has degree one, $\int J\Phi=1$. The mean of $\bar\partial h$ vanishes by periodicity. Therefore
$$
 \int |Dh|_{\rm F}^2=4\int|\bar\partial h|^2
 =4\left(\int|\bar\partial\Phi|^2-|\bar\partial L|^2\right)\le4e^2.
$$
In the disk-centered Cauchy–Pompeiu formula the integral of $\bar\partial L/(z-y)$ is exactly zero on every centered annulus; $\bar\partial L$ is constant. Thus one can use $|\bar\partial\Phi|$ for every interior-annulus estimate in the [pointwise translation proof](R940-two-integer-phase-anchors-remove-the-translation-freedom-from-all-harmonic-area-moments-of-an-isoperiodic-torus-family.md). Its circular area bound uses injectivity of source disks and target degree one, both available here. The boundary mean still uses the periodic part $h$, its source-flat Poincaré inequality, and the source shortest lattice and dual-lattice lengths $s_0,s_0^*$. The same translation $v=\int h$ works at all points, with
$$
 \|\Phi-L-v\|_\infty
 :=\sup_y|\Phi(y)-Ly-v|
 \le e C_0,\qquad
 C_0=\frac4{\pi\sqrt{3\pi}\,s_0s_0^*}
      +\frac{\sqrt{2\log(2)/\pi}}{1-2^{-1/K}} .
$$

For the probability-normalized physical areas let $f$ be the raw pullback area ratio. It lies in $[a,b]=[1/K,K]$. With source probability measure and $m=\mathbb E f$, the normalized $L^1$ discrepancy is $\mathbb E|f-m|/m$. Convexity of the absolute value on $[a,b]$ bounds it by $2(b-m)(m-a)/(m(b-a))$. The maximum over $m$ is attained at $\sqrt{ab}$ and equals $2(\sqrt b-\sqrt a)/(\sqrt b+\sqrt a)=2\epsilon$. The assertion at $\epsilon=0$ follows by equality. This bound allows unequal physical areas and is sharp as a bound from the raw ratio alone. The total area ratio also remains a separate necessary constraint.

Finally a mode $k$ has target-plane covector $\xi_1=B_1^{-\mathsf T}k$, and $L^{\mathsf T}\xi_1=B_0^{-\mathsf T}k$. The *same* marked torus translation for every $k$ therefore puts the normalized endpoint coefficients within
$$
 e_k=2\epsilon+2\pi|B_1^{-\mathsf T}k|\,C_0e .
$$
Under the two endpoint metrics in the reverse order one gets another bound with the source and target exchanged. The affine term and the translation are shared across all three modes in a fixed order, as required for the three closed disks above. No true equality of the endpoint periods or physical areas has entered this necessary test.

## One continuous registration and arbitrarily many waves

A continuous family supplies more information than individually choosing a translation for each endpoint comparison. Choose a finite set of nonzero integer waves $k_j$, let $m_j(t)$ be their nonvanishing true complex coefficients and compare with $m_j(0)$. Define the continuous lifts $\phi_j(t)=\arg(m_j(t)\overline{m_j(0)})$ starting at zero. Assume the radial tolerance conditions hold and their cosine-law half-widths $\theta_j(t)$ are continuous and strictly below $\pi$ for the whole interval. For any actual continuous registration as above the flat translation can be lifted as a real vector $v(t)$ starting at zero. On each wave the integer selecting the allowed residual phase interval cannot jump, since adjacent copies have disjoint closures. Consequently,
$$
 -\theta_j(t)\le\phi_j(t)+2\pi k_j\mathbin{\cdot}v(t)\le\theta_j(t)
$$
in the real line, without any reduction modulo $2\pi$. For the three specific waves this gives
$$
 |\phi_1(t)-2\phi_2(t)+\phi_3(t)|\le\theta_1(t)+2\theta_2(t)+\theta_3(t).
$$
It can exclude a movie whose terminal compound phase has wound by $2\pi$, although the principal terminal angle is zero. In the three-wave case one can explicitly choose residual phases $d_i=\operatorname{sgn}(c_i)\theta_i\Delta/(\sum |c_j|\theta_j)$, where $c=(1,-2,1)$ and $\Delta=c\cdot\phi$. Setting all $d_i=0$ at a zero denominator gives continuity because $|d_i|\le\theta_i$. The first two equations determine a continuous real $v(t)$ and the third follows from the real relation.

For a general finite list let $K$ be the matrix with rows $k_j$. The entire system at a time is feasible precisely when for all real $c$ with $K^{\mathsf T}c=0$ one has
$$
 |c\cdot\phi|\le\sum_j |c_j|\theta_j .
$$
Indeed $\phi$ must belong to the sum of $\operatorname{range}(K)$ and the closed coordinate box with half-widths $\theta_j$. Finite-dimensional separation gives exactly these inequalities. It suffices to check the minimal linear dependencies of the wave rows. To see this, intersect the nullspace with the closed sign orthant of $c$. It is a pointed polyhedral cone. On an extreme ray the restricted nullspace on its nonzero support has dimension one, since otherwise a small positive and negative perturbation inside that support would split the ray. Every member is a nonnegative combination of these sign-compatible extreme rays. The absolute values in the right-hand sides then add exactly. In two dimensions each minimal dependency has at most three members. A nonparallel triple has coefficients $\det(k_2,k_3),\det(k_3,k_1),\det(k_1,k_2)$. Parallel pairs are tested separately. The same translation satisfies *all* the wave disks when these real-lift conditions hold.

If the conditions hold at every time, one can choose the least-Euclidean-norm point of each closed feasible translation polygon, also when it is unbounded. This selection is continuous. Its negative belongs to the cone of its active constraint normals; a linearly independent subset of at most two fixed normals suffices for the optimality condition. A convergent sequence of times has a subsequence with this same active subset. The projection onto the associated affine equalities and its multipliers are continuous functions of their right-hand sides. Their limit is feasible and satisfies the same nonnegative multiplier conditions. Uniqueness of the least-norm point proves continuity without any prior uniform bound on the polygon diameters. The selection starts at zero. This proves equivalence for continuous translations of the chosen finite *coefficient data*. An actual common metric still requires the full surface and all the geometric constraints. A vanishing mode or a half-width reaching $\pi$ requires renewed branch accounting.
