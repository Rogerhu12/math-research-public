# A common open sector of saturation for every tangent graph at a defective minimum

**Proved.** In the [single-pole minimum theorem](./R940-one-strict-differentiability-point-at-the-pole-forces-an-exact-harmonic-disk-at-a-bounded-Hessian-minimum.md) drop the assumption that $\nabla f$ is differentiable at zero. Keep the half-turn, the graph budget $\operatorname{Lip}(\nabla f)\le B$, the stated freedom to replace the graph, the harmonic coordinate hypotheses and the same objective $\mathcal F$. The replacements used here can be restricted to pairs of balls disjoint from zero and exchanged by the half-turn.

For any sequence $r_i\downarrow0$ take a locally $C^1$ convergent subsequence of the rescalings
$$
 f_i(y)=\frac{f(r_i y)-f(0)}{r_i^2}.
$$
Such subsequences exist on the whole plane by $\nabla f(0)=0$, the common graph bound and diagonal compactness. Call any limit $g$ a tangent graph. It is even with the same gradient Lipschitz bound. A direction is accessible if **some** tangent graph has **some** point $p$ on the open ray where its gradient is differentiable with $\|D^2g(p)\|<B$.

If accessible directions are dense on the circle, then $\mathcal F=0$. Equivalently, if the minimum is positive, there exists **one open angular interval** $I$ such that **every tangent graph** has
$$
 \|D^2g(y)\|=B\quad\text{for almost all }y\ne0\text{ with } y/|y|\in I.
$$
In fact every point of gradient differentiability on these rays saturates. No quadratic tangent graph, let alone a unique quadratic tangent, is required for the sufficient condition.

## Perturbations at two scales

The singular adjoint expansion in the [single-pole analysis](./R940-one-strict-differentiability-point-at-the-pole-forces-an-exact-harmonic-disk-at-a-bounded-Hessian-minimum.md#expansion-of-the-adjoint-under-dilation) uses only the gradient Lipschitz bound, $\nabla f(0)=0$ and the harmonic hypotheses. In particular in any fixed rescaled ball the same stress has
$$
 S(r_i y)=(\log r_i)S_1+(\log|y|)S_1+S_0(y/|y|)+o_{L^2}(1),
$$
also with indices raised and the area density included. The tensors on the right are common to all sequences. $S_1$ is traceless, $S_0$ is even and continuous in angle, and its trace is $2F_0(Ay/|y|)$ in the notation there.

Choose a tangent graph $g$ and one strict point $p\ne0$. For small fixed $\ell<|p|/4$ take a ball of radius $\ell$ about $p$ in its plane. Let $Q$ be the quadratic Taylor polynomial of $g$ there. In this paragraph first fix $\ell$ and then take $i$ sufficiently large. On $|y-p|\le 2\ell$ the jets of $f_i$ differ from $Q$ by at most $\epsilon_\ell\ell^2$ in value and $\epsilon_\ell\ell$ in gradient, where $\epsilon_\ell\to0$. This follows by differentiability and local $C^1$ convergence, with the threshold index allowed to depend on $\ell$.

For a fixed $\psi\in C_c^\infty(B_{1/2})$ prescribe
$$
 Q(y)\pm a\ell^2\psi((y-p)/\ell)
$$
inside $(1-\delta_\ell)\ell$ about $p$, keeping $f_i$ on the collar from $\ell$ to $2\ell$, with $\delta_\ell\to0$ and $\epsilon_\ell/\delta_\ell^2\to0$. Choose $a>0$ with strict Hessian bound on the entire quadratic plus bump. The [one-jet interpolation proof](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md#replacement-with-a-shrinking-transition-region) applies unchanged. Indeed the cross pairs have separation at least $\delta_\ell\ell$, the slack is a fixed positive multiple of squared separation and the discrepancy is $O(\epsilon_\ell\ell^2)$. Only the displayed collar is needed. Glue to $f_i$ outside the outer circle and reflect into the disjoint opposite ball. The gradient bound on segments follows by splitting at the two circles. Scale back to the original chart. If necessary take a common small fixed fraction of these variations to meet the local minimum neighborhood, absorbing it in $a$.

In the rescaled variables the gradient changes on the first ball are
$$
 \pm a\ell\nabla\psi((y-p)/\ell)+o(\ell).
$$
The error is uniform in all sufficiently large $i$ at fixed $\ell$. In adding the metric variations we must control the linear term involving the **nonzero** slope $\nabla g(p)$. In the physical graph chart the slopes there are only $O(r_i)$, but this alone would give an error of order $r_i^2o(\ell)$, insufficient after division by $\ell^2$. We therefore use a separate constant normal for each ball, that of slope $r_i\nabla g(p)$ on the first ball and its reflected normal on the second.

Use the same implicit interior coordinate change as in the [pointwise stress test](./R940-a-strict-pointwise-second-jet-suffices-for-the-stress-test-even-with-dense-active-curvature-constraints.md#eliminating-the-tangential-term-before-estimating-the-second-order-cost). On the physical ball the old gradient differs from the chosen slope by $O(r_i\ell)$ since $\nabla f_i(p)\to\nabla g(p)$. The normal height changes are $O(r_i^2\ell^2)$ and their gradients equal
$$
 \pm\frac{a r_i\ell}{\sqrt{1+r_i^2|\nabla g(p)|^2}}\nabla\psi((y-p)/\ell)
    + r_i o(\ell)+ O(r_i^2\ell^2)
$$
at physical argument $r_i y$, by differentiating the implicit equation and using the common Lipschitz bound. This coordinate change is paired equivariantly so the changed harmonic coordinate differences are odd. Thus each metric change is $O(r_i^2\ell^2)$ and their sum on this ball is
$$
 r_i^2\left[2a^2\ell^2d\psi\otimes d\psi+o(\ell^2)+o_i(1)\right].
$$
The covectors are evaluated in the bump variable. Here $o_i(1)$ tends to zero for fixed $\ell$.

## Angular conclusion

Apply the localized Taylor estimate for $\mathcal F$ from the single-pole theorem. For fixed $\ell$ all changes are $O(r_i^2)$ and supported in a fixed multiple of the $r_i$ ball, so its remainder is $o_i(r_i^4)$. First divide the two added minimum inequalities by $r_i^4|\log r_i|$, take $i\to\infty$, divide by $\ell^4$ and let $\ell\to0$. The reflected ball contributes the same value. This gives
$$
 \int (-S_1)(d\psi,d\psi)\ge0 .
$$
The estimates suffice for taking upper limits without any convergence assumption on the interpolating jets. Test by cutoff sine waves as in the pointwise argument. Thus even one accessible ray forces $-S_1\succeq0$, whence $S_1=0$. With that term absent, repeat with division by $r_i^4$ and then $\ell^4$. The angular coefficient is continuous near $p\ne0$, giving $S_0(p/|p|)\succeq0$. The point and the tangent graph can be chosen anew for each direction.

Density of accessible directions now gives positive semidefiniteness on the whole circle, and the angular separation proof gives $\mathcal F=0$. Failure of density gives an open interval missed by every such ray. Almost-everywhere differentiability of the Lipschitz gradient proves the saturation assertion.

An equivalent practical way to disprove saturation on a proposed interval is to find a sequence of polar blow-ups for which the mean of $\|D^2 f_i\|^2$ on some fixed ball in that sector stays strictly below $B^2$. Indeed on that ball the Hessians converge weakly along a convergent tangent subsequence by the uniform bound and the distributional derivative identity. Convex lower semicontinuity gives a strict integral bound for the tangent Hessian. This last test is sufficient, with no converse assumed. Certification of such slack in every open sector for a true minimizer and the spatial regularity of the resulting carrier remain separate problems.
