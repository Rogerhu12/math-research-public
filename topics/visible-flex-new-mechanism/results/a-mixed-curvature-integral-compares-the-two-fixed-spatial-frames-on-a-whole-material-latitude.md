# A necessary mixed-curvature integral compares both fixed physical frames on one whole latitude

Take a regular $C^2$ isometric immersion of $ds^2+p(s)^2du^2$, $p>0$, and fix two labels of positive angular separation $\delta$ at the same radial station. All quantities in the next statement refer to one connected oriented arc between them. Write $Q_0,Q_1$ for its endpoints in space, $T_i=X_s$ for the two radial unit vectors and $N_i$ for its oriented unit normals. The length is $l=p\delta$ and $K=-p''/p$. Suppose the principal curvatures have absolute value at most $B>0$. In an application to positive reach one may use $B=10/D_{\rm lower}$ for a diameter lower bound forced by these same retained physical data. A smaller trial budget has its own, more restrictive conclusion.

With $y$ denoting arclength on the latitude, set $e=X_u/p$ and $T=X_s$. The tangential component of $T_y$ is $(p'/p)e$ by the metric connection. Write its normal component as $mN$, where $m=\mathrm{II}(T,e)$. Hence
$$
 R=T_1-T_0-(p'/p)(Q_1-Q_0)=\int_0^l m(y)N(y)\,dy.                    \tag{1}
$$
The Gauss equation gives $|K|\le B^2$. For two principal values $k_1,k_2$ in $[-B,B]$ with product $K$, $(B^2-k_1^2)(B^2-k_2^2)\ge0$ gives $|k_1-k_2|\le B-K/B$. The off-diagonal coefficient in any oriented orthonormal basis has absolute value at most half that spectral gap. Consequently
$$
         |R|\le \tfrac12 (B-K/B)l.                                       \tag{2}
$$
At $K=B^2$ the vector $R$ must vanish exactly. The identity is unaffected by reversing the choice of unit normal.

For any fixed unit test vector $a$, $|N_y|\le B$ gives the stronger family of necessary inequalities
$$
 |a\cdot R|
 \le \tfrac12(B-K/B)l \int_0^1
 \min\{1,|a\cdot N_0|+Blx,|a\cdot N_1|+Bl(1-x)\}\,dx.              \tag{3}
$$
It also works for $|a|\le1$. The minimum of the three affine functions of $x$ is concave, so a composite midpoint average gives an upper bound for its integral. An interval enclosure for the two endpoint normals can replace their two absolute projections with rigorous upper endpoints. This keeps the exclusion direction intact. The test uses physical radial tangent **vectors**, including their signs, in (1). An angle-free chord length loses that information.

There is a separate turning cost for the physical tangent $e$. Its derivative satisfies $e_y=-(p'/p)T+\ell N$, where $\ell=\mathrm{II}(e,e)$. Put $k=\sqrt{(p'/p)^2+B^2}$, so $|e_y|\le k$. Given any unit $a$, write $\alpha_i=\arccos(a\cdot e_i)$ and choose nonnegative $l_0+l_1=l$. On the part of length $l_i$ next to endpoint $i$, the spherical distance from $a$ to $e(y)$ is at least $(\alpha_i-ky)_+$ in the distance $y$ from that endpoint. Direct integration with $g(x)=x-\sin x$ gives
$$
 a\cdot(Q_1-Q_0)\le l-
 \frac1k\sum_{i=0}^1\left[g(\alpha_i)-g((\alpha_i-kl_i)_+)\right]. \tag{4}
$$
If $k=0$, the tangent is constant and the two endpoint tangents must coincide. Otherwise (4) holds for every split and every test direction, regardless of winding of the curve in space. The splitting prevents charging the same angular turn twice. Choosing a direction and split numerically, freezing them, and bounding (3) or (4) outward can prove a failure. Passing only a finite family of these tests leaves the full-arc conditions open.

The three equations constrain a future surface only when it retains the specified material marks, radius, endpoint vectors and curvature budget. The bridge interior may otherwise vary arbitrarily. The frozen-turn calculations use rational enclosures of the mathematical meridian integrals. An independently interpolated hard rim or a numerical interior donor carries a separate registration or error-box hypothesis. These necessary inequalities by themselves do not construct an immersion or certify a tube.

## A finite convex change of the common radius at retained physical meridians

Suppose the two physical meridians, their unit-speed parameter $s$, their oriented frames and the angle separation $\delta$ stay fixed. Put $\Delta Q=Q_1-Q_0$, $\Delta T=T_1-T_0$ and $\Delta N=N_1-N_0$. The quantities $p,p',c=p''$ may now vary. Multiplying (2) by $p>0$ gives
$$
 |p\Delta T-p'\Delta Q|\le {\delta\over2}\,q(p,c),\qquad
 q(p,c)=Bp^2+pc/B.                                                        \tag{5}
$$
On a positive-curvature latitude let $\sigma$ denote the common sign of its oriented second form. The two eigenvalues of that form lie in the signed interval with endpoints $\sigma K/B,\sigma B$. Thus for $h=\sigma(B+K/B)/2$ and $d=(B-K/B)/2$ the shifted shape operator has norm at most $d$. The vectors $N_y+h e=-(\ell-h)e-mT$ and $T_y-(p'/p)e=mN$ are orthogonal, and each length is at most $d$. Integrating their two-column operator gives the sharper necessary inequality
$$
 \left\|\left[
 p\Delta N+{\sigma\over2}(Bp-c/B)\Delta Q,\;
 p\Delta T-p'\Delta Q\right]\right\|_{\rm op}
 \le {\delta\over2}\,q(p,c).                                               \tag{6}
$$
This is the integrated two-column estimate used for the distinct registered spindle mirrors. Its sign requires a true choice of common normal and definite second form. Reversing that normal reverses the first column. For each proposed strictly positive $p$ the scalar Gauss test $-B^2p\le c\le B^2p$ still applies. At $K=B^2$ (6) requires both columns to vanish. Formula (5) applies at either sign of $K$.

At any reference $(p_0,c_0)$ write $x=p-p_0$, $y=c-c_0$. The concave quadratic
$$
 q_-(p,c)=q(p_0,c_0)+(2Bp_0+c_0/B)x+(p_0/B)y-y^2/(4B^3)
$$
satisfies the exact identity $q-q_-=B(x+y/(2B^2))^2$. Replacing $q$ by $q_-$ in (5) or (6) therefore guarantees the corresponding necessary inequality for the proposed radius. At the reference the two right sides agree through first order, including when the matrix norm has a multiple maximizing direction. This statement compares the two functions and their directional derivatives. It does not assert equality of tangent cones at a degenerate feasible point.

For affine radius data $p,p',c$ at fixed $s$, introduce scalars $v,t$ with $v\ge y^2/(4B^3)$ and $0\le t\le(\delta/2)(q(p_0,c_0)+Dq(x,y)-v)$. The vector-norm row of (5) is a second-order cone; the matrix row of (6), with the displayed $3\times2$ matrix $A$, is equivalent to the affine semidefinite condition
$$
 \begin{pmatrix}tI_3&A\\A^\top&tI_2\end{pmatrix}\succeq0 .
$$
This gives a finite convex restriction in any fixed sign chamber. If a candidate may change the sign of $K$, enforce (5) everywhere and assign (6) only to specified positive-curvature intervals whose signs are separately controlled. When $p''=z f_0 f_1$ with fixed turns $f_i$ and fixed initial radius and slope, $p,p',c$ depend affinely on the coefficients of $z$. Bounds at finite selected stations protect those stations. A full interval claim additionally requires all-station enclosure or polynomial positivity. If the hard curves themselves violate a signed tangent-ball condition at the required radius, changing the reference profile cannot remedy that violation.
