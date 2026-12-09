# R633. The projected source of the second smooth material test

**已证明（局部源价）。** On the same actual R628 response and the two original nine-element material patches, the complete projected-source part of the second smooth compensated test is less than
$$
1.923055\,10^{-17}\quad(q_1),\qquad
1.892919\,10^{-17}\quad(q_3).
$$
These are unnormalized physical pairings. They include the original potential and every internal distributional jump of the original test. The angular return, the replacement from the true inverse Hessian to the smooth coefficient, the other cutoff and connection terms, and the uniform nonlinear neighborhood are separate quantities. This lemma does not assert a new inverse or a complete nonlinear remainder.

## Fixed response, coefficients and test

Use the original cosine space $E=\operatorname{ran}\Pi_{354}$, physical frequencies $3j$, and normalized angular measure $d\theta/(2\pi)$. The actual response, including its compact held part, satisfies
$$
\|h\|_{H^1}<R=7.158933\,10^{-10}.
$$
Its held part has empty support on the patches $I_1$ consisting of elements 3031–3039 and $I_2$ of elements 3076–3084. Keep the original metric, material nodes and raw principal matrix $A=-J_A\operatorname{cof}B_A$, whose radial entry $a$ is positive here. Let $C_a=(\Pi a|_E)^{-1}\Pi a$ be its actual weighted projection.

The [first projected-source proof](../notes/2026-12-09-e68bc6c3-R633-the-first-projected-source-in-both-material-tests.md) specifies the same two cutoffs: rise by $3s^2-2s^3$ on the first three cells, stay equal to one on the middle three, and fall by the reflected cubic on the last three. Both the value and first derivative vanish at each external end. The different original type cutoff equals one on both patches.

For $0\le\lambda\le1$, let $\alpha_\lambda=j_\lambda/j_A$ be the exact density ratio along the actual R628 response segment and let $\widetilde U=-w_A^{-2}B(v_b,g_A)^{-1}$. This uses the original smooth scalar in the same true metric. Set
$$
S_\lambda=\alpha_\lambda\widetilde U,\qquad
\psi_2=\chi\,(\nabla h)^{\mathsf T}S_\lambda\nabla h,\qquad
\Phi_2=C_a\psi_2.
$$
The [same-metric smooth coefficient estimate](../notes/2026-12-09-e68bc6c3-R633-a-smooth-first-test-for-the-fixed-raw-material-operator.md) supplies $S_\lambda$ and both first derivatives uniformly in $\lambda$. The actual $h$ is $C^2$ here, so $\psi_2\in H^1_0$ on each patch. There is no new radial derivative jump in this test. The original $q$ may have derivative jumps; they remain in its full weak action below.

## Norm of the whole second test

Write $E_i=\|\nabla h\|_{L^2(I_i\times\mathbb S^1)}$. The two patches are disjoint, hence
$$
E_1^2+E_2^2<R^2.
$$
For upper bounds $U_i,U_{\tau i},U_{\theta i}$ on $S_\lambda$ and its derivatives, put
$$
G_i=\|\nabla h\|_{\infty,I_i},\qquad
T_i=\|(h_{\tau\tau},h_{\tau\theta})\|_{\infty,I_i},\qquad
A_i=\|(h_{\tau\theta},h_{\theta\theta})\|_{\infty,I_i}.
$$
Here the Euclidean norm is taken after enclosing the two components. Let $d_i=\|\chi'\|_\infty$. Product differentiation gives
$$
\|\psi_2\|_2\le L_iE_i,\qquad L_i=U_iG_i,
$$
and, with $\|v\|_{H^1_{100}}^2=10000\|v\|_2^2+\|v_\tau\|_2^2+\|v_\theta\|_2^2$,
$$
\|\psi_2\|_{H^1_{100}}\le H_iE_i,
$$
where
$$
H_i^2=(100U_iG_i)^2+
\bigl[(d_iU_i+U_{\tau i})G_i+2U_iT_i\bigr]^2+
\bigl[U_{\theta i}G_i+2U_iA_i\bigr]^2.
$$
The estimate puts one derivative of $h$ in $L^2$ and the other factors in their previously proved uniform norms. It neither repeats a whole-domain energy on both patches nor assumes the unknown high angular band is small.

The physical Hessian slots in the original eight-jet bounds are converted by
$$
h_{\tau\tau}=w^2H_{ss}+u h_\tau,\qquad
h_{\tau\theta}=w^2H_{s\theta}+u h_\theta,\qquad
h_{\theta\theta}=w^2H_{\theta\theta}-u h_\tau.
$$
All three connection terms are included. Enlarge each original eight-jet upper bound by $1.00001$, exactly as in the first projected-source calculation. The resulting values are:

| Quantity | First patch | Second patch |
|---|---:|---:|
| $G_i$ | $4.472479\,10^{-7}$ | $4.542892\,10^{-7}$ |
| $d_i$ | 571.797820 | 571.797820 |
| $L_i$ | $.000015509099$ | $.000015069806$ |
| $H_i$ | $.043711693$ | $.044982876$ |

Differentiating the defining equation for $C_a$, and using its weighted least-squares orthogonality, gives
$$
\|C_a\psi\|_{H^1_{100}}
\le \sqrt{a_+/a_-}\,
 \bigl(\|\psi\|_{H^1_{100}}
       +\|\nabla\log a\|_\infty\|\psi\|_2\bigr),\qquad
\|C_a\psi\|_2\le\sqrt{a_+/a_-}\|\psi\|_2.
$$
This is the same complete finite projection used in the first test. The actual coefficient ranges and logarithmic derivatives give:

| Bound divided by $E_i$ | $I_1$ | $I_2$ |
|---|---:|---:|
| $\|\Phi_2\|_{H^1_{100}}$ | .067040387 | .068187057 |
| $\|\Phi_2\|_2$ | .000023775356 | .000022834084 |

Every displayed factor is a strict upward bound.

## Full weak action, with potential and internal nodes

The [whole distributional projection identity](../notes/2026-12-09-e68bc6c3-R633-the-whole-weak-test-and-its-local-radial-dual.md) states
$$
\langle L_Aq,\psi_2\rangle
=\varepsilon f_q(\Phi_2)+\varepsilon\int Vq\Phi_2+
 \int a(I-C_a)(R_A(q)/a)\,\psi_2,
$$
where $f_q=\varepsilon L_Aq-Vq$ is the actual scalar weak load and $\varepsilon=-1$ for the present positive radial coefficient convention. The last integral is the separate angular return. The first two terms together are the projected source priced here.

Each full internal $a[q_\tau]\delta_{\tau_i}$ is already part of $f_q$. It has not been removed from this source. Its pairing with the angular-return part is zero by the weighted projection identity, which is a different statement.

The [measured original adjoints](../notes/2026-12-09-e68bc6c3-R633-local-actions-of-the-two-original-material-adjoints.md) give the following raw weak-action bounds in ordinary flat $H^1$. Our stronger $H^1_{100}$ norm also bounds that norm:

| Patch | $\epsilon_{i,1}$ | $\epsilon_{i,3}$ | $\|Vq_1\|_2$ | $\|Vq_3\|_2$ |
|---|---:|---:|---:|---:|
| $I_1$ | $2.140900\,10^{-7}$ | $2.294374\,10^{-7}$ | $8.119081\,10^{-5}$ | $1.049918\,10^{-4}$ |
| $I_2$ | $2.760519\,10^{-7}$ | $2.521524\,10^{-7}$ | $1.113\,10^{-4}$ | $1.002\,10^{-4}$ |

The two strong potential columns are square sums of the original value-slot enclosure, whose other two slots are zero. They do not come from an abstract conversion of an $H^{-1}$ estimate into $L^2$. Specifically, in the original NPZ member read 'slotErrorSquared_<first>[3,:,2,:]', sum over all nine cells and take the square root for the two original tests. The underlying value enclosure is
$$
w^2J(2|K|+3|F|/W)\,\|q\|_{2,I_e}.
$$
Its complete physical coefficient radii are included. The resulting first-patch values are below $8.11908008\,10^{-5}$ and $1.04991734\,10^{-4}$; the table uses further upward rounding. The second-patch table uses the deliberately wider bounds shown.

For $C_i=.067040387,.068187057$ and $D_i=.000023775356,.000022834084$, Cauchy–Schwarz on the same two response energies gives
$$
\begin{split}
\left|\sum_{i=1}^2
 \{\varepsilon f_q(\Phi_2|_{I_i})+
   \varepsilon\int_{I_i} Vq\Phi_2\}\right|
&\le \sum_i(\epsilon_{i,q}C_i+\|Vq\|_{2,I_i}D_i)\,E_i\\
&<R\left[\sum_i(\epsilon_{i,q}C_i+\|Vq\|_{2,I_i}D_i)^2\right]^{1/2}.
\end{split}
$$
The separate weak-load prices are below $1.694583\,10^{-17}$ and $1.651544\,10^{-17}$, and the separate potential prices below $2.284710\,10^{-18}$ and $2.424114\,10^{-18}$. Combining within each patch before the last Cauchy–Schwarz step gives the two bounds stated at the start.

The constants hold uniformly along the stated actual response segment. They are not a uniform estimate on an arbitrary strong neighborhood of the approximate solution.

## Exact scalar calculation and original inputs

[Exact rational consumer](../notes/r508_physical_material_integral/r633_second_projected_material_source.py) reads the complete original 18-row return report, SHA-256 e67293f1e9434f003f9fa54d621bef7fe3d1c95d783c0d3803f9fa6c17e9a528, from run 48404632807/artifact 16334807046. It imports the exact constants and integer square-root enclosure from the previously published first-source consumer. The full original mesh endpoints, the three-cell transition widths and the original type-cutoff interval are checked.

The known adjoint data are signed-original-adjoint-local-rows.npz, SHA-256 432ea424618de3ee72054905900f3773cafea7935b8b9640220d4f9864315451, and local-adjoint-source-prices.json, SHA-256 e0b1da138df1bc3baef7f0e5ec09d9e78733a6a877cb2f83c18a5acc82e94791, in run 48379272680/artifact 16321243683. The clock-weighted raw weak prices and their full force correction are those of the linked adjoint proof.

Square roots use integer upper bounds on denominator $10^{40}$. The final two strict inequalities may also be checked without a square root: square each stated rational endpoint and compare with
$$
R^2\sum_i(\epsilon_{i,q}C_i+\|Vq\|_{2,I_i}D_i)^2.
$$
Both comparisons hold by exact integer arithmetic. The host was offline during this calculation; a direct rational evaluation in the available JavaScript runtime verified the test factors and the strict scalar comparisons. The Python implementation subsequently ran successfully in run 48422799118, job 148728320411, after an actual pull at 22:41:08.110404 UTC on 9 December 2026 at 0c0799a8a781de9b99a1b77d94d367a1062d67f1. Both README blobs were unchanged. Its output SHA-256 is 83537a4ca6acf2e35fbff4f44383eb10ea3ef1fa0532572ca23045190fdabe9e, in artifact 16342847524. The [complete replacement and true Gram proof](../notes/2026-12-09-e68bc6c3-R633-the-physical-second-material-test-and-the-four-observation-gram.md) records the same run's additional complete physical bounds.
