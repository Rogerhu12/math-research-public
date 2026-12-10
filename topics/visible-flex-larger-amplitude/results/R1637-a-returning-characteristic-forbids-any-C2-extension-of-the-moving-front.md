# R1637. A returning characteristic forbids any $C^2$ extension of the moving front

Take the exact initial metric of the broad [R1607 torus](R1607-two-macroscopic-quarter-screw-torus-families.md). Prescribe only its straight front
$$
 X_h(q,z)=\Gamma_h(q)+z B_h(q),\qquad |z|\le b,\quad b=.08 ,
$$
with the original labels, original clock and actual binary width. The remaining surface may change arbitrarily. At some $3/4<h_*<7/8$ there is **no $C^2$ isometric extension even to a neighborhood across the lower edge at $q=31/25$**. A separate rigid placement of the given strip at this time has no effect on the result. No temporal regularity, opposite ruling, global injectivity or normal-radius hypothesis is needed for this local exclusion.

[R1611](R1611-an-initial-material-shortcut-for-the-opposite-ruled-strip.md) used prescribed data on the other side. [R1628](R1628-exact-material-area-form-on-the-thick-broad-quarter-screw.md) and [R1632](R1632-a-conformal-gap-on-the-thick-torus-with-any-material-registration.md) excluded the two full endpoint images even with various changes of registration. The present obstruction is at a single intermediate instant with **no prescribed data beyond one front**. It applies to the exact common metric and gives no uniform lower bound on a zeroth-order Gram error.

## Data at the lower edge

Extend the straight formula analytically through $z=-b$. Put $y=-z-b$ so $y>0$ is the side to be filled. Use $y$ there as the pre-density coordinate measured into the original first turning ramp, multiplied by $1+e$ where $e$ is the turning-density amplitude. More explicitly $y=(1+e)(-r L_c(q)) - b$ near the lower edge in the signed meridian label $r<0$. This gives the same smooth chart on both sides. The extended straight formula has metric
$$
 \bar g = (1+z^2\tau^2)dq^2+dy^2
$$
for all $h$. Put $D=1+z^2\tau^2$. In the normal direction $(z\tau T+H)/\sqrt D$, its second form has components
$$
 \bar L_h=(\kappa_h D-z\tau')/\sqrt D,\qquad
 \bar M=\tau/\sqrt D,\qquad \bar N=0
$$
in $(q,y)$ order. Here $T,H,B$ are the R1607 frame vectors at the time under discussion.

At $q=31/25,z=-b$ write $A_h=\kappa_hD-z\tau'$. The [directed sign checks](../notes/2026-12-10-r1637-directed-tangency-and-changed-front-developments.md) give
$$
 \tau>.06,\quad A_0>1,\quad A_{3/4}>.10,\quad A_{7/8}<-.04,
 \qquad \partial_q A_h>.20\quad(3/4\le h\le7/8).
$$

The closure branch is continuous by R1607. Fix a time $h_*$ with $A_{h_*}=0$ here. Then at this point
$$
 \bar L_{h_*}=0,\quad \partial_q\bar L_{h_*}>0,\quad
 \bar M>0,\quad \bar L_0\ne0.
$$

The actual target metric $g$ on $y\ge0$ is induced by the **initial** immersion turning away from its initial ruled surface. On this side both immersions extend real analytically to the edge. Their position difference has expansion
$$
 F_0-\bar X_0=c(q)y^5(H_0+\eta T_0)+O(y^6),\qquad c(q)\ne0 .
$$
Indeed the reflected turning angle starts with a nonzero multiple of $y^4$ by the ramp polynomial. The speed factor differs from its straight value by $O(y^8)$ and the additional angle rotation is of order twelve. The fixed chart width is essential here. The expansions may be differentiated one-sidedly. The leading vector has nonzero normal component because $1+\eta z\tau>0$.

Consequently
$$
 g-\bar g=O(y^4),\qquad \Gamma(g)-\Gamma(\bar g)=O(y^3),\qquad
 K_g\det g-K_{\bar g}\det\bar g=c_1(q)y^3+O(y^4),\quad c_1(31/25)\ne0 .
$$
For the last assertion the change in the $yy$ second-form coefficient is $20c(q)y^3(1+\eta z\tau)/\sqrt D+O(y^4)$, and changes in the normal and the two other coefficients are $O(y^4)$. Multiply the leading term by the initial $\bar L_0$.

## A scalar equation with a strict one-sided source

Use one fixed height direction, the straight moving surface's unit normal at the contact. Write $w$ for the height of a putative extension and $w_0$ for the height of the straight continuation at $h_*$. Their two-jets agree on the edge. Both gradients vanish at the contact. An isometric height satisfies the Darboux equation
$$
 \mathcal R(w)=\det(D^2 w-\Gamma(g)\,dw)
            -K_g\det g\,(1-|dw|_g^2)=0 .
$$
Indeed the covariant Hessian is the second form times the normal component of the fixed direction. Gauss's equation applies to a $C^2$ immersion: smooth approximation in $C^2$ gives convergence of both second forms and distributional metric curvatures, the latter from convergence of the metrics in $C^1$. On the analytic side the resulting identity is pointwise.

For $w_0$ the equation holds with $\bar g$. Using the three preceding differences, and $dw_0=0$ at the contact, gives on the actual metric
$$
 \mathcal R(w_0)=y^3 R(q,y),\qquad R(31/25,0)\ne0.
$$
The Christoffel difference enters multiplied by $dw_0$, so it cannot cancel the indicated cubic coefficient at that point. This comparison requires no derivative of the unknown extension beyond order two.

## Partial Legendre coordinates that preserve the regularity needed

Use a chart $(s,t)$ obtained by issuing $g$-geodesics with initial velocity $\partial_y+\partial_q$ from $(31/25+t,0)$, $s$ their affine parameter. The side $s\ge0$ uses the analytic germ of $g$ from the filling side. In particular the two Christoffel symbols with lower indices $ss$ vanish identically. The chart is regular and $y/s$ extends positively to the boundary. The equation residual is multiplied by a positive squared Jacobian, so the strict cubic source is preserved. At the contact $w_{ss}=(w_0)_{ss}=2\bar M>0$.

For each height take separately
$$
 \xi=w_s,\qquad Z=w-s\xi,\qquad Z_\xi=-s,\quad Z_t=w_t .
$$
These are local $C^1$ coordinate changes and the transformed functions are $C^2$ up to the boundary. The common boundary is $\xi=\chi(t)$ with $\chi(t)=(w_0)_s(0,t)$ smooth. Both domains contain the same sufficiently small half-neighborhood $\xi\ge\chi(t)$, and both functions and first derivatives agree there on the edge. Put
$$
 p=(\xi,Z_t),\qquad
 b=\Gamma_{st}\cdot p,\quad c=\Gamma_{tt}\cdot p,\quad
 L=K_g\det g\,(1-|p|_g^2),
$$
with all metric data evaluated at $(-Z_\xi,t)$. Substitution yields exactly
$$
 Z_{tt}+2bZ_{\xi t}+(b^2+L)Z_{\xi\xi}-c
        =-Z_{\xi\xi}\,\mathcal R(w).
$$
To verify, use $w_{ss}=-1/Z_{\xi\xi}$, $w_{st}=-Z_{\xi t}/Z_{\xi\xi}$, $w_{tt}=Z_{tt}-Z_{\xi t}^2/Z_{\xi\xi}$. The choice of transverse geodesics eliminates the extra determinant term that would remain with a general chart.

Subtract the two equations, keeping the principal coefficients of $Z$ and moving coefficient differences times second derivatives of $Z_0$ into the first-order terms. This is legitimate by the mean value formula in the first derivatives on a sufficiently small chart. In coordinates $x=\xi-\chi(t),t$ the difference $U=Z-Z_0$ has zero first jet on $x=0$ and satisfies
$$
 U_{tt}+2b_* U_{xt}+(b_*^2+L)U_{xx}+\mathbf c\cdot DU=x^3 f(x,t)
$$
where $b_*=b-\chi'$, the principal coefficients are $C^1$, $\mathbf c$ is bounded continuous and $f$ is continuous with $f(0,0)\ne0$. Indeed the straight inverse $s_0=-\partial_\xi Z_0$ is comparable to $x$ with positive smooth quotient, and $Z_{0,\xi\xi}$ is nonzero. We have $L<0$ throughout a sufficiently small neighborhood since $K_g<0$ at the contact.

On the edge let $l,m,n$ be the $ss,st,tt$ entries of the covariant Hessian of the common height. There $b_*=-m$ and $b_*^2+L=ln$ by the equation at the edge. At zero $m=\bar M>0,\ l=2\bar M,\ n=0$ and $n'=\partial_q\bar L_{h_*}>0$ since the normal factor is one and $\bar L_{h_*}$ vanishes. The slopes of the two characteristics written $dx/dt$ are $b_*\pm\sqrt{-L}$. Call the slope vanishing at the contact $r$ and the other $v$. We have
$$
 r(0,0)=0,\qquad v(0,0)=-2m\ne0,\qquad
 r_t(0,0)=-l n'/(2m)<0.
$$
This last sign is what forces a characteristic to return to the same edge **on the filling side**.

## Contradiction in the small returning arcs

Let $Y=\partial_t+r\partial_x$, $X=\partial_t+v\partial_x$. For small $\delta>0$ solve $x'=r(x,t)$ from $x(0)=\delta^2$. Write its graph as $x=d(t)$ until it hits zero on either side. Indeed $d'(0)=O(\delta^2)$ and $d''=r_t+r_x r$ stays between two strictly negative constants. Thus the two hitting times are at distances comparable to $\delta$ from zero, the maximum of $d$ is $O(\delta^2)$, and $d\ge\delta^2/2$ on a central interval of length at least $c_0\delta$. These assertions follow by integrating the two constant bounds on $d''$.

In the region $0\le x\le d(t)$ a $Y$-curve followed to the left hits the boundary $x=0$ within time $O(\delta)$ by uniqueness and order of the scalar flow. An $X$-curve followed forward hits the same boundary within $O(\delta^2)$: $v$ is bounded strictly below zero and $|d'|=O(\delta)$, so the curve cannot leave through the top.

The two products $YXU,XYU$ have the prescribed principal part, with bounded extra first-order coefficients. Put $M_\delta=\sup |DU|$ in this region. Integrate $YXU$ along the $Y$-curves from the edge and $XYU$ along the $X$-curves to the edge. Since $XU$ and $YU$ vanish on that edge and the directions are uniformly independent,
$$
 M_\delta\le C\delta(\delta^6+M_\delta),
 \qquad M_\delta=O(\delta^7).
$$
Finally integrate $YXU$ on the top $Y$-curve from one endpoint to the other. The integral is zero by the two endpoint values of $XU$. The integral of $d(t)^3 f(d(t),t)$ has fixed sign and absolute value at least $c_1\delta^7$, by the central interval estimate. All first-order terms together contribute $O(\delta^8)$. This is impossible for small $\delta$.

The same argument works for any changed straight-motion law at an edge where the initial cubic coefficient is nonzero, the mixed form is nonzero and the simple angular zero has this returning sign. For the present movie a continuation must therefore change the imposed motion on the straight face, its intrinsic transition data, or another hypothesis of this test.

## The sign obstruction persists for flat sources

There is a useful stronger version of the final argument. In the same transformed problem it suffices that the continuous source $S$ have a single sign and be nonzero somewhere in every small returning region. No power-law lower bound is needed. Write $\Omega$ for such a region and $J=\int_\Omega |DU|$. Transport along $Y$ backwards to the edge and along $X$ forwards as above. Integration over the initial point of the transported segments gives
$$
 J\le C\delta(\|S\|_{L^1(\Omega)}+J).
$$
Indeed, for either scalar flow at fixed elapsed time, restrict starting points to the subset where the segment stays in the region. The flow is injective there and its inverse Jacobian is bounded by $\exp(C\delta)$ by the $C^1$ coefficient bound. Integrate the transported right side first in the initial point and then over elapsed times at most $C\delta$. This proves the displayed estimate by uniform independence of the two fields.

Now integrate $Y(XU)$ over the whole region. The flux of $(XU)Y$ is zero, since $Y$ is tangent on the upper arc and $XU=0$ on the bottom. Thus $\|S\|_1=|\int_\Omega S|\le C J$, contradicting the estimate for small $\delta$. In particular flattening a ramp to infinite order cannot remove this obstruction if the residual still has a strict one-sided sign and the transformed coefficients retain the stated regularity.
