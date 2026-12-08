# Physical forcing in the ordered material meridian comparisons

Let \(J:X\to Y\) be the actual augmented material derivative at the chosen field, with the material \(H^1\) spaces identified with their duals by the Riesz maps. Put \(T=\left(\begin{smallmatrix}0&J^*\\J&0\end{smallmatrix}\right)\) on \(X\oplus Y\). For an output source \(g\in Y\) put \(g_D=(0,g)\). Assume that the two ordered comparison endpoints have certified a physical shift \(\sigma>0\) at this field. Then
\[
 \|J^{-1}g\|^2
 \ \le\ \sigma^{-1}\langle g_D,(T-\sigma I)^{-1}g_D\rangle .
\]
Indeed the diagonal output block of that resolvent is \(\sigma(JJ^*-\sigma^2 I)^{-1}\). One can take a smaller positive shift if the comparison has only established the closed lower bound \(\sigma\).

Add a real coordinate \(t\) with cross term \(2t\langle g_D,x\rangle\) to \(T-\sigma I\). Keep its physical diagonal zero. Suppose an ordered lower form on \((x,t)\) has the same number of negative directions on the \(x\)-space as \(T-\sigma I\). Its source Schur value \(S_-\) then satisfies
\[
 S_-\le-\langle g_D,(T-\sigma I)^{-1}g_D\rangle,\qquad
 \|J^{-1}g\|^2\le -S_-/\sigma.
\]
To see the Schur order, move on the linear path from the lower form to the true bordered form. Its physical block stays invertible by the established comparison. Differentiating the eliminated quadratic form gives the derivative of the full quadratic form on the lifted stationary coordinate. This derivative is nonnegative. The fixed coercive positive and negative radial complements can equivalently be eliminated first.

For the existing two scalar material sweeps write \(x=(u+v)/\sqrt2,\ y=(u-v)/\sqrt2\), where \(u\) is the domain field and \(v\) the test field. A field source pairs with \(v\) and hence has opposite signs on \(x\) and \(y\), just like the two physical parameter columns. A scalar gauge source pairs directly with its matching gauge coordinate. Thus in the doubled terminal convention the extra source has sign \(+1\) in the relative signature \((+,+,-,-)\) of the two parameters and two gauges. Its two direct gauge cross entries are twice the given gauge outputs. After eliminating the comparison columns and four physical ports the doubled source Schur matrix is \(2S_-\).

The [material sweep](r508_physical_material_integral/material_terminal_envelope_inertia.py) now accepts any checked finite family of physical loads. On each of the 4119 elements it installs all seven material test shapes at once. It adds the southern and northern cut loads at their actual exterior nodes exactly once. Both field-to-source and source-to-source terms are propagated through every internal radial and angular elimination. The [matched input reader](r508_physical_material_integral/material_terminal_matched_endpoint.py) accepts signed binary64 arrays with sizes \((4119,7,355,k),(2,355,k),(2,k)\), their three SHA-256 digests and a common power-of-two normalization \(s\). The field and cut arrays use the weak cosine moments themselves. The final two rows are the polar centering and amplitude anchor outputs. The normalization of a physical Schur bound is restored by \(s^2\).

A continuous bound also needs the retained-source error, its true inhomogeneous zero-end load, and the two polar and gauge errors. For a retained dual error \(\epsilon_N\), reserve \(\mu\|v\|^2\) from the available field allowance and charge \(\epsilon_N^2/\mu\) on the physical source diagonal. On a coercive zero-end block \(G\) with trace coupling \(B\) and source \(q\), the exact loss on \((r,t)\) is \(\|G^{-1/2}(Br+tq)\|^2\). If parts of the \(9/8\) radial allowance were already assigned to the physical parameter rows, split the remaining load budget jointly among parameters and the new source, or use signed cross terms against their measured sources. Charging the new square alone after dropping \(2t\langle G^{-1}Br,q\rangle\) does not enclose this loss. Source errors that have only an \(H^1\)-dual bound can instead be propagated with the complete inverse at the same state.

For a load that is a Bernstein quadratic in the same real control, keep its three coefficients together. The source Schur form on these three new coordinates gives its value on that actual vector of Bernstein weights. This retains correlations between the source, the change in the field, the metric and the two gauge values. The formula gives an \(H^1\) response. Further derivative or analytic-strip estimates require a physical strong forcing enclosure and reconstruction of the actual meridional solution.

R604 supplies the full-space \(0\le j\le354\) shift at the R580 state. The matched R596 source uses its separate coefficient envelope and physical endpoint comparison. No specific R596 inverse or source-Schur value is asserted by this calculation alone.
