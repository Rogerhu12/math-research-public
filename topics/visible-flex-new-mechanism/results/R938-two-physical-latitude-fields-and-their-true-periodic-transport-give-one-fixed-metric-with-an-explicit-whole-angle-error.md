# Two physical latitude fields determine a periodic orthogonal material chart and one common metric

Let \(X(q,\phi)\) be one actual immersed annulus, periodic in \(\phi\) with period \(2\pi\), on a compact interval \(q_0\le q\le q_1\). Its boundary curves are the true physical boundaries of this annulus. Put
\[
 E=|X_q|^2,\qquad F=X_q\cdot X_\phi,\qquad G=|X_\phi|^2,\qquad
 W=X_q-\frac FG X_\phi,\qquad A=|W|>0,
\]
and
\[
 v_0=-F/G,\qquad B=-\,\frac{W\cdot X_{\phi\phi}}G.
\]
Assume \(G>0\). These quantities use one position and its actual derivatives. Separately interpolated vector arrays need a common differentiable position before the assertions below apply.

For the coordinate regularity, assume \(X\) is \(C^2\) and the chosen angular velocity is \(C^2\), including its periodic seam. A \(C^3\) position is a sufficient condition for \(v_0\) to have this regularity. The stated angular regularity may instead be checked directly on a piecewise radial construction. It does not follow from an arbitrary \(C^2\) position alone.

## Exact transport and its complete first form

Start with the given positively oriented material label on the first hard circle, written as an increasing lift \(\Phi_0(u)\). Suppose its true speed is the constant \(P_0>0\):
\[
 \sqrt{G(q_0,\Phi_0(u))}\,\Phi_0'(u)=P_0,\qquad
 \Phi_0(u+2\pi)=\Phi_0(u)+2\pi.
\]
Define the actual characteristic flow by
\[
 \partial_q\Phi(q,u)=v_0(q,\Phi(q,u)),\qquad
 \Phi(q_0,u)=\Phi_0(u).
\]
A periodic velocity on the compact cylinder has a unique full-interval flow. Moreover
\[
 \Phi_u(q,u)=\Phi_0'(u)
 \exp\!\left(\int_{q_0}^{q}(v_0)_\phi(t,\Phi(t,u))\,dt\right)>0.
\]
Uniqueness gives the same degree-one lift at every \(q\). Thus this is a genuine global periodic material chart, with no independent angular fitting at later radii.

Set \(Y(q,u)=X(q,\Phi(q,u))\) and \(h=\sqrt{G(q,\Phi)}\,\Phi_u\). The chain rule gives
\[
 Y_q=W(q,\Phi),\qquad Y_u=X_\phi(q,\Phi)\Phi_u,
 \qquad Y^*e=A(q,\Phi)^2\,dq^2+h(q,u)^2\,du^2.                 \tag{1}
\]
In particular the mixed entry vanishes exactly for this unmodified flow.

Its angular speed obeys
\[
 \partial_q\log h=B(q,\Phi(q,u)).                            \tag{2}
\]
Indeed the left side is
\[
 \frac{G_q+v_0G_\phi}{2G}+(v_0)_\phi
 =-\frac{X_q\cdot X_{\phi\phi}}G
   +\frac{F(X_\phi\cdot X_{\phi\phi})}{G^2}=B.
\]
Consequently \(A=a(q)\) and \(B=b(q)\), independent of the physical longitude, are sufficient for one exactly rotational induced metric. They are also necessary for rotationality of (1). The corresponding positive radius is
\[
 p(q)=P_0\exp\!\left(\int_{q_0}^{q}b(t)\,dt\right),\qquad
 g=a(q)^2\,dq^2+p(q)^2\,du^2.                                \tag{3}
\]
For a sufficiently differentiable exact pair its curvature is
\[
 K_g=-\frac{b'(q)+b(q)^2-[a'(q)/a(q)]b(q)}{a(q)^2}.
\]
The \(A,B\) equations constrain the actual shape and its family of physical latitude curves. Existence of the angular flow alone does not make either field independent of angle.

## A quantitative whole-angle bound on a fixed reference

Choose once the positive radial function \(a\), the radial function \(b\), and \(P_0\), and use (3) as the single reference. Suppose the following bounds hold for every actual characteristic and every \(q\):
\[
 \left|\log\frac{A(q,\Phi(q,u))}{a(q)}\right|\le\eta_A,
 \qquad
 \left|\int_{q_0}^{q}[B(t,\Phi(t,u))-b(t)]\,dt\right|\le\eta_B.
\]
By (2), \(|\log(h/p)|\le\eta_B\). The two eigenvalues of the relative Gram matrix in the \(g\)-orthonormal frame lie in
\[
 [e^{-2\eta},e^{2\eta}],\qquad \eta=\max(\eta_A,\eta_B).
\]
Therefore
\[
 \left\|g^{-1/2}(Y^*e-g)g^{-1/2}\right\|_{\mathrm{op}}
 \le e^{2\eta}-1.                                           \tag{4}
\]
For example the sufficient threshold is
\(\eta\le\tfrac12\log(1+10^{-6})\).
A pointwise enclosure \(|B(q,\phi)-b(q)|\le\beta(q)\) gives the direct bound
\(\eta_B\le\int_{q_0}^{q_1}\beta(q)\,dq\), without assuming cancellation along a trajectory. A tighter signed accumulated enclosure can be used when available.

All these are continuum bounds; finite angular reads are only measured residuals. Once a candidate is selected, \(a,b,P_0\), the physical position definition and the material-flow definition stay fixed during numerical refinement. Refitting any of them defines a new candidate, not a refinement of the old reference.

## A cutoff or a different periodic velocity has an explicit shear cost

Let \(v\) be another actual \(C^2\) periodic velocity with the same initial registration. Keep its true flow and put
\[
 d=v+F/G,\qquad \sigma=\sqrt G\,d,\qquad
 C_v=\frac{G_q+vG_\phi}{2G}+v_\phi
     =B+\frac{\partial_\phi(\sqrt G\,d)}{\sqrt G}.
\]
Now the exact identities are
\[
 Y_q=W+dX_\phi,\quad
 Y^*e=(A^2+\sigma^2)dq^2+2\sigma h\,dq\,du+h^2du^2,\quad
 \partial_q\log h=C_v.                                     \tag{5}
\]
Here \(\sigma\) and the other physical fields are evaluated at \((q,\Phi)\). If the velocity is tapered to preserve an end chart, neither the shear nor the extra term in \(C_v\) may be discarded.

Relative to the same \(g\), (5) is the Gram matrix of the triangular matrix
\[
 T=\begin{pmatrix} A/a&0\\ \sigma/a&h/p\end{pmatrix}.
\]
If \(|\log(A/a)|\le\eta_A\), the accumulated \(C_v-b\) error is at most \(\eta_B\), and \(|\sigma/a|\le\zeta\), then with
\[
 \delta=e^{\max(\eta_A,\eta_B)}-1+\zeta
\]
one has
\[
 \|T^\mathsf{T}T-I\|_{\mathrm{op}}\le 2\delta+\delta^2.       \tag{6}
\]
This follows from \(\|T-I\|\le\delta\). Formula (5), rather than the sufficient upper bound (6), can also be used to enclose the two actual relative eigenvalues directly.

A two-sided coordinate construction that blends transported angles must first identify its actual derivative \(\Phi_q\) and positive \(\Phi_u\). Its effective velocity satisfies \(v(q,\Phi)=\Phi_q\). Equations (5) then apply to that velocity. The interpolation of two separately produced flows is not automatically the orthogonal flow.

## The second hard circle and the complete time action

Suppose the true final hard circle has original positive arclength angle \(\Psi_1(w)\) and constant speed \(P_1\). In the exact \(A,B\) case, periodicity gives
\[
 2\pi p(q_1)=\int_0^{2\pi}h(q_1,u)\,du
 =\operatorname{length}(X(q_1,\cdot))=2\pi P_1.
\]
Hence \(\Phi(q_1,u)=\Psi_1(u+c)\) for one constant phase \(c\). If an exact open hard collar uses this same \(q\) as its intrinsic radial coordinate, orthogonal transport keeps its hard angular coordinate constant throughout that collar. The phase is then constant there and the actual two-jets agree after that one fixed registration. A prescribed relative phase still requires checking \(c\); it is not forced to vanish. Endpoint arclength agreement alone gives no radial two-jet match for a different physical latitude chart.

For approximate fields, the reference must also be joined to the two true hard metrics with their required radial jets. Neither a small accumulated error nor a cutoff substitutes for those joins. No limit theorem is used to assert that the target endpoint data are attained.

On the completed registered annulus, addition of a material phase to \(u\) is now an exactly periodic \(C^2\) action. Since (3) is invariant under this addition, a bound over all \(q,u\) in (4) or (6) covers all material phases with that same reference. This action on a static carrier preserves its image. A genuinely changing image requires the separate fixed physical mark and its verified joins and reach estimates. The result supplies an exact reduction and a quantitative metric test, not the still missing complete thick nearly isometric carrier.
