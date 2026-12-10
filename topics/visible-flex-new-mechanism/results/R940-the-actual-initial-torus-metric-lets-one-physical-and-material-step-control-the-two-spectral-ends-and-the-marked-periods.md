# A fixed initial metric and a joint physical and material step on the closed torus

Let $B_t$ denote the saved incoming family after selection of its physical coefficient field. Fix $g=(dB_0)^T dB_0$ on the whole original material torus. The same tensor is used for every time and every proposed increment. Its exact marked period matrix and total area agree with the corresponding initial physical data. A separate comparison against the earlier frozen product tensor records the effect of changing the target.

On the regular $8\times8$ material grid take the periodic bumps $b_j(q)=(1-|q-c_j|^2/R^2)_+^4$, $R=3/16$. For dyadic world vectors $w_j(t)$ and material vectors $m_j(t)$, the actual map at gain $h$ is
$$
A_t(q)=B_t(q)+h\sum_j b_j(q)w_j(t),\qquad
\phi_t(q)=q+h\sum_j b_j(q)m_j(t),\qquad F_t=A_t\circ\phi_t .
$$
The construction sets the initial vectors to zero. It sets both terminal vectors to zero whenever the closed support meets a rational or binary representation of a signed endpoint witness. Between knots both sets of coefficients are interpolated using the continuous convex weights $1-(3s^2-2s^3)$ and $3s^2-2s^3$.

At most 16 closed bump supports meet any material point. The scalar radial derivative is bounded by $2/R$ since $8z(1-z^2)^3$ on $[0,1]$ attains its maximum at $z=1/\sqrt7$ and $64\cdot6^6<4\cdot7^7$. A single rational test on the largest squared integer material coefficient verifies $(32/R)^2\max_{t,j}|m_j(t)|^2<1$ at the knots, hence everywhere. For $0\le h\le 1$ the material translation has Lipschitz constant strictly below one, so $\phi_t$ lifts to a global diffeomorphism of the plane commuting with integer translations. Thus the images and their physical curvature and reach coincide with those of $A_t$. The exact marked Dirichlet periods of the two parametrizations agree by change of variables. Initial diameter and the selected terminal material marks retain their incoming values. The true image-motion lower bound loses at most the supremum of the terminal physical increment, which the code bounds on all closed grid cells.

To obtain the controls, write $T=dB_t$, $Z=Tu$ for a material direction $u$ with $g(u,u)=1$, $W=\sum b_j w_j$ and $v=\sum b_jm_j$. The first directional metric variation is
$$
2\left\langle Z,D_uW+D^2B_t(u,v)+T D_uv\right\rangle.
$$
Each time knot uses the signs of both spectral ends and the true vector-valued response of the two marked harmonic periods and area to $W$. The period rows have zero material columns by the preceding identity. The solver also uses physical normal-curvature and normal-chord responses. The reported objective after any finite change uses the full map $A_t(\phi_t(q))$ and its actual material Jacobian. The construction supplies no continuous reach or one-part-per-million conclusion for a newly selected physical field until those quantities are separately bounded on that field.

The reproducible implementation is `scripts/r940_correct_the_true_normal_fields_and_positive_material_charts_together_against_the_single_actual_initial_torus_metric.py`. Its baseline is selected from run 48478340663; the immutable incoming physical state determines $B_0$ and the target.
