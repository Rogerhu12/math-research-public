# Odd Gauss supports move a closed sphere on its exact area and total mean-curvature level

Let \(X:S^2\to\mathbb R^3\) be a smooth embedded oriented sphere with outer normal \(N\). Write \(S=dN\) in the physical tangent plane and \(M=\tfrac12\int\operatorname{tr}S\,dA\). The outward unit sphere has \(S=I\). For a smooth function \(h\) on the round unit sphere, set
\[
 Q_h=\nabla^2h+hI,\qquad
 Y=X+h(N)N+\nabla h(N).
\]
In the statements about the enclosed body, assume \(Y\) is an embedding with the indicated normal outward. For the integral identities it suffices that its differential has positive determinant in the common oriented tangent planes. The explicit reciprocal-radius spheres in the accompanying calculation are smooth wherever their normal offsets are regular.

The differential of the degree-one homogeneous extension's gradient at \(N\), restricted to \(N^\perp\), is \(Q_h\). Thus
\[
 dY=dX+Q_h\,dN,\qquad dN\text{ is unchanged}.
\]
The signed area multiplier is \(\det(I+Q_hS)\). The curvature measure \(K\,dA\), including its sign, is preserved under this change at each material point. With the fixed normal field, \(\det(I+(Q_h+sI)S)\) gives the area multiplier of each further normal offset. If it stays positive for \(|s|<r\) and \(X\cdot N+h(N)+s>0\) throughout, radial projection of each offset is a positive local diffeomorphism of degree one. Its radius increases strictly in \(s\) at fixed radial direction. This proves the global normal tube on that candidate.

Every continuous function \(f\) has \(\int f(N)K\,dA=\int_{S^2}f\,d\sigma\), by the signed degree one of the Gauss map. Expand the determinant along \(\lambda h\). Its linear coefficient integrated over the surface equals \(\int h(N)\operatorname{tr}S\,dA\), by the first variation of area with normal speed \(h(N)\) on a closed surface. Its quadratic coefficient is \(\int_{S^2}\det Q_h\,d\sigma\). On the unit sphere integration by parts and the integrated Bochner identity give \(\int\det(\nabla^2 h)=\tfrac12\int|\nabla h|^2\), hence
\[
 A(Y)-A(X)=\int h(N)\operatorname{tr}S\,dA+
             \int_{S^2}\left(h^2-\tfrac12|\nabla h|^2\right)d\sigma.
\]
Apply this identity to \(h+s\) and differentiate in the constant \(s\). The resulting linear coefficient in \(s\) gives \(M(Y)-M(X)=\int_{S^2}h\,d\sigma\).

Choose finitely many real round-sphere harmonics \(e_j\) orthonormal in ordinary spherical area, with degrees \(\ell_j\ge2\). For \(h=\sum h_j e_j\), define
\[
 q_j=\ell_j(\ell_j+1)/2-1,\quad b_j=\int e_j(N)\operatorname{tr}S\,dA,\quad
 c_j=b_j/(2\sqrt{q_j}),\quad z_j=\sqrt{q_j}\,h_j .
\]
The total mean curvature is unchanged, and the exact area difference is \(2c\cdot z-|z|^2\). All solutions of the area equation are \(z=(I-O)c\) with \(O\) orthogonal. For every unrestricted real vector \(v\), the following smooth choice at every time includes the case \(c=0\):
\[
 d=\frac{v}{1+|c|^2},\quad J=d c^T-c d^T,\quad e=|c|^2|d|^2-(c\cdot d)^2,\qquad
 z=\frac{2(e c-Jc)}{1+e}.
\]
Indeed \(J^2c=-ec\), and \(z=(I-(I-J)^{-1}(I+J))c\). At \(v=0\), \(c\ne0\), its derivative has range all of \(c^\perp\), the tangent to the exact area level. If \(c=0\), the level in these strictly higher harmonics consists only of \(h=0\).

When every harmonic is odd, all directional widths are unchanged. For each direction \(w\), the support maximum of either embedded body is attained at a point with outer normal \(w\). The two surfaces have exactly the same material fibers of \(N\). At every point of the fiber \(N=w\), \(w\cdot(Y-X)=h(w)\). Taking the two maxima gives an exact support shift \(h(w)\), even when a fiber includes several maximizers. The support shifts at \(w,-w\) cancel. In particular the full Euclidean diameter of that time section is preserved. Marked material displacements must still be recomputed. The pointwise preservation of the signed Gauss map also explains why changes of the underlying reciprocal surface are permitted in the same physical update.

For a reciprocal sphere \(X_0=n/u(n)\) followed by the existing exact scale \(a>0\) and constant parallel \(d_0\), put \(s=u^2+|\nabla u|^2\), \(B=\nabla^2u+uI\) and \(T=\operatorname{tr}B-\nabla u^TB\nabla u/s\). The same harmonic moments are
\[
 b_j=a\int_{S^2}e_j(N)\frac{T}{u^2}\,d\sigma,
 \qquad N=(un+\nabla u)/\sqrt{s}.
\]
The parallel contributes \(2d_0\int e_j(N)K\,dA=0\). This expression fixes the mathematical \(c(t)\) by exact integration whenever the underlying physical world is specified. Numerical quadrature and sampled focal tests have their own errors. The companion computation varies the underlying reciprocal profiles together with these exact-level degrees of freedom on the [six-step spherical family](R940-a-smooth-positive-comparison-tensor-approximates-the-optimal-log-strain-on-every-material-fiber-with-a-relative-bound.md#further-physical-changes-with-all-fifth--and-sixth-degree-material-harmonics).

For arbitrary smooth zero-mean support basis functions \(f_i\), replace the diagonal \(q_j\) by the quadratic form
\[
 C_{ij}=\int_{S^2}\left(\tfrac12\nabla f_i\cdot\nabla f_j-f_i f_j\right)d\sigma .
\]
It is positive definite on any such finite span containing no nonzero restriction of a linear ambient function. This follows from the round spherical spectrum: only degree one has zero cost on the mean-zero subspace. Changing basis to whiten \(C\) gives exactly the area sphere above. For a physical seam whose normals lie on the equator, a zero-mean span of \(f_i(n)=n_z^4 g_i(n)\) has its support vectors \(f_iN+\nabla f_i\) and their first two spherical derivatives zero there. Every material position and both spatial derivatives along that seam therefore agree with the original ones. Mirror symmetries can be imposed on the basis. For a centrally symmetric original world the odd coefficients \(b_j\) vanish, so the mean-zero odd area level contains only zero. A mirror-invariant even subspace can have nonzero \(b\); the full width identity above requires oddness.

## Two endpoint displacement witnesses survive a finite-dimensional physical change

Fix the material registration and finitely many marks. Write \(x_i,y_i\in\mathbb R^3\) for their initial and final positions. For the time being fix the initial endpoint. Choose a nonnegative weight vector \(w\) of sum one. Subtract the respective \(w\)-means to obtain \(a_i=x_i-\bar x,\ b_i=y_i-\bar y\). If the change of the final marked positions is linear in coefficients \(h\), write \(d_i=D_i h-\sum_j w_jD_jh\) for the centered change. Impose the ten linear scalar constraints
\[
 \sum_i w_i a_i d_i^T=0,\qquad
 \sum_i w_i b_i\cdot d_i=0 .
\]
For every \(R\in O(3)\), including all optimal rotations in the case of ties, exact minimization over the translation gives
\[
\begin{split}
 \min_p\sum_iw_i|y_i+D_i h-Rx_i-p|^2
 &=\sum_i w_i|b_i-Ra_i+d_i|^2\\
 &=\min_p\sum_iw_i|y_i-Rx_i-p|^2+\sum_iw_i|d_i|^2 .
\end{split}
\]
The first constraint kills the cross term for every \(R\), and the second kills the remaining cross term. The same identity holds after minimizing over either connected component of \(O(3)\). Since a maximum dominates a weighted root mean square, an existing weighted displacement lower bound survives. Different positive weights may be used for the two determinant signs. Together they give at most twenty homogeneous rows. The proof allows weights of zero, repeated marks and rank-deficient cross covariance.

For the support deformation above, \(D_i h=h(N_i)N_i+\nabla h(N_i)\) is linear at each fixed final point. In the whitened area coordinates \(z\), let \(P\) be the orthogonal projection onto the joint nullspace of these rows. The restricted area level has equation \(2(Pc)\cdot z=|z|^2\). If \(Pc\ne0\), one may rotate \(Pc\) within this nullspace and use \(z=Pc-O(Pc)\). If \(Pc=0\), only \(z=0\) survives the area condition. Orders \(3,5,7\) supply \(7+11+15=33\) independent odd harmonics, hence leave at least thirteen linear dimensions before the area condition. Nonzero motion on the restricted area sphere also needs \(Pc\ne0\). One can use the same projector throughout the time interval, with the rotation equal to the identity at the initial time. Strict embedding, outward orientation, tube bounds and the complete metric error for the changed time interval require their own verification. Oddness preserves each diameter under the embedding hypothesis above, including a strict difference of diameters used as an unmarked witness.

### A physical test before imposing the endpoint rows

Starting from the six accepted degree-five and degree-six material updates, twenty reciprocal-profile coefficients and ninety odd normal-support controls were varied about the recomputed physical section. Seven accepted steps reduced the working maximum absolute log strain from \(0.25390169\) to \(0.25023018\). On the independent 65-clock mesh the same fixed comparison tensor gave \(0.25864015\) at the parent and \(0.26852352\) at the new endpoint of the search. The independent price increased. The final sampled initial diameter was \(7.10963439\), and the two weighted displacements were \(2.13405525,\ 2.61280785\). An independent centered difference through a nonzero support field checked both angular world derivatives to \(7.86\,10^{-9}\). At five physical clocks the high-order quadrature of the actual changed surface and its own underlying section differed in area by at most \(4.42\,10^{-8}\) and in total mean curvature by at most \(4.62\,10^{-13}\). These last numbers measure quadrature of the exact smooth formulas. The run used five time profiles and unprotected endpoints. Independent clock and angular extrema must participate in the next physical descent.

The returned coefficients and trial history are in `actual-reciprocal-sphere-with-an-area-level-gauss-support.npz`, artifact 16584102650 of run 48900968139, ZIP SHA-256 `9915a8178883208c9534c931a269491c5fea291b85a559636c62ce58e72b3979`. The source is [the reciprocal and odd-support physical solver](../scripts/r940_move_the_physical_sixth_degree_sphere_on_an_exact_gauss_support_area_level_and_reprice_the_entire_material_metric.py).

### Both endpoints may change simultaneously

Let \(a_i,b_i\) again be centered positions and \(d_i,e_i\) the centered changes of the initial and terminal positions. For each witness weight \(w\) impose
\[
 \sum_iw_i(a_i e_i^T+d_i b_i^T)=0,\qquad
 \sum_iw_i(a_i\cdot d_i+b_i\cdot e_i)=0.
\]
These are ten homogeneous linear conditions on the two endpoint changes together. For every \(R\in O(3)\) the new centered squared displacement differs from the old one by exactly \(\sum_iw_i|e_i-Rd_i|^2\ge0\). This follows by expanding the square before taking any minimum. Hence both signed displacement lower bounds survive simultaneous physical endpoint motion. The 33+33 endpoint harmonics retain at least 46 linear dimensions after the two full ten-row weight systems. A convenient smaller admissible product space imposes the earlier one-end conditions separately on \(d\) and \(e\). In that product subspace, the two separate area identities can each be met by their own projected rotation. The initial diameter stays fixed under its own odd support if the new physical movie remains outward embedded.

On the six-step reciprocal sphere, the numerical singular-value decomposition of the original 20-row terminal system on 33 odd harmonics gave rank 20. The smallest singular value of the row-normalized system was \(4.3553\,10^{-7}\). Its numerical 13-dimensional nullspace had absolute unscaled row residual below \(2.78\,10^{-16}\). The projected area centers had norms between \(0.60591\) and \(1.41698\) over 65 clocks. A nonzero terminal update with whitened support norm \(0.2732931\) increased the two weighted squared displacements by \(8.06178\,10^{-6}\) and \(0.0065789820\). This check concerns the marks and the area level. For the smaller shape step accepted on all 65 clocks and 3,204 angular sites the peak decreased from \(0.25864015030\) to \(0.25864000847\), where it was attained at the frozen initial endpoint. The accepted one-sided support, singular vectors, and both weight-system tests are in run 48902432375, artifact 16584369764, ZIP SHA-256 `52087748ce262a6c642f1c0e6fe2d6bc0f3dca51f455ea45ba74f9e4207d5068`. The fresh-clock diagnostic stopped when a local variable shadowed its quadrature weights. The repaired bilateral evaluator restores the accepted member for the three-way independent comparison.

Six bilateral physical steps, starting from the saved one-sided update, then reduced the 65-clock two-bank peak from \(0.25864000847\) to \(0.25738104839\). The two endpoint nullspaces each had dimension 13, with an additional 33 free interior components. An independent directional check of the rank-two Cayley derivative differed by \(1.17\,10^{-11}\). The largest marked coordinate changes were \(0.00109059\) initially and \(0.00444502\) terminally. Both saved signed displacement bounds survived the actual recomputation. On an independent rotated mesh and 97 clocks, the three peaks for the original sphere, saved one-sided change and bilateral change were \(0.26040982,\ 0.26040982,\ 0.25970799\), respectively. Their minimum sampled focal/support margins at radius \(0.709976457\) were \(0.0090560,\ 0.0089502,\ 0.0119969\). These are finite checks; the full spatial and temporal tube enclosure of the older reciprocal sphere does not transfer to the changed support without a new estimate. Both endpoint projections and the accepted physical controls are in run 48903512262, artifact 16585336601, ZIP SHA-256 `d4d5e913407cb9b014961393100cfc1e906b2260d3790a540ee2dc8e6162bf9e`. [Bilateral physical solver](../scripts/r940_move_both_marked_ends_of_the_reciprocal_sphere_without_decreasing_either_signed_witness.py).
