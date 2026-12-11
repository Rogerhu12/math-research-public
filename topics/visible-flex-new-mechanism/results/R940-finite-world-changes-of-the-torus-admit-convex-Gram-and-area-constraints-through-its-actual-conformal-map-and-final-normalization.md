# Finite Gram and area inequalities for physical torus changes followed by a conformal map

Let $x(c,p)$ be affine in the same real control vector $c$ over a closed surface. Let $T(c,p)$ contain its two material tangent rows, and put $G_0=T_0T_0^T>0$ at the reference control. An additional fixed change of material coordinates can be applied when comparing the tensors. Apply the same special conformal map with parameter $b$ to the whole surface. Its positive denominator is $w(c)=1-2b\cdot x(c)+|b|^2|x(c)|^2$. The new density before the final constant scale is $J(c)/w(c)^2$, where $J(c)=|T_1(c)\times T_2(c)|$. Let $v=w_0+dw_0[c-c_0]$, so $w\ge v$.

Take the lower projected area $j$ from the two real squared area loads, or construct it directly. In the original whitened oriented tangent frame the projected map is $az+b'\bar z$. With $a(c_0)=1$, $b'(c_0)=0$, one can use $j=J_0(2\mathop{\rm Re} a-1-|b'|^2)$. The true area upper bound $U=\tfrac12 J_0\|G_0^{-1/2}T(c)\|_F^2$ follows from the arithmetic–geometric mean of the squared singular values. Both model areas have the true value and derivative at $c_0$.

On the branch $j>0$, $v>0$, put $u_0=J_0/w_0^2$. Then
$$
2u_0-u_0^2\frac{w^2}{j}
\ \le\ \frac{J}{w^2}\ \le\
\tfrac12\left(\frac{(U/v)^2}{J_0}+\frac{J_0}{v^2}\right).
$$
For the lower bound, take the affine minorant of the reciprocal at $1/u_0$ and use $J\ge j$. The function $w^2/j$ is convex, by the quadratic-over-linear perspective with convex positive numerator factor and concave positive denominator. For the upper bound apply Young's inequality to $(U/v)(1/v)$. The function $U/v$ is nonnegative and convex, since $U$ is a squared norm of affine tangents, so its square is convex. Both bounds again have the true value and first derivative at $c_0$. Any fixed positive measure preserves their concavity and convexity under integration. For a positive quadrature rule the corresponding statement controls that quadrature's exact finite sum.

Let $A$ be the resulting total area and let $A_*$ be the desired final area. Requiring the integrated lower bound to be at least $A_- >0$ and the integrated upper bound to be at most $A_+$ puts $\sqrt{A/A_*}$ in a fixed interval $[m_-,m_+]$. For a fixed material target, write $C(c)$ for the affine raw tangent matrix whitened by that target and with the fixed material Jacobian applied. Choose any fixed isometric two-frame $P$ in space, for example the initial thin polar frame, independently at each material point. The two finite constraints
$$
\|C(c)\|_{\rm op}\le\sqrt{1+\varepsilon}\,m_-v(c),\qquad
\mathop{\rm sym}(C(c)P)\succeq\sqrt{1-\varepsilon}\,m_+w(c)I
$$
are convex in the common world coefficients. The second bounds each $\|C(c)^Tz\|$ from below by testing with $Pz$ for unit $z$. Conformality gives the true final tensor as $C C^T/[w^2(A/A_*)]$ in the whitened frame; its spectrum therefore lies in $[1-\varepsilon,1+\varepsilon]$. This argument permits nonuniform displacements coupled through the same area scale. The finite-grid implementation uses the actual integer second-torus modes, global mass rule and original physical pole at each terminal phase. Continuous certification additionally requires enclosing the integrals and point inequalities over their domains.

## A simultaneous change of the conformal pole

The pole can also move affinely in the same controls as the raw world. For two three-vectors let their quaternion product be $b x=(-b\cdot x,b\times x)$ and define $h=1+bx$, so the true positive denominator is $w=|h|^2$. With increments $B,X$, let $h_1=h_0+b_0 X+B x_0$. For any fixed $\eta>0$ set $z=(\eta |B|^2+|X|^2/\eta)/2$. The remainder satisfies $|BX|\le z$. Consequently
$$
v=2\langle h_0,h_1\rangle-|h_0|^2-2|h_0|z
\ \le\ w\ \le\ (|h_1|+z)^2=W.
$$
Here $v$ is concave, $W$ is convex, and both have the true value and derivative at zero increment. On $v>0$ the preceding lower area bound applies with $W$ in place of $w$, and the upper bound applies with $v$. The quadratic-over-linear upper is still convex because the positive denominator $v$ is concave. The lower spectral constraint uses $W$ on its right, the upper spectral constraint uses $v$. Thus the raw-torus modes and three new world-pole coordinates can enter the same finite convex choice. A changed raw face is still necessary to change its marked Dirichlet class. A nonzero pole correction changes the physical family and requires verification of its own reach and terminal motion.
