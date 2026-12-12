# R2513. Exact Cauchy residuals relative to a moving physical second form, without a radial curvature derivative in the forcing

Fix the target $g=g_0$ on the annulus of R2505. Use a native time section $P_t$ with second form $(L_t,M_t,N_t)$ and $k_t^2=-K_t\det g_t$. Write $k^2=-K_g\det g$. Start at a closed material circle, for example $x=1.354$. The following three formulas permit an actual space-position reconstruction and an error test against $g$.

**Two arbitrary signed increments.** Take smooth $m,n$ with $N=N_t+n\ne0$, put $M=M_t+m$, and enforce the target Gauss equation by setting
$$
 \lambda=L-L_t=\frac{2M_tm+m^2-(k^2-k_t^2)-L_tn}{N_t+n}.
$$
Denote the algebraic Christoffel terms of the two Codazzi equations in R2510 by $S_M,S_N$, and evaluate superscripts $0,t$ using $(g,L,M,N)$ and the native data. The residuals are exactly
$$
 r_M=m_x-\lambda_q-(S_M^0-S_M^t),\qquad
 r_N=n_x-m_q-(S_N^0-S_N^t).
$$
This follows by subtracting the **true native Codazzi equations**. In particular no radial derivative of either Gaussian curvature, or of a native second form entry, is needed to compute the forcing. On setting $U=(M+k)/N,\ V=(M-k)/N$, the two signed slope residuals of R2501 are $(r_M-U r_N)/N,\ (r_M-V r_N)/N$, as one sees by substitution. Those expressions can be used both for a validated approximate solution and for the zero-increment reference. In the latter case the only curvature-difference derivative in the forcing is $\partial_q((k^2-k_t^2)/N_t)$. The $\ell_x$ of the fixed target still occurs in the slope stability coefficient.

At any shared radial edge one may switch between this reference and the native slopes of R2501. The triangle inequality charges exactly the supremum norm of the reference difference. For zero $m,n$ its pointwise value is $\lvert k-k_t\rvert/\lvert N_t\rvert$ for either branch. Independently valid upper bounds may be minimized at the edge before carrying them into the next cell.

**An explicit incoming periodic second form.** Write $\sigma=\sqrt{g_{qq}}$, $a=g_{xq}/\sigma$, $d=\sqrt{g_{xx}-a^2}$ on the starting circle. Rescale the native incoming curve by the length ratio $\rho$ and relabel it by native parameter $\phi(q)$ to meet the target arclength, as in R2510. Its native Frenet tangent, normal, binormal, curvature and torsion are $T,\nu,\beta,\kappa,\tau$, evaluated at $\phi(q)$. Let $k_g=(\langle P_{0x},P_{0qq}\rangle-a\sigma_q)/(d\sigma^2)$ be the signed intrinsic geodesic curvature in the transverse direction, set $\sin\theta=\rho k_g/\kappa$, and use the sign of $\cos\theta$ of the nearby native branch. Provided $|\sin\theta|<1$, the transverse vector is $aT+d\sin\theta\,\nu+d\cos\theta\,\beta$. The normal from the ordered material tangents is $\cos\theta\,\nu-\sin\theta\,\beta$. Differentiating in the Frenet frame gives
$$
 N_{\rm in}=\sigma^2\kappa\cos\theta/\rho,\qquad
 M_{\rm in}=d\theta_q+(\sigma/\rho)(a\kappa\cos\theta-d\tau).
$$
Thus the incoming form can be priced using only the native circular three-jet and the corresponding target edge data. In particular it depends on the moving physical curve even when the target is held fixed.

**Position and frame cost.** For the motion with that data let $B$ have orthonormal columns $Y_q/\sigma$, $(Y_x-aY_q/\sigma)/d$ and $n_Y$, where the last column is the normal for $(x,q)$. Its radial skew matrix $B^TB_x$ has lower triangular entries
$$
 d\,\Gamma^x_{xq}/\sigma,\qquad M/\sigma,\qquad (L-aM/\sigma)/d.
$$
These follow by taking normal and tangential components of the derivative of the first two columns. Write $\Omega,\Omega_t$ for the target and native skew matrices. The proper relative rotation $R=BB_t^T$ obeys $R_x=B(\Omega-\Omega_t)B_t^T$. Integrating the Euclidean norm of the three independent skew entries bounds the accumulated relative rotation angle. There is no exponential frame factor. The displacement then obeys
$$
 (Y-P_t)_x=(R-I)P_{t,x}+RB_t(a-a_t,\ d-d_t,\ 0)^T .
$$
Together with the scalar comparison in R2501 these identities separately quantify metric solvability, curvature, frame and world position. For a numerical construction one may evolve $r_M=r_N=0$ in the displayed increment equations, integrate $R-I$ and $Y-P_t$, and evaluate the actual resulting Cartesian metric independently.
