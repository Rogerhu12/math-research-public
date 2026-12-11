# R1715. The leading metric at a fractional saddle pole admits the full finite phase reversal

**Status: proved.** The two exact isometric images in [R1711](R1711-explicit-jacobi-spheres-with-two-angular-kernels-and-distinct-isometric-images.md) have a fractional saddle at each pole. The leading three metric rows admit a strongly spatially $C^2$ deformation across the whole phase interval that reverses this saddle. The construction matches the full angular dependence of those rows. It also supplies an explicit horizontal position correction and its uncancelled error.

Use true horizontal material coordinates $(x,y)=(r\cos q,r\sin q)$ in the tangent plane. The leading normal height at the north pole of the initial image is $f_0=r^d A_0(q)$ with $A_0=c\cos 2q$, $c\ne0$, $2<d<4$. The background axis height has exponent $2/(1-\chi)>d$. The powers of the primary horizontal correction give derivative order $d+2\chi/(1-\chi)>2d-2$, since $d=(\sqrt{4-3\chi^2}-\chi)/(1-\chi)$. Higher modes have still larger exponents. Consequently the first nonconstant tensor of the actual common metric in these coordinates is $df_0\otimes df_0$ of order $r^{2d-2}$.

## Four moving zero rays

For $f=r^d A(q)$, the determinant of its Euclidean Hessian in the radial orthonormal frame is
$$
 \det D^2 f=(d-1)r^{2d-4}
 [d A(A''+d A)-(d-1)(A')^2].
$$
Define $C(q)$ by setting this expression for $A_0$ equal to $-d^2(d-1)C(q)r^{2d-4}$. The two angular coefficients $d(4-d)c^2$ and $4(d-1)c^2$ are strictly positive, so $C>0$. It is smooth and has period $\pi/2$.

Rotate the four consecutive zeros of $A_0$ by an amount $\theta\in[0,\pi/2]$. On each of the four moving intervals $(a,a+\pi/2)$ solve
$$
 -w''-w=C(q)w^{1-2d},\qquad w>0,\qquad w(a)=w(a+\pi/2)=0.
$$
Then give $A_\theta=\pm w^d$ alternating signs, starting at $\theta=0$ with the signs of $A_0$. On each open interval this substitution gives precisely the original prescribed Hessian determinant.

Here are the existence, uniqueness and endpoint estimates for this singular equation. Put $\alpha=1/d$, $v=k\sin(2(q-a))^\alpha$. Direct differentiation gives
$$
 (-v''-v)v^{2d-1}
 =k^{2d}\left[4\alpha(1-\alpha)+(4\alpha^2-1)\sin^2(2(q-a))\right].
$$
The bracket has minimum $4/d-1>0$. Two fixed positive choices of $k$ therefore furnish a subsolution and a supersolution for every interval and angle. On truncated compact subintervals use the values of the lower barrier as boundary data and solve between the two barriers. For clarity, on a given truncation the unknown stays in a fixed positive range; add a sufficiently large multiple of $w$ to both sides so the right side is increasing there, invert the positive Dirichlet operator $-\partial_q^2+M$, and iterate from the lower barrier. Interior compactness and the barriers give a solution on the open interval with continuous zero traces. If $w_1>w_2$ somewhere, then on every such component $-u''-u<0$, $u=w_1-w_2>0$ with zero traces. Dividing by $\cos(q-a-\pi/4)>0$, which solves $-h''-h=0$, and taking a positive interior maximum excludes this. Thus the solution is unique. Translated to a fixed interval the forcing depends continuously on $\theta$. Multiplicatively close positive functions $C$ lead to multiplicatively close solutions by scaling a solution by $(1\pm\varepsilon)^{1/(2d)}$ and comparing.

Near a left endpoint set $s=q-a$, $A=w^d$, and
$$
 E=(w')^2+w^2-\frac{C}{d-1}w^{2-2d},
 \qquad E'=-\frac{C'}{d-1}w^{2-2d}.
$$
The barrier gives $A\asymp s$. The energy identity first gives $E=O(s^{-1+2/d})$ and hence
$$
 (A')^2=d^2\left[C/(d-1)+A^{2-2/d}E-A^2\right].
$$
The positive sign of $w'$ near the left endpoint follows from concavity, positivity and the zero trace. It follows that $A'=s_0+O(s)$ and $A=s_0s+O(s^2)$, where $s_0=d\sqrt{C(a)/(d-1)}$. With $C_1=C'(a)$ a further integration gives
$$
 E=\frac{C_1s_0^{-2+2/d}}{(d-1)(1-2/d)}s^{-1+2/d}+O(1).
$$
Thus $A'=s_0+s_1s+O(s^{2-2/d})$ with $s_1=d^2C_1/[s_0(d-2)]$. Substitution into
$dAA''=(d-1)(A')^2-d^2A^2-d^2C$ gives $A''=s_1+O(s^{1-2/d})$. The same argument from the other endpoint, with the coordinate and chosen signs restored, gives the intrinsic endpoint formulas
$$
 |A'|=d\sqrt{C/(d-1)},\qquad
 A''=\frac{d^2 C'}{(d-2)A'}.
$$
The adjacent alternating signs give matching one-sided first and second derivatives. These estimates are uniform in $\theta$, since the barrier constants, interior value and derivative bounds, and $C^2$ bounds for $C$ are uniform. Interior ODE convergence together with the uniform endpoint estimates yields continuous dependence into $C^2$ on each translated closed interval. Periodicity then gives strong $C^2$ continuity across the moving four seams. Uniqueness identifies the starting solution with $A_0$ and the terminal one with $-A_0$ after the four-interval sign shift. Each height extends across $r=0$ in spatial $C^2$, with vanishing second derivatives there, uniformly in $\theta$.

## Three physical tensor entries

Write $e_q^*=r\,dq$ for the angular unit covector in the tangent plane and $m=2d-1$. The exact angular determinant identity gives
$$
 df_\theta\otimes df_\theta
 =\frac{d}{2m}D^2(f_\theta^2)
  +\frac{d^2C(q)}{m}r^{2d-2}e_q^*\otimes e_q^* .
$$
Indeed the $rr$ and $rq$ entries follow by differentiating $r^{2d} A^2$; the remaining coefficient is exactly $[ (d-1)(A')^2-dA(A''+dA)]/m$. Consequently the genuine Cartesian maps
$$
 U_\theta=\frac{d}{4m}\nabla(f_0^2-f_\theta^2),\qquad
 F_\theta=(x+(U_\theta)_1,y+(U_\theta)_2,f_\theta)
$$
satisfy the exact identity
$$
 (dF_\theta)^T dF_\theta
 =I+df_0\otimes df_0+(dU_\theta)^T dU_\theta .
$$
Although $A_\theta$ is only asserted to be $C^2$ at the rays, both $A^2$ and $AA'$ as used in the two polar components of $U$ are $C^2$. In fact
$(AA')'=(2d-1)(A')^2/d-dA^2-dC$ is $C^1$. The same identities give strong $C^2$ continuity of $F_\theta$. The last tensor is $O(r^{4d-4})$ in the orthonormal frame, uniformly over the finite phase. Both endpoint horizontal corrections vanish. These maps give an embedded graph on a fixed sufficiently small disk by the uniform smallness of $DU$. This is a full-angle solution of the leading pole problem with its remaining error displayed explicitly. The higher terms of the actual R1711 metric and the annular and global matching are still required.

## An exact radial disk for comparison

A different physical disk gives an elementary finite example when the angular forcing is constant and the leading height is exactly quadratic. Fix $k>0$. In material coordinates on a disk define
$$
 g=dx^2+dy^2-k(x\,dx+y\,dy)^2 .
$$
For $a b=-k$ take the actual positions
$$
 F_{a,b}(x,y)=
 \left(\int_0^x\sqrt{1-(k+a^2)s^2}\,ds,       \int_0^y\sqrt{1-(k+b^2)s^2}\,ds,       \tfrac12(ax^2+by^2)\right).
$$
On $r<R$ with $R^2(k+\max(a^2,b^2))<1$ both horizontal coordinates are strictly monotone and give a single embedded graph. Direct products of the two tangent vectors give $g$ at every point. A compact interval of $a>0$ admits one common positive $R$, while material rotations on that disk supply a second phase since $g$ is radial. The center is the unique point maximizing intrinsic $K$ on this disk: in circumference radius $r$, $K=-k/(1-kr^2)^2$. The squared norm of the second form at the center is $a^2+b^2$. Therefore changing this value gives noncongruent images. This separable translation-surface disk supplies an exact curved boundary trace. Its enclosing closed surface and global tube would have to be supplied by another construction.

## A finite disk with a whole two-sided normal-chord bound

Take $k=a=1$, $b=-1$, and $R=3/5$. For each coordinate put $s(u)=\sqrt{1-2u^2}$ and $s_R=\sqrt7/5$. For every distinct pair of material points $p,q$ in the closed disk, let $v=q-p$, $m=(q+p)/2$, $\omega=v/|v|$. Their two horizontal differences are $v_i\bar s_i$, where $\bar s_i$ averages $s$ along the corresponding coordinate segment. Since $1-s(u)\le c u^2$ with $c=2/(1+s_R)<80/61$,
$$
 \bar s_i^2\ge 1-2c(m_i^2+v_i^2/12).
$$
The vertical difference is $m_xv_x-m_yv_y$. The symmetric matrix with diagonal $(2c-1)\omega_x^2,(2c-1)\omega_y^2$ and off-diagonal $\omega_x\omega_y$ is bounded above by $(2c-1)I$: the complementary determinant is $\omega_x^2\omega_y^2((2c-1)^2-1)\ge0$. Using $|m|^2+|v|^2/4\le R^2$ and $2c/3\le2c-1$ now gives
$$
 |F(q)-F(p)|^2\ge[1-(2c-1)R^2]|v|^2>\tfrac{634}{1525}|v|^2.
$$
The unit normal at $p$ is $(-p_x s(p_y),p_y s(p_x),s(p_x)s(p_y))/\sqrt{1-|p|^2}$. For every intermediate $x$ on the segment,
$$
 |N(p)\cdot F_{xx}(x)|\le[2R|p_x|/s_R+s(p_x)]/\sqrt{1-R^2}
 \le 1/[s_R\sqrt{1-R^2}]<50/21 .
$$
The bracket increases with $|p_x|\le R$ and at $R$ equals $1/s_R$. The same estimate holds for $F_{yy}$ and $F_{xy}=0$. Taylor's formula followed by the chord lower bound gives
$$
 \frac{|F(q)-F(p)|^2}{2|N(p)\cdot(F(q)-F(p))|}>
 \frac{13314}{76250}>0.1746
$$
whenever the denominator is nonzero. Directly the two diagonal second coefficients have magnitudes $s(p_y)/(s(p_x)\sqrt{1-|p|^2})$ and its interchange. The metric has smallest eigenvalue $1-|p|^2$, giving $\sup|S|\le1/[s_R(1-R^2)^{3/2}]<3.70$. The strict chord bound persists with a smaller strict margin for $a$ sufficiently close to $1$ by the same bounds on first and second derivatives.

At $a=1$, a quarter material turn and inverse horizontal rotation exchange the two pairs of rim heights $\pm0.18$. If a proposed receiver has a fixed label on the axis at height $-0.60$, assign weight $0.90$ equally over the four rim points and the rest to the receiver label. The vertical cross-covariance after centering is $0.9(0.1)(0.6)^2-0.9(0.18)^2>0$ and both horizontal covariance entries are positive. The minimizing full Euclidean pose is the aligned one, so the supremum marked displacement is at least $0.36\sqrt{0.9}>0.341$. At these parameter values both ordered-pair and mark margins therefore meet the stated fractions for a hypothetical completed body with $D_0\le1.70$. Its shoulder, receiver and cross-piece tube must still be constructed on that same body.
