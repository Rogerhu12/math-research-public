# The complete material tensor on a curved time interval

Let $F_0,F_1$ be two spatial embeddings with common material coordinates, and let $H$ denote any one fixed positive comparison form. Write the two $2\times3$ tangent matrices in an $H$-orthonormal frame as $T_0,T_1$. Set $E=(T_0+T_1)/2$, $U=T_1-T_0$, $x=s-1/2$, and $q=s(1-s)$. For a single periodic world field $V$ between the two time nodes, put

$$
Y(s)=(1-s)F_0+sF_1+qV,\qquad W=dV.
$$

At both nodes the entire spatial embedding and all of its material derivatives agree with the original node. Let $G_i=T_iT_i^T$ and $B=(G_0+G_1)/2$. Direct multiplication gives, at every $s$,

$$
G_{Y(s)}-(1-s)G_0-sG_1
=q\left(4[(E+W/4)(E+W/4)^T-B]+x(UW^T+WU^T)-x^2WW^T\right).
$$

This identity includes all three entries. In particular, suppose first that $E$ has row rank two. Write $J=EE^T$, $A=J^{-1/2}E$, and $P=I+J^{-1/2}UU^TJ^{-1/2}/4$. The material matrix field $W_*=4J^{1/2}(P^{1/2}-I)A$ solves the midpoint Gram equation exactly. If $m=\sigma_{\min}(E)$ and $M=\sigma_{\max}(E)$, then $\|W_*\|\le M\|U\|^2/(2m^2)$ by $\sqrt{1+y}-1\le y/2$. The uniform spectral norm of the remaining time error is at most

$$
\frac{\|U\|\|W_*\|}{6\sqrt3}+\frac{\|W_*\|^2}{64}.
$$

Indeed $\max q|x|=1/(12\sqrt3)$ and $\max qx^2=1/64$. Thus a portion of the interpolation error is cubic in a small nodal differential change when the frame has a uniform positive lower singular value. A chosen pointwise midpoint frame need not integrate to a periodic world displacement. If the actual periodic differential has $\|dV-W_*\|\le e$, one must add at most $(\max_i\|T_i\|+\|W_*\|/4)e/2+e^2/16$. This follows by expanding the Gram of $dY(s)+q(dV-W_*)$.

On a periodic material torus, two scalar Fourier frequencies for each world coordinate suffice to compute the least-squares periodic primitive of a proposed differential. The zero derivative mode vanishes, and projecting an incompatible gradient leaves a measurable residual. The [quintic world-coefficient implementation](../scripts/r940_integrate_the_full_midpoint_tangent_frame_and_control_every_intervening_gram_on_the_dyadic_torus.py) performs that projection and can update the nearest midpoint frame again using the actual integrated displacement. It can also target $(1-\beta)B+\beta H$ at the midpoint. The first bracket in the identity then retains the prescribed term $4\beta(H-B)$ and the actual frame error.

Every one of these temporal corrections leaves the two nodal lower bounds on the error intact. The interior curvature, interactions between distant material points, and full-time fixed metric must be checked for the changed world. The starting and ending surface of a chain of these edges keep the same diameter and motion witnesses. Achieving a one-ppm error throughout an entire closed-surface motion still requires a compatible sequence of spatially integrated nodal embeddings.
