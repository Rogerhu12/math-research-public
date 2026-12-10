# Uniqueness from a complete simple turning circle

Fix the annular metric $w(t)^2(dt^2+d\theta^2)$. Suppose the boundary circle $t=t_0$ is a simple zero of $k=u'=-w^2K$, with $k>0$ on the adjacent negative leg. Consider a periodic reference zero-Gauss graph on that side with $q,\rho>0$, bounded first angular slopes of its curvature speeds in the $Y$ coordinate, and Lipschitz initial $c$. Within periodic $C^2$ zero-Gauss graphs, identical height and radial derivative on the *entire* circle uniquely determine the scalar throughout the connected negative band where the reference has these regular positive graphs. The root data give the same $c_0,d_0,z_0$, since the tangential second derivative and the mixed derivative there are derivatives of those Cauchy data. In particular the conclusion applies to the two ends of the explicit analytic middle solution. It does not assert determination by a proper subarc.

Here are the weak regularity details. Put $m_c=qc$ and $P=c^2-kd^2$, $d=1/q$. The exact conservation laws are
$$
 q_t+(qc)_\theta=uqP,\qquad (qc)_t+(qP)_\theta=-uqc .
$$
They hold distributionally for the physical $C^2$ scalar by the [frame and curvature identities](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md). Near the circle $q>0$ by continuity. In the normalized mass coordinate $Y_\theta=q/\bar q$ choose the origin on a continuous drift foot $\theta'=c$ from a common initial point. The conservation law for $q$ makes the integrated coordinate $C^1$ even for merely continuous curvatures. Its drift $\mathcal B=Y_t+cY_\theta$ has $\mathcal B(0)=0$, $\mathcal B_Y=u(P-\langle P\rangle)$, and $(\log\bar q)'=u\langle P\rangle$. The Jacobian is $J=\bar qd$. Differentiating $\theta_t+\mathcal B\theta_Y=c$ gives $J_t+(\mathcal BJ)_Y=c_Y$. In the second conservation law test in $Y$, or integrate on moving intervals. The transformed density and flux are $\bar q c$ and $\mathcal B\bar q c-kd$. Hence
$$
 D_{\mathcal B}d=c_Y/\bar q-uPd,\qquad D_{\mathcal B}c=kd_Y/\bar q-u(1+P)c .
$$
This derivation uses products of continuous fields with the $C^1$ coordinate and requires no chain rule for the unknown angular derivatives. On compact interior times $s_i=c\pm\sqrt k\,d$ therefore solve linear transport along the two Lipschitz angular velocities $\mathcal B\mp\sqrt k/\bar q$, with continuous source. The characteristic integral identity holds for continuous distributional solutions: change variables by the $C^1$ flow of this velocity (its $Y$ derivative is continuous) and integrate the resulting one-dimensional distributional equation.

Let $h=|t-t_0|$ increase into the negative side, $\sigma=dt/dh$. A speed foot moves only $O(h)$ in $Y$ from its launch. Its regular reaction is bounded. The exchange contribution to the increasing-$t$ equation is
$$
 A(s_\pm-s_\mp)=\pm[(\sqrt k)'+u\sqrt k]\,d .
$$
Since $k$ increases outwards sufficiently close to this simple root, the leading integral along the foot is $\pm\sqrt{k(t)}\,d_0(Y)+o(\sqrt{k(t)})$ by uniform continuity. The regular integrals are $O(h)$, and replacing the launch value $c_0$ at the foot by $c_0(Y)$ also costs $O(h)$. Consequently each solution has, uniformly on the circle,
$$
 s_\pm(t,Y)=c_0(Y)\pm\sqrt{k(t)}d_0(Y)+o(\sqrt{k(t)}) .
$$
The difference of the two speeds is $o(\sqrt k)$ at equal normalized coordinates. The difference of the two log normalizations is $O(h)$.

For positive outward times compare the two transport systems along the unknown characteristics. The reference first slopes are bounded. On the whole periodic circle the difference of the two drift primitives is bounded by a constant times the speed difference by the common choice of origin. The offsets $\pm\sqrt{k}/\bar q$ cost a bounded multiple of the difference of log normalizations. The cubic reaction and the normalization equation are locally Lipschitz in these two differences. The sole singular growth of their combined maximum norm $V$ is $2(\sigma A)_+$. Near the root this is at most $(d/dh)\log\sqrt k+|u|$. For any $0<\epsilon<h$ in this neighborhood it follows that
$$
 V(h)\le e^{C h}\sqrt{k(h)/k(\epsilon)}\,V(\epsilon).
$$
Taking $\epsilon\downarrow0$ gives $V(h)=0$. Usual comparison continues the equality over compact interior intervals; the regular endpoint limits agree. The physical maps obey the same drift equation with the same launch and the frame system reconstructs the same scalar. If positivity on the competing solution was assumed only locally at launch, equality with the positive reference rules out an earlier loss by continuity. Thus a construction fixing a whole regular positive receiver through its full Cauchy circle cannot put all its bending on the opposite negative band by adding a solution with zero data there.
