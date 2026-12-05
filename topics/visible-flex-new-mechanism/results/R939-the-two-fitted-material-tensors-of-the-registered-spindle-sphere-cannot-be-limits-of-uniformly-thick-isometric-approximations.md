# The two fitted material tensors of the spindle sphere cannot be limits of uniformly thick isometric approximations

**Proved for two identified material metrics.** At the same interior material point both have Gaussian curvature smaller than $-88022$. Every exact $C^2$ isometric embedding of either has reach below $0.00338$. A sequence of immersions attaining relative Gram errors tending to zero for either fixed tensor cannot have a common reach lower bound of $0.00338$. The conclusion leaves the possibility of achieving a single prescribed positive error open. The Cartesian positions in the source artifact may be retained for a different choice of reference.

## The two exact representatives

The parameter files are in artifact 15920387732, SHA-256 `832ec05b3dfdc50b42b8ac0c6f3d43a19905568282a87e868b4aa3f7eabe0cc9`, from the [common-tensor experiment](../notes/2026-12-05-47490718962-a-single-three-component-tensor-fits-the-full-registered-movie-and-one-new-spatial-step-preserves-the-sampled-balls.md). The member `fitted_reference.npz` contains `original_radial`, `original_angular`, `original_cholesky`, `S`, `POLE`, `radial_knots`, `angular_count` and `coef`. The first metric is the pooled reference in [47489669550](../notes/2026-12-05-47489669550-restoring-the-true-polar-arclength-and-moving-both-arms-clears-the-sampled-normal-balls-on-three-whole-sphere-grids.md). On the material patch examined here the normalized polar radius is constant $S$ and the cutoff is one. For each stored radial row and component take the dyadic node values `original_cholesky[row,3,j,component]` as the values at the $101$ equally spaced angular knots $2\pi j/101$. Interpolate with the unique periodic cubic spline. Between two consecutive dyadic radial knots use the convex weights $1-w,w$, where $w=t^3(10-15t+6t^2)$ and $t$ is the fraction of the cell. This definition gives exact $C^2$ seam matching. If the three fields are $z_0,z_1,z_2$, let
$$
 L_0=\begin{pmatrix}e^{z_0}&0\\ S z_1 & S e^{z_2}\end{pmatrix},\qquad G_0=L_0L_0^T.
$$
The interval computation permits the whole scale range $1.005\pm0.000002$, including the stored scale. The material cutoff and the varying normalized radius in the rest of the sphere are those of the cited experiments. Changing them away from this open patch cannot alter its curvature.

The second metric is $G_1=L_0(I+V)L_0^T$ from 47490718962. Its three symmetric components use the dyadic `coef` array, the stored radial knots for the clamped cubic B-spline and the 12 equally spaced periodic angular cardinal cubics. The cap cutoff is also identically one throughout the test cells. All computations below use the exact spline definitions. They do not differentiate finite differences or identify separately rounded polynomial coefficients at a seam.

## Curvature on one open cell

For either metric write its lower triangular square root as $\bigl(\begin{smallmatrix}a&0\\ b&c\end{smallmatrix}\bigr)$. The orthonormal coframe $a\,ds+b\,du,c\,du$ has connection $U\,ds+V_1\,du$, where
$$
 U=(a_u-b_s)/c,\qquad V_1=(Ub-c_s)/a,\qquad K=((V_1)_s-U_u)/(ac).
$$
These follow by exterior differentiation of the coframe. For the second metric the three lower-triangular entries are $a_0h$, $b_0h+c_0v$, $c_0d$, where $h=\sqrt{1+V_{11}}$, $v=V_{12}/h$, and $d=\sqrt{1+V_{22}-v^2}$.

The saved polynomial coefficients also supply approximate angular nodal second derivatives $m_j$. For data $f_j$ and step $h_0=2\pi/101$, the exact derivatives solve the cyclic system $M_{j-1}+4M_j+M_{j+1}=6(f_{j-1}-2f_j+f_{j+1})/h_0^2$. Its inverse has infinity norm at most $1/2$, by comparing the largest component with its two neighbors. Thus an interval for the residual at every node supplies a rigorous enclosure for the true $M_j$. The cubic on the test cell follows directly from $f_j,f_{j+1},M_j,M_{j+1}$. The radial step and B-spline recurrence use interval arithmetic on all derivatives through order two.

| Radial cell and fraction | Angular cell, fraction 0.37 | Directed curvature of $G_0$ | Directed curvature of $G_1$ |
| --- | --- | --- | --- |
| 227, 0.80 | 96 | $-88188\pm0.556$ | $-88023\pm0.520$ |
| 173, 0.80 | 93 | $79391\pm0.802$ | $79391\pm0.802$ |
| 127, 0.80 | 93 | $-78201\pm0.656$ | $-78201\pm0.656$ |

The first point is approximately $(s,u)=(-0.685152640,5.995154139)$. The floating scan only selected the three cells. Each curvature interval was subsequently obtained by direct 140-bit ball arithmetic from the stored coefficients and the defining formulas.

## Exact embeddings and limits

For any exact $C^2$ embedding of reach at least $r$, both normal curvatures have absolute value at most $1/r$. The Gauss equation gives $|K|\le1/r^2$. Since $1/(0.00338)^2<88022$, the first row proves the asserted strict reach bound. In particular this is incompatible with the diameter-scaled target for these spindle bodies, whose initial diameter already exceeds seven on the saved physical vertices.

Here is the separate stability statement. On any closed smooth surface with Gaussian curvature at least $-1/r^2$, the area of a geodesic ball of radius $h$ is at most $2\pi r^2(\cosh(h/r)-1)$. Indeed the radial Jacobi density before its cut time is bounded by $r\sinh(u/r)$ by the scalar comparison inequality. Integrating the minimizing sectors proves the bound, including balls with cut points. For a $C^2$ immersed surface whose principal curvatures have absolute value at most $1/r$, approximate the immersion in $C^2$ by smooth immersions. Their principal curvature bounds and distances converge uniformly with an arbitrarily small increase to $1/r$. Ball inclusions and convergence of area densities give the same upper area estimate.

Suppose $(1-\epsilon_j)G\preceq I_j\preceq(1+\epsilon_j)G$ on the whole surface, where $\epsilon_j\longrightarrow0$ and $I_j$ are induced by embeddings of reach at least $r$. Then
$$
 (1-\epsilon_j)\,|B_G(p,h)|_G
 \le |B_{I_j}(p,\sqrt{1+\epsilon_j}\,h)|_{I_j}.
$$
Letting $j$ tend to infinity transfers the hyperbolic upper area bound to $G$. In the open smooth cell of the first row,
$$
 |B_G(p,h)|_G=\pi h^2-\pi K_G(p)h^4/12+o(h^4).
$$
Comparison with the fourth-order expansion of the upper bound requires $K_G(p)\ge-1/r^2$. Taking $r=0.00338$ gives a contradiction. This argument concerns the entire sequence at fixed $G$. It makes no estimate of the scale at which a particular one-part-per-million tolerance must fail.

## Support-center check on the actual position arrays

The same diagnostic read the 25 stored position and tangent arrays from the independent final layout. The maximum over $O\in\mathbb R^3$ of $\min_i (X_i-O)\cdot N_i$ was negative at each of the 25 separate times for either orientation. With the recorded orientation its computed values range from $-1.57887$ to $-2.07322$. With the other orientation the range is $-3.60545$ to $-4.24147$. This removes the common-center proof of thickness for these positions; the negative values do not assert a normal-ball intersection.

For the common-center question at all times together, one can check just four saved directions. Write the unnormalized oriented normals as $w_i$. Nonnegative cofactors $\alpha_i$ of the three by four matrix with columns $w_i$ give $\sum_i\alpha_iw_i=0$. Therefore every center has minimum support at most $\sum_i\alpha_i w_i\cdot X_i/\sum_i\alpha_i|w_i|$. The cross products, cofactors and dot products were formed over the exact dyadic data before enclosing the square roots. For the positive orientation the time-and-node pairs are $(4,4295),(24,908),(24,909),(24,10539)$ and the upper bound is below $-2.07425966$. For the negative orientation the pairs are $(6,4428),(24,724),(24,10724),(24,10777)$ and the upper bound is below $-4.24562730$. These strict bounds concern the saved dyadic jets.

Run 47491262328, job 145584297296, attempt 1, trigger `2c3966bf34856e9c207859fca7ba07b618eb5582`. The [code](../scripts/r939_verify_the_intrinsic_curvature_of_the_shared_full_tensor_and_test_for_a_common_radial_support_center_on_the_saved_spheres.py) is blob `ff8e00887f406296177b2adedbd4bf040bb06430`. The [configuration](../computations/registered-original-spindle-common-tensor-curvature-and-whole-family-support-center-20261205.json) has SHA-256 `e94522f2242bfd9e12ad3d51278e8c015a68af005426af62c9a5523248983481`. Output artifact 15920860487 is 5696 bytes with SHA-256 `27988d81557791b0d2d7b8e699beb5b4a8c3b5bc621c3b26e18326c5a8061f23`. Its 37412-byte summary has SHA-256 `e41ca3bdbc4bcbfa598121628e05dc809f6bd4198b5ec272f6813b5b8acce24a`. No physical frame or material fitting program was rerun.
