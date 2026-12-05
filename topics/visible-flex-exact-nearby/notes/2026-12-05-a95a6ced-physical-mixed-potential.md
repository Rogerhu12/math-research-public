# A physical mixed-curvature potential on the R395 disk

For the frozen seven-angle negative input \(H=.32,\ c=2/3-.0000993993685275221\), the [companion module](2026-12-05-a95a6ced-physical-mixed-potential.mjs) solves a finite angular and radial approximation to the positive problem with physical \(B\) prescribed. It returns the entire finite physical \(C\) row at the root. The following identities hold on genuine disks. The numerical case does not establish an infinite-dimensional positive solution or a static match.

Let \(y\) increase from the root toward the pole of the positive disk, with metric \(dy^2+a(y)^2d\theta^2\). Write \(v=a_y,\ b=v/a,\ d_0=\sqrt{1-v^2}/a,\ d=K/d_0^2\), and \(x=\int_0^y a^{-1}\,dy\). Use positive-frame entries \(A,C\) and let \(B\) be the **outward** mixed entry in the R393 convention. In the inward radial frame that entry is \(-B\). The function \(h\) with \(h_y=a\) has \(\nabla^2h=v g\), so the one-form \(II(\nabla h,\cdot)\) is closed by Codazzi. Equivalently \((-a^2B)_y=(aA)_\theta\). Thus the potential \(q\), up to an additive constant, satisfies
\[
 q_y=aA,\qquad q_\theta=-a^2 B.
\]
It is smooth at a regular pole because the radial vector field \(a\partial_y\) is smooth there. Positive determinant and \(C>0\) give
\[
 q_y=\frac{a^2K+q_\theta^2/a^2}{a C},\qquad
 (a C)_y=q_{\theta\theta}/a^2+bq_y .
\]
The rotational reference has \(C=d_0,\ B=0,\ q_{{\rm rot},y}=aK/d_0\). Introduce \(U=(q-q_{\rm rot})/a^2,\ V=C-d_0\). Since \(a_x=av\), direct substitution gives
\[
 \begin{split}
 U_x&=-2vU-dV+\mathcal R,\\
 V_x&=U_{\theta\theta}-v(d+1)V+v\mathcal R,\qquad
 \mathcal R={dV^2+U_\theta^2\over d_0+V}.
 \end{split}
\]
For example, \(q_y/a-K/d_0=(K+U_\theta^2)/(d_0+V)-K/d_0=-dV+\mathcal R\). The radial Codazzi equation then gives the second line. The boundary datum is \(U_\theta(0,\cdot)=-B(0,\cdot)\). If \(B=\sum b_n\sin n\theta\), prescribe \(U_n(0)=b_n/n\) for all nonconstant cosine modes. The independent output \(C=d_0+V\) still has to agree as a function with the same negative donor.

The R395 metric has a spherical polar neighborhood. In the pole limit \(v=-1,\ d=1\). For a positive frequency \(n\) the limiting homogeneous system has exponents \(2-n\) and \(2+n\); its bounded branch satisfies \(V_n=nU_n\). In particular \(n=2\) can have a constant regular mode. For a smooth pole, the limiting physical tensor is one fixed symmetric matrix in Cartesian coordinates. Consequently \(V\) has a mean and a possible second harmonic, while the limiting \(U_\theta\) is the polar shear with the same harmonic amplitude. If the mean of \(V\) is \(m\) and its harmonic amplitude is \(p\), the pole determinant gives \(p^2=m(2d_0+m)\). The quadratic expression \(\mathcal R\) consequently equals \(2m\) as an angular function there. Thus \(V_0=\mathcal R_0/2\), and the additive gauge regularizing \(U\) gives \(U_0=-\mathcal R_0/4\). The mean of \(U\) never feeds \(V\) or \(\mathcal R\); the code may normalize that mean at the root for convenience. The finite outer \(x\)-cut introduces a polar truncation error.

The module accepts uniformly spaced optical samples and any finite sine vector, with the orientation above. The default input has 48 harmonics \(n=2,4,\ldots,96\) of the frozen material mixed row from the negative \(1024\)-angle, \(900\)-radial-step diagnostic. The source contains all coefficients; the input data with the measured negative \(C\) were also saved as Git blob `9a1c587f6c1422b010f6576cce9bf71f8162c854`. The default follows the R395 radial prescription with the unmollified quintic steps, standard floating RK4 and a floating amplitude bisection, using the same frozen root radius and slope. It uses \(x\in[0,4.5]\), 750 radial cells, 108 positive response harmonics in addition to the mean, and 218 midpoint angles on the physical half-period. On each cell it applies implicit midpoint to the linear system with \(\mathcal R\) held fixed. A backward scalar elimination enforces the polar relation, then a forward pass imposes the actual prescribed root coefficients. The quadratic source is resampled with damping \(0.8\).

With all 48 input harmonics, the floating positive-root values are approximately \(C(0)=.589398,\ C(\pi/2)=.810669\); the corresponding 48-harmonic negative target gives about \(.593261,.805666\). The 19th source update has maximum sampled Fourier coefficient change below \(2\times10^{-11}\). Using only the first 20 input harmonics changes the first-axis return to about \(.59442\). In particular the sign of that apparent axis defect depends on the cutoff. The full returned cosine coefficients are exposed by the exported routine. The compact seam cannot be inferred from the two axis numbers.

At the simple root \(d\to0\) and \(U_\theta^2\) can remain nonzero. At a nonzero mixed datum the derivative of the quadratic source with respect to \(V\) contains \(-U_\theta^2/(d_0+V)^2\) there. The fixed finite iteration gives no frequency-independent bound on the Green map in this degenerating collar. Nor does the finite negative vector enclose the continuum data. A positive existence or sign certificate would need the appropriate full estimates and controlled data. The [R395](../results/R395-spherical-pole-positive-cap-with-complete-finite-budget.md) full geometric assertions continue to require true complete matching.


## A finite refinement and an exact energy identity

For the same 48 prescribed Fourier coefficients a separate native calculation used 1500 radial cells, optical cutoff \(5.4\), 160 positive response harmonics, 641 angular points and 23 damped passes. It returned \(C(0)=.58933804644,\ C(\pi/2)=.81067189726,\ \langle C\rangle=.71549297042\), with largest sampled source change \(4.56\times10^{-13}\). The largest individual coefficient among the added output frequencies beyond the default 108 positive harmonics was below \(4.92\times10^{-9}\), and their absolute sum was below \(2.31\times10^{-8}\). The first-axis change from the shorter mesh and cutoff is about \(5.95\times10^{-5}\). Both runs prescribe the same finite input, so this comparison does not enclose the omitted negative input frequencies.

For two **actual** positive disks on the same strictly positive metric, use the inward mixed components \(B_i=-B_i^{\rm out}\), \(u_i=B_i/C_i\), \(w=q_1-q_2\) and \(p=a(C_1-C_2)\). Write \(\delta A=A_1-A_2\), and likewise for the other entries. Then
\[
 w_y=a\delta A,\qquad w_\theta=a^2\delta B,\qquad
 p_y=w_{\theta\theta}/a^2+bw_y .
\]
The common positive determinant gives exactly
\[
 \delta A=(u_1+u_2)\delta B-
          \left(u_1u_2+\frac{K}{C_1C_2}\right)\delta C .
\]
Thus \((\delta B)^2-\delta A\,\delta C\)
is \(C_1C_2(u_1-u_2)^2+K(\delta C)^2/(C_1C_2)\). Indeed the first summand is the product \((\delta B-u_1\delta C)(\delta B-u_2\delta C)\). Integration by parts around the full material circle gives the nonlinear identity
\[
 \partial_y\left\{\int wp-\frac b2\int w^2\right\}
 =-a^2\int\left[C_1C_2(\delta u)^2+
                       \frac K{C_1C_2}(\delta C)^2\right]
   -\frac{b_y}{2}\int w^2 .
\]
Here \(b_y=-K-b^2\), so the last term on the right is nonnegative. To integrate through the pole, normalize the two additive constants to give \(w=0\) there; then \(w=O(r^2)\) in the distance \(r\) to that regular pole, \(p=O(r)\), while \(b=O(r^{-1})\). This justifies integrability and vanishing endpoint terms. The elliptic comparison for the primitives bounds \(|w|\) by the oscillation of its rim value in this gauge. The identity controls the nonlinear difference of the two physical shear ratios and the curvature-weighted angular curvature difference; it gives no unweighted root derivative norm by itself.
