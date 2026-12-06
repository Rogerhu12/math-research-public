# R496. An invertible infinite-dimensional radial part of the full mixed Jacobi operator

Take the actual 2244-node degree-64 balanced R487 scalar with physical amplitude $-5.739030447708013\,10^{-8}$ and zero compact metric phase. Use its true continuous annular coefficients, the fixed real radial correction cutoff and the complete physical threefold angular sector, including its mean. There is a closed infinite-dimensional subspace on which its genuine weak Jacobi form is coercive through both physical turning circles. Its inverse from the dual of the meridional derivative norm to that norm is less than $62.94$. This construction eliminates every meridional component between a mode-dependent set of nodal values at every angular frequency. The remaining infinite nodal system retains the characteristic resonances.

Let $I=[0,T]$ be the finite material clock between the polar cuts. For each Fourier index $j\in\mathbb Z$ choose a partition of $I$ containing the cuts and any fixed interior matching or amplitude-anchor latitudes, with maximal width at most
$$
 h_j=(500+100|j|)^{-1}.
$$
Choose the same partition for $j$ and $-j$. For example equal subintervals on each side of the finitely many required latitudes suffice. Let $\mathcal Z$ consist of all $u\in H^1(I\times S^1)$ in the threefold symmetry class whose individual coefficient $u_j(t)$ vanishes at every node of that coefficient's own partition. Any fixed $u_j\in H^1(I)$ has a continuous representative, so the shared subspace is closed. It contains smooth interval-supported functions already for the constant angular mode, and contains all angular indices simultaneously.

In the material angle the frequency of $u_j$ is $3j$. Per-cell Dirichlet Poincaré and Parseval give
$$
 \|u_\theta\|\le \sup_j(3|j|h_j/\pi)\|u_\tau\|\le.01\|u_\tau\|,\qquad
 \|u\|\le \sup_j(h_j/\pi)\|u_\tau\|\le\|u_\tau\|/1500.
$$
These inequalities hold on the whole subspace and use no commutation of the Jacobi operator with individual Fourier projections. Thus $\|u_\tau\|$ is a complete norm on $\mathcal Z$. Complete the actual variable-coefficient principal square pointwise, writing $D=-\widetilde A_{ss}>0$, $b=\widetilde A_{s\theta}/\widetilde A_{ss}$ and $d=\widetilde A_{\theta\theta}-\widetilde A_{s\theta}^2/\widetilde A_{ss}$. The weak form of R476 on zero cut traces is
$$
 \mathcal E(u)=\int D|u_\tau+b u_\theta|^2-d|u_\theta|^2-V_c |u|^2 .
$$
At the specified scalar, the [continuous angular and radial certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-balanced-n64.md) gives $W>.6319375$, $W<7$, $-B_{\theta\theta}>.3886175$, $|B_{s\theta}|<1.140$, $|B_{ss}|<8.150$, $|B_{\theta\theta}|<7.524$ and $w<1.721$. The independent true meridian bounds give $|K|<9.55$, $|k|<9.512$. Substitution in $D=-B_{\theta\theta}/W^{3/2}$ and $b=-B_{s\theta}/B_{\theta\theta}$ yields $D>.0209833$, $|b|<2.934$. For $d$, the genuine convex combination involves $(B_{ss}-B_{s\theta}^2/B_{\theta\theta})/W^{3/2}$ and $K/(B_{\theta\theta}\sqrt W)$, giving $|d|<30.914$. Keeping the off-shell term $V_c=3w^2\det(B)W^{-5/2}-kW^{-3/2}$ gives $|V_c|<1772$. Therefore
$$
 \mathcal E(u)\ge[.0209833(1-.01\cdot2.934)^2-.0001\cdot30.914-1772/1500^2]\|u_\tau\|^2>.0158911\|u_\tau\|^2 .
$$
Boundedness of the full form and this coercivity give the claimed inverse on $\mathcal Z$ by the Hilbert-space representation theorem for coercive forms.

To identify its complement, interpolate each individual Fourier coefficient by continuous affine functions on its own partition. The derivative of the interpolant $Pu_j$ is the cell average of $u'_j$, an orthogonal projection. In particular $\|(Pu)_\tau\|\le\|u_\tau\|$ and $\|[(1-P)u]_\tau\|\le\|u_\tau\|$. Apply the two Poincaré estimates to $(1-P)u$. The triangle inequality for the derivative, angular and value triple now gives
$$
 \|Pu\|_{H^1}\le(1+\sqrt{.01^2+1500^{-2}})\|u\|_{H^1}<1.010023\|u\|_{H^1}.
$$
Thus $P$ is a bounded projection on the full Hilbert space, its kernel is precisely $\mathcal Z$, and its closed range carries the nodal norm $\|P u\|_{H^1}$. Given arbitrary data and remaining nodal unknowns, the unique bubble component is recovered by the exact inverse above. Substituting yields the exactly equivalent Schur problem on the nodal range. The cap graphs act only on the nodal unknowns because every coefficient's endpoint trace in $\mathcal Z$ is zero. The chosen interior point gauges also vanish on this subspace. The finite physical and multiplier forcing columns transform by the same bounded elimination. No invertibility of the remaining nodal Schur operator has been used.

There are $O(1+|j|)$ meridional nodes for the indicated example partition of each coefficient, and infinitely many coefficients remain. The result does not give a uniform inverse for every angular truncation of that system, a small-divisor estimate, or a full nonlinear zero. It can be applied with new constants on a different physical field once the changes in the true coefficients have been enclosed there.

[Directed all-mode price](../notes/2026-12-06-e68bc6c3-R487-low-schur-paired-operator-price.mjs) · [Meridian and full angular operator formulas](../notes/2026-12-06-e68bc6c3-R487-low-schur-far-tail.md)


### The complete turning bridge on the final physically refitted field

The same infinite-dimensional elimination holds on the whole intrinsic metric bridge of the 7232-node degree-96 final physically refitted trial, with zero nodal traces at its two ends. This includes both genuine curvature turning circles and the entire negative band between them. For this assertion the final [bridge strip certificate](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) pays $-B_{\theta\theta}>.35177188$, while $W>.63100457$ and $|W|<7.000933$. The two measured common-metric meridional Hessian differences add to less than $.000874194$, and the mixed differences to less than $.066390825$. Add the prescribed log-radius and slope changes at the old scalar. The true curvature difference obeys $|\delta k|<.02994$ by the [directed curvature-column enclosure](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column-receipt.json). Substitution yields $D>0.0189901$, $|b|<3.4296$, $|d|<34.2842$, $|V_c|<1794$. The same mode-dependent partitions now give $\mathcal E(u)>0.0134844\|u_\tau\|^2$ on the genuine all-mode radial subspace and inverse norm below $74.16$. The exterior polar regions are separate from this final-field bridge statement. [Directed price and input binding](../notes/2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.mjs) · [Receipt](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-bridge-radial-receipt.json)
