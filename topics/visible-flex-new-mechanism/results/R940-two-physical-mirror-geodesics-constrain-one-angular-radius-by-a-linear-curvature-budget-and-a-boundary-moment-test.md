# A common angular radius for actual mirror geodesics

In a disk with exact metric $ds^2+J(s)^2d\theta^2$, angle of period $2\pi$, take $s=0$ at the rim and $s=L$ at the regular pole. Put $J(0)=C,\ J'(0)=q$. Assume $J$ is $C^2$ and positive before the pole. Suppose the embedded disk has two vertical spatial mirrors corresponding to $\theta=0,\pi/2$ and absolute principal curvatures bounded by $1/r$. The [two length bounds](./R940-the-two-tilted-axis-meridians-force-the-long-branch-of-the-chord-bound-for-an-alternating-helix.md) used only individual geodesics. The following constraints link **the same positions in both arcs**.

Let $X_i(s)=(a_i(s)e_i,z_i(s))$ be the meridian points for horizontal orthogonal unit directions $e_i$, and write $\kappa_i$ for the signed planar meridian curvatures with the same surface-normal convention. Then
$$
 J(L)=0,\quad J'(L)=-1,\quad
 J\ge B=\frac2\pi\sqrt{a_1^2+a_2^2+(z_1-z_2)^2},
 \qquad -mJ\le J''\le mJ,\quad m=\min(|\kappa_1|,|\kappa_2|)/r.
$$
If the curvatures extend continuously to the pole,
$$
 \lim_{s\uparrow L}\frac{J''(s)}{L-s}=-\kappa_1(L)\kappa_2(L).
$$
Indeed the polar slope follows from regularity at the pole. The chord is shorter than or equal to the length $\pi J/2$ of the connecting quarter. At either mirror the shape preserves the meridian and transverse directions by reflection. Thus $-J''/J=K=\kappa_i c_i$, where $c_i$ is a transverse curvature bounded in absolute value by $1/r$. At the pole the two meridians give the two orthogonal principal directions. This proves the claims even for changing curvature sign. Every interior zero of either planar curvature requires $J''=0$.

## Eliminate the free radius from a necessary test

Let $Y_0,Y_1$ solve $Y''=mY$ with the respective data $(C,q)$ at zero and $(0,-1)$ at $L$. Put $A=\min(Y_0,Y_1)$. Then $B\le J\le A$. To prove the upper bounds, subtract the actual solution from either model starting at its data endpoint and orient the interval away from that endpoint. The difference satisfies $u''=mu+g$, $u=u'=0$ initially, with $g=mJ-J''\ge0$. Integrating twice and iterating the nonnegative Volterra kernel proves $u\ge0$.

For any real $C^2$ weight $f$, put $d_\pm=f''\pm m|f|$. A test using only the two curves is
$$
 \int_0^L\min(Bd_-,Ad_-)\,ds
 \ \le\ f(L)-C f'(0)+q f(0)\
 \le\int_0^L\max(Bd_+,Ad_+)\,ds .
$$
In fact the middle term equals $\int_0^L(f''J-fJ'')\,ds$ by two integrations by parts. Bound the integrand using the previous inequalities. Piecewise $C^2$ weights with continuous first derivative work as well.

For computation in the period-eight chart use $j=\pi J/4$. At the pole in the normalized coordinate $y=s/L$, its cubic jet satisfies $j_{yyy}(1)=(\pi/4)L^3\kappa_1(L)\kappa_2(L)$ if the third derivative exists. With prescribed meridians, all the displayed constraints on the radius itself are linear in its spline coefficients. This can initialize the actual cap solve including a hyperbolic pole. The continuous necessary tests above do not require the spline hypothesis. A failed finite spline fit alone cannot exclude an arbitrary radius.
