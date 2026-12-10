# Producing the extra sheets at the waist without moving either marked intercept

## A sharper parity requirement

For [the pole count](R940-the-pole-uses-two-sheets-so-each-mirror-that-needs-an-interior-unit-crossing-costs-another-pair.md) assume the two axial rim values of $\omega_3-1$ have opposite signs. Then $w=2\bmod 4$. Indeed the first material quarter of $F-(1,0)$ begins and ends on opposite real rays, so the argument increment is an odd multiple of $\pi$. The next quarter is the reversed conjugate, with identical increment. Repeat for the second half. Therefore one forced interior unit level on just **one** mirror already requires at least six sheets. An increase from two to four is not available in this sign class.

## Shoulder opening law

Take the [running angular equations](R940-the-planar-waist-starts-with-an-exact-area-debt-and-opposite-characteristic-derivatives-alone-change-its-height-budget.md) with $V=e_3$ initially and a positively oriented strictly convex plane waist enclosing the axis. Write $g(\phi)=C_0 c(0,\phi)$ for its rate of turning per material angle. Suppose the roots of $g=1$ are simple. Use a true regular development with $C'(0)=0$, $K=-d^2(s)$, $d$ nonnegative, bounded, nondecreasing and strictly positive for small $s>0$. Assume continuous first and second angular derivatives of $c,b$ up to the initial circle, and classical evolution for $s>0$.

Then the winding of $(\omega_3-1,t_3)$ on every sufficiently short positive station is exactly **half the total number of simple roots**. It has the same value later so long as the two projected fields do not simultaneously hit the pole value.

In fact $a=(b^2-d^2)/c$ and $(C^2 b)_s=C a_\phi$. Near the initial station $c$ is bounded away from zero and $b_\phi$ bounded, so $|a_\phi|\le M(|b|+d^2)$. As $b(0)=0$, Gronwall gives $b=O(I)$ with $I(s)=\int_0^s d^2(\sigma)\,d\sigma$. This is $O(s d^2(s))$. Therefore
$$
 a_\phi=d^2(s)(c_\phi(0)/c(0)^2+o(1)),\qquad
 |V-e_3|=O(I)
$$
uniformly, the latter by $V_s=-aN$. Use $\omega_s=-a_\phi T+b_\phi V$ and $t_s=X\times\omega_s$. The $b_\phi$ term in the third component of $t_s$ is $O(I)$, while $(X\times T)_3=p+o(1)$ with $p=X(0)\cdot N(0)>0$. Integrating gives
$$
 \omega_3-1=g-1+o(1),\qquad t_3/I=-p c_\phi(0)/c(0)^2+o(1).
$$
The positive rescaling leaves winding unchanged. The limiting loop avoids zero. At every crossing of the positive imaginary ray, $g'<0$, so the argument crosses in the positive direction. There is exactly one such crossing per two simple roots. This proves the law without dividing by $d(0)$ or assuming an initial jump in curvature.

## Preserving the physical arc and the marks

Assume there is exactly one simple mean crossing $\alpha$ in the open quarter, away from the protected angular interval, with $g'(\alpha)<0$ and $g$ of class $C^2$ nearby. Choose $B>-g'(\alpha)$ and
$$
 M(u)=B u(1-u^2)_+^5 .
$$
Add $\epsilon M((\phi-\alpha)/\epsilon)$ to $g$ on this quarter. Its integral is zero. The tangent-angle increment is supported in the pulse and is uniformly $O(\epsilon^2)$. The equation for mean crossing on the rescaled interval is a $C^1$ perturbation of
$$
 u[g'(\alpha)+B(1-u^2)^5]=0,\qquad -1\le u\le1.
$$
There are exactly three simple roots for small enough $\epsilon$. The nonzero roots are simple too because the positive factor $(1-u^2)^5$ is strictly decreasing for $0<u<1$ with nonvanishing derivative there.

At fixed $C_0$, the resulting position discrepancy beyond the pulse is $O(\epsilon^3)$. Pick two fixed smooth tangent-angle bumps off the pulse and the protected interval and away from the mirrors, at two nonparallel tangent directions. Their derivative columns for integrated displacement are the integrals of the rotated unit tangents times $C_0$ and the bump. Narrow nonnegative bumps make these columns independent. By the inverse function theorem correct the two displacement components exactly with amplitudes $O(\epsilon^3)$. There are no further mean crossings since the correcting supports are compact and a positive distance from the old mean level. The supports can all be taken within the same connected free interval as $\alpha$.

Reflect to the other quarters. Both intercepts, the perimeter, and the literal protected arc at the original parameter values are unchanged, while the positions converge in $C^2$ to the old waist. Any strict planar curvature bounds persist. There are now twelve crossings on the full circle. The resulting six-sheet conclusion concerns any regular short development under the stated hypotheses; the admissible distance need not be uniform as the pulse narrows. A full terminal cap, its metric, and the global rolling test do not follow from this opening result.
