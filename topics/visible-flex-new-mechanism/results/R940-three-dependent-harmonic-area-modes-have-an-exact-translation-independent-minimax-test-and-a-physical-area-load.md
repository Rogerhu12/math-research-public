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
