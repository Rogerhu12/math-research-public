# R1656. Opposite fans through simultaneous contact on a geodesic neck

**Proved.** Change the radial input of [R1650](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) on its active side. A single exact $C^2$ isometric annulus from the unit planar circle passes across a geodesic latitude where the two expanding fans first meet. There is true interaction beyond that circle. The image is embedded on a fixed interval across the contact. The compensating rotation gives a strong spatial-$C^2$ isometric movie.

Two such annuli with a stationary common exterior give a connected embedded two-boundary surface with $D_0\le2.92$, full-Euclidean registered motion $>.604$ and positive unlabelled discrepancy. The family has a common positive normal tube. [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md) obstructs the closed target for this aligned double backing. The individual real annulus and its continuation across both contacts can be used with a changed marked arrangement.

## A radial input with simultaneous events

Use $I=dv^2+r(v)^2du^2$, $u$ modulo $2\pi$, $r=1-v$ just outside $v=0$. Write $p=r'$, $k=\sqrt{r''/r}$, $\nu=\sqrt{1-p^2}$, $X=\int_0^v k/\nu\,dv$, $J=r^2 k$. On the first part, with $y=1-r$, take
$$
 \delta=10^{-12},\qquad 3.265\le b\le3.27,\qquad
 \nu=b y\sqrt{y/(y+\delta)},\qquad p=-\sqrt{1-\nu^2}.
 \tag{1}
$$
Then $dv/dy=1/\sqrt{1-\nu^2}$, $v(0)=0$, $rk^2=\nu\nu_y$, $J^2=r^3\nu\nu_y$. Switch at the first maximum of $J$ and use subscript $s$ there. Write $Q=(\log\nu)_y$, $H=1/(rQ)$, $d=3\delta^2/(4(y+1.5\delta)^2)$. The sign of $(J^2)_y$ is that of $1+d-3H$. This is strictly decreasing through zero since $d$ decreases and $H$ increases, and direct substitution at $1/4$ and $1/4+10^{-11}$ gives opposite signs. Hence $1/4<y_s<1/4+10^{-11}$. Next hold $J=J_s$ constant. With
$$
 q^2=p_s^2+J_s^2/r_s^2,\quad R=J_s/q,\quad
 v_c=v_s-p_s r_s/q^2,\qquad r^2=R^2+q^2(v-v_c)^2,
 \tag{2}
$$
both $p$ and $r''$ agree at the switch. In particular $r$ is $C^2$. The angle $\tau=\arcsin(p/q)$ satisfies $\tau_v=k$ on (2). The waist at $v_c$ has $\tau=p=0$. We choose $b$ with
$$
 X_c=X_s+\int_0^{-\tau_s}\frac{dt}{\sqrt{1-q^2\sin^2 t}}=\pi/2 .
 \tag{3}
$$

At $\delta=0$ the first integral becomes
$$
 X_s^0=2\int_0^{\pi/6}(1-b^2\sin^4 t)^{-1/2}\,dt .
$$
Indeed with $y=\sin^2 t$ the exact integrand has the extra numerator $\sqrt{1+\delta/(2(y+\delta))}$ and uses $\nu^2$ in the denominator. Since $0\le b^2 y^2-\nu^2\le b^2\delta/4$ for $y\le1/4$ and $\sin t\ge 2t/\pi$, the change including the endpoint shift is less than $4\cdot10^{-6}$. For the numerator use $\sqrt{1+z}-1\le z/2$ and integrate $\delta/((2t/\pi)^2+\delta)$ on the positive half-line. In the second integral of (3) the changes of $q^2$ and $-\tau_s$ are below $10^{-9}$ by (1),(2), and its change is below $10^{-8}$.

At $\delta=0$ the enclosures are

| $b$ | $X_s^0$ | second integral |
|---|---|---|
| $3.265$ | $(1.15695,1.15698)$ | $(.41412,.41416)$ |
| $3.27$ | $(1.15749,1.15753)$ | $(.41220,.41225)$ |

To check these inequalities put $L=\pi/6$ or $L=-\tau_s$ respectively and $s_2=\sin^2 L$, equal to $1/4$ or $p_s^2/q^2$. Use the moments
$$
 H_j=\int_0^L(\sin^2 t/s_2)^jdt,\qquad
 H_{j-1}=\frac{2j s_2 H_j+\sqrt{s_2(1-s_2)}}{2j-1}.
$$
The recurrence follows by integration by parts. Start with $0\le H_{120}\le1$ and go down to zero, bounding the square root between adjacent multiples of $10^{-12}$ by squaring. With $c_0=1$, $c_{j+1}=c_j(2j+1)/(2j+2)$, sum $2c_j(b^2/16)^j H_{2j}$ or $c_j(p_s^2)^j H_j$ respectively for $0\le j\le50$. Add $2(.669)^{51}/(1-.669)$ to each upper sum to cover the binomial tails. This gives the displayed outward bounds. Thus (3) follows by continuity with a fixed interior choice of $b$.

Some bounds used below, uniformly on the parameter interval, are
$$
 \begin{split}
 .2924&<v_s<.2928,\quad .8162<\nu_s<.81751,\quad
 .5759<-p_s<.57771,\\
 .694&<R<.695,\qquad .477<v_c<.479,\qquad
 .386<-\tau_s<.389,\qquad 2.33<q^2<2.337 .
 \end{split}\tag{4}
$$
They follow from the elementary formulas, using $v_s=\arcsin(b/4)/b$ at $\delta=0$ with error below $10^{-9}$ here. At zero $\delta$, $q^2=1+b^2/8$, $R=3\sqrt3 b/(16q)$ and $v_c-v_s=(3/4)\sqrt{1-b^2/16}/q^2$. In particular $.1847<v_c-v_s<.1861$. The sum $v_c$ at zero $\delta$ decreases in $b$, since the derivative of its second term is less than $-.15$ and the derivative of the first is below $.05$. Trigonometric bounds here can be checked by the sine and cosine series through degree twelve with the next term bounding the error.

## The fan and an additional ordering

Write $a=(\log\nu)_X$ and $g=(\log J)_X/2$, the coefficients called $A/X,G/X$ in R1650. Then
$$
 a\ge g\ge0,\qquad a_X\le0,\quad g_X\le0,\quad (a-g)_X\le0
 \qquad (0<X<X_c)
 \tag{5}
$$
on the open pieces. At the switch $g$ reaches zero continuously. For the early piece direct differentiation gives
$$
 Q=\frac{y+1.5\delta}{y(y+\delta)},\qquad
 a=\sqrt{(1-\nu^2)/H},\qquad
 g/a=(1+d-3H)/4.
$$
Here $H<.334$, $H_y/H\ge1/y$, $0<d\le1/3$. For $a-g=a(3-d+3H)/4$ use $-d_y\le2/(3y)$ and $3-d-3H>1.66$ to obtain the stated derivative sign. On (2), $a=-p\sqrt{q^2-p^2}/\sqrt{1-p^2}$ decreases to zero.

Use the positive half-wedge $0<u<X$ of R1650. In characteristic parameters $s,t$ its equations are
$$
 \begin{array}{ll}
 X_s=C,\ X_t=wB,&u_s=-xC,\ u_t=B,\\
 C_t=CBa(x-w),&B_s=-CBg(1-xw),\\
 x_t=B[g(1-xw)-ax(x-w)],&
 w_s=C[a(x-w)+gw(1-xw)] .
 \end{array}\tag{6}
$$
The subscripts here denote differentiation. In the frame $E=F_v,T=F_u/r,N$ of R1650 put
$$
 l=-\frac{rk^2}{\nu}\frac{2x}{1+xw},\qquad
 m=k\frac{xw-1}{1+xw},\qquad
 n=\frac{\nu}{r}\frac{2w}{1+xw}.
 \tag{7}
$$
The matching zero and unit traces are $x=w=0$ at $u=0$ and $x=w=1$ at $u=X$. We claim that the construction applies and
$$
 0\le x\le w\le1.
 \tag{8}
$$

At the origin $k$ is asymptotic to a positive constant times $v$, $\nu$ to a positive constant times $v^{3/2}$, and $Xa\to3$, $Xg\to1$. The R1650 regularizations therefore apply unchanged on a small fixed initial interval. Use the zero control. The square in (6) is invariant by $a\ge g\ge0$. Extension uses $B\le1$, $C>0$, and, with the regularizing shift $\epsilon$, $\epsilon+\max(s,t)\le X\le\epsilon+s+t$ as before. For fixed positive $s$ the integrated coefficient of $C$ stays bounded and for fixed positive $t$ the integrated coefficient of $B$ stays bounded, using $X_s=C$. For the auxiliary rectangles extend both coefficients by zero beyond the waist. They are locally Lipschitz away from zero, with $a,g,a-g$ nonnegative and nonincreasing. Smooth approximation away from the tip preserves these inequalities by convolving $g$ and $a-g$ separately with a nonnegative unit-mass kernel. Keep the tip exact by a smooth cutoff to the convolution on a fixed small interval of strict derivative inequalities where the convolution converges in $C^1$. The interior derivative bounds of R1650 then apply on compact subsets uniformly in the approximation. Passing to the limit first for each regularization and then at the tip keeps (6) and the continuous physical traces. The pullback proof of Codazzi is applied with the actual coefficients in (6).

For the zero and unit traces the estimates there need only be propagated from a fixed small $X$ by bounded coefficients. Indeed $x\le C_1 t/X$ on the whole range follows from $Xa,Xg$ bounded and $X\ge\epsilon+s$. At fixed $t$, the small-$X$ bound on $w$ at a fixed early level carries forward by $|dw/dX|\le C_2(x+w)$. At the other side $1-w\le C_3s/(\epsilon+t)$ follows by integration along $s$. The early estimate on $1-x$ then propagates at fixed $s$ by $|dx/du|\le C_4((1-x)+(1-w))$ away from the tip. The estimates relating small $u$ to small $t$ and small $X-u$ to small $s$ require only bounded $Xa,Xg$. This gives the same two physical traces through the waist.

For (8) work on a regularization. Put $D=w_t/B-g(1-w^2)$. Initially $D=0$ on $s=0$ and $w-x\ge0$ on $t=0$. Differentiating (6) yields
$$
 \begin{split}
 (w-x)_t/B&=D-(gw+ax)(w-x),\\
 D_s/C&=\left(-a+g(2-3xw)\right)D+(2g^2-g_X)(1-w^2)^2\\
 &\quad+w(x-w)\left[a_X-a^2+2ag-3g^2+(2g^2-g_X)w^2\right].
 \end{split}\tag{9}
$$
The square bracket is at most $(a-g)_X-(a-g)^2\le0$. Thus the two nonnegative fields propagate by the scalar integrating factors and iteration on small rectangles. This gives (8) through the waist after the indicated limits. Also $x<1$ inside the open wedge since $x_t/B\le(2g+a)(1-x)$ and $x(s,0)=0$ with bounded integrated coefficient for $s$ away from zero. At fixed $t>0$, $w>0$ follows from $w_s\ge-Caw$.

## Actual continuation through contact

Reflect (7) across $u=0$ by reversing $l,n$ and keeping $m$. At $u=\pi$ take the opposite copy, reversing all signs there before making the same reflection. Between the wedges take the two rotational sectors as in R1650. Equivalently, on $0<u<\pi$ the two fans are mirror images across $u=\pi/2$ with $n,l$ preserved and $m$ negated. The sectors have positive angular width until (3), where at $u=\pi/2$ both meet with $n=1/R$, $m=0$, $l=-R k_c^2$. The opposite contact is its sign reversal.

Near $u=0$ a whole open strip ending at the waist has $l=0$, $m=-k$, $rn=f(u)$ for a continuous $f$. In fact in (6) the characteristics at fixed $s>X(v_s)$ start with $x=0$ and keep $x=0$ since $g=0$ there. At $X$ near $X_c$ and $u$ sufficiently small the inverse has $s>X(v_s)$, by the zero trace coordinate bounds. Then (7) and $(rn)_v=m_u+pl$ give the claim, also after reflection. This strip continues by exactly the same formulas on (2) since $k_v=-2pk/r$. The opposite strip continues with the corresponding signs reversed. Both central meridians have $l=0$ from the initial edge, so they are the straight rays $(\pm(1-v),0,0)$.

On a closed subinterval of $0<u<\pi$ overlapping both strips the waist has $n>0$ by $w>0$, including contact. Use the two initial feet $\alpha\le\beta$ in this angular interval and write
$$
 A'=(1+m/k_c)/2,\qquad B'=1-A',\qquad A(u)+B(u)=u,\quad H=Rn/2
$$
with the waist values. Set $u=A(\alpha)+B(\beta)$ and solve
$$
 \begin{split}
 \tau(\alpha,\beta)&=\int_\alpha^\beta H(s)\,ds
 -\int_\alpha^\beta\int_s^\beta
 (prk)(\tau(s,t))A'(s)B'(t)\,dt\,ds,\\
 P&=-\tau_\alpha,\quad Q=\tau_\beta,\quad
 L=A'(\alpha)Q+B'(\beta)P .
 \end{split}\tag{10}
$$
Here $p,r,k$ are the functions of $\tau$ from (2). The integral is a contraction on sufficiently short triangles at the diagonal by bounded smooth coefficients. It gives a $C^1$ solution with continuous mixed derivative $\tau_{\alpha\beta}=prk A'B'$. Since $P=Q=H>0$ on the diagonal, $P,Q,L$ stay positive nearby. The map to $(u,\tau)$ is invertible there on a uniform neighbourhood of a smaller compact interval by the inverse theorem and compactness of the injective diagonal. Now put
$$
 n=\frac{2PQ}{rL},\qquad m=k\frac{A'Q-B'P}{L},\qquad
 l=-2rk^2\frac{A'B'}L .
$$
These agree on the diagonal with all three waist values, using $ln=m^2-k_c^2$ there. The Codazzi forms are $P\,d\alpha+Q\,d\beta$ and $k(A'\,d\alpha-B'\,d\beta)$ exactly as in [R1645](R1645-a-true-isometric-saddle-collar-across-a-moving-zero-of-the-bent-plate.md). Their exterior derivatives give the required equations by (10) and $k_\tau=-2p/r$. Gauss holds by substitution. Where the data have $A'=0$ identically this is the same ruled strip with $m=-k$ and $rn=2H(u)$, and similarly for $B'=0$. This glues the overlapping solutions beyond the waist. Use the opposite tensor on the other half. Continuity cancels all boundary terms, including those at the switch and waist.

The positive contact produces a nonrotational interaction arbitrarily close beyond $v_c$ even on the central meridian $u_0=\pi/2$. Indeed on a small triangle around it put
$$
 U=P/A',\qquad V=Q/B',\qquad d_1=U-\nu,\qquad d_2=V-\nu .
$$
These denominators are positive here. Since $\nu_\tau=-prk/\nu$,
$$
 (d_1)_\beta=(prk/\nu)B'd_2,\qquad
 (d_2)_\alpha=-(prk/\nu)A'd_1 .
$$
At a left diagonal point $\alpha=\beta<u_0$, $d_1=1/x-1>0$, $d_2=w-1$ and $|d_2|\le d_1$ by (8). On the right the two roles exchange. In the triangle of feet in $[u_0-e,u_0+e]$ let $M>0$ be the maximum of the left diagonal $d_1$. The two suprema of absolute values are at most $2M$ by the integral equations for small $e$, so the change of either field from its respective foot is at most $C eM$. Take a left maximizing foot and its reflected right foot. The solution is symmetric by uniqueness in (10), and there $u=u_0$, $U=V>\nu$. Thus $n=U/r>\nu/r$. This gives true interaction on an open set for arbitrarily small positive intervals beyond contact.

## Physical embedding

The continuous tensor integrates to one periodic immersion with the prescribed planar exterior at the unit circle by the frame argument of R1650. This uses the true metric on both pieces. Write $\lambda=\arccos(-p)$ through the waist. Then $\lambda_v=rk^2/\nu$ and
$$
 \sqrt{l^2+m^2}\le\lambda_v .
 \tag{11}
$$
Indeed $rk/\nu\ge1$, since its square is $rQ$ on (1) and $(q^2-p^2)/(1-p^2)$ on (2). Use $4x^2+(1-xw)^2\le(1+xw)^2$ in (7). This also works on the reflected pieces. Consequently the full frame rotates by at most $\lambda$ along a meridian, measured from its planar initial frame. In particular $N_z\ge\cos\lambda>0$ before the waist and $|F_z|\le Z(v)=\int_0^v\nu\,dv$ through it.

The angle of $T$ from its initial horizontal vector is at most $\int_0^{v_c}k\,dv<.81$. For the second part this integral is $-\tau_s<.389$. For the first part use
$$
 \int_0^{y_s}\frac{b\sqrt y}{\sqrt{1-y}\sqrt{1-b^2y^2}}\,dy.
$$
This upper bound is less than $.418$ by $1/\sqrt{1-y}<1.156$ and $1/\sqrt{1-b^2 y^2}\le1+.741(4y)^2$ on the interval, using convexity in $y^2$ and the bound at $y_s$. The horizontal point $F_h$ is within distance $v_c<.479$ of its initial unit vector, so its polar angle differs from $u$ by less than $.50$. Thus the angular derivative of its polar angle is positive and the angle has degree one around every latitude. At fixed physical angle the horizontal radius decreases strictly up to the waist by $N_z>0$ in the open part. These statements give embedding including the waist by continuity and strict decrease on every intervening open interval. A short planar outer annulus fits by the same argument.

Embedding persists on a fixed positive extension through the waist by compactness of the closed parameter interval through $v_c$ and local injectivity of the continued immersion. Indeed distinct coinciding pairs as the extension decreases would have a common limit in the earlier parameter domain, contradicting the local immersion chart there. The annulus admits the strong spatial-$C^2$ isometric motion $F_t(v,u)=R_{-t}F(v,u+t)$ with $R$ a vertical rotation, fixing the whole planar exterior.

At $u_0$ and its opposite the limiting rotational positions at contact are $(0,\pm R,\mp Z_c)$ with
$$
 .302<Z_c<.306.
 \tag{12}
$$
The early integral differs from $(1-\sqrt{1-b^2/16})/b$ by less than $10^{-8}$. The zero-$\delta$ expression increases in $b$ and exceeds $.12932$ at the lower end. For the error use $b y-\nu\le b\delta/2$ and the Lipschitz bound of $\nu/\sqrt{1-\nu^2}$ on these values. On the later part put $D=v_c-v_s$ and $d=-p_s/\sqrt{q^2-p_s^2}$. The height increment is
$$
 D\int_0^1\sqrt{1-z(t)}\,dt,\qquad
 z(t)=p_s^2(1+d^2)t^2/(1+d^2 t^2).
$$
Here $.331<t^{-2}z(t)\le.390(1-.14t^2)$ for $t>0$ by (4) and convexity of $(1+d^2 t^2)^{-1}$ in $t^2$. Use $1-z/2-.16z^2\le\sqrt{1-z}\le1-z/2$ for $0\le z\le.334$ to obtain (12).

## A common exterior and a large material pair

Set the two planar heights at $\pm H_0$ with $H_0=.888$. Use the active surfaces
$$
 (F_h,H_0+F_z),\qquad (F_h,-H_0-F_z)
$$
with the same compensated angle at each time from zero to $\pi$. Use the entire annuli through a fixed sufficiently small positive extension of the waist. Their height ranges are disjoint. Their projected radii are below one except at the two attaching circles by the monotonicity above and compactness near the waist.

Take stationary planar annuli out to radius $1.001$, then turn to a vertical circular cylinder with meridian tangent $(\cos\beta,-\sin\beta)$ going down from the top. Use radius of curvature
$$
 .2941+.000025/\sqrt{\sin(2\beta)},\qquad 0<\beta<\pi/2,
$$
and reflect this bend at the lower end. Its finite extent fits within the available vertical space. Curvature tends to zero at both ends so the attachments to the plane and cylinder are $C^2$. The two integration increments beyond the circular bend are each below $.0001$, since $\int_0^{\pi/2}(\sin 2\beta)^{-1/2}d\beta<4$ by concavity of sine on a half period. On the upper plane add two fixed nonzero smooth graph bumps with support radii $.00008,.00011$ centred at $(1.0005,0)$ and $(0,1.0005)$, of heights below $.00001$, with no open planar portions, for example the R1650 profiles.

The bends and cylinder have distance from the origin at most
$$
 \sqrt{1.001^2+(.888-.2941)^2}+.2941+.0002 < 1.46
$$
by comparison with the circular bend. On an active piece through contact, the component of $F_h$ along the initial outward horizontal radius lies in $[1-v,r]$ by (11). Its other component has magnitude at most $Z$ by the same estimate. Thus the squared distance from the origin is at most $r^2+Z^2+(.888+Z)^2$. Use $r\le1$, $Z<.131$ before the switch and $r\le.75$, $Z<.306$ thereafter. Both bounds are below $1.45^2$. A sufficiently short extension preserves the bound $1.46$ throughout, giving $D_0\le2.92$. This is a connected embedded surface with two inner boundaries. The compact family has positive reach uniformly. A fixed compact $C^2$ embedded surface with smooth boundary admits the two-foot chord estimate of R1653 with some finite constant by Taylor expansion in straightened charts and compactness away from the diagonal. The constants can be chosen uniformly by compactness in strong spatial $C^2$. This gives no quantitative factor of the diameter.

Use the two material points at $u=\pi/2,v=v_c$ on the upper and lower annuli. Their distance changes from $2(H_0-Z_c)$ to $2(H_0+Z_c)$. Even after an arbitrary full Euclidean registration the larger pointwise error is thus at least $2Z_c>.604>.2D_0$. The plane rings are the only maximal connected planar open pieces, distinguished by the two additional missing disks in the upper one. The upper and lower centres and the two different support circles force a congruence to be the identity. At the half turn the upper boundary point of projected angle $\pi/2$ changes height by a nonzero amount. Indeed the angular derivative stays positive on the short extension and the height change tends to $2Z_c$ as that extension decreases. Hence the images have positive discrepancy modulo Euclidean motions.

## Curvature and the closed support bound

For $v\le v_c$ we have $k<2.202$, $A_0=rk^2/\nu<3.37$. The largest value of $k$ is $q^2/J_s$, within $10^{-8}$ of $16(1+b^2/8)/(3\sqrt3 b)$, increasing in the present range. The logarithmic derivative of $A_0$ in $r$ on (2) is $(-3+r^2k^2/\nu^2)/r\le0$ since $r^2k^2/\nu^2=1+(q^2-1)/(1-p^2)$ decreases from $r_s Q_s\le3$. Thus the waist value $q^2/R$ suffices. In a positive sector put $B_0=\nu/r$. For $\kappa=3.42$ a necessary and sufficient condition on each fan half for absolute principal curvatures at most $\kappa$ is
$$
 2(B_0 w-A_0 x)
 \le (\kappa-k^2/\kappa)(1+xw).
 \tag{13}
$$
Indeed the determinant is $-k^2$, so the trace must have absolute value at most $\kappa-k^2/\kappa$. The negative-trace inequality is automatic because
$$
 2(A_0 x-B_0 w)/(1+xw)\le A_0-B_0
 \le\kappa-k^2/\kappa
$$
by $0\le x\le w\le1$, $A_0\ge B_0$ and $A_0B_0=k^2$. The same criterion applies to the opposite copy. On (1), $2B_0\le 2(.81751)/(.75-10^{-11})$ and $k^2\le3.27B_0$, enough for (13). The positive-trace inequality on the later strip requires further control or a change of input.

For this double backing a closure retaining $D_0\le2.92$ already fails at the outward-facing points. There the tangent planes contain the vertical direction. On a closed surface of reach $\rho$ the inner normal ball lies inside the enclosed body, so its top or bottom horizontal support bounds the diameter. Here the two extreme supports give $D_0\ge2(.888+Z_c+\rho)$. With $\rho\ge.1D_0$ this implies $D_0>2.975$. The stronger two-sided obstruction of [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md) concerns attempts to change the backing depth. The simultaneous contact construction and the two actual marked points use the same fixed radial metric and the same exterior throughout.
