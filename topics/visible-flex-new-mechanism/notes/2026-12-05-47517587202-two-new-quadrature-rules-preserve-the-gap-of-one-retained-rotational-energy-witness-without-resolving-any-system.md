# Two new quadrature rules preserve the gap of one retained rotational-energy witness

The numerical quarter-turn energy gap remains about 7.7% after two new integrations of the **same fixed potential and divergence-free flux**. This is further numerical evidence for the [previous boundary-energy test](2026-12-05-47516452311-three-nested-primal-and-dual-boundary-energy-tests-expose-the-fixed-initial-bridges-rotational-anisotropy.md); directed bounds on these integrals are still absent. It is not a certified continuous exclusion.

## Unchanged physical and variational input

Run 47517587202 restores the finest quarter-turn witness from 47516452311: 40,960 triangles, 20,736 vertices, the original 64-node periodic boundary definition, its selected coefficient vector, the primal potential, the periodic dual stream and its constant radial-flux period. The actual initial surface is still the area-shaped frame zero of 475127 with the original 475117 material labels.

The physical shape hash is 6187925e820d6ade93321ba047514f0ae24648645e8cfb43f3900de9b3579928; the material-map hash is 80b67b115f8e28f3b67fddcd4cd1daac24a054603d1dd0cb13793a299a5dadfc. The restored area-shape coefficient difference is zero.

Write \(A=\sqrt{\det G}\,G^{-1}\), \(q=(\psi_u+c,-\psi_x)\). The retained values being integrated are
\[
 U=\int \nabla v^TA\nabla v,\qquad
 L=2\int_{\partial}f_{\pi/2}q\cdot n-\int q^TA^{-1}q.
\]
With exact arithmetic and the prescribed traces, the primal/dual inequalities give
\[
 L\le {\cal D}_0(f_{\pi/2}),\qquad {\cal D}_0(f)\le U.
\]
The trial functions need not be exact PDE solutions. Their conformity, boundary values and the values of these fixed integrals are the relevant proof obligations.

The numerical boundary reset from the original coarse trace changes a primal nodal value by at most \(1.1102230246251565\,10^{-16}\). The recovered boundary pairing is 1.0769984997079654. Before changing the integration rule, the reconstructed upper/lower energies are .9999999999999457 and 1.0769984997079778, versus the saved .9999999999999996 and 1.0769984997079733. An eventual directed proof must also enclose the boundary arithmetic or define its exact binary boundary trace explicitly.

No primal or dual linear system is solved again. No physical step, area root, old meridian equation or prior physical optimization is repeated.

## Actual new integrations

Each triangle is integrated by a tensor Gauss rule of order four and then order six after a Duffy map from the unit square. Both passes reevaluate the actual surface first derivatives at every quadrature point. Every new position, tangent frame, first form and conductivity is retained.

For a \(2\) by \(2\) determinant-one conductivity, \(A^{-1}=\operatorname{adj}A\), and the adjugate is linear in its entries. Consequently the numerical dual integral is obtained from the adjugate of the same numerical mean conductivity; this is the mean of the pointwise inverses, not the ordinary inverse of a mean.

| Rule | New actual points | Primal upper trial \(U\) | Dual lower trial \(L\) | Numerical \(L/U\) |
| --- | ---: | ---: | ---: | ---: |
| Original retained rule | 0 | .9999999999999457 | 1.0769984997079778 | 1.076998499708 |
| Duffy order 4 | 655,360 | 1.000001038344318 | 1.0770024333191106 | 1.0770013150209146 |
| Duffy order 6 | 1,474,560 | 1.0000008976695778 | 1.0770025456104304 | 1.0770015788188778 |

From order four to six, \(U\) changes by \(-1.4067474030\,10^{-7}\) and \(L\) by \(1.1229131980\,10^{-7}\). Relative to the original retained integration, the order-six changes are \(8.9766963207\,10^{-7}\) and \(4.0459024526\,10^{-6}\).

These differences measure the observed stability of two specific numerical rules. They do not bound either rule's error or establish interval positivity between its points.

## Exact remaining certification target

For the reflection-preserving physical family in the earlier theorem, put
\[
 C=\frac{1+\varepsilon}{1-\varepsilon}.
\]
Its necessary rotational energy inequality is \(L\le CU\) if the actual initial metric is the fixed reference. If both time slices are merely within relative error \(\varepsilon\) of an unrestricted common reference metric, the necessary inequality is \(L\le C^2U\).

Suppose the saved order-six trial values receive directed errors \(e_U,e_L\ge0\), including physical coefficient, integration and arithmetic errors:
\[
 U_{\rm exact}\le U_6+e_U,\qquad L_{\rm exact}\ge L_6-e_L.
\]
At \(\varepsilon=10^{-6}\), a strict exclusion follows from the respective inequalities
\[
 e_L+C e_U < .07699964793705738
\]
or
\[
 e_L+C^2e_U < .076997647929262.
\]
The displayed right sides are numerical target margins; a final proof must round their evaluations in the appropriate directions too. This reduces the unresolved task to bounding two fixed integrals. It does not require resolving or improving the old PDE systems.

If the order-six ratio were already a certified continuous lower ratio, it would imply fixed-initial-reference error at least .037073432973828584 or unrestricted-common-reference error at least .01854309026637626. They remain **conditional values**.

The later same-point curvature audit found a genuine narrow bend in this old initial body. Changing that physical initial join changes the coefficient \(A\) and requires a new intrinsic comparison. Breaking the complete moving spatial reflections also changes the rotational test's hypothesis. The present data remain tied to their exact original physical input; they are not transferred to a repaired body or an asymmetric family.

## Execution receipt and recovery

[Run 47517587202](https://github.com/Rogerhu12/math-research-public/actions/runs/47517587202), job 145666469033, attempt 1, trigger 28e45298d82e76a5ee3f8dfe2d81d22b9d721230.

Entry blob dd1ec7f7498bd580decec45723e2398393cbf61a; configuration blob c1c77bd04273fd72f2c50e49a7239a5a485d4c11; configuration SHA-256 ef32c1bd338cd1d72e83e9496a2d5758ded5a4b8cd56bf6b81dd0c7423438740. Summary SHA-256 e7e93477b401e6dc0301fed1ce65d489425f09cbd9075aa43f8f3148e46399dd.

Actual new work: 260 first-jet evaluations comprising 2,129,920 points; zero primal systems, dual systems, physical steps or area roots. Scientific wall time is 256,134,127,096 ns; total including imports is 256,779,342,954 ns.

Artifact **15931668506**, 237,722,553 bytes, SHA-256 0d9c5806c5b9d6f77be5b4f642d19f4a1df2f2edef4ec4cd42058105edd7d652.

- Order-four source data: 80 files, 72,106,310 bytes.
- Order-six source data: 180 files, 161,193,665 bytes.
- fixed-integrals-rule-4.npz: 2,165,754 bytes, SHA-256 9e2441596c25c403190fca203adf7801f596ee6044bf4355d2d613a149c107dd.
- fixed-integrals-rule-6.npz: 2,163,926 bytes, SHA-256 89646dfb8cadf4a02a48a7dd13b2ca43aec4dd700147bd414a64e81d6f4c90e3.

Each integral file contains the numerical mean conductivity, fixed primal gradients, fixed dual flux, triangle areas, boundary definition and coefficient vector, triangulation, radial nodes, potential, stream and period. The source manifests retain every new field's exact byte count and SHA-256. Subsequent work can restore these data without paying for the same quadrature points again.
