# A moving straight characteristic between two fixed mirrors at a flat material lip

**Proved.** There is a common smooth metric on a rectangular strip with one exactly planar side, a whole moving region of strictly negative Gaussian curvature and two fixed mirror planes at the ends. A straight geodesic orthogonal to the lip can move to **any prescribed station in an interior compact interval**, continuously in the two-derivative topology. The lip has exactly the same position, frame and zero second form in every pose. It can therefore be joined to an open rigid planar face. One can also have fixed open regions next to both ends, with several moving straight geodesics between them. The physical image changes.

This is a higher-order zero of the curvature than in the [saddle cells with a nonzero transverse rate at the edge](R940-a-transverse-rate-that-changes-sign-gives-exact-saddle-cells-with-moving-interior-straight-lines-and-fixed-outer-jets.md). We give the estimates in the flat-edge case since here the entering curvature along a mirror starts at zero and can be matched to a plane. The construction is local in the direction away from that plane.

## 1. Data and the equations for one half of a cell

Fix an integer $p\ge3$. In coordinates $u,x$ put
$$
 g=du^2+j(u)^2 dx^2,\qquad j''=u^{2p-2}j,\quad j(0)=1,\quad j'(0)=0
 \quad (u\ge0).
$$
Thus $K=-u^{2p-2}$. On $[0,u_*]\times[0,L]$ we prescribe the lip $X(0,x)=(0,x,0)$ and $X_u(0,x)=(1,0,0)$. We seek a straight characteristic at $x=0$ and an end mirror at $x=L$. All estimates will be uniform over any given compact range $0<L_{\min}\le L\le L_{\max}$ for sufficiently small $u_*>0$.

Write the covariant second form in the order $u,x$ as
$$
 h_{uu}=u^{p-2}A,\qquad h_{ux}=u^{p-1}B,\qquad h_{xx}=u^p C .
$$
With $D=u\partial_u,\ \lambda=u j'/j,\ \beta=jj'/u$, the Gauss and Codazzi equations are
$$
 AC=B^2-j^2,\qquad
 A_x=(D+p-1+\lambda)B,\qquad
 B_x=(D+p-\lambda)C-\beta A.                                          \tag{1}
$$
For instance $h_{xx,u}=h_{ux,x}+(j'/j)h_{xx}+jj'h_{uu}$ gives the last equation. Use the variables
$$
 s=\frac{A}{j+B},\quad r=\frac{j-B}{A},\qquad
 (A,B,C)=\frac{j}{1+rs}(2s,1-rs,-2r).
$$
We use the last formula at the straight line too. Set $t=-\log u$, and write $a=(p-1)/2,\ b=(p+1)/2$. The variable $t$ here measures distance from the lip and is independent of the motion parameter. Direct substitution gives
$$
\begin{aligned}
 s_x-r s_t &= a+b rs+\lambda(1-rs)+\beta s^2,\\
 r_t+s r_x &= b r+a r^2s-\lambda r(1-rs)+\beta s .
\end{aligned}                                                        \tag{2}
$$
The end condition is $rs=1$ at $L$, or $B=0$. At zero we want $s=r=0$.

## 2. Removing the singular end

The leading, $t$-independent system with $\lambda=\beta=0$ has a solution $s_0,r_0$. To see this, use a coordinate $\ell$ with $dx/d\ell=s_0,\ \ell(L)=0$, and set $z=s_0r_0$. The equations read
$$
 z_\ell=p z(1+z),\qquad z(0)=1,\qquad
 (\log s_0)_\ell=a+bz .
$$
Hence for $-\infty<\ell\le0$
$$
 z=\frac{e^{p\ell}}{2-e^{p\ell}},\qquad
 s_0=c_L\exp\left(a\ell+\int_0^\ell b z(\tau)\,d\tau\right),\qquad
 x=\int_{-\infty}^\ell s_0(\tau)\,d\tau .
$$
The constant $c_L$ is proportional to $L$ and is fixed by $x(0)=L$. We have $s_0\asymp e^{a\ell}\asymp x$ and $r_0=z/s_0=O(e^{b\ell})$.

Set $s=s_0(1+P)$ and $r=(z+J)/s_0$. The exact system on the fixed half-line is
$$
\begin{aligned}
 P_\ell-(z+J)P_t
    &=-aP+b(1+P)J+\lambda[1-(1+P)(z+J)]
                       +\beta s_0^2(1+P)^2,\\
 J_\ell+(1+P)^{-1}J_t
    &=[p+(b+2a)z]J+aJ^2-b\frac{P}{1+P}(z+J)\\
    &\qquad-\frac{\lambda(z+J)}{1+P}[1-(1+P)(z+J)]
                       +\beta s_0^2 ,\\
 J(0,t)&=-P(0,t)/(1+P(0,t)).
\end{aligned}                                                        \tag{3}
$$
The second equation is integrated backwards in $\ell$, the first forwards from $-\infty$ with the bounded solution condition. Extend $\lambda,\beta$ smoothly to the full $t$-line, unchanged for $t\ge-\log u_*$ and cut to zero below $-\log u_*-1$. Their norms through any fixed number of derivatives tend to zero because $\lambda=O(u^{2p})$, $\beta=O(u^{2p-2})$ on the original end. Denote a common bound through three derivatives by $\eta$.

## 3. The two transports contract together

Here are details for a bounded solution of (3) with small derivatives. They also give a selection continuous in $L$. Given a small function $P$ with small first two $t$ derivatives, first solve for $J$ by the second transport and its prescribed end value. With this $J$ solve the first equation for a new $\widehat P$, using $\widehat P$ on the right in place of $P$. Both are scalar transport equations with prescribed speeds at the step in question. The estimate along any characteristic for the backwards equation has kernel at most $e^{-(p-o(1))(v-\ell)}$ for $\ell\le v\le0$, by the positive coefficient $p+(b+2a)z$ and smallness of the other terms linearized in $J$. The forward equation has kernel at most $e^{-(a-o(1))(\ell-v)}$ for $v\le\ell$. The errors here can be made arbitrarily small by shrinking the ball for $P$ and then $\eta$.

In more detail, for $P$ in a ball of small radius $\rho$ through two $t$ derivatives, the end value and inhomogeneous source for $J$ at zero unknown are $O(\rho+\eta)$. Integrating backwards keeps $J=O(\rho+\eta)$ on every finite interval with the same constant, by the linear damping there. Differentiating once and twice in $t$ gives the same damping up to $O(\rho+\eta)$ and the same order of bound for these derivatives. The forward scalar equation has the analogous estimates. Its bounded solution may be obtained by integrating from zero data at $-n$ and sending $n$ to infinity. Differences from the earlier initial value decay exponentially. The differentiated estimates, or interpolation on compact intervals, give classical convergence. The coefficients on the full real $t$-line have bounded derivatives, so these characteristic integrations have no lateral edge.

The improvement required for the iteration is in the size of the **composition**. For two inputs let $M=\sup|\Delta P|$, and put $a'=a-o(1),\ p'=p-o(1)$. Along the characteristics of either chosen input the other speed differences multiply a first derivative of size $O(\rho+\eta)$. The end condition has Lipschitz bound $1+o(1)$. It follows that
$$
\begin{aligned}
 \sup_t|\Delta J(\ell,t)|
 &\le M\left[(1+o(1)) e^{p'\ell}
      +\int_\ell^0 e^{-p'(v-\ell)}(b z(v)+o(1))\,dv\right],\\
 \sup_t|\Delta\widehat P(\ell,t)|
 &\le (b+o(1))\int_{-\infty}^\ell
               e^{-a'(\ell-v)}\sup_t|\Delta J(v,t)|\,dv .
\end{aligned}                                                        \tag{4}
$$
Use $z(v)\le e^{pv}\le e^{p'v}$. The nonconstant terms in the first bracket are bounded by $e^{p'\ell}(1+o(1)-b\ell)$. The forward integral of $e^{p'v}(1-bv)$ is maximal at $\ell=0$, since the integrand before applying the forward kernel is increasing for $v\le0$ and $p'>b$. Therefore the contraction constant is at most
$$
           \frac b{a+p}\left(1+\frac b{a+p}\right)+o(1)
                          \le .75+o(1).                              \tag{5}
$$
For the first two $t$ derivatives of one iterate the same inequalities hold with $M$ the maximum of the input norms through order two, with an added $O(\eta)$ in the composed bound. Indeed the only leading undamped input terms are the derivative of the end value and $-b z\partial_t^i P$ in the second equation, followed by $b\partial_t^i J$ in the first. In the transport commutators a derivative of the speed is multiplied by a derivative of a small unknown. The other products are absorbed by $o(1)$ times the input norm and $O(\eta)$ using the preliminary bounds. This proves invariance of the ball after choosing $\rho$ small and $\eta$ sufficiently small relative to it.

Starting at zero gives uniform convergence by (4), convergence of first $t$ derivatives by interpolation, and convergence of first $\ell$ derivatives on compact intervals by (3). In particular the solution is classical and $O(\eta)$ through first derivatives. Dependence on $L$ follows also from (4) by including the uniformly continuous dependence of $s_0^2$ on $L$. All estimates concern the extended coefficients, but on $u\le u_*$ the resulting equations are exactly the desired ones.

For use strictly away from the straight characteristic and the lip, any prescribed finite number $m$ of derivatives can be obtained by taking $u_*$ sufficiently small depending on $m$. Repeat the preliminary bounds through $m+1$ derivatives in $t$. At each order a commutator between transport and these derivatives has a differentiated speed times a derivative of a small unknown, with neither factor of order higher than $m+1$. The same leading bound (5) holds with the error depending on this fixed order. Interpolation and (3) then give continuous dependence through $m$ derivatives on every compact set with $u,x>0$, up to the end mirror.

The loss of a factor $s_0$ in the definition of $r$ is harmless. The backwards inhomogeneous bound for $J$ is now $O(\eta)(z+s_0^2)$ and the end value is $O(\eta)$. Since $p'>2a$, convolution gives $J=O(\eta e^{2a\ell})$. The same applies after one $t$ derivative and then to $J_\ell$ by (3). Thus
$$
                 s=O(x),\qquad r=O(x),\qquad
          A,C=O(x),\qquad B=j+O(x^2)                              \tag{6}
$$
at the straight line. These estimates hold with bounded first $x$ derivatives for $s,r,A,B,C$ on $x>0$ by $dx/d\ell=s_0$. This bound also follows for $s$ using the first equation of (3). The first $t$ derivatives of $s,r$ are $O(x)$ as well.

## 4. The actual immersions, both mirrors and the common lip

Recover the frame and position by integrating the first and second forms with the stated initial position and constant frame at $u=0$. On $0<x<L,\ u>0$ the equations (1) are exactly the compatibility equations. The data on $u=0$ are compatible since the connection and the second form vanish there. One can integrate first along $u$ on each such line. The transverse equation follows by differentiating the frame ODE and using compatibility, with zero discrepancy at $u=0$. This differentiation is justified on compact interior $x$ intervals by the bounds just proved. The resulting frame and position extend continuously to $x=0,L$ and all second derivatives extend by the Gauss formula. In particular the resulting map is $C^2$ up to the edges. At $u=0$ it extends as an exact plane to $u<0$ with the same two derivatives. The continued metric there is $du^2+dx^2$. The one-sided analytic metric on $u\ge0$ has a $C^{2p-1}$ extension this way.

By (6), at $x=0$ we have $A=C=0,\ B=j$, so $X(u,0)=(u,0,0)$ exactly. Its normal and transverse tangent are determined along the line by the universal mixed entry $u^{p-1}j$. They do not depend on $L$. At $x=L$, $B=0$ throughout, and $\partial_u(X_x/j)=0$ there. Hence this edge lies in the fixed plane of second coordinate $L$ with the correct conormal for reflection. It is a planar unit-speed curve of curvature
$$
       u^{p-2} j(u)c_L(1+P(0,-\log u)) .                              \tag{7}
$$
In (7) the zero argument is the end $\ell=0$ of (3). For example, at sufficiently small $u_*$ the leading coefficient on this edge differs for two choices of $L$ in ratio two, uniformly on $0<u\le u_*$. The bound $P=O(\eta)$ and the exact linear dependence of $c_L$ on $L$ suffice for this conclusion.

For a full cell between the two fixed mirror planes $x=0,H$ in world coordinates, put the straight characteristic at an arbitrary $x=\theta$ with $\theta,H-\theta$ in the prescribed compact range. On the right of it use the half construction of length $H-\theta$. On the left use the one of length $\theta$ with reversed $x$ and the opposite sign for the second form. In common coordinates this reverses $A,C$ and preserves $B$. Thus the position, frame and second derivatives agree at the characteristic by (6) and the common frame ODE there. The edges at $0,H$ are the two genuine planar mirror curves. All parts are continuous in $\theta$ in two derivatives, including across the moving line by (6). In particular an open interval of material labels changes the sign of $h_{uu}$ as the straight line passes it, since $s>0$ on each positive-length half. There is no positive-curvature sign change.

A second arrangement keeps the two outer mirrors and even their neighborhoods fixed. Measure $x$ along the straight lip and start from a fixed straight characteristic. Follow one half of length $L_1$ up to a mirror and its exact reflection for another $L_1$. This ends at a straight characteristic with the opposite mixed entry. Use a second such pair with the opposite sign of the second form and half length $L_2$. Keep $L_1+L_2$ fixed and vary the split. The last straight characteristic and its whole frame and second form are fixed. Attach an unvarying half-cell at each outside end, with the corresponding mixed sign, up to its mirror. Thus the entire construction has stationary neighborhoods at both ends. This also works with any finite succession of pairs with alternating signs and fixed total length. Reflection at the mirrors is legitimate because $B=0$ there and the conormal is fixed. There is no position drift in these joins since the lip and its full initial frame have already been prescribed everywhere.

For a compact range of lengths and a finite array, small $u_*$ makes all surfaces uniformly small-slope single graphs over the initial plane, with second derivatives tending uniformly to zero as $u_*\downarrow0$. This follows by integration from the lip and the factor $u^{p-2}$ in the second form. The planar projection is injective by its uniformly small derivative deviation from the identity on the rectangle. A change of the straight station is a genuine change of the graph: at a material station strictly on opposite sides of the line in two poses the $u$ curves have opposite strictly signed normal curvature for $u>0$, and their vertical coordinate has opposite sign by $X_{uu}=h_{uu}N$ and the fixed initial frame. This remains true in a neighborhood of the selected station and hence for common horizontal arguments at small positive $u$. With the fixed lip, the normal frame and the stationary outside cells this is physical motion.

This furnishes a flat entry and arbitrary internal leading lengths at one common metric, with both mirror planes and either choice of signed bend on a given first half. The opposite long edge $u=u_*$ is generally moving. The argument supplies no closure of that edge.
