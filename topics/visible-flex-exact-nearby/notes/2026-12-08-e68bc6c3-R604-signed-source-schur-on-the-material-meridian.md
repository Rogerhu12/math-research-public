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

## Physical data at R596

The three physical load arrays use the common quadratic Bernstein coordinates of the R596 control. The joined body has SHA-256 <code>a20ea6cb1ea88c66492187d8f170fc36d12f0b8e1d5c388190afc4e68946d3ff</code>, the two cut rows <code>78d4a5b984a7ddfe68bd3ad0487a10b5e7579b45f0d849c76167a4d6a802ef26</code>, and the two gauge rows as a little-endian NumPy array <code>1ac1e1cc6101f81bb93dd230dcca0ea4779b89fd1e5893b6e90869b417d774bb</code>. They use the positive shooting convention and carry the two independent parameter loads in the body and the northern scale load at the cut. The three assemblies recover signed cancellation on the 47 low test orders, with the linear finite-element projection below \(1.197\,10^{-16}\) at each Bernstein coefficient. [Joined physical source](r508_physical_material_integral/material_terminal_unshifted_source_traces.py)

The [weighted error integration](r508_physical_material_integral/material_terminal_joined_source_budget.py) reads the 355 directed angular error integrals of the reference forcing. For element \(i\) write \(Q_{ij}=\int |r_j|^2d\tau\), where \(r_j\) is a weak cosine moment of the error itself. With \(m_0=1,m_{j>0}=1/2\) and \(W=(.05K_t+10^{-10},.05K_a+10^{-10},.05K_v+10^{-9})\), the squared dual bound is
\[
  \sum_{i,j}\frac{Q_{ij}}{m_j(W_{vi}+9j^2 W_{ai})}.
\]
The time widths are already in \(Q_{ij}\). Run 48017663530, job 147310595108, obtains a weighted dual norm below \(3.814910\,10^{-11}\) on the upper comparison and \(5.160925\,10^{-11}\) on the lower one. The three remaining retained errors, computed by adding their individual positive prices, are below \(8.286502\,10^{-17},4.169069\,10^{-18},8.319772\,10^{-17}\) in the ordinary material dual. The full zero-end source bounds in that dual are \(2.021587\,10^{-15},1.276904\,10^{-15},2.023105\,10^{-15}\). The derivative norm on each zero-end space therefore gains the factor \(J_h=\sqrt{1+(1+1062^2)(h/11)^2}\). With the R596 zero-end coercivity \(c>.09989\), the individual zero-end responses before retained-state feedback have \(H^1\) norm below \(J_{\max}^2\epsilon_Z/c\).

The same diagonal weight can serve both physical parameters and the additional source. If \(u\) is the combined two-parameter load and \(v\) the source, then \(\|u+v\|^2\le(17/16)\|u\|^2+17\|v\|^2\). Use this inequality in the retained weighted dual and again after allocating \(9/8\) of the radial graph to the field trace. For the remaining ordinary retained error reserve \(\mu_s\) in each comparison field and charge its square divided by \(\mu_s\) on the source. These charges apply to each Bernstein coefficient separately, with all three cross terms retained for the exactly encoded functional. This bounds errors in the signed reference forcing. The nonlinear source at R596 also contains the change from its known center and the reverse Taylor remainder on its remaining physical correction.

For an explicit trial \(z\) in the complete input space, put \(v=(z,0)\) and \(R_\sigma=(T-\sigma I)^{-1}\). There is a second source identity
\[
 \langle g_D-Tv,R_\sigma(g_D-Tv)\rangle
 =\langle g_D-\sigma v,R_\sigma(g_D-\sigma v)\rangle
   +\sigma\|z\|^2 .
\]
Indeed \(g_D-Tv=g_D-\sigma v-(T-\sigma I)v\), and both \(\langle g_D,v\rangle\) and \(\langle Tv,v\rangle\) vanish. The left side bounds \(\sigma\|J^{-1}g-z\|^2\). The right side can be evaluated by a joint source calculation using the original output load and the input Riesz functional of the explicit trial. The two scalar meridian problems receive the relative field loads \(g-\sigma z\) and \(g+\sigma z\) in the existing source convention. The two input parameter components keep their Euclidean pairing with \((16\delta\eta,\delta\kappa)\). Thus an ordered calculation can test a complete reconstructed physical response without identifying it with a linear combination of the comparison meridians.
