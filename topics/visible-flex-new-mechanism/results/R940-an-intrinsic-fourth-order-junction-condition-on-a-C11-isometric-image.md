# An intrinsic fourth-order junction condition on a C¹,¹ isometric image

**Proved.** Use length units $r$ and consider two opposite signed radius-$r$ contact arcs with common endpoint on a $C^{1,1}$ isometric image of a smooth metric, with reach at least $r$. Let
$$
       K(p)=-a^2,\qquad 0<a<1,\qquad
       n=\frac{v-w}{|v-w|},\qquad L=\frac{v+w}{|v+w|},
$$
where $K$ is in the scaled units and $v,w$ point into the positive and negative arcs respectively. By [the angle and tangent theorem](./R940-at-a-junction-of-opposite-contact-arcs-the-angle-and-the-whole-quadratic-tangent-are-forced.md) these vectors are defined, with $n,L$ orthonormal. By [the cubic comparison](./R940-an-opposite-arc-junction-reflects-the-directed-geodesic-across-the-curvature-gradient.md), $K_L=0$. Put $A=K_n$. We prove the additional equality
$$
        4a^2 K_{nn}+(1+4a^2+7a^4)K_{LL}
                  +\frac{5a^2-1}{1+a^2}A^2=4a^4(1+a^2)^2 .                    \tag{1}
$$
The second derivatives are the intrinsic Hessian. To use unscaled data take $a^2=-r^2K(p)$, $A=r^3 K_n$ and multiply the unscaled Hessian entries by $r^4$. In particular
$$
                            K_{LL}\ge\frac{A^2}{(1+a^2)^2}                       \tag{2}
$$
in scaled units. The metric need not be analytic. No smooth extension of either one-sided second form is assumed.

The proof works with a distributional fourth-order remainder. The jump in the ordinary cubic gradient cannot be discarded when computing the fourth-order transmission law.

## Quadratic and cubic terms

Write the actual graph as $G(x,y)$ over the tangent plane, height along the selected normal, with axes $n,L$ and origin at the junction. We use
$$
       b=(1+a^2)^{-1/2},\qquad u=ab,\qquad D=1-a^2,\qquad
                v=(b,u),\quad w=(-b,u).
$$
In these coordinates the intrinsic curvature has the expansion
$$
 K=-a^2+A x+\tfrac12(K_{nn}x^2+2K_{nL}xy+K_{LL}y^2)+O(|(x,y)|^3).
$$
Indeed in smooth geodesic normal coordinates for the material the change of coordinates from the tangent graph is $C^{1,1}$ with derivative the identity at zero after alignment. Its second derivatives are $O(|(x,y)|)$ a.e.: differentiate the metric transformation at differentiability points to obtain the connection transformation law. The Christoffel symbols on the graph have this bound by its metric $I+dG\otimes dG$, and those in smooth normal coordinates have it as well. The change is thus the identity up to $O(|(x,y)|^3)$, by integrating the derivative estimates on balls. This proves the expansion without assuming a pointwise second jet for the full immersion.

The known quadratic term and the continuous piecewise cubic used here are
$$
 \begin{aligned}
    Q(x,y)&=a x y+\tfrac D2 x|x|,\\
    P(x,y)&=
       \begin{cases}
         \tfrac12 A b X Y^2-\tfrac16 A u Y^3,& x\ge0,\\
         P(-x,y),&x<0,
       \end{cases}
        \qquad X=b x+u y,\quad Y=-u x+b y .
 \end{aligned}                                                                \tag{3}
$$
Indeed $X,Y$ are coordinates along and perpendicular to $v$, and on the positive half-plane $Q=(X^2-a^2Y^2)/2$. For the second arm use the graph $-G(-x,y)$ with its first curvature derivative $-A$. The two displayed cubics thus have the prescribed sign and agree in value on $x=0$.

## Remainder control through the line

Write $g=G-Q-P$ piecewise on the two half-planes. For each fixed $C$ and small $\rho>0$ we claim on the positive half-plane
$$
      \int_{|Y|\le C\rho}
         \sup_{\,aY\le X\le C'\rho}|g(X,Y)|\,dY=O(\rho^5),                     \tag{4}
$$
where $C'$ is any fixed sufficiently large constant. The same holds after reflection on the other side. The upper bound on the **positive part** holds by (3) of [the cubic comparison](./R940-an-opposite-arc-junction-reflects-the-directed-geodesic-across-the-curvature-gradient.md). That estimate holds for every choice of $X$ as a function of $Y$, hence for the supremum by countable approximation. On $X=aY$, equivalently $x=0$, the reflected upper bound controls the negative part as well because the cubics and quadratics agree there. Transverse parameters on this line for the two arms have the same absolute scale. On a farther line $X=X_*$ with $C'\rho<X_*\le C''\rho$, the absolute value has the same integral bound for some $X_*$, by (5) of the cubic comparison on a larger disk in the positive cone and averaging in $X$. Finally $g_{XX}\le C_0\rho^2$ by the graph curvature bound. Interpolation between $aY$ and $X_*$ gives the lower estimate on the full interval, proving (4).

Consequently on each fixed multiple of the radius $\rho$,
$$
                 \int|g|=O(\rho^6),\qquad
                 \int|\nabla g|^2=o(\rho^6).                                   \tag{5}
$$
For the second assertion use $\sup|\nabla g|=o(\rho)$ on the closed half-disks, by $C^1$ convergence to $Q$ at quadratic scale. The estimates of the cubic proof also give $|g_{YY}|\le-g_{XX}+C_0\rho^2$. On each horizontal segment in $(X,Y)$ in a half-disk, the integral in $X$ of $|g_{XX}|+|g_{YY}|$ is therefore $o(\rho)$ uniformly for a.e. $Y$, by the bound on $g_X$ at the two ends. With (4) this gives $\int|g\Delta g|=o(\rho^6)$. Integrate by parts on the half-plane with a smooth cutoff on a slightly larger disk, of derivative $O(1/\rho)$. The cutoff term is $o(\rho^6)$ by the first estimate of (5), and the boundary term on $x=0$ is $o(\rho^6)$ by its trace bound in (4). This proves (5) on both sides. Also on $|x|\le\epsilon\rho$ in the same disk, (4) gives $\int |g|\le C_1\epsilon\rho^6$ since the $X$ interval at fixed $Y$ has length $O(\epsilon\rho)$.

## Distributional transmission

Write in rescaled variables
$$
       G_\rho(z)=G(\rho z)/\rho^2=Q(z)+\rho P(z)+\rho^2 U_\rho(z).
$$
By (4)–(5), after extraction $U_\rho$ converges weakly as locally finite signed measures to $U$ with no mass on $x=0$. The bounds on the mass in narrowing strips justify passage with the multiplier $\operatorname{sign}(x)$ as well. Moreover $(G_\rho-Q)/\rho$ converges strongly in $W^{1,2}_{\rm loc}$ to $P$, by (5) for gradients and the $L^1$ bound for the mean. These are ordinary Sobolev functions since both lower-order terms are continuous across $x=0$.

For a Lipschitz scalar function $B$ interpret $\det D^2 B$ distributionally as
$$
           -\tfrac12\operatorname{div}\operatorname{div}
                                 (J\nabla B\otimes J\nabla B)
$$
with $J$ a right-angle rotation. This agrees with the a.e. determinant for $C^{1,1}$ functions by smoothing. The linearization at $Q$ is
$$
          \mathcal L W=-2a\,\partial_{xy}W+
                     D\,\partial_{yy}(\operatorname{sign}(x)W) .
$$
Indeed for a $C^{1,1}$ increment contract against the cofactor of $D^2 Q$ and use that the variable coefficient depends only on $x$. The formula extends to the present Lipschitz increments by smoothing and the distributional determinant expression. In particular $\mathcal L P=A x$ with no line term, since $P_y$ has matching traces. Expand
$$
                  \det D^2 G_\rho=K(\rho z)(1+\rho^2|\nabla G_\rho|^2)^2.
$$
Subtract the constant and linear orders and divide by $\rho^2$. The strong gradient convergence just proved gives
$$
 \mathcal L U+\det D^2P
     =\tfrac12(K_{nn}x^2+2K_{nL}xy+K_{LL}y^2)-2a^2|\nabla Q|^2.                  \tag{6}
$$
The determinant of $P$ in (6) includes on the line the measure
$$
                  [P_x]\,P_{yy}(0,y)\,\delta_{x=0},                              \tag{7}
$$
with brackets denoting positive side minus negative side. This follows by writing $\det D^2 P=\partial_x(P_xP_{yy})-\partial_y(P_xP_{xy})$. The latter identity holds by smoothing since $P_y$ is locally Lipschitz and $P_x$ locally bounded, so the products converge locally in $L^1$. Only the first derivative across the line contributes the indicated jump.

## Identify the solutions on the incident sectors

On $x>0$, $\mathcal L=\partial_{YY}-a^2\partial_{XX}$. Use the portion $Y>0$, $X>aY$. In this sector we prove
$$
        U^+(X,Y)=X^4/8+d_1 X^2Y^2+d_2 XY^3+d_3Y^4,                             \tag{8}
$$
where $E=(-u,b)$ in the $n,L$ frame and
$$
     d_1=(K_{vv}-a^2)/4,\qquad d_2=K_{vE}/6,\qquad
     d_3=(K_{EE}/2-2a^6+A^2 b^2+2a^2 d_1)/12 .
$$
Indeed there $\det D^2 P=-A^2 b^2Y^2$, so substitution shows (8) solves (6) with axis values $X^4/8$ and zero $Y$ derivative. To justify the data for the **weak** limit, on any compact region inside $x>0$ meeting the positive $X$ axis the actual values are
$$
 U_\rho(X,0)=B_\rho(X)=
     \frac{1-\sqrt{1-\rho^2X^2}-\rho^2 X^2/2}{\rho^4},
              \qquad (U_\rho)_Y(X,0)=0
$$
for positive $X$, by the exact contact arc. Here $B_\rho\to X^4/8$ smoothly on compact sets. The function
$$
               V_\rho=\mathbf{1}_{Y>0}(U_\rho-B_\rho)
$$
is locally $C^{1,1}$ in $x>0$ for sufficiently small $\rho$ on each fixed compact subset. The possible crossing of $Y=0$ occurs only at positive $X$. There is no boundary distribution in its weak second derivatives.

For clarity, on $Y>0$ inside this half-plane the quadratic determinant remainder in (6) before passage to the limit is $\det D^2(P+\rho U_\rho)$. To pass after multiplication by $\mathbf{1}_{Y>0}$, replace $P+\rho U_\rho$ by $P+\rho B_\rho+\rho V_\rho$ on the **whole** local region. This has the same determinant on $Y>0$, and determinant $\det D^2(P+\rho B_\rho)$ on $Y<0$. Its gradients converge strongly to $\nabla P$ in local $L^2$ by (5). Subtracting the smooth lower-side contribution proves convergence of the upper-side term to $\mathbf{1}_{Y>0}\det D^2P$ there. The other terms on the right side of the scaled wave equation converge locally uniformly before restriction. Thus any measure limit of $V_\rho$ solves the same whole local wave equation as $\mathbf{1}_{Y>0}(U^+-X^4/8)$ and vanishes for $Y<0$. This argument needs no trace convergence of weak second derivatives.

Their difference solves the homogeneous constant-coefficient wave equation in $x>0$ and vanishes below the axis. It vanishes on $Y>0$, $X>aY$ by ordinary wave uniqueness, also for distributions: each backward characteristic triangle down to a level just below zero fits strictly inside $x>0$ if the level is close enough to zero. Smooth the solution on a small neighborhood of this triangle, apply the classical wave formula and pass to the limit. Hence (8) holds. Reflection applied to $-G(-x,y)$ gives the negative-side formula $U^-(x,y)=-\widetilde U^+(-x,y)$ in the corresponding sector, where the reflected calculation replaces $A$ by $-A$ and $K_{nL}$ by $-K_{nL}$.

## The last scalar comparison

The sectors just obtained cover the respective sides near every point $x=0,y>0$. Since $U$ has no measure on that line, (6)–(7) give
$$
                       2a[\partial_y U]=[P_x]P_{yy}(0,y).
$$
By (3), $[P_x]=A(1-a^2)b^4 y^2$ and $P_{yy}(0,y)=2A u b^3 y$. Both traces of $U$ are homogeneous quartics there by (8), so
$$
                        [U]/y^4=A^2(1-a^2)b^8/4.                              \tag{9}
$$
On the other hand at $x=0$ the coordinates are $X=ab y$, $Y=b y$. The jump from (8) is twice its part even in $K_{nL}$, giving
$$
 \frac{[U]}{2 b^4 y^4}
     =-\frac{a^4(1+a^2)}6
       + b^2\left(\frac{a^2 K_{nn}}6+
          \frac{(1+4a^2+7a^4)K_{LL}}{24}+\frac{A^2}{12}\right).
$$
Equating to (9) gives (1).

Finally the [single-arc inequality](./R940-a-single-saturated-circular-geodesic-forces-a-Jacobi-inequality-and-a-second-equality-test.md) on both incident arcs extends to the endpoint by continuity of the intrinsic data. Averaging the two inequalities and using $K_L=0$ yields
$$
             K_{nn}+a^2 K_{LL}\le a^2(1+a^2)^2-2 A^2/(1+a^2).
$$
Combining this with (1) gives (2). All limits used above occur on the same given image. The conclusion requires exact intrinsic data and does not assert this equality at a contact of a merely approximate isometry.
