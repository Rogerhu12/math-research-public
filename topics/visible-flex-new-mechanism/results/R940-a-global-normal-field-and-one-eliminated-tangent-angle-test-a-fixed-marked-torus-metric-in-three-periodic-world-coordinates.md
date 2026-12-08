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
