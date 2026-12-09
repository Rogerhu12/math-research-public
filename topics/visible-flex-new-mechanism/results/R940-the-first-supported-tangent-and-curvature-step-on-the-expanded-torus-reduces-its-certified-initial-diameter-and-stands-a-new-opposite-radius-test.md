# A physical tangent and curvature update on the expanded torus

The actual nonlinear half step at run 48246307709/J148105533529 reduced the 241-by-2,125 log peak from 0.14122841667 to 0.14089646715. The RMS increased from 0.04422327192 to 0.04487952783. At the old working radius 0.955 the largest sampled absolute focal factor fell from 1.00214614836 to 1.00058624932. The sampled ordered ordinary rolling factor stayed at 0.99982518294. The largest cross-center ratio $2r/|c_+-c_-|$ stayed at 1.00000434778. The maximum absolute curvature of the selected common target on the table is 0.785933086. The two physical first variations checked against centered differences had absolute errors below $4.0\,10^{-12}$.

The compact ambient map, including its similarity component, changes the actual initial surface. Its global Lipschitz bound for the perturbation is below 0.017335148. Directed endpoint accounting gives $D_0\le9.530285044$, $\delta_{\rm mat}\ge2.885781179$ and $\delta_E\ge1.151249961$. The material excess above $0.3D_0$ is greater than 0.02669566. These are continuous endpoint statements. The stored finite table also reveals its worst log site moved to phase 234 and material 776. Its strongest sampled focal position moved to phase 33 and material 1829. The construction and all coefficients are saved in artifact 16256667739 (71,587,872 bytes, SHA-256 b42a6fb6e71d66a0ff0809a6a7299ec6bb8b22f9fd4e15af17306986e216d28a).

## Radius normalized by the new initial diameter

The radius $r=0.9531$ exceeds the proved $D_0/10$. By linear scaling of the focal and ordinary factors, their finite-table maxima at this working radius are below one. The raw ratio between opposite ball centers can be extremely close to one even in a patch with comfortable radius margin. It must be recomputed.

For any two distinct points with chord $d=X_j-X_i$, compatible unit normals $n_i,n_j$, and $L=|d|^2$, put $a=|d\cdot(n_i+n_j)|$ and $b^2=|n_i-n_j|^2$. The reciprocal of the limiting radius for **both orders** of the opposite-center test is
$$k_{ij}=\frac{a+\sqrt{a^2+Lb^2}}{L}.$$
Indeed the two squared center distances minus $4r^2$ are $L\pm2r\,d\cdot(n_i+n_j)-r^2b^2$. Their joint nonnegativity is equivalent to $rk_{ij}\le1$. When $k_{ij}=0$ every finite radius passes this particular test. At a simple signed active pair the first variation satisfies
$$2(k_{ij}L-a)\,\delta k_{ij}=2k_{ij}\,\delta a+\delta b^2-k_{ij}^2\,\delta L.$$
If $a=0$, the two signed rows can be kept individually. At coincident material points the quotient is not used.

Two spatial trees at the enlarged test radius $r/\lambda$ isolate all pairs with $rk_{ij}>\lambda$ by opposite-center intersection. Counting nearby self-pairs cannot certify the full continuous surface. The finite implementation separately evaluates the returned active pairs with directed arithmetic from their original binary table jets. This scope leaves errors of the physical six-jet table and the continuous intervals between its rows to be controlled.

[Supported physical fields](R940-the-new-smooth-common-density-nearly-attains-the-fixed-table-optimum-and-the-next-tangent-stretch-can-leave-focal-curvature-stationary.md). [Normalized contact and physical update source](../scripts/r940_solve_for_supported_physical_torus_deformations_using_the_true_normalized_critical_radius_of_every_opposite_normal_pair.py).
