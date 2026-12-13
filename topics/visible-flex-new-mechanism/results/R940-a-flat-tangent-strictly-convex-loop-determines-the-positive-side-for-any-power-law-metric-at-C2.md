# A flat tangent strictly convex loop determines the positive side for any power-law metric at $C^2$

**Proved.** Consider a pair of $C^2$ isometric immersions with the same metric on a collar $0\le s<\varepsilon$, $\theta\bmod 2\pi$. Suppose both have the same position on $s=0$, a planar simple closed curve of strictly positive curvature, and the same tangent plane there, equal to the plane of the curve. Let both immersions go to the exterior of the planar domain in horizontal projection. Suppose for some $q>0$
$$
                  c s^q\le K(s,\theta)\le C s^q,\qquad
                    0<s<\varepsilon                                       \tag{1}
$$
with positive constants $c,C$. Here $s$ is any regular transverse coordinate and $K$ is the common Gauss curvature. Then after a possible reflection in the plane the immersions agree on a smaller full collar and throughout the connected positive region to which both extend. No radial metric, power series, or derivatives of $K$ are required.

For example, a rigid flat patch cannot feed a nontrivial continuous isometric motion directly into such a positive shoulder. Both first and second derivatives of the height may vanish on the whole rim. For a round flat tangent inlet of a radial metric the conclusion forces the angular action to be by spatial rotations. Thus one cannot join this inlet to the [large nonround positive band](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) through only this positive region. Through additional radial passages satisfying the [round propagation theorem](R940-one-round-orbit-propagates-across-every-simple-change-of-curvature-on-a-C2-closed-surface.md) rotation continues as well. The argument does not treat a mixed-sign collar, a curved inlet or a flat-to-positive transition of infinite order.

## 1. Mean surface and height difference

Let $\Omega$ be the planar domain and choose vertical signs so both immersions $X_1,X_2$ are locally convex graphs with positive definite height Hessian on the open collar. This is possible by local invertibility, compactness, the prescribed projection side, and $K>0$. For either graph write its planar coordinate as $x$, $d$ for signed distance from $\partial\Omega$ positive outside, and $u$ for height. Uniformly $d\asymp s$. We have $u=Du=0$ at the boundary. Extending by zero over $\overline\Omega$ gives a convex function on a small outer enlargement, as is seen along lines. The graph curvature formula gives
$$
                c_1 d^q\le\det D^2u\le C_1 d^q,\qquad d>0 .                 \tag{2}
$$
The elementary estimate in Section 3 will give
$$
                            |Du|\le C_2 d^{(q+1)/2}.                         \tag{3}
$$

Set $Z=(X_1+X_2)/2$ and $U=(X_1-X_2)/2$. The first derivatives of the immersions coincide along the rim by the metric, the prescribed positions and the projection side. Hence on a thin full collar we can use the horizontal projection of $Z$ as planar coordinates $x$ and write
$$
                        Z=(x,z(x)),\qquad U=(P(x),w(x)).
$$
These new coordinates also satisfy $d\asymp s$. In them $z,w$ and their gradients vanish on the rim. By (3), boundedness of the individual planar coordinate changes gives $|Dz|+|Dw|\le C d^{(q+1)/2}$.

Equality of metrics is the infinitesimal bending equation
$$
                    P_{i,j}+P_{j,i}=-z_i w_j-z_j w_i .
$$
Taking $\partial_{22}$ of the $11$ equation, $\partial_{11}$ of the $22$ equation and subtracting twice $\partial_{12}$ of the $12$ equation gives
$$
                    {\rm div}({\rm cof}(D^2z)\nabla w)=0 .                 \tag{4}
$$
This calculation holds in distributions by smoothing the heights before computing the second derivatives of their products of first derivatives.

The matrix $D^2z$ is positive definite in the open collar, with determinant at least $c_3 d^q$. Indeed take the upward unit normals $N_Z,N_1,N_2$. In the $x$ coordinates the normal second form of $Z$ is
$$
                        h_Z=\tfrac12\sum_{i=1}^2 (N_Z\cdot N_i)h_i .
$$
The tangential terms cancel after projection to $N_Z$ because the two original immersions have the same Christoffel symbols and their mean differential is $dZ$. The two weights are bounded below by a positive constant on a thin collar, and each $h_i$ is positive definite with determinant comparable to $d^q$ by (1). This proves the bound for $D^2z$ by the graph formula.

Use normal coordinates outside the planar boundary, with distance again denoted by $s$ and $\theta$ proportional to boundary arclength. This $C^1$ change preserves (1) up to constants. Write $J$ for its positive area density and $A$ for the coefficient matrix of (4) in ordinary $(s,\theta)$ divergence form. Change of variables yields
$$
    A_{\theta\theta}= z_{ss}/J,\qquad
                  \det A=\det D^2 z\ge c_3 s^q .                            \tag{5}
$$
Here $z_{ss}$ uses straight unit planar normal lines and $J$ stays bounded above and away from zero. The matrix is continuous up to the rim and positive definite inside. There is a $C^1$ stream function $v$ with
$$
                 v_\theta=(A\nabla w)_s,\qquad
                 v_s=-(A\nabla w)_\theta
$$
where the subscripts on the right indicate the two flux components. The form is weakly closed with continuous coefficients. Its angular period is zero since $\nabla w=0$ at $s=0$. Take $v=0$ there.

## 2. Logarithmic estimate on concentric subannuli

Put $F=(w,v)$. Its Jacobian $J_F=\nabla w\cdot A\nabla w$ is nonnegative. On every interior compact coordinate disk $|DF|^2\le C J_F$ by strict ellipticity. Hence either $F$ is constant or its zeros are isolated there. This uses the planar factorization of T. Iwaniec and V. Šverák, *On mappings with integrable dilatation*, 1993, in the form quoted in Marta Lewicka, L. Mahadevan and Mohammad Reza Pakzad, [*The Monge–Ampère constraint: Matching of isometries, density and regularity, and elastic theories of shallow shells*](https://ems.press/content/serial-article-files/16575?nt=1), 2017, Theorem 6.5, p. 55. The maps on these disks are $C^1$ with bounded distortion and hence meet its hypotheses. Local constancy propagates by the same factorization on overlapping disks.

Suppose $F$ is nonconstant. Fix a small $s_0>0$ on whose circle it is nonzero. On the full annulus $0<s<s_0$, almost every image point has at most $N_*$ preimages for some finite $N_*$. Indeed for nonzero image values sufficiently close to zero, off the critical values, the number is the degree, since the Jacobian is positive at every preimage. The degree is the winding of the fixed top loop about the value, since the lower boundary is zero. For image values bounded away from zero the preimages are in a compact interior strip after including the top circle, where local factorization gives a finite valence bound by a finite cover. The boundary image and critical values have area zero.

For a dyadic shell $b<s<2b$ below $s_0$ put $c_b=b^{q/2}$ and $F_b=(w,v/c_b)$. Its Jacobian is $J_b=J_F/c_b$ and it has the same multiplicity bound. The two radial derivative estimates from (5) are
$$
  |w_s|^2\le (A^{-1})_{ss}J_F,\qquad
  |v_s|^2\le A_{\theta\theta}J_F .
$$
Consequently
$$
         |\partial_s F_b|^2\le C\,\frac{A_{\theta\theta}}{c_b} J_b,\qquad
           \int_b^{2b}\!\!\int\frac{A_{\theta\theta}}{c_b}\,d\theta ds
                      \le C b^{1/2}.                                     \tag{6}
$$
The last bound only needs the integrated $z_{ss}$ term of (5) and (3), with no pointwise Hessian asymptotics.

Take $\delta\in(0,1/2)$ and $L_b=\log\max\{\delta,|F_b|\}$. Cauchy–Schwarz and the area formula give
$$
 \begin{aligned}
      \int_b^{2b}\!\!\int |\partial_s L_b|\,d\theta ds
       &\le C b^{1/4}
         \left(\int_{\{|F_b|>\delta\}}\frac{J_b}{|F_b|^2}\,d\theta ds\right)^{1/2}\\
       &\le C' b^{1/4}
                   \sqrt{1+|\log\delta|+|\log b|} .
 \end{aligned}                                                           \tag{7}
$$
The integral on the right is over the shell and $|F_b|\le C(1+c_b^{-1})$. The constants are independent of $b,\delta$.

From the gradient bound for $w$ and boundedness of $A$ we have $v_s=O(s^{(q+1)/2})$, hence $v/c_b\to0$ uniformly on the shells as $b\downarrow0$.

For fixed $\delta$ the lower endpoint logarithm is therefore $\log\delta$ on all sufficiently small shells. Passing from one shell to the next **outwards** only increases $c_b$, so it can only decrease $L_b$ at the shared endpoint. Summing (7) for $b=s_0 2^{-j}$, $j=1,2,\ldots$, gives an upper bound $C''(1+\sqrt{|\log\delta|})$ for the increase in angular integral from $2\pi\log\delta$ to the top. But the top logarithm is bounded below independently of $\delta$ since $F$ has no zero there. This is a contradiction.

Thus $w=0$. The planar field $P$ has zero symmetric gradient, so its second derivatives vanish and it is a planar infinitesimal rigid motion. Since it vanishes on the rim we have $U=0$.

This agreement extends through the connected positive region. Near any frontier point of the open agreement set the positions, first and second derivatives match by continuity. Choose the common tangent plane there as horizontal plane. The same mean graph calculation gives an elliptic equation (4) on a small disk, now uniformly positive definite after orienting heights. Its local stream map is constant on an open set, hence everywhere on that disk by the same factorization. This gives identical heights, and the planar fields again agree. It follows that there is no such frontier within the positive region.

For a radial metric $ds^2+R(s)^2d\theta^2$ with a round flat tangent inlet of radius $R(0)$, $|R'(0)|=1$ follows from its tangent data. On the positive side write $k,n$ for the meridian and angular entries of the positive normal derivative. Weak Codazzi gives $(R\overline n)'=R'\overline k$, where the bar denotes angular mean. Since $n=0$ at the rim, $R'(0)=-1$ is impossible. Thus the projection goes to the exterior. Compare the immersion with each angular shift followed by the opposite spatial rotation. They agree to first order at the rim and bend to the same side, so the angular action is indeed by rotations.

## 3. An elementary convex graph estimate

Work with one original height $u$, convex and zero on $\overline\Omega$, with the strictly convex outer part satisfying (2). The gradient is injective on the outer part, since equal gradients would imply affinity on a segment beginning there. We compare areas of gradient images using the determinant. Write
$$
                  \alpha=(q+3)/2,\qquad
          L_e(x)=e\cdot(x-p_e),\quad p_e=\arg\max_{\overline\Omega}e\cdot x
$$
for a planar unit vector $e$. Strictly positive curvature on the $C^2$ boundary gives uniformly $|p_e-p_{e'}|\le C|e-e'|$ and $L_e(y)\le-c|y-p_e|^2$ for $y\in\overline\Omega$. These follow from the inverse normal map, the local quadratic bounds and compactness. Also $|L_e(p_{e'})|\le C|e-e'|^2$.

**Lower height.** Fix $e$ and a small depth $t>0$. Let $h$ be the largest number such that
$$
                 h(L_e(x)+t)\le u(x)\quad\text{on }d(x)=t .
$$
It is positive and attained with equality at some $x_*$ where the linear factor is positive. The convex section
$$
                         \{x:u(x)\le h(L_e(x)+t)\}
$$
contains $x_*$ and the cap $\{x\in\overline\Omega:L_e(x)\ge-t\}$. The convex hull of these two subsets is inside the outer enlargement $d\le t$, and $u\le 2ht$ on it.

In coordinates $\xi=L_e(x)/t$, $\eta=e^\perp\cdot(x-p_e)/\sqrt t$ the hull is uniformly bounded. In fact the nearest boundary point to $x_*$ satisfies $L_e\ge-2t$ and the quadratic estimate applies. The cap contains a fixed small coordinate ball about $(-1/2,0)$ for all small $t$ by the uniform $C^2$ bound. On bounded scaled sets $d(x)/t$ is uniformly Lipschitz in the scaled coordinates, since $\nabla d(x)=e+O(\sqrt t)$ there. At $x_*$ this scaled distance is one. Taking convex combinations of $x_*$ with the ball using a small fixed weight on the ball yields a scaled ball of fixed positive radius inside the hull with $d\ge t/2$.

On its concentric half-ball convexity and $0\le u\le 2ht$ bound the two planar gradient components by $Ch$ and $Ch\sqrt t$. By (2) the determinant integral on the half-ball is at least $c t^{q+3/2}$, so
$$
               c t^{q+3/2}\le C h^2\sqrt t,\qquad h\ge c' t^{\alpha-1}.
$$
At the particular point $x=p_e+t e$ the defining inequality for $h$ now gives $u(x)\ge c t^\alpha$. This holds uniformly in direction.

**Upper slope.** Now let $x$ be any point of depth $t$, and write $Du(x)=h e$ with $h>0$. Convex support at $x$ and $L_e(x)\le t$ give
$$
                     u(y)\ge h(L_e(y)-t).
$$
Use the sector of slopes $\nu h e'$ with $1/4<\nu<1/2$ and the angle from $e$ to $e'$ of absolute value less than $\sqrt t$. All these slopes are reached as $Du(y)$ at positive depths $d$ tending uniformly to zero with $t$. Indeed maximize $\nu h e'\cdot y-u(y)$ on a fixed small closed outer enlargement. The maximum is interior for small $h$ by strict positivity of $u$ on the outer boundary. The gradient cannot be zero at the maximum, and away from the inner domain it is bounded below on compact outer subannuli. Here $h\to0$ uniformly by continuity at the rim.

Comparing to $p_{e'}$ and using the previous support gives
$$
       h(L_e(y)-t)\le u(y)\le \nu h L_{e'}(y).
$$
Since $L_{e'}(y)\ge0$, the nearest boundary point has $L_{e'}\ge-d$ and $|y-p_{e'}|\le C\sqrt d$. Thus
$$
        |L_e(y)-L_{e'}(y)|\le |e-e'|\,|y-p_{e'}|+|L_e(p_{e'})|
                                \le C(t+\sqrt{td}).
$$
Since $1-\nu\ge1/2$ the two support inequalities imply
$$
              c d^\alpha\le u(y)\le C h(t+\sqrt{td}).
$$
We can assume $B=h/t^{\alpha-1}\ge1$. For $d\ge t$ the last comparison gives $d\le C t B^{1/(\alpha-1/2)}=:D_*$, also valid for $d<t$ after enlarging $C$. This bound tends to zero since $D_*=C(h\sqrt t)^{1/(\alpha-1/2)}$. The distance of $y$ from $p_e$ is at most $C\sqrt{D_*}$ by the same projection estimate. The preimages of the sector therefore lie in a region of area at most $C D_*^{3/2}$ and determinant at most $C D_*^q$. Comparing areas yields
$$
         c h^2\sqrt t\le C D_*^{q+3/2},\qquad
             B^2\le C B^{(q+3/2)/(\alpha-1/2)} .
$$
The exponent on the right is strictly below two. This bounds $B$, proving (3) and completing the argument.
