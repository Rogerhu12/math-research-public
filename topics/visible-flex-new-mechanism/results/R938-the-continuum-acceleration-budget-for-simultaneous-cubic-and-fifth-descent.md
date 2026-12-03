# The full first-shoulder acceleration budget for two polar functionals on the exterior transfer leaf

Fix the complete material from [the actual corrected five-window step](R938-one-actual-finite-step-on-the-five-window-full-transfer-leaf.md). The following statement applies to any smooth positive first mode with the same nonzero subordinate Robin coefficients. Let $[a,b]$ be its first nonconstant shoulder in true canonical arclength. For a real log perturbation $f$ compactly supported in $(a,b)$, write $I_3,I_5>0$ for the baseline signed functionals. Among **all** tangent perturbations preserving the full exterior transfer and satisfying $\|f''\|_\infty\le B$, the supremum of the smaller fractional decrease of $I_3$ and $I_5$ has the explicit dual formula (3) below. It uses the five true weak adjoint weights on this one material. This budget concerns the second derivative of the log control. A finite deformation has its own principal curvatures, diameter and reach.

## True weights directly in the acceleration variable

Let $v=f''$. The lower endpoint has $f=f'=0$, so that $f'(t)=\int_a^t v(x)\,dx$. The far endpoint has the same two zero traces if and only if $\int_a^b v=\int_a^b xv=0$. Write $\omega=-b_2/a_2$ for the logarithmic rate of the true first field at this material, where $a_2,b_2$ are its two physical components. The derivative of the potential under multiplication of the regular first field by $\exp(\epsilon f)$ is $\dot q=v/4-\omega f'$. The finite formula has the additional $\epsilon^2(f')^2/4$ term in $q_\epsilon$.

The five weights $P_i$ against $\dot q$ consist of the three exterior transfer weights $Y^2,YU,U^2$ in a fundamental pair of the unit Jacobi equation, and the two polar output rows after the three subordinate waist amplitudes have been eliminated. Their absolute scale is the one of the physical $I_3,I_5$, including the complete spherical contributions. On the full-transfer tangent space the scale $d$ and polar parameter are fixed. The terminal rows may therefore be differentiated holding these fixed. Subtracting an arbitrary combination of the three transfer rows leaves the two constrained derivatives unchanged. The real 15-component forward system and five terminal rows give these weak weights without differentiating them in arclength. [Complete forward, terminal and weak adjoint equations](R938-the-local-cubic-and-fifth-adjoints-on-the-physical-transfer-leaf.md)

By Fubini, for each such row
$$
 \int_a^b P_i(t)\big(v(t)/4-\omega(t)f'(t)\big)\,dt
  =\int_a^b K_i(x)v(x)\,dx,\qquad
 K_i(x)=\frac14P_i(x)-\int_x^b P_i(t)\omega(t)\,dt. \tag{1}
$$
This identity is valid for real bounded controls and integrable coefficients. The true shoulder stays in a regular first-field chart. In particular its continuous potential can include the finite compact polynomials in the measured material; this formula does not use their third derivatives.

## Supremum over the full interval

Put $\mathcal E=\operatorname{span}\{1,x,K_1,K_2,K_3\}\subset L^1(a,b)$ and $g_1=-K_4/I_3$, $g_2=-K_5/I_5$. Let
$$
 \mathcal V=\{v\in L^\infty(a,b):\ \|v\|_\infty\le1,\ 
                  \int ev=0\ \text{for every }e\in\mathcal E\}.
 \tag{2}
$$
The sharp fractional tangent budget is
$$
 \boxed{\quad
 B\,\sup_{v\in\mathcal V}\min\!\left(\int g_1v,\int g_2v\right)
 = B\min_{0\le\lambda\le1}\inf_{e\in\mathcal E}
       \big\|\lambda g_1+(1-\lambda)g_2-e\big\|_{L^1(a,b)} .
 \quad}                                                      \tag{3}
$$
To prove it, the set of pairs $(\int g_1v,\int g_2v)$ is convex compact in $\mathbb R^2$, by weak-star compactness of the unit ball and weak-star continuity of all seven integrals. The minimum of its two coordinates is the infimum over $\lambda\in[0,1]$ of their convex combination. Finite-dimensional affine minimax interchanges the maximum and this infimum. For fixed $\lambda$, the supremum over (2) of the functional represented by $g_\lambda$ is the norm of the coset $g_\lambda+\mathcal E$ in $L^1/\mathcal E$. Indeed the dual of this quotient consists precisely of $L^\infty$ controls annihilating $\mathcal E$ and a norming functional exists by Hahn–Banach. This proves (3); rank deficiencies in $\mathcal E$ simply reduce its dimension. The finite-dimensional space is closed, the distance is continuous in $\lambda$, and the maximum is nonnegative since $v=0$ is allowed.

The **same supremum** holds for $f\in C^\infty_c((a,b))$ with all five constraints exact. Choose a basis $e_1,\dots,e_r$ of $\mathcal E$. There exist compact smooth test functions $\phi_j$ with moment matrix $(\int e_i\phi_j)$ invertible: otherwise all smooth test vectors would span a proper subspace of $\mathbb R^r$, contradicting distributional linear independence. Approximate any feasible bounded $v$ weak-star by smooth compact $v_n$ with $\|v_n\|_\infty\le1$, by cutting off near the endpoints and mollifying the zero extensions with progressively shorter supports. Subtract from each $v_n$ a combination of the fixed $\phi_j$ cancelling the small moment defects. Its coefficients tend to zero. Divide by the maximum of one and the resulting sup norm. The corrected controls remain compact and all five moments vanish; their objectives tend to those of $v$. Their double primitives from $a$ have compact support because both affine moments vanish. This proves the smooth assertion. A fixed feasible control gives a lower bound, and any pair $\lambda,e$ gives an upper bound by its actual $L^1$ integral, even when the best primal and dual controls are unknown. Equality fixes the sign of an extremal bounded $v$ on every set where its optimal dual residual has a strict sign.

Two simple bounds show why this differs from continuing tiny disjoint windows. If $L=b-a$, then $\|f'\|_\infty\le BL/2$ and $\|f\|_\infty\le BL^2/16$ under the four clamped endpoint conditions. Indeed at any positive interior maximum, both endpoint derivatives of each subinterval from $a$ or to $b$ are zero. A Lipschitz derivative of constant at most $B$ with two zero endpoints is bounded by the triangular envelope, of integral $B$ times one quarter of the squared subinterval length. Apply this using the shorter of the two lengths, and repeat for $-f$. Formula (3) allows the complete remaining interval and respects all five physical moment conditions simultaneously. It is a tangent statement. Even a positive value does not locate a finite common zero of the functionals.

The corresponding numerical entry restores the authenticated new material, eliminates its three physical subordinate angular amplitudes, and computes the five $K_i$ by (1). It can save a smoothable primal control in acceleration units, raw physical moment residuals, and a dual competitor on the whole shoulder. Numerical quadratures of the dual integral are estimates; a rigorous upper certificate also needs an outward error bound on the physical weights and on that integral. [Whole-shoulder numerical entry](../scripts/r938_full_shoulder_acceleration_budget_on_the_measured_finite_transfer_leaf.py)
