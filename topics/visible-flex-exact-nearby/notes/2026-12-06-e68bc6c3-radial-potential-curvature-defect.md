# What the complete radial-potential residual does to the frame

This is an exact diagnostic for the current full bridge equation. It extends the algebra in [R1107, section 3](../../visible-flex-larger-amplitude/results/R1107-a-radial-elliptic-disk-solves-the-entire-rounded-cup-and-its-marked-spatial-return-is-one-boundary-function.md) to a trial with nonzero Gauss residual. Use the conformal metric and the complete polynomial residual from [the preceding note](2026-12-06-e68bc6c3-polynomial-radial-potential-residual.md). All displayed differential identities are on a smooth trial; the residual does not need to vanish.

Write $w=\sqrt W$, $u=w_\tau/w$, $k=-u_\tau$, and choose one **signed** support
$$
p=\epsilon\sqrt{2v-|\nabla_gv|^2},\qquad \epsilon\in\{1,-1\},\qquad p\ne0.
$$
Thus $p^2=D/W$. Define $b=(\nabla_g^2v-g)/p$, and $S=wb(U,U)$, $P=wb(U,V)$, $Q=wb(V,V)$ in the orthonormal material frame. The chosen sign of $p$ must match the choice of normal in the incoming data. Put
$$
R_G=SQ-P^2-k,\quad
R_P=P_\tau-S_\theta+uP,\quad
R_Q=Q_\tau-P_\theta-uS.
$$
With $\mathcal F=\det_g(\nabla_g^2v-g)-Kp^2$, the exact identities are
$$
R_G=\frac{W\mathcal F}{p^2},\qquad
R_Q=\frac{R_Gv_\tau}{wp},\qquad
R_P=-\frac{R_Gv_\theta}{wp}.                         \tag{1}
$$
To verify them, first differentiate $p^2$ to obtain $p_i=-b_{ij}v^j$, without using Gauss. The third-derivative commutator in R1107 gives
$$
p(\nabla_\tau b_{\theta\theta}-\nabla_\theta b_{\tau\theta})=R_Gv_\tau,
\qquad
p(\nabla_\tau b_{\theta\tau}-\nabla_\theta b_{\tau\tau})=-R_Gv_\theta.
$$
The two covariant differences on the left are $wR_Q$ and $wR_P$. The determinant identity supplies the first equality in (1).

## Period drift is a weighted Gauss error

For the attempted orthonormal frame equations
$$
U_\tau=SN,\quad V_\tau=PN,\quad N_\tau=-SU-PV,
$$
$$
U_\theta=uV+PN,\quad V_\theta=-uU+QN,\quad N_\theta=-PU-QV,
$$
the commutator is the infinitesimal rotation with frame components
$$
\rho=(R_Q,-R_P,R_G)
=\frac{R_G}{p}\left(\frac{v_\tau}{w},\frac{v_\theta}{w},p\right).
$$
The last vector has length $\sqrt{2v}$, so
$$
|\rho|=\frac{W|\mathcal F|\sqrt{2v}}{|p|^3}
=\frac{|E|\sqrt{2v}}{4W^{3/2}D^{3/2}}.              \tag{2}
$$
No spatial immersion is assumed in this formula: the vector is expressed in the abstract orthonormal frame. When the residual vanishes, reconstruction identifies it with $F-O$.

For periodic coefficient data on $[0,T]\times S^1$, suppose the initial angular frame connection has its genuine identity period. In a radial parallel-transport gauge, differentiating angular transport gives the conjugated curvature integral. Conjugation preserves the rotation-vector norm. The rotation-angle distance of the angular holonomy $H(T)$ from the identity therefore obeys
$$
\operatorname{dist}_{SO(3)}(H(T),\mathrm{Id})
\le\int_0^T\int_0^{2\pi}|\rho(\tau,\theta)|\,d\theta\,d\tau.       \tag{3}
$$
The same statement for a rectangular angular sector compares its two boundary transports. This is a necessary consistency diagnostic, not an inverse estimate for correcting a nonzero residual. The exact equation plus the actual incoming period gives all later periods; a trial's angular agreement on several sampled circles does not replace the equation.

There is a useful independent scalar check. Where $Q$ has one strict sign, put $q=\langle Q\rangle$, $I=q^2+u^2$, $A=q\langle P^2/Q\rangle$, $B=q\langle1/Q\rangle-1$. The same calculation as [R459](../results/R459-a-full-circle-curvature-budget-for-an-ordinary-reflecting-waist.md), now retaining (1), gives
$$
I'-2u(A+kB)
=2q\left\langle R_G\left(\frac uQ+\frac{v_\tau}{wp}\right)\right\rangle.       \tag{4}
$$
For inward normal and negative support the second summand in parentheses is $-v_\tau/(w|p|)$. This accounts for the sign in that implementation. In particular, making $\langle R_G\rangle=0$ does **not** by itself eliminate the budget defect; its angular weight is not constant.

## Eliminating the radial mean equation

For a prescribed complete trial $v(\tau,\theta)$ define
$$
\begin{aligned}
G&=v_\tau^2+v_\theta^2,\quad D=2vW-G,\\
L&=v_\tau(v_{\tau\tau}-v_{\theta\theta})+2v_\theta v_{\tau\theta},\\
M&=(v_{\tau\tau}-W)(v_{\theta\theta}-W)-v_{\tau\theta}^2.
\end{aligned}
$$
Both support signs give the exact identity
$$
SQ-P^2=\frac{M+uL-u^2G}{D}.
$$
Thus on a region with $W,D>0$ the scalar initial-value system
$$
W_\tau=2uW,\qquad
u_\tau=-\left\langle\frac{M+uL-u^2G}{D}\right\rangle             \tag{5}
$$
imposes the radial mean of Gauss exactly. The remaining equation is the whole nonconstant angular part of $(M+uL-u^2G)/D$, not a chosen finite head. Ordinary local ODE uniqueness applies on a strict positive $W,D$ neighborhood; continuation to the desired waist is an additional condition.

The genuine incoming $W_0,u_0$ remain fixed. One must also match the actual incoming $k_0$, equivalently the value of the average on the right of (5) at zero, or impose its full correct second jet. The terminal stationary condition remains $u(T)=0$. An ODE-generated $W$ is generally not polynomial: the finite polynomial quadrature rule of the preceding note must then be replaced by a justified approximation and remainder bound, or by a directly certified ODE/residual calculation. This elimination supplies more radial freedom than a small fixed polynomial ansatz. It supplies neither a global bridge nor the missing nonlinear correction theorem.
