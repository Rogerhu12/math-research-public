# A support change on two inverse sheets of the same Gauss map

Let $X$ be a regular oriented surface, $N$ its unit normal, $S=-dN$ its shape operator and $g$ a fixed positive target on its material domain. On a regular inverse sheet of $N$ use an orthonormal frame of $T_nS^2$ at the prescribed normal $n$. Write $R=S^{-1}$ in that frame and let $B$ be the expression of $g$ in the Gauss coordinates. A single spherical function $h$ defines
$$
Y=X+h(N)N+\nabla_{S^2}h(N),\qquad C=\nabla_{S^2}^2h+hI.
$$
The derivative of the added vector with respect to the Gauss point is $C$. Thus the pullback of the Euclidean metric of $Y$ to the normal plane is $(R-C)^2$. The same $C$ acts on every inverse sheet above $n$.

Suppose two sheets at $n$ are required to induce $\lambda g$ with the same $\lambda>0$. Write $D=R_1-R_2$ and $\mathcal L_D(U)=DU+UD$. Subtraction gives
$$
\mathcal L_D(C)=R_1^2-R_2^2-\lambda(B_1-B_2).
$$
If the two eigenvalues of $D$ and their sum are nonzero, $\mathcal L_D$ is invertible on symmetric matrices. Therefore $C=C_0+\lambda C_1$, with $C_0=\mathcal L_D^{-1}(R_1^2-R_2^2)$ and $C_1=-\mathcal L_D^{-1}(B_1-B_2)$. Put $V=R_1-C_0$. Taking the trace of the first sheet equation leaves
$$
\|C_1\|_F^2\lambda^2-
[2\langle V,C_1\rangle_F+\operatorname{tr}B_1]\lambda+
\|V\|_F^2=0.
$$
There are at most two positive candidates. If $C_1=0$, the equation is linear with strictly negative slope. Each retained root must satisfy the full first sheet equation; then the difference identity supplies the second. Additional sheets impose their own equations. Across different normals the proposed tensors still have to be realized by one spherical function. For instance, on the whole round sphere this requires the Codazzi equations: the tangent-vector-valued one-form $C\,dn$ is then closed in $\mathbb R^3$ (symmetry cancels its normal term), has a global primitive $Z$, and $h=Z\cdot n$ gives $Z=hn+\nabla h$. Translations change $h$ by a first harmonic.

For a closed torus the signed area change under this spherical displacement is exactly $-\int h(N)\operatorname{tr}S\,dA$. The integrated quadratic term equals the degree of the Gauss map times $\int_{S^2}\det C\,d\sigma$, and that degree is zero. Consequently one can seek physical controls satisfying a single linear integral condition per time, fit the measured two-sheet differences on the actual torus, and then test both original metric equations and the full geometry. Signed area agrees with area when the material immersion retains its orientation relative to $N$. [Area-neutral torus supports](../scripts/r940_repair_period_shooting_by_exactly_area_neutral_gauss_supports_while_testing_every_signed_contact_and_the_fixed_full_tensor.py).

## A physical fit on the common-area quarter torus

The input is the attained 36-direction torus after its true positive area normalization. Keep its initial section fixed and use two independent targets: the existing held tensor, and the initial physical section's own induced tensor. At each training section Newton iteration in the material coordinates finds distinct inverse sheets of selected actual normals, checking both normal residual and separation. Solve the two-sheet difference equations together with measured metric and contact rows using one spherical function. Its basis consists of second through fourth powers of linear functions on the sphere, with one smooth mask vanishing to first order at the normals of both sets of terminal motion marks and of the terminal diameter witness. This makes the terminal displacement vanish at those points, so the previously directed endpoint estimates apply to this particular construction.

For the row $l_j=-\int h_j(N)\operatorname{tr}S\,dA$, apply the matrix $(|l|^2I-ll^T)/(|l|^2+10^{-6})$ to the coefficient vector separately at each time. This produces one continuous family with identically zero signed-area change; the finite computation uses two quadratures of this integral. The program checks orientation, both target errors, both signed ball tests, focal curvature and the intrinsic periods and area affinity on the physical candidates. A subsequent continuous geometric proof would still be required for a retained outcome. [Physical control and repricing](../scripts/r940_change_the_true_equal_area_quarter_torus_by_an_area_neutral_support_fitted_on_pairs_of_inverse_gauss_sheets.py) and [two-sheet solver](../scripts/r940_recover_shared_spherical_supports_from_distinct_real_material_sheets_of_the_same_torus_normal.py).
