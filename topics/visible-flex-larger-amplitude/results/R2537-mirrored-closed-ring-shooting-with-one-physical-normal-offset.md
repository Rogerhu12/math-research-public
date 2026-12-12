# R2537. A scalar periodic speed repair with both material mirrors and an explicit shooting bracket

**Proved.** Let $Y(q)$ be a smooth regular closed space curve with the two physical material mirrors of R2151, nonzero curvature, $q\in\mathbb R/2\pi\mathbb Z$. Let $s=|Y_q|$, $T=Y_q/s$, $k=|T_q|$, $N=T_q/k$, $B=T\times N$, $w=N_q\cdot B$, and let $S(q)>0$ be the target speed with the same reflection symmetry. Seek the actual position
$$
 Z=Y+\lambda N+h(q)T
$$
with one constant $\lambda$ per circle and a tangential coefficient $h$ odd under both material reflections. This uses the original material angle. Direct differentiation gives
$$
 Z_q=(s-\lambda k+h')T+khN+\lambda wB.
$$
Thus the positive branch of $|Z_q|=S$ is exactly
$$
 h'=\sqrt{S^2-k^2h^2-\lambda^2w^2}-s+\lambda k .
$$
Set $L=\pi/2$. Start from $h(0)=0$ and choose $\lambda$ to get $h(L)=0$.

**A test using the uniform speed error.** Suppose $S\ge S_0>0$, $0<k_0\le k\le k_1,\ |w|\le w_1$, and $|S-s|\le e$. Choose $\Lambda,H>0$, put $z=k_1^2H^2+\Lambda^2 w_1^2$, $d=\sqrt{S_0^2-z}>0,\ b=z/(S_0+d)$. It suffices that
$$
 L(e+\Lambda k_1+b)<H,\qquad e+b<\Lambda k_0,\qquad
 \Lambda w_1^2/d<k_0 .
$$
For $|\lambda|\le\Lambda$, the first inequality keeps the genuine ODE solution in $|h|<H$ by the first-exit argument. Indeed, the difference between the square root and $S$ is at most $b$. At $\lambda=\Lambda$ the derivative is everywhere positive and at $\lambda=-\Lambda$ it is everywhere negative. Moreover the right hand side has partial derivative in $\lambda$ at least $k_0-\Lambda w_1^2/d>0$ throughout the tube. The variational equation starting at zero therefore gives positive endpoint derivative. There is exactly one $\lambda\in(-\Lambda,\Lambda)$ with $h(L)=0$. For fixed positive $S_0,k_0$ and finite $k_1,w_1$, the test holds for sufficiently small $e$ by first choosing $\Lambda$ as a suitable multiple of $e$ and then $H$ as a suitable larger multiple of $e$.

At each axis $S,s,k,w^2$ are even, while $h=0$. Thus $h''=0$ at both ends by the displayed ODE. Odd reflection gives a $C^2$ periodic function. In higher regularity this follows from uniqueness under the reflection of the ODE. Under a vertical reflection $T$ changes sign in addition to the ambient reflection, and $N$ follows the ambient reflection directly. Hence both terms of the corrected position respect both physical mirrors. Under the horizontal reflection the same functions on the two hemispheres suffice. Strict tube inequalities give smooth dependence on parameters by the ODE and scalar implicit function theorem. With uniform coefficients the same statements hold for a compact movie. In the polar chart use $s=|Y_q|/r,\ S=\sqrt{g_{qq}}/r,\ \lambda_{\rm physical}=r\lambda,\ h_{\rm physical}=rh$. After the R2533 polar tangent correction $e=O(r^2)$. Smooth parameter dependence and the vanishing of the source and its first radial derivative at zero give $\lambda,h=O(r^2)$ with the radial and angular derivative orders of R2533. The resulting pole correction has zero Cartesian two-jet.

This gives a sphere-compatible alternative to the pure Frenet graph. The oblique direction $T-N$ alone is not invariant under the two vertical mirrors. The present symmetric scalar shooting law can project each trial of an all-component surface solver back onto the fixed prescribed angular metric. The mixed and radial costs still require evaluation on the resulting positions.