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

## A spatial blend of two registered physical sheets

For two actual maps $F,J:M\to\mathbb R^3$ and a scalar material field $a$, set $X=F+a(J-F)$. At a material point put $d=J-F$, write the two tangent vectors as rows, and take $LL^T=g$ for one fixed comparison metric. At a fixed value $a$ define $E=L^{-1}(DF+a(DJ-DF))$. Where $d\ne0$ let $n=d/|d|$ and $B=E(I-nn^T)E^T$, with eigenvalues $b_1\le b_2$. The full relative Gram of $X$ equals
$$
B+zz^T,\qquad z=En+|d|L^{-1} da .
$$
Consequently the smallest achievable maximum ordinary relative spectral error over one free material gradient at this point is $|b_2-1|$. Rank-one interlacing places $b_2$ between the two eigenvalues of every updated Gram. Taking $z$ equal to either square root of $b_2-b_1$ along a unit $b_1$-eigenvector makes both eigenvalues exactly $b_2$. A vanishing displacement leaves the actual Gram $EE^T$ independent of $da$.

The second-torus implementation evaluates these lines for the moving sheet and a single spatially registered copy of its actual initial sheet. It fits the proposed values and gradients by one periodic scalar over the entire material torus, then reconstructs the resulting three physical coordinates in the declared dyadic spline basis. It checks the full two-sided Gram on those actual maps. Pointwise choices of signs or gradients supply no global integrability certificate. The old comparison and the true metric induced by the same first sheet have independent admission tests. A changed initial sheet requires its own diameter and metric comparison.

A second scalar field can move along one constant world vector $e$ selected from the stretched and compressed physical tangents. Consider $F+a(J-F)+be$ at fixed scalar values. When $J-F$ and $e$ are independent, write $\nu$ for the unit normal to their span. The retained part of the whitened Gram is $B=(E\nu)(E\nu)^T$. The two free material gradients can supply an arbitrary $2\times2$ matrix $Z$ in the remaining plane. Hence the exact pointwise minimum of the two-sided spectral error is $\max(0,\lambda_{\max}(B)-1)$. Indeed, for $c=\max(1,\lambda_{\max}(B))$ the positive square root of $cI-B$ gives $ZZ^T=cI-B$. Necessity follows from $B+ZZ^T\succeq B$. When the two world vectors are dependent the preceding one-gradient test applies. The implementation fits the first scalar differential on the whole periodic material domain, evaluates the actual resulting first jet, then fits the second scalar differential. All principal-direction prices refer to the resulting physical coefficients. 
