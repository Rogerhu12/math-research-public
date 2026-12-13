# A curvature cost for a saturated straight geodesic of a positive limiting error

**Proved.** In the [saturated geodesic alternative](./R940-a-saturated-straight-geodesic-must-join-the-two-types-of-contact.md) take $g$ smooth and $X$ of class $C^2$. Keep the notation $\lambda=1+\sigma e$, $\sigma=\pm1$, and let $s\in[0,l]$ be $g$-length from the scalar contact to the two-sign contact. Along the segment let $r$ be the spatial stretch in the perpendicular material direction. Set
$$
  h=\sigma(\lambda-r^2),\qquad Q=K_g-r^2 K_A,
$$
where $K_A$ is Gaussian curvature on the actual image. Then $h(0)=0$, $h(l)=2e$, and $0<h<2e$ in the interior. For every nonnegative convex piecewise linear function $f$ on the segment with $f(l)=0$,
$$
  \int_{(0,l)}\frac{h}{d}\, f\,d f''
  +\int_0^l \left(\frac{\sigma\lambda Q}{d}+B\right)f^2\,ds\le 0,
 \qquad
 (d,B)=
 \begin{cases}
    (1,r'^2)&\sigma=+1,\\
    (r^2,\lambda r'^2/r^4)&\sigma=-1 .
 \end{cases}                                                        \tag{1}
$$
Here $f''$ is the positive measure of changes of slope. In particular $\sigma Q$ must be **strictly negative arbitrarily close to the scalar end**. For the upper contact the target curvature must be strictly negative there along a sequence. For the lower contact, if the reach is at least $R$, there must be points arbitrarily close to the scalar end with $K_g> -r^2/R^2$. The test retains the twisting of the image tangent plane. Even negative target curvature does not suffice for an upper contact if the actual saddle twists too rapidly.

For $0<x<l$ use the linear interpolant through $(0,1),(x,(l-x)/(2l)),(l,0)$. This gives a test involving just one value of $h$,
$$
     \frac{(l-x) h(x)}{4lx\,d(x)}+\int_0^l Bf^2\,ds
        \le \lambda\int_0^l\frac{(-\sigma Q)_+}{d} f^2\,ds .            \tag{2}
$$
Every shorter initial segment can be used as well. With $l$ in (2) replaced by $2x\le l$, $h(x)\le16\lambda x^2 d(x)\max_{[0,2x]} ((-\sigma Q)_+/d)$. Hence a cap on available curvature forces quadratic departure or slower even when only continuity of the second derivatives is specified.

## Transverse tests with one free endpoint

Use Fermi coordinates $(s,y)$ for $g$ along the arc. They can also be used on a strip mapping locally to the material surface. Write $g=dy^2+J^2ds^2$, where $J(s,0)=1$, $J_y(s,0)=0$, $J_{yy}(s,0)=-K_g(s)$. These relations follow from the Jacobi equation for the variation along the transverse normal geodesics. On the arc,
$$
       X_s=\sqrt\lambda\,T,\qquad Z=X_y=rU,\qquad U\perp T,\quad |U|=1 ,
$$
with $T$ constant. Hence $U'$ is normal to the image. Since the $ss$ entry of its second fundamental form vanishes and the mixed entry is $rU'\cdot N$, we have
$$
              |U'|^2=-\lambda K_A.                                    \tag{3}
$$
At the scalar end all first derivatives of $A-\lambda g$ vanish by the one-sided quadratic form inequality. Consequently $X_s\cdot X_{yy}=0$ there, by differentiating $A_{sy}$ in $y$ and subtracting half the $s$ derivative of $A_{yy}$. This endpoint identity is essential.

Use any Lipschitz transverse shift $y=\eta w(s)$ with $w(l)=0$. Its $g$ energy is
$$
              l+\eta^2\int_0^l (w'^2-K_g w^2)\,ds +o(\eta^2).
$$
For the spatial energy subtract the constant velocity $\sqrt\lambda T$ before squaring. The integral of the linear term is determined by the change of the endpoints. It is $o(\eta^2)$ by orthogonality and the endpoint identity. The velocity difference divided by $\eta$ tends in $L^2$ to $(wZ)'$ by the $C^2$ hypothesis. The two metric bounds therefore imply
$$
      \sigma\int_0^l
        \left(|(wZ)'|^2-\lambda w'^2+\lambda K_gw^2\right)ds\le0 .      \tag{4}
$$
For $\sigma=+1$ set $w=f$. The terms containing $f'$ in (4) are $-hf'^2-h'ff'$. Their integral is $\int hf\,d f''$, since $h(0)=0$ and $f(l)=0$. For $\sigma=-1$ take $w=f/r$, so that $wZ=fU$. Now the corresponding terms including the sign are $-(h/r^2) f'^2-(h/r^2)'ff'$. Integrating them by parts gives exactly the other row of (1), by (3). The change of test accounts for the sign of the $r'^2$ term at the lower contact.

Substitution gives (2). To get the sign condition in any initial interval, end a nonzero test in that interval with a positive interior slope jump at a point where $h>0$. The same proof works with the shorter endpoint. Use (3) and the bound $K_A\ge-1/R^2$ for the two stated consequences. This is a necessary test for a pose stopping first-order descent. It does not by itself ensure a uniform descent step or eliminate all such poses.
