# The actual small spindle closes across the whole positive-curvature transition and the long flat annulus

**状态：已证明。** 指定 $\sigma=.21$ 的完整真实正端 reach 大于 $.36$；末节对实际拟合参数盒给统一大于 $.26$ 的较弱界。未闭中桥与全时族仍开放。

Use the single fixed material and physical spindle of [the two-axis construction](R938-a-small-round-polar-metric-with-a-physical-two-axis-bridge-of-common-length.md), with $\sigma=.21$, $h=10/11$, unit spherical radius, intrinsic disk angle $.10$ and pole height $1.155$. On the pole side the same physical spindle first extends to disk angle $.16$. It then extends as an exact isometric $C^2$ embedding across the entire $.04$ transition of nonconstant positive Gauss curvature, up to its circle of zero Gauss curvature. From that circle it extends through the whole adjacent flat annulus of width $x_+>.35$. The resulting compact physical disk, including its outer boundary, has reach **greater than $.36$**. It has one polar point and one set of actual outer positions, frames and shape traces. This is a statement about the prescribed off-axis spindle on the fixed metric, without assuming a closing solution on the remaining bridge or transferring any reach from the rotational reference.

## An outward regular system on the positive transition

Use the inward meridian coordinate $t$, $g=dt^2+p^2du^2$, $v=p'$, $L_0=\sqrt{1-v^2}$ and $l_0=L_0/p$. The second form entries in the circumferential/inward orthonormal frame $(e,T)$ are $l,m,n$, with normal $N=T\times e$. Write $n_0=-p''/L_0$ and $b=n_0/l_0$. On this transition $v=-\sin\beta<0$, $n_0=\beta'=S$ rises from zero to one in the inward direction, and $p''=-n_0\cos\beta$. At the inner end $p=\cos\beta=\sin(.16)$. At a point of this ramp, with inward endpoint $t_f$,
$
 p=\sin(.16)+\int_t^{t_f}\sin\beta,\qquad
 L_0=\sin(.16)+\int_t^{t_f} n_0\sin\beta .
$
Thus $p\ge L_0$, and $L_0-n_0(t)p\ge0$ by the monotonicity of $n_0$. In particular $0\le b\le1$, and $b\ge1/2$ on the inner half of the transition. All these bounds include the true zero-curvature endpoint.

Put $x=\int_t^{t_f}p(\xi)^{-1}\,d\xi$, so that $\partial_x=-p\,\partial_t$. Set
$
 l=l_0(1+r),\qquad m=l_0 w,\qquad n=\frac{n_0+l_0 w^2}{1+r}.
$
This gives $ln-m^2=K=-p''/p$ identically. The full two Codazzi equations $(pl)_t=(p^2m)_u/p^2+v n$, $(p^2m)_t=(pn)_u$ are exactly
$
 r_x=-w_u+2vb\,r-vP,\qquad w_x=b r_u-P_u+v(1+b)w,\qquad
 P=\frac{w^2+b r^2}{1+r}.
$
No derivative of $b$ occurs. For example $pL_0'/L_0=vb$. The system is therefore regular all the way to $b=0$. Reconstruction from this system uses full Gauss and both Codazzi equations, not just a linearized curvature field.

## The actual angular data and an analytic estimate

For real $r,w$ put $Z=r+iw$ and use the periodic Wiener norm
$
 E=\sum_{j\in\mathbb Z}e^{\eta|j|}|Z_j|,\qquad
 M=\sum_j |j|e^{\eta|j|}|Z_j|,\qquad H=\sum_j j^2e^{\eta|j|}|Z_j|.
$
Conjugation preserves each norm, so those of $r,w$ are separately bounded by the corresponding quantities for $Z$. At $x=0$ the real polar data are from the true spindle at angle $.16$; there $l_0=1$. Let $c=\cos(.16)$, $a=1-\sin^2(.16)\cos^2u$, $\zeta=e^{-2iu}$ and $\epsilon=(1-c)/(1+c)$. The spindle's shape in the same $(e,T)$ frame gives exactly
$
 Z=\sqrt{1+D^2}-1+D\frac{\zeta-\epsilon}{1-\epsilon\zeta},
 \qquad D=\frac{.21}{2\sqrt{a(a+.21)}}.
$
Indeed the trace-free part of $l+im$ is $(\lambda-\lambda^{-1})(c\cos u-i\sin u)^2/(2a)$, with $\lambda=\sqrt{1+.21/a}$. This identity retains cancellations in the constant and circular harmonics.

At $\eta_0=.4$ one has $E(0)<.23$ and $M(0)<.47$. Here are direct bounds. Let $d=1-a$, $q=e^{.8}<2.226$, $\epsilon<.00644$. Then $\|d\|_{\eta_0}=\sin^2(.16)(1+q)/2<.0411$, and $\|d_u\|_{\eta_0}<.057$. Nonnegative binomial majorants give $\|D\|<.09920$, $\|D_u\|<.00540$ by differentiating the two inverse square roots. The corresponding bounds for $\sqrt{1+D^2}-1$ and its derivative are $1-\sqrt{1-.09920^2}<.00494$ and $.00054$. The Möbius factor has norm at most $\epsilon+(1-\epsilon^2)q/(1-\epsilon q)<2.266$ and its derivative has norm at most $2q/(1-\epsilon q)^2<4.585$. Hence $E(0)<.00494+.09920(2.266)<.23$ and $M(0)<.00054+.00540(2.266)+.09920(4.585)<.47$.

The derivative-linear part of the equation for $Z$ is $i[(1+b)Z_u+(b-1)\overline Z_u]/2$. Its norm contributes at most $M$. The zero-order linear part is $v[(1+3b)Z+(b-1)\overline Z]/2$ and contributes at most $-2|v|bE$ to the upper norm derivative: keep its real scalar diagonal term on each Fourier coefficient and bound the conjugate term by the triangle inequality *after* summing. This also applies to $M$. For the nonlinear term write $w^2+br^2=bZ\overline Z+(1-b)w^2$. Majorize $P$ by the single positive series $f(E)=E^2/(1-E)$. Product convolution and $|j+k|\le |j|+|k|$ then give the first derivative bound $f'(E)M$ and the second bound $f'(E)H+f''(E)M^2$. Since $|v|\le1$, the continuous upper-derivative inequalities on $E<1$ are
$
 \begin{split}
 D^+E&\le [\eta'+(1-E)^{-2}]M+f(E)-2|v|bE,\\
 D^+M&\le [\eta'+(1-E)^{-2}]H
       +\frac{2M^2}{(1-E)^3}+\big[(1-E)^{-2}-1-2|v|b\big]M .
 \end{split}
$
They hold also for symmetric Fourier Galerkin projection, including at coefficients which are zero.

Choose $\eta=.4-x/.77^2$. In outward arclength $y$ along the ramp, $p\ge\sin(.16)+y\cos(.18)$. The total $x$ is below $.226$. Its first half has $.111<x_1<.120$, using $p\le\sin(.16)+.02$ for the lower bound and the logarithmic integral of the preceding lower support for the upper bound. The second half has $x_2<.112$, since $p\ge\sin(.16)+.02\cos(.18)$. These estimates follow for example from $\sin(.16)>.1593$ and $\cos(.18)>.9838$. The residual analytic width exceeds $.018$.

While $E\le.23$, its first-half derivative is at most $-(.983-.23/.77)E$, whence $E(x_1)<.214$. On the second half its possible increase is at most $.112(.23)^2/.77<.008$. This closes the bootstrap. For $M$ use $2/.77^3<4.39$. Its quadratic majorant on the first half has linear coefficient at most $-.295$, on the second at most $.687$. Starting at $.47$, the solution of $Y'=4.39Y^2+cY$ shows $M(x_1)<.605$, $M(x_1+x_2)<.95$. For example with $c=-.295$ take the increasing positive solution at $.120$ and use $e^{-.295(.120)}<.966$ and $[1-e^{-.295(.120)}]/.295\le.120$. On the second half $e^{.687(.112)}<1.081$ and $[e^{.687(.112)}-1]/.687<.1165$. The resulting bound is $.605(1.081)/(1-4.39(.605)(.1165))<.95$.

For existence, project the nonlinear equations to $|j|\le m$ and start at the projected true data. The estimates just proved bound these real-coefficient-compatible systems uniformly for the whole interval; their denominators stay uniformly away from zero. On every smaller fixed angular strip the exponential bounds give uniformly summable tails for all angular derivatives. The equations bound the time derivatives there, so a diagonal Arzelà–Ascoli limit satisfies the full equations and the given initial data. Coefficient multiplication and reciprocals pass to the limit by the same algebra bounds. The equations also give classical time regularity and one-sided limits of the required derivatives. At the sphere end the shape agrees with the physical spindle in the same oriented coordinate. At the other end it has $K=0$, $l>0$. Integrate the Gauss–Weingarten equations from the actual inner circle. Their flatness gives independence of path on the universal cover, and the circle monodromy is the identity because it is the identity on the true spindle. This reconstructs a periodic isometric immersion with the prescribed true frame, position and matching second jets. No quotient by separate meridian rigid motions is taken.

## The full flat outlet, its curvature and its reach

At the zero-curvature outlet put $p_*=\sin(.16)+\int_{\rm ramp}\sin\beta>.1986$, and $\theta=\arg(1+Z)=\arctan(m/l)$. The estimates give
$
 |\sin\theta|\le .23,\qquad |\theta_u|\le .95/.77<1.24.
$
The adjoining material is exactly flat with $a_0=p'=-\cos(.18)$. Moving outwards, $p$ increases from $p_*$ to $p_*+|a_0|x_+$, where $x_+<.37$. Therefore $c_*=p_*/p>.35$. In the Euclidean development of this cone the zero-curvature direction is the straight generator with tangent proportional to $T-\tan\theta\,e$. Label its initial angular address by $\xi$. At an outer circle its angular address is
$
 u=\xi-\frac{\theta(\xi)-\arcsin(c_*\sin\theta(\xi))}{a_0},
 \qquad
 J=\partial_\xi u=1-\frac{\theta'}{a_0}
 \left(1-\frac{c_*\cos\theta}{\sqrt{1-c_*^2\sin^2\theta}}\right).
$
This follows by resolving the straight line's conserved transverse distance $p_*\sin\theta$ in polar coordinates of the developed plane. It has the same formula for either sign of $a_0$, with $t$ following the corresponding signed direction on the generator. Equivalently use the signed straight-generator construction in [the developed-cone result](R938-a-true-noncircular-negative-shoulder-crosses-to-a-developed-flat-cone-with-its-normal-tube.md). Since $|\cos\theta|>\sqrt{1-.23^2}>.973$, the factor in parentheses belongs to $[0,1-.973c_*]$. Thus
$
 J\ge1-1.261(1-.973c_*)>.16,\qquad c_*/J<2.09 .
$
For the last bound, the ratio $c_*/[1-1.261+1.261(.973)c_*]$ decreases for $c_*>.35$. The increasing degree-one angular map has a global inverse. For clarity, take the initial unit vector $V=\cos\theta\,T-\sin\theta\,e$. Compare the actual ruled surface $\Gamma(\xi)+dV(\xi)$ with the analogous straight lines in the planar development. Along the initial rim both $\Gamma'$ and $V$ have the same intrinsic components, and $V'$ is tangent since $II(e,V)=0$. Its components are the intrinsic covariant derivative computed in the same first form. The three coefficients of each ruled metric, obtained from $\Gamma'+dV'$ and $V$, agree exactly with the planar coefficients. The angular Jacobian just bounded ensures regularity. At the initial side the circumferential normal curvature is that of the actual rim, and the rank-one tensor with this entry and kernel $V$ is unique. Hence all second jets match. The rim normal stays constant on each straight ruling. In particular its outer full shape and frame are now determined by the actual cap construction.

The cone has rank-one form. At the foot and current material circles $|N_\xi|=p_*l_*/\cos\theta$ and $|N_u|=p l/\cos\theta_p$, where $\sin\theta_p=c_*\sin\theta$. Since $N_u=N_\xi/J$, its nonzero principal curvature has magnitude
$
 |\lambda|=\frac{c_*}{J}\frac{l_*}{\cos\theta\,\cos\theta_p}
 \ <\ 2.09\,\frac{(.18/.1986)(1.23)}{1-.23^2}\ <2.50 .
$
On the preceding curved ramp $l_0\le1$, $n_0\le1$. Hence $l\le1.23$, $|m|\le.23$ and $0\le n\le(1+.23^2)/.77$, giving both principal magnitudes less than $1.60$. The actual spindle out to $.16$ has principal magnitudes below $1.11$. Its inward normal at the physical pole is vertically downward. The normal tilt on the spindle is bounded by $1.11(.16)$ and the whole curved ramp adds at most $1.60(.04)$. The flat annulus transports exactly those normals. Thus the complete actual disk has normal tilt smaller than $.25$ from downward vertical.

Projection to the horizontal plane is therefore locally invertible. Every latitude has a regular horizontal projection. In the $(e,T,N)$ orientation, $e_u=-vT+plN$, so the signed turning of its horizontal tangent has the sign of $vN_z+plT_z$. On the flat annulus $|v|>.983$, $N_z<-\cos(.25)$, $|T_z|<\sin(.25)$ and $p<.57$, $l<2.50$. The expression is strictly positive. Only the outer boundary needs this sign. Its projected tangent has turning number one by regular homotopy from a small polar circle. Strictly positive turning through $2\pi$ makes this projected boundary a strictly convex simple curve. Degree of the locally invertible disk projection now gives one preimage of every interior point and none outside. Interior points cannot map to boundary because their images are open. The entire physical disk is a single graph over that convex domain, including its boundary.

For its height graph $z=F(y)$, $\|D^2F\|\le\|S_X\|/|N_z|^3<2.50/\cos^3(.25)<2.76$. The convex-domain Taylor estimate consequently bounds every two-point signed surface-normal quotient by $2.76$. This also controls nearest points on the boundary of the compact disk. Indeed, for a unit proximal normal $\nu=(\nu_h,\nu_z)$ at $y$ and any domain point $y'$, first-order optimality along the lifted straight segment gives $(\nu_h+\nu_z\nabla F(y))\cdot(y'-y)\le0$. Taylor's formula bounds the remaining normal component by $2.76|y'-y|^2/2$, hence by $2.76$ times half the squared spatial chord. If one ambient point at distance $d<1/2.76$ had two nearest points, the squared-distance equality would contradict this strict inequality. Thus the compact embedded piece has reach at least $1/2.76>.36$. The reflected lower component and the upper component also have mutual clearance. Every upper point lies on a unit material meridian at intrinsic distance at most $.16+.04+.37=.57$ from the pole at height $1.155$. Because the normal tilt is less than $.25$, the vertical speed of this tangent is at most $\sin(.25)$, and the upper height exceeds $1.155-.57\sin(.25)>1.01$. The two compact components are separated by more than $2.02$. Their disjoint union therefore retains reach greater than $.36$. Normal clearance against the missing middle annulus requires its actual geometry.

The full mixed-bridge run may independently approximate these endpoint data. The theorem removes the positive transition and the entire long flat annulus from the unknown side of an exact single-disk construction. It gives no closing solution on the remaining curved middle annulus, and makes no global material-motion claim.

## Uniform recovery for the actual fitted spindle interval

The compact boundary solve permits $\sigma\in[.19,.23]$ and pole height in $[1.14,1.17]$ on the **same** $p$. Its complete physical pole end, including the full $x_+$ flat interval, exists over that entire range. Here an explicit weaker uniform reach bound is $.26$.

Use the formula for $Z$ at $\eta_0=.4$ above with its actual $\sigma$ in $D=\sigma/(2\sqrt{a(a+\sigma)})$. The binomial bounds for $D,D_u$ increase in $\sigma$ after bounding $\|1-a\|<.0411$; alternatively use the numerator $.23$ and the denominator $.23$ at that maximum, and bound logarithmic derivative factors separately at $.19$. These give $\|D\|<.1078$, $\|D_u\|<.00591$, and hence $E(0)<.251$, $M(0)<.51$ with the same Möbius estimates. Subdivide the outward ramp into four arclengths of $.01$. The following are rational rounded bounds in order from the spherical side. The lower bounds for $b$ follow from $b\ge n_0$, monotonicity, and $S(.25)=.070556640625$.

| quantity | first | second | third | fourth |
|---|---:|---:|---:|---:|
| clock length less than | .0611 | .0577 | .0546 | .0518 |
| lower bound for $b$ | .929 | .5 | .0704 | 0 |
| bound for $E$ on the segment | .251 | .231 | .225 | .230 |
| upper bound for $M$ at exit | .563 | .648 | .793 | 1.011 |

The clock upper bounds use $\log(1+.01\cos(.18)/p_{\rm left})/\cos(.18)$ with $p_{\rm left}\ge \sin(.16)+.01(i-1)\cos(.18)$. The first and second clock lengths are greater than $.0590$ and $.0557$ respectively, from $p\le\sin(.16)+.01i$. On each segment take $-\eta'=(1-E_{\rm cap})^{-2}$ using its tabulated bound. The sum of the four possible losses is less than $.385$. For the $E$ row, the first exit is at most $.251\exp[-(2(.9838)(.929)-.251/.749)(.0590)]<.231$. The second is below $.231\exp[-(.9838-.231/.769)(.0557)]<.223$. The third grows by at most $.0546[.225^2/.775-2(.9838)(.0704)(.225)]<.0019$ (use the maximum on $0\le E\le.225$); the fourth by at most $.0518(.230)^2/.770<.0036$. This closes all four caps. For the $M$ row use the increasing positive Riccati majorant with $a=2/(1-E_{\rm cap})^3$ and $c=(1-E_{\rm cap})^{-2}-1-2(.9838)b_{\rm lower}$. Its exit from $m$ over time $T$ is $m e^{cT}/[1-a m(e^{cT}-1)/c]$ (continuous value at $c=0$). Substituting the previous row's exit and each indicated maximal clock length gives the displayed bounds; all four denominators are positive. The same Galerkin construction therefore applies.

At the flat outlet $|\theta'|<1.011/.77<1.314$. The factor $1.261$ in the earlier lower bound for $J$ may now be replaced by $1.336$. Thus $J>.118$ and $c_*/J<2.95$. The flat curvature is below $3.49$, and on the ramp it is below $1.68$ by the cap $E\le .251$. The true spindle bounds and the ramp length again keep the downward normal within $.25$ everywhere, also on the straight rulings. The horizontal turning numerator at the outer boundary remains positive since $.983\cos(.25)-.57(3.49)\sin(.25)>0$. The same convex-graph proof gives the strict reciprocal Hessian bound $\cos^3(.25)/3.49>.26$. The lower heights $1.14-.57\sin(.25)>.99$ separate the two reflected components. These uniform, weaker constants do not replace the sharper $.36$ bound for the specified $\sigma=.21$.

## The actually selected spindle has the sharper end radius

The actual frozen compact return selected $\sigma=.19,H=1.17$ in run 47019727451. It enjoys the stronger end-piece reach bound $>.36$. Indeed put $a_\eta=1-\|1-a\|_{\eta_0}>0$. The positive-series majorants used above give
$$
 \|D\|_{\eta_0}\le\frac{\sigma}{2\sqrt{a_\eta(a_\eta+\sigma)}},\qquad
 \|D_u\|_{\eta_0}\le
 \frac{\|(1-a)_u\|_{\eta_0}\,\sigma(2a_\eta+\sigma)}
 {4a_\eta^{3/2}(a_\eta+\sigma)^{3/2}}.
$$
Both displayed right sides increase with $\sigma>0$; differentiating the second after dropping its positive constant gives numerator $2a_\eta^2+a_\eta\sigma+\sigma^2/2>0$. The Möbius bounds are independent of $\sigma$, so the initial $E<.23,M<.47$ at $.21$ apply also to $.19$. Every subsequent ramp and cone comparison uses the fixed $p$ and those bounds. Translating the pole to $H=1.17$ changes no curvature or one-piece reach and increases the two reflected pieces' clearance. This stronger estimate still covers only the actual complete polar ends, not the missing middle or its mixed normal chords.
