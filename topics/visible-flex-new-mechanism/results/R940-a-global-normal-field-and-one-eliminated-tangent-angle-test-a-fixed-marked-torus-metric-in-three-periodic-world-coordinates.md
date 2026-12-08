# Globally reconstructed frames for a fixed metric on a marked torus

Take a positively oriented regular marked torus in a periodic chart \(x,y\), initial frame \(b_1=F_x/|F_x|\), \(n=F_x\times F_y/|F_x\times F_y|\), \(b_2=n\times b_1\). These vectors give a single global moving frame. It can be changed by any smooth global field \(R:T^2\to SO(3)\) used in the construction. No directional projection chart for a normal has to stay nonzero. The material metric \(H\) has coframe \(\theta^1,\theta^2\) given by rows of the positive Cholesky factor transposed, that is \(\theta^a=L_{ia}dx^i\), \(LL^T=H\).

Define the unique intrinsic connection \(\alpha_H\) by \(d\theta^1=\alpha_H\wedge\theta^2,\ d\theta^2=-\alpha_H\wedge\theta^1\). Write \(\alpha=b_2\cdot db_1\) and \(m_a=n\cdot db_a\). Rotate the tangent frame within its plane by the material angle \(\phi\), obtaining \(e_1=\cos\phi\,b_1+\sin\phi\,b_2\), \(e_2=-\sin\phi\,b_1+\cos\phi\,b_2\), \(\alpha_e=\alpha+d\phi\), and rotated second forms \(m_a^e\). The \(\mathbb R^3\)-valued form \(A=\sum e_a\theta^a\) realizes \(H\) pointwise. In each connected spin homotopy class \(k\in\mathbb Z^2\), the exact equations for \(A\) to be the differential of globally single-valued periodic coordinates are

\[
 \alpha_H-\alpha=d\phi,\qquad
 m_1^e\wedge\theta^1+m_2^e\wedge\theta^2=0,\qquad
 \int_{T^2} A_x\,dx\,dy=\int_{T^2} A_y\,dx\,dy=0 .
\]

The first equation includes the two angular periods \(2\pi k_i\). Once the first two hold, \(A\) is closed, so its two coordinate means measure the two world periods. The resulting potential is unique up to translation. A nonzero world period cannot be removed by translation. On a regular continuous time branch the two winding integers are locally constant. The implementation selects the winding-zero branch relative to the displayed parent frame. For a general fixed sector first subtract \(2\pi k_i dx^i\), then restore the corresponding affine part of the angle. The argument concerns an immersion. Injectivity, rolling radius and both displacement tests are additional global conditions.

Solve a zero-mean scalar periodic Poisson problem to project \(\alpha_H-\alpha\) to exact forms. This leaves the material potential \(f\) and the angle constant \(\sigma\). In the formula for \(A\), its normal curl and the two world means depend linearly on \((\cos\sigma,\sin\sigma)\). The exact minimizer of the sum of the squared normal curl divided by the squared area density and of the two squared world means is the lowest eigenvector of their \(2\times2\) matrix of inner products. There is an overall sign choice and a degenerate eigenspace is possible. The projected material potential need not make the tangential residual vanish. The work computes that residual independently. In any actual globally periodic immersion reconstructed by this procedure all three displayed conditions must vanish. 

Under an infinitesimal ambient rotation \(\eta(x,y)\) of the preliminary frame,
\[
 \delta\alpha=n\cdot d\eta,\quad
 \delta f=-\Delta^{-1}\operatorname{div}(n\cdot d\eta),\quad
 \delta A=(\eta+\delta f\,n)\times A,\quad
 \delta m_a^e=(e_a\times n)\cdot(d\eta+\delta f\,dn).
\]
The last two formulas hold at fixed \(\sigma\). At a minimizing angle they differentiate the scalar merit by the envelope rule when the lowest eigenvalue is simple. With a repeated eigenvalue a chosen minimizing direction must be repriced after the finite rotation. The algorithm recomputes the minimizing angle for every trial. Finite updates use the actual pointwise \(SO(3)\) exponential and its exact first spatial derivative. The residual test uses an independently reevaluated physical field.

The spatial target used as a numerical guide has an explicit positive global definition. On a fixed periodic table evaluate the balanced 48-phase target of the parent. Fourier-interpolate the log of each Cholesky diagonal and the lower off-diagonal. Reconstruct its finite trigonometric Cholesky factor and differentiate the same coefficients. The resulting guide is held fixed during a solve. The final world corrections are assessed against the original 48-phase target, and the difference between both fields is independently recorded. A directional check of the earlier implicit-center derivative is carried alongside this construction. This makes any discrepancy in the guide visible at the point where it affects the physical result.

[Global frame and derivative code](../scripts/r940_eliminate_the_tangent_frame_angle_and_both_periods_of_a_fixed_torus_metric_from_real_surface_jets.py) · [Whole-state Cartesian and normal continuation](../scripts/r940_continue_the_returned_torus_by_eliminating_the_scalar_spin_and_both_world_periods_and_updating_its_physical_gauss_normal.py) 

## Physical run from the actual seventh update

Run 48042361269, job 147395054500, finished after 1830.27 s. Artifact 16162655089 has 20,746,783 bytes and SHA-256 ff34bb3f9745a3b1d35628236e76030b0b393e5e2bfd86e31fcc5bfdf658ee5f. The complete nonlinear seven-step inputs were replayed once. Sixty angular-normal problems supplied three accepted physical updates. The strongest frame-objective ratio was .528760168 and the largest pointwise frame Gram roundoff was 8.19e-12. The final centered frame derivative was −.409954229892 against the analytic −.409954229844.

The working log peak went .154152039 to .152428162. At 117 independent times the peak went **.156207821 to .156321258**, ordinary relative error .144618594 to .144715621, while RMS log fell .060791807 to .059201976. The worst registered point occurs at initial time and material coordinates (.18470992366412214,.7533389830508475). Thirty selected times already force unrestricted pointwise-center log error at least .144599052 on the audit grid. The 85 by 43 smooth guide had maximum relative log discrepancy .180843 from the separate fiber-center target. Its own material derivative converged under independent differencing, but the purported derivative of the latter separate center still differed up to .01193. These gauges have distinct numerical accuracy.

At 91 times and 155 by 63 material locations the resulting sampled initial diameter is 9.482772545, focal radius .948647076, ordinary candidate radii 1.143221815 and .949018124, opposite radius .949011178, marked half-change 2.880256917, and endpoint sampled diameter half-difference 1.285893236. There is .000369821 sampled geometric surplus. Full-time certified reach on the earlier rational movie applies to that earlier movie. All three actual updates, including the independent peak regression, are retained in the single artifact.
