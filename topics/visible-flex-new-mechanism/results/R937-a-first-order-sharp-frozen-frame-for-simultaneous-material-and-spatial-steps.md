# R937. A first-order sharp material frame for a finite two-coordinate and Cartesian step

**Proved.** Fix the rotational material tensor of the R937 annulus in its original marked coordinates. A change in the radial material coordinate can be included in the affine frame of a simultaneous spatial and two-coordinate step. The remaining error uses the variation of the derivative of that one fixed tensor and a product of the coordinate displacement and its derivative. The two convex Gram conditions of [R935, §6](R935-a-finite-Cartesian-full-step-after-freezing-the-material-chart.md) then apply with an explicit additive error. The statement concerns every point where its hypotheses are checked. It gives a continuum bound when checked over the entire annulus.

Fix $0<\eta<1$. Write the frozen metric as $g=m(t)^2dt^2+D(t)^2(d\theta+c(t)dt)^2$, with $m,D>0$ and $m,D,c$ continuously differentiable. Set
$$
 W(t)=\begin{pmatrix}m(t)&0\\D(t)c(t)&D(t)\end{pmatrix}.
$$
Let $F(t,\theta)=(t+v,\theta+b)$ be a degree-one material change equal to the identity on both open hard collars. Write $f=(v,b)$ and $J=Df$. At an original material point let $W_0=W(t)$, $W'_0=W'(t)$ and $P=W_0^{-1}$. For an actual spatial field $Y=X+Z$ affine in its Cartesian coefficients, the normalized physical and target matrices are
$$
 A=dY\,P,\qquad T=W(t+v)(I+J)P .
$$
All labels here are original material labels. The new physical surface at a target label is evaluated at $F^{-1}$ of that label. Its relative Gram criterion, pulled back to the original label, is $a T^{\mathsf T}T\preceq A^{\mathsf T}A\preceq d T^{\mathsf T}T$, where $a=1-\eta$ and $d=1+\eta$.

Choose $|v|\le\delta$, $\|W_0JP\|_{op}\le j$ at this point. On all allowed positions $s$ between $t$ and $t+v$, take verified upper bounds
$$
 k\ge\sup_s\|(W(s)-W_0)P\|_{op},\qquad
 \omega\ge\sup_s\|(W'(s)-W'_0)P\|_{op}.
$$
The affine target frame and its error bounds are
$$
 T_1=I+W_0JP+vW'_0P,\quad e=\delta\omega+kj,\qquad
 E=2\big(1+j+\delta\|W'_0P\|_{op}\big)e+e^2.
$$
In fact $T-T_1$ is the sum of $[W(t+v)-W_0-vW'_0]P$ and the product $[(W(t+v)-W_0)P][W_0JP]$. The fundamental theorem of calculus bounds their norms by $\delta\omega$ and $kj$. Expanding $T^{\mathsf T}T$ about $T_1$ bounds its difference from $T_1^{\mathsf T}T_1$ in operator norm by $E$. Uniform continuity on a compact annulus gives $\omega=o(1)$ as $\delta\to0$ and $k=O(\delta)$. A Lipschitz $W'$ gives $e=O(\delta^2+\delta j)$. If $v=0$, both $k$ and $e$ can be set to zero even when the angular shear is large.

Fix reference matrices $A_*,B_*$ and define $L_C(B)=C^{\mathsf T}B+B^{\mathsf T}C-C^{\mathsf T}C$. Then
$$
 L_{A_*}(A)\succeq a(T_1^{\mathsf T}T_1+E I),\qquad
 A^{\mathsf T}A\preceq d\{L_{B_*}(T_1)-E I\}
$$
suffice. This follows by the positive remainder $(B-C)^{\mathsf T}(B-C)$ and the two Gram estimates. The conditions are convex on a fixed trust region with fixed error bounds. The natural initial choice $B_*=I$ and the actual current $A_*$ make both affine supports exact at zero displacement and zero trust radius. If only an approximate enclosure of $E$ is available, the same formulas select numerical trials. Acceptance still uses the original $g$ at the actual new labels.

For the R937 source one can construct these boxes using only the three frozen coefficients $(g_{tt},g_{t\theta},g_{\theta\theta})$ and their first radial derivatives. Thus $D=\sqrt{g_{\theta\theta}}$, $Dc=g_{t\theta}/D$, $m=\sqrt{g_{tt}-(Dc)^2}$; the derivative of each is obtained by the chain rule with positive denominators. If an interval crosses a true material interface, take the union of the one-sided evaluations. Subdivide whenever positivity of a denominator cannot yet be bounded. For a test on a finite set the exact frozen target can instead be replayed directly at each displaced label, without assigning a rigorous continuous value to a sampled enclosure.

For clarity concerning realizability, use normalized radial coordinate $x=(t-t_-)/(t_+-t_-)$ and periodic angular lift $\theta$. Suppose a finite $C^2$ compactly supported update $f=(f_1,f_2)$ in these coordinates has entrywise absolute derivative bounds $M_{ij}\ge |\partial_j f_i|$ throughout the infinite periodically extended strip, with $M$ nonnegative and spectral radius less than one. Extend $f$ by zero outside the strip. Since $(I-M)^{-1}(1,1)^{\mathsf T}$ is strictly positive, its weighted maximum norm makes $f$ a contraction. For every requested lifted target label $w$, the equation $z=w-f(z)$ has precisely one solution. The inverse respects periodicity and fixes both hard open collars. Its first derivative is $B=(I+Df)^{-1}$, and its second differential on vectors $p,q$ is $-B D^2f[Bp,Bq]$. The bound applies equally to both source endpoints and their entire hard collars. The inverse is a genuine $C^2$ diffeomorphism. In actual radian and radial units the two diagonal scale factors must also be applied to derivatives and inverse derivatives.

A full material change preserves the image of each complete moving piece under the registered circle-action construction. A proposed nonzero Cartesian field alters that image. Sharp finite reduction of the matrix inequalities, physical curvature, both ordered rolling-ball directions, stationary and moving unions, and the held displacement of a new spatial field retain their separate mathematical obligations.
