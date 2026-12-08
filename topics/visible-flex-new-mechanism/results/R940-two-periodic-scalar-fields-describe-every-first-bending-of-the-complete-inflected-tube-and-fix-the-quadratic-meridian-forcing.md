# Two periodic scalar fields describe every first bending of the complete inflected tube and fix the quadratic meridian forcing

**Proved for the fixed analytic tube in [the complete initial construction](R940-a-complete-analytic-torus-containing-the-inflected-asymptotic-circle-has-reach-at-least-1-73-and-diameter-at-most-17-15573.md).** Every differentiable bending velocity has a two-scalar global representation. Its two first-order equations close on the actual material torus. The pure circular harmonics of order at most one carry exactly the six rigid infinitesimal motions. The material circle's arclength equation also prescribes a quadratic normal component that a second test drawn solely from the linear kernel misses.

## Physical equations

Use physical meridian arclength \(v=\rho x\) and the globally periodic adapted frame \(U=X_v,\ J=U\times N,\ N\), as in the [whole tube Gauss–Codazzi computation](R940-the-first-bending-equations-on-the-whole-circular-tube-split-into-invariant-angular-half-spaces-with-both-spatial-periods.md). Here \(N\) points towards the tube axis at \(x=0\), \(X_t=\alpha U+D J\), \(D=w+H>0\), \(H=h_c\cos x+h_s\sin x\). The \(t\)-coefficients are periodic and depend only on \(t\). The principal curvatures in the \(U,J\) directions are \(1/\rho,H/(\rho D)\) in the \(+N\cdot X_{ij}\) convention. In particular \(U_x=N,\ N_x=-U,\ J_x=0\).

Write an arbitrary velocity \(V=pU+qJ+hN\). Then \(\dot G_{xx}=2\rho(p_x-h)\), so \(h=p_x\). In the orthonormal derivative directions \(\partial_v,\ J=(\partial_t-\alpha\partial_v)/D\), the intrinsic derivatives are \(\nabla_U U=\nabla_U J=0,\ \nabla_J U=(D_v/D)J,\ \nabla_J J=-(D_v/D)U\). Direct differentiation of the other two Gram components gives
\[
 \rho p_t=\alpha p_x-Dq_x+D_xq,\qquad
 \rho q_t=\alpha q_x+H p_x-H_xp .
\]
Conversely every pair of periodic smooth solutions gives the actual globally periodic \(V=pU+qJ+p_xN\) and identically vanishing first variation of the full metric. This equivalence needs no spatial integration or seam condition beyond the two material periods.

The operator \(H\partial_x-H_x\) does not send modes \(0,\pm1\) to \(\pm2\), since \(i(n-1)\) multiplies the upward coefficient from \(n=1\) and \(i(n+1)\) the downward coefficient from \(n=-1\). The restricted evolution is a real six-variable linear ODE in \(t\). At a single true circle the six rigid velocities \(a+\Omega\times X\) give all six pairs of low coefficients bijectively. Indeed, a rigid velocity with \(p=q=0\) there has \(h=p_x=0\) and vanishes on a whole circle, which forces \(a=\Omega=0\). Conversely the ambient projections have angular degree at most one since \(X\) is the centre plus a radius in the \(U,N\)-plane and \(J\) is constant on that circle. Uniqueness of that ODE proves the statement for purely low fields. Higher modes can force lower ones.

## Finite material correction

For a twice parameter-differentiable trial \(Y_a=X+aV+a^2W/2+o(a^2)\) with fixed \(G_{xx}\), set \(W=p_2U+q_2J+h_2N\). Its exact second derivative requires
\[
 h_2=p_{2,x}+|V_x|^2/\rho.
\]
This condition is independent of the remaining two quadratic Gram equations. The sign follows from \(X_x\cdot W_x=\rho(p_{2,x}-h_2)\). Hence searching corrections within the homogeneous first-order circle equation alone gives a restricted comparison and can overstate the second-order defect.

There is also a finite local retraction onto the set of closed material circles of speed \(\rho\). For each \(t\), let \(L(t)\) be the length of the actual deformed closed fibre \(Y(t,\cdot)\), and replace the curve by its similarity of ratio \(2\pi\rho/L(t)\) about its barycentre. Reparametrize from the old marked start by the inverse of its normalized cumulative arclength. Every resulting fibre has the exact old pointwise \(G_{xx}\); both material periods and smoothness persist while the speed is nonzero. At the undeformed tube this map fixes every first variation with \(\dot G_{xx}=0\), and fixes the two-jet of any trial for which both first and second derivatives of \(G_{xx}\) vanish. The other two metric equations, focal bounds, all pairs and macroscopic amplitudes require independent checks.
