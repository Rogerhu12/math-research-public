# Every regular rim foot requires at least three pi of argument on the rest of the trace

Let the positive disk and the physical angular bending $Y=X_\phi$ satisfy the [rotation-chart assumptions](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md), with strict global support by each interior tangent plane. No mirrors are needed. Write $t=Y-\omega\times X$. For a point $Q$ on the surface set $e=N(Q)$ and, in any oriented orthonormal frame on $e^\perp$, consider the rim loop
$$
 B_Q(\phi)=\operatorname{pr}_{e^\perp}\big(t(\phi)+\omega(\phi)\times Q-Y(Q)\big).
$$
Here the point denotes its position when used as a vector. The orientation of the frame is the one with cross product $e$.

At any rim parameter $\alpha$ suppose the trace data are $C^3$ locally, $\omega'(\alpha)\ne0$, and normal curvature of the rim tangent is strictly positive. Let $Q_0=X(\alpha)$. Assume also that $B_{Q_0}$ has no zero on the **remaining open arc**. Then
$$
 \lim_{\delta\downarrow0}\Delta_{[\alpha+\delta,\alpha+2\pi-\delta]}\arg B_{Q_0}
 \ \in\ \{3\pi,5\pi,7\pi,\ldots\}.
$$
This is entirely a test of the prescribed data at the true rim, not a choice of the center or normal of the unknown pole.

## Approaching a rim foot by interior contacts

Here is an almost-everywhere argument for the interior fact we need (the polar projection also admits a stronger local index argument at exceptional points). Throughout, $d(t+\omega\times Q)=(X-Q)\times d\omega$. Its projected Jacobian is nonnegative by
$$
 (-\det D)[-e\cdot(X-Q)] [N\cdot(X-Q)]\ge0,\qquad d\omega=D\,dX .
$$
On a compact interior chart the [positive shape reduction](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md) bounds $|D|^2$ by a constant times $-\det D$. The tangential projection of $\omega$ onto a fixed plane close to the chart tangent plane, composed with reflection, is locally quasiregular. It cannot be constant on any open set: by the open and discrete theorem and overlapping charts this would give constancy throughout, contrary to the nonzero rim derivative. See W. Bergweiler and D. A. Nicks, [Foundations for an iteration theory of entire quasiregular maps](https://arxiv.org/abs/1210.3972), 2012 preprint, p. 7. Thus there are interior Lebesgue points with $D$ invertible arbitrarily near $Q_0$: otherwise $D=0$ almost everywhere on some open set.

Center a tangent graph at such a point $Q$ and write $X-Q=(x,z)$, $z=-x^t S x/2+o(|x|^2)$, $S>0$. Let $\Omega=\omega_{\rm hor}$ in this frame and $D_0$ its derivative at the Lebesgue point, $\det D_0<0$. Tangency gives $d\omega_3=\nabla z\cdot d\Omega$. With $J$ the positive quarter turn,
$$
 dB_Q=J(zI-x\nabla z^t)d\Omega,\qquad
 L(x)= x(Sx)^t-\tfrac12(x^t S x) I .
$$
Here $B_Q$ also denotes the same projection on the disk. Consequently along a sequence of shrinking circles
$$
 B_Q(x)=\tfrac13 J L(x)D_0x+o(|x|^3)
$$
uniformly. Indeed the derivative remainder relative to the field $J L(x)D_0$ has norm at most $C|x|^2(|D_x\Omega-D_0|+o(1))$. Integrate radially on almost every ray (absolute continuity on subannuli and continuity at zero). The angular integral of the absolute error is $o(r^3)$ by the Lebesgue point estimate in the disk of radius $r$. To pass to uniform control observe that $J L(x)D_0$ is itself a gradient matrix: it is the local $L^1$ limit of $r^{-2}(dB_Q)(r x)$ as $r\to0$, hence curl-free. Its primitive is the indicated homogeneous cubic. On some radius between $r/2$ and $r$ the integral of the tangential derivative error in arclength is $o(r^3)$ by averaging. The one-dimensional fundamental theorem now gives uniform control on these circles.

The cubic has winding three. Deform $S$ to the identity through positive matrices, since $\det L(x)=-(x^tSx)^2/4$ never vanishes off zero. At the identity $L$ is a positive multiple of reflection about the radial axis, sending the degree $-1$ vector $D_0x$ to degree $2-(-1)$. Whenever the full rim avoids zero its winding is therefore at least three: use one of the small circles, and nonnegative degree on the remaining annulus by the Jacobian formula and interior approximation as in the [vertical test](R940-the-vertical-rotation-and-translation-loop-on-a-true-mouth-can-have-no-negative-winding-and-must-cover-the-pole-twice.md).

## At the actual parabolic rim

For $Q=Q_0$ the same tangential projection formula holds along the trace. It uses only the first order variation of the normal there; tangency of $\omega'$ follows also by taking the distributional angular limit of the interior identity $N\cdot d\omega=0$. Put $\tau=X'(\alpha)$ in the tangent frame. We have $x=\tau u+o(u)$ at $\alpha+u$, $\tau^tS\tau>0$, even when $\det S=0$. Thus
$$
 B_{Q_0}(\alpha+u)=u^3 b+o(|u|^3),\qquad b=J L(\tau)\Omega'(\alpha)/3\ne0.
$$
Choose the target frames continuously as $Q$ varies. In a fixed small interval about $\alpha$, the third derivative of $b\cdot B_Q$ stays strictly positive, so each real level is taken at most three times there.

Fix a small $\delta$. Take the good interior $Q$ tending to $Q_0$ and, if needed, translate the target value by a vector tending to zero, so it misses the rim and still has degree three on the chosen small circle about $Q$. This is possible since the complementary arc avoids zero uniformly for fixed $\delta$ and the short arc has area zero in the plane. The whole argument increment about that target is at least $6\pi$.

On the short arc the argument can gain at most $3\pi+o(1)$ as $Q\to Q_0$ and then $\delta\downarrow0$: the directions at the two ends tend to $-b/|b|$ and $b/|b|$, and the line perpendicular to $b$ through the target can be crossed at most three times by Rolle's theorem. On the remaining arc the argument increment converges for fixed $\delta$ by uniform convergence and avoidance of the origin. Its limit as $\delta\downarrow0$ exists by the endpoint directions in the cubic expansion, and is an odd multiple of $\pi$. Subtracting proves the claim.

The test requires the genuine trace and the stated local smoothness. An additional zero on the complementary arc is not a violation by itself. A particular winding obtained by using estimated fields or chords must allow for data errors, especially near the cubic contact.
