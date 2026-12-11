# A common area potential on the actual physical caps, with no unknown longitude

This gives a different set of **physical equations** for the [full oval sphere](./R940-a-closed-moving-sphere-with-the-required-reach-and-both-displacements-at-all-times-before-metric-matching.md). The earlier circle-action criterion becomes a three-component covariant Hessian equation with one scalar unknown on each physical cap and one scalar profile common to all times. We specify the actual two-end jets, the Cartesian Jacobian, and how to evaluate the reconstructed metric. This does not assert that these equations have been solved on the complete cap.

## One fixed scalar profile

Assume the physical upper disks $X_t$ are regular and embedded, smoothly closed at a pole, meet the mirrored waist with the prescribed jets, and depend continuously on time with enough uniform derivatives for the operations below (for instance $C^4$ in space). Take a scalar $f_t$ on the upper disk, zero at the waist and with a single maximum $A$ at the pole. Require $df_t\ne0$ on the punctured disk and use the same positive $A$ at every time. Prescribe a smooth function $W$ on $[0,A]$ with
$$
 W>0\quad(0\le f<A),\qquad W(0)=C^2,\quad W'(0)=0,\quad
 W(A)=0,\quad W'(A)=-2.
$$
The circle coordinate has period $2\pi$. For a smooth symmetric extension at the waist take $W$ even there. At the waist prescribe inward gradient of length $C$ and boundary phase $s/C-\pi t/2$, with $s$ actual arclength starting on the same axis.

On each physical disk solve
$$
 \nabla^2 f_t=\tfrac12 W'(f_t)\,g_t,\qquad g_t=X_t^*e.
$$
The norm identity $|\nabla f_t|^2=W(f_t)$ follows from the equations and the prescribed waist gradient, because the differential of their difference is zero. Let $K_t$ be the oriented $90$-degree rotation of $\nabla f_t$, with sign chosen to give positive angle on the waist. Directly from the Hessian equation, $K_t$ is Killing. Also
$$
 V_t=\frac{\nabla f_t}{W(f_t)},\qquad [V_t,K_t]=0.
$$
In fact both $\nabla_{V_t}K_t$ and $\nabla_{K_t}V_t$ equal $W'K_t/(2W)$. The $V_t$ flow preserves the angle action and takes a waist ring onto every regular level. Thus the period remains exactly $2\pi$, with the original first period and degree. In the coordinates transported by this flow the **actual** metric at every time is
$$
 g=\frac{df^2}{W(f)}+W(f)\,d\theta^2 .
$$

This also controls the angular period globally. The integral curves of $\nabla f/\sqrt W$ are unit geodesics since their covariant acceleration is zero. At the pole the Hessian is $-g$, and the infinitesimal angular action rotates its tangent plane with unit speed. With $r=\int_f^A W(q)^{-1/2}\,dq$, one has $W=r^2+O(r^4)$. The maps are expressed through the actual geodesic exponential at the pole with the usual angular parameter. This proves regularity of the completed material disk under the stated smoothness and uniformity hypotheses. The regularity argument also extends to $C^2$ physical disks and $C^2$ potentials satisfying the exact equations, with the prescribed regular profile jets. The metric is then $C^1$ and the angular field is $C^1$. Its periodic flow has derivative at the pole equal to the standard rotation. Averaging any $C^1$ coordinate chart against the inverse rotation gives an equivariant chart with invertible derivative at the pole. Together with the radial length variable this first gives a $C^1$ isometry from the regular model disk. A $C^1$ isometry between $C^1$ metrics is $C^2$ here as follows. Change variables in the weak Laplace equation for a target coordinate, obtaining $\Delta_g Y^\alpha=(\Delta_{\widetilde g} y^\alpha)\circ Y$. The right side is continuous and locally bounded, and the source divergence coefficients are locally Lipschitz and uniformly elliptic. Interior difference quotients give $Y\in W^{2,2}_{\rm loc}$. The metric identity can now be differentiated almost everywhere and its three Koszul combinations solved for the second derivatives, giving the coordinate formula $\partial_{ij}Y^\alpha=\Gamma^k_{ij}\partial_kY^\alpha-\widetilde\Gamma^\alpha_{\beta\gamma}(Y)\partial_iY^\beta\partial_jY^\gamma$. The right side is continuous. Uniform continuous dependence of the metrics in $C^1$, and of the first derivatives of the maps, gives the same dependence of these second derivatives. This justifies the required spatial regularity without imposing a smoother completion as an additional requirement.

The mirrored disk is covered by the odd extension of $f$ and the even extension of $W$, with $W'(-A)=2$. It gives a connected closed material sphere. The actual embedding, reach, diameter and the two displacement bounds must still be checked for these same placements.

At the waist the intrinsic curvature is $-W''(0)/2$. For the analytic oval with $K_0<0$, fix $W''(0)=-2K_0$. For physical cap coordinates $(x,y)$ with the waist at $y=0$ and pole at $y=1$, leading polar horizontal position $L(1-y)n(\pi x/4)$ and waist speed $|X_y|=L$, use
$$
 f=CLp_1(y)+Ap_0(1-y)-L^2p_2(1-y)\n +(10A-4CL-\tfrac32L^2)y^3(1-y)^3+B_f(y,x).
$$
Here the $p_j$ are the previously used quintic two-jet basis. Take $B_f$ to vanish through order two at the waist and through order three at the pole. This gives the correct waist gradient and the expansion $A-L^2(1-y)^2/2+O((1-y)^4)$ at the pole. The displayed sixth-degree correction is essential when the free scalar vanishes through order three there. Without it the quintic interpolation leaves a radial cubic coefficient $-10A+4CL+3L^2/2$. In the physical tangent coordinates the metric has no first-order term. The covariant Hessian equation would therefore force this cubic coefficient to vanish, imposing an unintended fixed value of $A$. The correction removes that artificial restriction while preserving both prescribed two-jets. An explicit profile basis is
$$
 W(A\eta)=C^2p_0(\eta)-2K_0A^2p_2(\eta)+2Ap_1(1-\eta)+B_W(\eta).
$$
The free profile vanishes through order two at zero and through order one at one, so its last curvature jet is free. The first and second formulas determine actual scalar functions on the moving surface. Their coefficients and the Cartesian cap fields are the new unknowns.

## Cartesian equations and linearization

For any physical chart let $X_i$ and $X_{ij}$ be the actual derivatives, $g_{ij}=X_i\cdot X_j$, $D^i=g^{ij}X_j$, $q^i=g^{ij}f_j$ and $w=q^iX_i$. With the unit normal $N$, set
$$
 R_{ij}=f_{ij}-w\cdot X_{ij}-\tfrac12W'(f)g_{ij}.
$$
These are precisely the required covariant Hessian residuals. A normal displacement contributes to them through the real second derivatives of the physical map. The derivative is
$$
\begin{split}
 \delta R_{ij}={}&\delta f_{ij}-(D^a\cdot X_{ij})\delta f_a
 -\tfrac12 W''(f)g_{ij}\delta f-\tfrac12g_{ij}\delta W'(f)\\
 &-w\cdot\delta X_{ij}
 +\sum_a\big((D^a\cdot X_{ij})w-q^a(N\cdot X_{ij})N\big)\cdot\delta X_a\\
 &-\tfrac12W'(f)(X_j\cdot\delta X_i+X_i\cdot\delta X_j).
\end{split}
$$
The term $\delta W'(f)$ in the first line holds $f$ fixed. The independent norm equation $E=|w|^2-W(f)$ has derivative
$$
 \delta E=2q^a\delta f_a-2q^a w\cdot\delta X_a
           -W'(f)\delta f-\delta W(f).
$$
It is useful numerically even though it follows from the exact Hessian equation and the waist jet. One can verify these formulas by differentiating $w\cdot X_a=f_a$ and $w\cdot N=0$. If $W$ is represented in $\eta=f/A$, its variations include the derivative of $\eta$ when $A$ changes.

## A quantitative evaluation for incomplete solves

A small Hessian residual by itself is not a complete metric certificate. It must be propagated in the actual scalar coordinates. Put $Q=|\nabla f|^2>0$, $n=\nabla f/\sqrt Q$, and transport angular labels by $\nabla f/Q$. In these coordinates the physical metric is
$$
 Q^{-1}df^2+a(f,\theta)^2d\theta^2 .
$$
For $e=Q-W$, the following identities are exact even when $R\ne0$:
$$
 \partial_f e=2R(n,n),\qquad
 \partial_f\log\frac{a^2}{W}=\frac{2R(T,T)}Q-\frac{W'e}{QW},
$$
where $T$ is the oriented unit tangent to the level. The first identity starts from $e=0$ at the waist. The second can start with arclength angle there, with $a^2/W=1$, on every compact subannulus. The two relative Gram eigenvalues for this constructed registration are $W/Q$ and $a^2/W$. Absolute uniform Hessian error therefore needs the indicated weighted integrals, especially near a pole. The displayed equations provide these directly and do not convert a finite collocation residual into an all-time claim.

For finite imperfect fields, using an arbitrary waist angular origin in this construction can produce a nonuniform limiting angular map at the pole. To retain regular material pole coordinates one may instead start the angular labels from the isotropic tangent circle at the pole and integrate the second identity backwards. With the fourth-order potential remainders and smooth physical jets, the near-pole field has the uniform derivative expansions required for this construction. In the mirror-symmetric class the four axis meridians remain the same gradient lines, so the quarter-turn waist marks remain fixed. The resulting full Gram must be evaluated at the waist as well. Once the equations hold exactly the two angular constructions agree by a rotation and all of these qualifications disappear.

The corresponding solver uses the last physical polar cap arrays, its complete Cartesian two-jets, free cosine coefficients for $B_f$, one shared $B_W$ and shared $A$, and affine time coefficients for the two physical and potential endpoint fields. The profile and potential changes are new intrinsic data while searching. After a satisfactory family is selected they must be fixed during the required spatial and temporal refinement.
