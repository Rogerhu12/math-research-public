# Exact Cartesian derivatives for two global invariants of the moving cap

**Proved.** Let $X(a,u)$ be a regular upper cap whose reflections form a closed $C^2$ surface. Use the outward orientation, and write
$$
 g_{ij}=X_i\cdot X_j,\quad q=\sqrt{\det g},\quad
 N=\frac{X_1\times X_2}{q},\quad b_{ij}=-N\cdot X_{ij},\quad
 T=g^{ij}b_{ij}.
$$
Thus $T$ is twice the mean curvature, with positive sign on a round sphere. Define
$$
 D_i=g^{ij}X_j,\quad L=g^{ij}X_{ij},\quad
 B^{ij}=g^{ia}b_{ab}g^{bj}.
$$
Repeated indices are summed. The derivatives of the area density and the total-curvature density are
$$
 \delta q=qD_i\cdot\delta X_i
$$
and
$$
 \delta(Tq)
 =
 q\sum_i\left((D_i\cdot L)N-2\sum_j B^{ij}X_j+TD_i\right)
 \cdot\delta X_i
 -q\sum_{i,j}g^{ij}N\cdot\delta X_{ij}.
$$
When the mixed derivative is stored only once, its coefficient is $-2qg^{12}N$.

## Proof

Differentiate $N\cdot X_i=0$ and $N\cdot N=1$. These identities give
$$
 \delta N=-\sum_i(N\cdot\delta X_i)D_i.
$$
The inverse-metric identity gives
$$
 \delta g^{ab}b_{ab}=-B^{ij}\delta g_{ij}
 =-2\sum_{i,j}B^{ij}X_j\cdot\delta X_i.
$$
Differentiation of the second fundamental form gives
$$
 g^{ij}\delta b_{ij}
 =-\delta N\cdot L-\sum_{i,j}g^{ij}N\cdot\delta X_{ij}.
$$
Finally $\delta q=qg^{ij}\delta g_{ij}/2$. Substitution and the product rule prove the displayed formulas. The argument uses exactly the two jets present in the actual cap implementation.

These formulas are pointwise algebraic derivatives. Applying fixed quadrature weights to both sides therefore gives the exact derivative of the corresponding finite quadrature functional.

## The two normalized geometric quantities

Suppose the cap has reflection symmetry in the two vertical coordinate planes and the closed surface is obtained by reflection across its waist plane. For the quadrant parameter domain define
$$
 F_1(X)=\frac{2}{\pi}\int_{\rm quadrant}q\,da\,du,\qquad
 F_2(X)=\frac{2}{\pi}\int_{\rm quadrant}Tq\,da\,du.
$$
Then $F_1$ is the upper-cap area divided by $2\pi$, and $F_2$ is the total mean curvature of the entire closed surface divided by $2\pi$. The lower-cap reflection doubles the integral of mean curvature, and $T=2H$ accounts for the factor in this formula.

For smooth variations of the closed surface, the integrated first-variation identities give
$$
 \delta F_1=\frac{2}{\pi}\int_{\rm quadrant}Tq\,N\cdot\delta X,\qquad
 \delta F_2=\frac{2}{\pi}\int_{\rm quadrant}2Kq\,N\cdot\delta X.
$$
They follow by integrating the preceding local identities and cancelling all internal reflection boundaries. At a regular pole the shrinking boundary contribution tends to zero. Smooth approximation gives the same integrated identities for the regular $C^2$ fields under consideration. Comparing quadrature approximations to these identities provides an integration check. The local two-jet derivatives above are used in the solver, so no integration-by-parts quadrature error is inserted into its Jacobian.

## A physical implicit correction

Let $h$ denote the free Cartesian coefficients and let the columns of a fixed matrix $B$ be two interior variation fields. They have zero prescribed waist and pole two-jets. Put
$$
 z=h+B\lambda,\qquad F(z,t)=(A,S).
$$
At any root with $DF(z,t)B$ invertible, the implicit function theorem supplies a unique local branch in $(h,t,A,S)$. Its derivative is
$$
 \delta z
 =\delta h+B(DFB)^{-1}
 \left(\delta(A,S)-DF\,\delta h\right).
$$
Both target quantities are free shared unknowns. Each corrected surface preserves the prescribed physical endpoint jets. The scalar potential has endpoint $A$, so the identity $F_1=A$ imposes its necessary global area condition. The equation $F_2=S$ imposes a necessary invariant of a differentiable exact isometric motion.

For a local residual $r(z,\phi,A,\ldots)$ this derivative produces a sparse Jacobian plus a matrix of rank at most two. If it is written $G+LR$, its normal matrix is
$$
 G^TG+G^TLR+R^TL^TG+R^TL^TLR.
$$
This permits the full Cartesian local equations to be solved while the two global invariants are enforced on the actual geometry.

The [implementation](../scripts/r940_exact_cartesian_area_and_total_mean_curvature_with_two_physical_corrections.py) uses the attained regular-pole cap as input. The existence and nonsingularity hypotheses for a branch throughout all times still require verification on that branch. These formulas supply no assertion that the remaining common-metric equations vanish.
