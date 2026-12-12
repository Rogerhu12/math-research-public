# R2501. A zeroth-order continuation test for the exact metric on a full material annulus

Use the orientation, coordinates and signed Gauss–Codazzi equations of R2510. With R2510's piecewise regularity and matching assumptions, let $g$ be one prescribed metric on $[a,b]\times S^1$, $k=\sqrt{-K_g\det g}>0$, $\ell=\log k$, and write $L,M,N$ for the second form entries in $x,q$. Set $u=(M+k)/N,\ v=(M-k)/N,\ h=u-v,\ s=(u+v)/2,\ p=uv$. The sign of $h$ may be negative. Write
$$
 A=(\Gamma^x_{xx}-\Gamma^q_{xq})s+\Gamma^q_{xx}-\Gamma^x_{xq}p,\qquad
 B=(\Gamma^x_{xq}-\Gamma^q_{qq})s+\Gamma^q_{xq}-\Gamma^x_{qq}p .
$$
With $D_z=\partial_x-z\partial_q$, the exact system becomes
$$
 D_vu=f=A-uB+\tfrac h2(\ell_x-u\ell_q),\qquad
 D_uv=g_1=A-vB-\tfrac h2(\ell_x-v\ell_q).
$$
Indeed $L/N=p,\ M/N=s,\ 2k/N=h$. In the first equation the term $-2kk_q/N$ from differentiating $L=(M^2-k^2)/N$ changes $-v k_q$ to $-u k_q$. The second equation follows with the opposite sign of $k$.

**Continuation depends only on bounds for the two slopes and their separation.** On each radial cell put $P=h u_q,\ Q=h v_q$. Direct differentiation gives
$$
 D_vP=\big((f-g_1)/h+f_u\big)P+f_vQ+h\,\partial_q f,\qquad
 D_uQ=(g_1)_uP+\big((f-g_1)/h+(g_1)_v\big)Q+h\,\partial_q g_1 .
$$
Here each partial derivative in $q$ holds $u,v$ fixed. For example $D_vh=f-g_1-hv_q$, cancelling the product $hu_qv_q$. If $u,v$ stay bounded and $|h|$ has a positive lower bound, this is a linear estimate for their first angular derivatives with bounded coefficients. Periodic characteristics and Gronwall bound them on the entire finite radial interval. The original equations then bound radial derivatives on each cell. Higher angular derivatives, when needed for smooth data, follow successively by differentiating the first-order equations. The top derivatives occur linearly, with already bounded lower derivatives. Local periodic characteristic solutions therefore continue to the far edge. At native knots $\ell_x$ can jump. Restart with the common $u,v$. Recover $N=2k/h,\ M=sN,\ L=pN$. Angular derivatives match. R2510's Gauss–Weingarten integration gives the periodic $C^2$ physical immersion from compatible incoming data. This argument requires piecewise bounded spatial derivatives of the displayed coefficients, including their explicit first angular derivatives.

**A computable error estimate.** Let $U,V$ be the slopes of a known native immersion with metric $g_n$, and let $f_n,g_{1n}$ be its sources. On a radial cell choose a tube $\max(|u-U|,|v-V|)\le r$ with $2r<\inf|U-V|$. Write $b_0$ for a uniform upper bound on
$$
 \max\{|f(U,V)-f_n(U,V)|,\ |g_1(U,V)-g_{1n}(U,V)|\}.
$$
For the target coefficients take the supremum over the tube and the material circle of
$$
 A_*=\max\{ f_u+|f_v+U_q|,\quad (g_1)_v+|(g_1)_u+V_q|\}.
$$
Then the upper right radial derivative of $e=\max(\|u-U\|_\infty,\|v-V\|_\infty)$ satisfies $D^+e\le A_*e+b_0$. To see this, the first equation for the difference is
$D_v(u-U)=f(u,v)-f_n(U,V)+(v-V)U_q$, and the second exchanges the two slopes. Apply the mean-value formula on the common straight segment and take the signed extremum on the periodic circle. At either extremum the transport term has zero angular derivative. The self coefficient keeps its sign. For a cell of width $d$, propagate
$$
 e_{\rm out}\le e^{A_*d}e_{\rm in}+b_0\,d\,\operatorname{exprel}(A_*d),\qquad
 \operatorname{exprel}(z)=(e^z-1)/z,\quad\operatorname{exprel}(0)=1.
$$
If both endpoint upper bounds lie strictly below $r$, the scalar comparison stays below $r$ throughout this cell. Iterate at every material join. All quantities for $g=g_0$ use the target and native Cartesian three-jets and the incoming error; Gaussian curvature of either actual immersion is obtained from its own second form. A successful strict chain gives **the complete prescribed metric $g_0$** on this annulus with its moving incoming curve. Sampling the chain offers a numerical diagnostic. A rigorous conclusion for a specific surface and time range requires outward bounds for every entry including time, angle and the one-sided radial derivatives.

On a planar mirror waist, let $\rho=\mathrm{length}_0/\mathrm{length}_t$ and let $\phi$ be the incoming arclength relabelling of R2510. Fix the vertical branch for the transverse vector $U_{\rm edge}$. Reflection gives $M_{\rm edge}=0$, and $N_{\rm edge}(q)=\rho\phi'(q)^2 N_t(\phi(q))$. The incoming scalar error relative to the native waist is therefore
$\sup_q |k_0(q)/N_{\rm edge}(q)-k_t(q)/N_t(q)|$. This uses the moving physical waist. The more general incoming curve construction of R2510 applies at any interior starting circle.

