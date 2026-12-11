# Positive conjugate boundary area can be decreased in every free physical patch

**Proved.** Hold the marked reference disk $s$ fixed and minimize the [single boundary quantity](./R940-two-harmonic-conjugates-give-a-single-sharp-boundary-test-and-a-uniform-reconstruction-bound-for-arbitrary-marked-disk-metrics.md) $I(s,t)$ by changing the physical disk $t$. There is a quantitative identity for its interior first variation. If $I>0$, its metric stress is nonzero except at isolated points. In particular a physical patch of arbitrarily small diameter anywhere in the interior with free smooth normal variations suffices to decrease $I$ strictly. A version for attained minima of a class of graphs with a Lipschitz gradient bound requires only a set of nonisolated strictly differentiable jets as specified below. This treats the conformal part with an arbitrary initial disk, without assuming its prescribed boundary parameter is conformal.

## An exact identity for the derivative

Use the notation and regularity of the boundary formula. Let $H$ be the harmonic pair on $t$ with fixed trace $p_s$ and let $U=U_t$. By the flux formula
$$
 I(s,t)+2\pi=E_t(H,U)=\int \langle dH,dU\rangle_{h_t}\,dA_{h_t}.
$$
Here $E$ denotes the bilinear Dirichlet form on pairs. In the coordinates $z=U$ write $B=DH$, $h=g_t=\rho\sigma^{-1}$. For a matrix $M$ put $M^\circ=M-\tfrac12\operatorname{tr}(M)\,\mathrm{Id}$. Define
$$
 \sigma^{1/2}B\sigma^{1/2}=m\,\mathrm{Id}+L+dJ,\qquad L=L^T,\quad\operatorname{tr}L=0 ,
$$
where $J$ is the positive quarter-turn. If the disk metric is perturbed by $\gamma$ in these fixed coordinates with both boundary traces fixed, then
$$
 DI[\gamma]=-\int_{\mathbb D} L:(h^{-1/2}\gamma h^{-1/2})\,dz .
$$
Indeed the variations of both harmonic pairs have zero trace and pair to zero by harmonicity. Differentiation of $\sqrt{\det h}\,h^{-1}$ gives $-\sigma^{1/2}(h^{-1/2}\gamma h^{-1/2})^\circ\sigma^{1/2}$. One can also obtain the formula by subtracting the two pairs of weak equations.

The trace of $H-P_t$ is $p_s-p_t$. Its integrated Jacobian is therefore $-I$, by Stokes. This also holds for $H^1$ extensions by approximating the zero-trace difference from a regular extension in $H^1$, since products of two gradients then converge in $L^1$. Now $DP_t=\sigma^{-1}$ and $\det\sigma=1$, so
$$
 \det D(H-P_t)=\det((m-1)\mathrm{Id}+L+dJ)
           =(m-1)^2+d^2-\tfrac12|L|_{\rm F}^2 .
$$
Consequently
$$
 \boxed{\displaystyle
 \tfrac12\int_{\mathbb D}|L|_{\rm F}^2\,dz
 = I(s,t)+\int_{\mathbb D}\big((m-1)^2+d^2\big)\,dz .}
$$
In particular positive $I$ forces a nonzero first variation in the space of metrics, with an explicit lower bound for its norm. Conversely if $I=0$, the two conductivities agree, $p_s-p_t$ is constant and $H=P_t$ up to that constant. For the last assertion $P_t$ is harmonic componentwise because $\sigma(DP_t)^T=\mathrm{Id}$.

## Why a freely chosen patch works

The invariant tensor whose zeros are tested by $L$ is
$$
 \mathcal T=\left(\operatorname{sym}\sum_a dH^a\otimes dU^a\right)^{\circ_h},
$$
where the trace is removed in $h$. Indeed $h^{-1/2}\mathcal T h^{-1/2}=L/\rho$ in the $U$ coordinates. Interior conformal charts here are available directly. Use $(U^1,Q_t^1)$ locally, since $dU^1\ne0$ and its conjugate has equal length and orthogonal differential. The coordinate functions of $U,H$ are harmonic in these conformal charts, so
$$
 \sum_a \partial_z H^a\,\partial_z U^a
$$
is holomorphic in the local complex coordinate, and its real and imaginary parts give the two independent components of $\mathcal T$ up to fixed nonzero factors and a sign. Thus a zero set with an interior accumulation point implies vanishing first in a neighborhood and then throughout by connectedness, contradicting the boxed identity for $I>0$.

Here is a direct shape variation. In a small graph patch, rotate the ambient coordinates so the tangent is horizontal at a chosen point with $L\ne0$. In the physical graph coordinates the mixed Dirichlet derivative has a continuous density $S$ such that $DI[\gamma]=\int S:\gamma\,dy$. At that point $S$ is nonzero, traceless and has a negative direction. For an interior graph change $f(y)\mapsto f(y)\pm a r^2\psi((y-y_*)/r)$ the metric variations are $O(r^2)$ supported in the radius $r$ ball. Their sum is $2a^2r^2d\psi^{\otimes2}$ in the rescaled variable. The two first-order formulas have individual remainder $O(r^6)$: on the patch the old harmonic gradients are bounded, and subtraction of the equations bounds each solution change in energy norm by $O(\|\gamma\|_2)=O(r^3)$. The conductivities have quadratic Taylor remainder in the metric, and the resulting mixed terms are bounded by the product of two such $O(r^3)$ norms.

Choose a compactly supported smooth cutoff times a sine in the negative direction, divided by its frequency. As the frequency grows the integral $\int S(y_*):(d\psi\otimes d\psi)$ tends to half the integral of the squared cutoff times the negative directional value. Fix one frequency with negative integral. For any sufficiently small fixed $a>0$, the sum of the two changes divided by $r^4$ now has negative limit. At least one sign decreases $I$. The two changes can be made arbitrarily small in spatial $C^2$ by choosing $a$ small before choosing $r$. For a half-turn class use a patch disjoint from its opposite and the corresponding rotated perturbation there. In this case both disks are assumed equivariant for the half-period shift. The harmonic extensions transform by a simultaneous sign up to translations in the conjugate trace, so the two patch contributions agree. The mirrored lower disk may be moved by reflection.

## Consequence under the local graph budget

Suppose instead that the class has the hypotheses for the [single strict jet test](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md), including admissibility of its local replacements and the harmonic chart hypotheses used above. The replacement argument applies to this mixed Dirichlet objective. In the constant-normal registration used there the individual metric changes are again $O(r^2)$ and their sum has the same leading rank-one term with an $o(r^2)$ error and a fixed positive amplitude factor. The registration is supported in the interior so both traces stay fixed. The just-proved $O(r^6)$ remainder continues to apply. Hence at every gradient differentiability point with strict Hessian budget at a local minimum the derivative density must be positive semidefinite and thus zero, since the tensor is trace-free in the metric. If these points have any interior accumulation point, the boundary quantity vanishes. In particular positive $I$ at such a minimum would force Hessian saturation almost everywhere on **every** patch with the stipulated replacement freedom.

This gives a direct descent test for the physical disks using just two harmonic pairs on the disk being changed, even if the initial conductivity is far from the identity. Its zero leaves the full area density equation open. Enforcing that density or other exact side conditions throughout the variation would require additional arguments.
