# R938. Two periodic curvature fields on the complete first bridge and the same marked closed shell

## The angular defect is an integral of two Codazzi residuals

Fix the R924 material $ds^2+D(s)^2d\phi^2$, $0\le s\le47/40$, and both full Enneper end germs. For each actual angle, integrate $X_s=T$ and $F_s=F[a]_\times$ from the left hard position and frame, with $F=[T,b,N]$, $a=(\omega,-k,0)$. Use two periodic fields controlling the principal value and its angle, as in [the Darboux boundary problem](R938-a-Darboux-boundary-problem-with-the-true-Gauss-curvature.md). The resulting $k,\omega,A$ obey $kA-\omega^2=K=-D''/D$ wherever the fields are defined. On the hard ends keep the true curvatures $(k,\omega,A)=p(\cos2\phi,-\sin2\phi,-\cos2\phi)$, $p=2/[a_i(1+r^2)^2]$. The positive principal eigenvector can therefore use the lift $t=-\phi$, with any periodic control added in the interior.

Write $c=(DA,-D\omega,D')$. If the angular frame were that of a true isometric surface we would have $F_\phi=F[c]_\times$. Define its **world-space** error by $e=\operatorname{ax}(F_\phi F^T)-Fc$, where $\operatorname{ax}([w]_\times)=w$. Also put $Z=X_\phi-Db$. Then
$$
 e_s=F\,C,\qquad Z_s=e\times T,\qquad
 C=\begin{pmatrix}\omega_\phi-DA_s+D'(k-A)\\-k_\phi+D\omega_s+2D'\omega\\-D''-D(kA-\omega^2)\end{pmatrix}.             \tag{1}
$$
In fact $\partial_s(F_\phi F^T)=F[a_\phi]_\times F^T$ by the frame equation, whereas $(Fc)_s=F(c_s+a\times c)$. Moreover $(Fc)\times T=D'b+D\omega N=(Db)_s$. The last component in (1) vanishes identically for the curvature parametrization. No division by the radial normal curvature occurs, including at an asymptotic tangent. For piecewise smooth continuous $D,D',k,\omega,A$ these integrated identities hold across the radial seams, using their one-sided derivatives in the open cells.

On the left hard germ $e=Z=0$, so on the entire bridge
$$
 |e(s,\phi)|\le\int_0^s |C(u,\phi)|\,du,\qquad
 |Z(s,\phi)|\le\int_0^s (s-u)|C(u,\phi)|\,du.                    \tag{2}
$$
This is a global sufficient error estimate for **the same spatial input**. If $|Z|/D\le\epsilon$, its normalized tangent matrix has columns $T,b+Z/D$, whence its relative Gram operator error is at most $2\epsilon+\epsilon^2$. The two radial position and frame equations already give unit meridian speed. If the two Codazzi residuals vanish and the right pose matches at each angle, a periodic full-bridge isometry results; right pose equality is an independent boundary condition. Equation (2) by itself provides no convexity, embedding or reach claim. The implemented cell residuals are samples and radial finite differences with separately recorded actual Gram entries.

## The right hard circle is physically installed even at a nonzero shooting residual

Let $X_L,F_L$ be the actual terminal position and frame obtained by forward shooting at a given angle. Let $P_1,F_1$ be the prescribed right hard pose and $Q=F_1F_L^T$. Near the right endpoint the shot and the prescribed patch have the same intrinsic equations and initial curvatures at their corresponding material points. Thus $P_1+Q(X-X_L)$ is the original hard patch throughout that open right collar. Choose a quintic scalar $w$ passing from zero on the left collar to one on the right collar, with two derivatives matching those constants. Put
$$
 \widetilde X=X+w\Delta,\qquad \Delta=P_1-X_L+(Q-I)(X-X_L).
$$
This construction is periodic. It keeps both prescribed Cartesian position, tangent and second-order material traces, including angular and radial-angular derivatives. On interior smooth cells its tangents are
$$
 \widetilde X_s=T+w'\Delta+w(Q-I)T,\qquad
 \widetilde X_\phi=Db+Z+w\Delta_\phi .
$$
Consequently if $\delta_1$ bounds $|w'\Delta+w(Q-I)T|$ and $\delta_2$ bounds $|Z+w\Delta_\phi|/D$ everywhere, the aligned world has relative Gram error at most $2u+u^2$, $u=\sqrt{\delta_1^2+\delta_2^2}$. This displays the separate costs of pose closure and field integrability. The pre-alignment shape determinant and shape bound cease to certify the altered surface; its actual first and second Cartesian derivatives determine both curvature and normal balls.

## One spatial input for the full measurements

The finite source integrates an entire period using two fields with six radial and three real angular modes each. These 36 coefficients replace the earlier first-shoulder basis. The finite family stores one Hermite representation in the radial material arclength and one periodic Fourier representation in angle. Both physical grids evaluate **the same** coefficients and their derivatives. At both exact end collars the evaluator takes the original Enneper function and all derivatives directly, including the endpoint coefficients of the adjacent polynomial. This removes the angular truncation error on the hard germs themselves. Outputs distinguish raw terminal pose, raw curvature equations, and the actual aligned and registered surface.

The cheap restricted search uses the resulting three Gram entries of the physical surface, its signed ordered normal contacts and its principal curvatures, together with the signed raw pose and integrated Codazzi residuals. The independent grid has different radial and angular marks. The entire 36-parameter vector and the full registered six traces are saved for its initial and proposed shapes. These are first-bridge proposals. To accept one as a closed-shell step the original two physical models must test both complete grids, with their original phase registration, stationary marks, mixed ordered pairs, opposing triangles and reference diameter. On that same shell a second search can also move the two remaining shoulders, both independent cone amplitudes, the insertion and original global coordinates. Its complete candidate is tested by the same four observations. Neither set of finite observations certifies all phases, all material labels or all global pairs.
