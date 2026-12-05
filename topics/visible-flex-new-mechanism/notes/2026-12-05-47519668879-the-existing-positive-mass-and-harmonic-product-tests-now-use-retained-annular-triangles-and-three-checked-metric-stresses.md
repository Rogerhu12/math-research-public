# The existing positive-mass and harmonic-product tests now use retained annular triangles

**Implementation and numerical derivative checks completed; no new physical-body result is claimed here.** The [R894 positive-mass variational bounds](2026-11-29-r894-positive-mass-two-rim-energy-and-relative-Gram-tolerance.md) and [R890 harmonic-product reconstruction and adjoint](../../visible-flex-larger-amplitude/results/R890-zero-screening-harmonic-products-recover-the-entire-marked-annular-metric.md) already supply the relevant mathematics. This implementation transfers those existing forms to the exact saved triangle quadrature used by the current five-body Dirichlet calculations.

The reason to retain the mass information is specific: in two dimensions $G\mapsto e^{2\omega}G$ leaves $A=\sqrt{\det G}\,G^{-1}$ unchanged. Matching only the zero-mass boundary energy cannot detect that change in area density. The two methods are used together.

## Input and actual finite spaces

The new module accepts the saved periodic triangles, constant element gradients, triangle areas, angular count, both marked piecewise-linear boundary traces, positive quadrature rule and **actual pointwise** first form $G$. It makes no surface evaluation and cannot substitute a model tensor for the physical input. The default rule is the original three positive barycentric points. Other explicitly supplied positive rules are accepted.

The primal finite space is continuous piecewise-linear. The independent flux has two continuous piecewise-linear coordinate components on the same periodic mesh, so it belongs to $H(\operatorname{div})$. Its normal flux agrees across every interior edge and across the periodic seam. The boundary pairing uses the consistent periodic one-dimensional mass matrix, with the opposite conormal signs on the two rims. This is essential: a product of the prescribed piecewise-linear trace and the continuous piecewise-linear flux is quadratic on an edge.

For each positive $\mu$, one sparse primal factorization supplies every marked trace and one distinct sparse flux factorization supplies every independent dual trace. Both fit the existing R894 forms:
$$
 U_\mu(v)=\int (\nabla v^TA\nabla v+\mu d v^2),\qquad
 L_\mu(q)=2\int_\partial f\,q\cdot n
 -\int\left(q^T A^{-1}q+\frac{(\operatorname{div}q)^2}{\mu d}\right),
 \quad d=\sqrt{\det G}.
$$
The complete primal coefficients and both flux components are retained. The common constant boundary load is included, in addition to the old nonconstant and opposite-constant modes. At zero mass its potential is exactly the constant one and requires no new Dirichlet solve.

The harmonic-product form uses the **retained** zero-mass potentials $C$, giving $C^TMC$. Only the zero-trace Poisson adjoints are new: $KZ=MC$ on the free vertices. Their boundary values are zero. A residual check reports whether the supplied old potentials really solve the same current stiffness form.

## Three metric covectors

The module returns weighted covectors $Q$ satisfying
$$
 \delta J=\sum_{\text{saved points}} Q^{ij}\delta G_{ij}.
$$
For physical tangents $T$, the corresponding Cartesian tangent covector is $2QT$. This lets the current actual spatial parameter transpose use the new objectives without differentiating a PDE solver through its internal factorization.

For a selected primal potential $v$, write $a=G^{-1}\nabla v$. Apart from the explicitly stored quadrature weight,
$$
 Q_U=d\left[\frac12\left(\nabla v^TG^{-1}\nabla v+\mu v^2\right)G^{-1}
             -aa^T\right].
$$
For a selected optimized flux $q$ and $j=\operatorname{div}q$, its lower-energy covector is
$$
 Q_L=\frac1d\left[-qq^T+
       \frac12\left(q^TGq+\frac{j^2}{\mu}\right)G^{-1}\right].
$$
The divergence term has a positive trace contribution after differentiating the negative complementary energy. It is not omitted.

For the harmonic product of a selected harmonic function $v$ with itself, let $z$ be its zero-trace Poisson adjoint. Put $a=G^{-1}\nabla v$ and $b=G^{-1}\nabla z$. The reused R890 adjoint gives
$$
 Q_M=d\left[\frac12\left(v^2-2\nabla v^TG^{-1}\nabla z\right)G^{-1}
                    +ab^T+ba^T\right].
$$
These formulas concern fixed marked traces and a fixed quadrature rule. A changing initial metric needs its own derivative, and a repeated generalized eigenvalue needs the full compressed derivative on its eigenspace. Neither is silently represented by a single chosen eigenvector.

## Completed numerical checks

Run 47519668879 uses analytic, nonconstant positive tensor fields on two periodic meshes. It does not evaluate or certify a physical surface. It checks a nonconformal variation of all three entries by centered finite differences at three step sizes, separately for the primal energy, the independent flux energy, and the harmonic-product form with recomputed harmonic functions.

| Radial / angular cells | Nodes | Best relative primal derivative error | Best relative dual derivative error | Best relative mass-adjoint error |
| --- | ---: | ---: | ---: | ---: |
| 6 / 24 | 168 | $2.66\,10^{-11}$ | $3.80\,10^{-11}$ | $2.18\,10^{-10}$ |
| 12 / 48 | 624 | $1.93\,10^{-10}$ | $9.52\,10^{-10}$ | $1.78\,10^{-9}$ |

The three positive masses are .25, 1 and 4. The minimum eigenvalues of the numerical upper-minus-lower matrices are respectively .00220627, .02998650 and .24964433 on the first mesh, and .000562114, .00754216 and .06565589 on the refined mesh. This checks the discrete conformity and boundary pairing with the positive rule. It is not a directed physical integration theorem.

A separate conformal perturbation changes the zero-mass energy by at most $1.49\,10^{-14}$ on these finite meshes, while the common-constant harmonic mass changes from 7.47699051554 to about 8.4748914. At mass one, the refined dual/primal comparison detects a numerical ratio 1.09977579624. This confirms that the implementation reads the information absent from the zero-mass form.

## Recovery and application boundary

[Run 47519668879](https://github.com/Rogerhu12/math-research-public/actions/runs/47519668879), job 145672952746, trigger 26df68cbfab1abddd4d6bb70b1f75fc6a3de77b0, attempt 1. Source blob **63662c40caaf75eeaaad4431c449f3604610afe4**:

[Retained-triangle implementation](../scripts/r939_read_positive_mass_and_harmonic_product_forms_on_retained_annular_triangles_with_actual_metric_stresses.py).

Scientific checks take 331,277,886 ns, total including imports 546,820,282 ns. Actual physical-surface reads are zero. Summary SHA-256 43ca98f3710c779a8bde384a73df1d90974c1c5465862bf51ea5c636d8b31fc5.

Artifact **15931974355**, 588,161 bytes, SHA-256 bcbfe0590b9070c94b14a88093dea9c415c365058c73683fc54a93036257d93b. It retains both harmonic/Poisson fields and all six independent primal/flux systems with their exact quadrature tensors.

The next application uses the new physical quadrature cache of the repaired five spindles. Its old zero-mass systems and physical optimization are restored, not rerun. The retained nine harmonic columns are augmented by the common constant, then the additional mass forms and adjoints are evaluated on precisely those same actual pointwise metrics. All resulting physical claims still need their own body identity, finite-grid receipt and continuous verification.
