# A minimum turning angle gap for a large displacement on the planar waist

**Proved.** Consider the [two opposed waist marks](R940-a-negative-belt-length-limit-for-the-two-opposed-waist-markers-on-a-mirror-sphere.md) in a three-mirror $C^2$ rotational-metric sphere. Assume the northern hemisphere has one negative belt starting at the waist, followed by one positive cap up to the pole, with a common parabolic parallel. If the difference of the two axial half-widths at the waist is at least $3r$, with $r$ one tenth of the diameter and reach at least $r$, the two meridians must differ somewhere in signed turning angle by more than $.62336$ radians. The difference is taken in a specific order, major minus minor, with positive turns toward the polar axis.

A sign test using just the northern rim of the negative belt often places this gap in the belt itself. For that test assume $C^4$ in the open positive cap and let $m$ be the mixed entry of $dN$ in the orthonormal frame pointing north and in the direction of increasing material angle. Take angle $0$ at the long axis and $\pi/2$ at the short one. If $m\le0$ on the rim between them, then in particular
$$
         \int_0^{s_*} (r^{-1}-r|K|)\,ds > .62336,                         \tag{1}
$$
where $s_*$ is the distance from the waist to the rim and $K$ the curvature of the prescribed metric. This gives a lower test on width to combine with the previously obtained upper test. We also derive a condition using the actual two waist curvatures. These conclusions concern the specified marks, and do not exclude greater amplitudes on other parallels.

## The meridians and their offsets

Use the assumptions of the linked result. Thus the metric is $ds^2+R(s)^2 d\theta^2$, $R(0)=1$, $R'(0)=0$, $R>0$ up to the north pole $s=L$ where $R(L)=0$. There are reflections in the equatorial and both vertical coordinate planes in the given material coordinates. Write $K=-R''/R$. Take $K<0$ at $0\le s<s_*$, $K>0$ at $s_*<s<L$. Write $a\ge c$ for the waist half-widths on the two axes and $H$ for the north pole height. In each of the two vertical planes use outward horizontal coordinate and height. Write the unit tangents on these meridians as
$$
          (-\sin\alpha_i,\cos\alpha_i),\qquad i=x,y,\qquad
                          \alpha_i(0)=0 .
$$
The corresponding exterior normal is $(\cos\alpha_i,\sin\alpha_i)$. These are principal meridians by reflection, with rate $k_i=d\alpha_i/ds$. The angular principal rate is $n_i$. The radial coordinate and height are positive on the open quadrant by the mirrors and injectivity. The pole normal is upward since the upper half of the vertical axis beyond the pole misses the surface. Indeed a point of the surface on that axis must be a material pole. The turning theorem on the simple closed meridian gives $\alpha_i(L)=\pi/2$ as a real lifted angle, since both reflections divide the total signed turn equally among the four quadrants.

We have $n_i>0$ on the negative belt by continuity from the strictly convex waist and $k_in_i=K<0$. Both rates are positive in the positive cap. To see the sign, maximize a linear function in a direction sufficiently near vertical upward, so any maximizing point must be in the open northern hemisphere. One can choose the direction outside the normal image of the parabolic parallel, a $C^1$ curve of zero spherical area. A maximizing point has positive semidefinite $dN$ for the exterior normal. Thus this point must be in the positive cap, and positive definiteness persists throughout the connected open cap. It follows that both angles first decrease and then increase. In particular
$$
            |\alpha_x'-\alpha_y'|\le r^{-1}-r|K|                          \tag{2}
$$
since each rate has absolute value at most $1/r$ and at least $r|K|$ and they have the same sign.

For the elementary turning estimate use units of $r$, so the diameter is ten. Put
$$
          X=a/r-1,\qquad Y=c/r-1,\qquad Z=H/r-1
$$
using the original lengths here. Each center obtained by moving one unit inward lies in the closed radius-four ball about the origin. Indeed the internal unit tangent ball lies in the closed bounded region by reach, and so does its central reflection. The closed region has the same diameter as its boundary. Such a center on either meridian cannot cross either coordinate axis in its vertical plane. For a positive meridian coordinate $w$, compare the opposite reflected foot with the open internal unit ball. Its squared distance from the center exceeds or equals one, giving $4w(w-N_w)\ge0$ with $N_w$ the corresponding normal component. By continuity this also gives $Y,Z\ge0$. In particular
$$
                   3+Y\le X\le4,\qquad 0\le Y\le1,\qquad 0\le Z\le4.
$$

One consequence without using the signs of the rates is that the two internal center curves have the same length $L'=L/r-\pi/2$. This follows by integrating $1-rk_i$ in the original arclength and dividing by $r$. The short-axis one necessarily has
$$
         L'-Y-Z\ \ge\sqrt{X^2+Z^2}-Y-Z\ \ge\sqrt{32}-5 .
$$
The second inequality follows by taking $X=3+Y$ and then maximizing $Y,Z$. Its horizontal and vertical coordinates therefore cannot both run monotonically to the pole.

For the long axis, write $u=-\alpha_x$ in the negative belt. Up to any $u\le\pi/2$, the speed of the inward center in normalized arclength $t=s/r$ is $1+du/dt\ge2\,du/dt$. Its two coordinates are at least $X+2(1-\cos u)$ and $2\sin u$. Consequently
$$
                 (5-2\cos u)^2+4\sin^2u\le16,\qquad
                              \cos u\ge13/20 .                               \tag{3}
$$
In particular the angle cannot reach $-\pi/2$. If the short axis ever reaches that angle, the angular gap at its first hit already exceeds $.707$, by (3). From now on we may take both angles in $[-\pi/2,\pi/2]$.

## Paying for the start and end of the gap

Let $\ell(t)=\alpha_x(rt)-\alpha_y(rt)$ and $d=\max\ell$. The width difference equals the integral of $\sin\alpha_x-\sin\alpha_y$ in $t$ and is positive. Thus $d>0$. Suppose $d\le .62336$ and set $M=\tan(d/2)$. The integrand
$$
       P=M(\cos\alpha_x+\cos\alpha_y)-(\sin\alpha_x-\sin\alpha_y)
$$
is nonnegative since it equals
$$
  2\cos\big((\alpha_x+\alpha_y)/2\big)
                   \big(M\cos(\ell/2)-\sin(\ell/2)\big).
$$
Its integral is $2MH/r-(a-c)/r$. The two ends force the following contributions.

* On $0\le t\le d$, $|\ell|\le t$ by (2) and $|\alpha_i|\le t$. For $\ell\ge0$ the displayed expression is bounded below by
$$
   2\cos(t-\ell/2)\big(M\cos(\ell/2)-\sin(\ell/2)\big).
$$
This decreases in $\ell$ on $[0,t]$, since its derivative is $M\sin(t-\ell)-\cos(t-\ell)<0$. Hence $P\ge M(1+\cos t)-\sin t$. The same holds if $\ell<0$, since then $P\ge2M\cos t$ and $M(1-\cos t)\le\sin t$. Integration gives a lower bound of $Md$, using $M\sin d=1-\cos d$.

* After first attaining $d$, the positive values of $\ell$ give $P\ge M\sin\ell-(1-\cos\ell)$ since the absolute mean angle is at most $(\pi-\ell)/2$. This right side is nonnegative for $0\le\ell\le d$. By $|\dot\ell|\le1$ and the return to zero, the integral over this second piece is at least
$$
        \int_0^d [M\sin v-(1-\cos v)]\,dv=2M-d .
$$
This follows also by integrating the derivative of a primitive applied to $\max(\ell,0)$ and needs no monotonicity of $\ell$. The first attainment of $d$ is at $t\ge d$, so the two charges are disjoint.

Using $H/r\le5$, this proves
$$
           3\le (a-c)/r \le (2Z-d)\tan(d/2)+d
                             \le(8-d)\tan(d/2)+d.                           \tag{4}
$$
The last function increases on $[0,.62336]$ and is below $2.99998$ at the right endpoint. For instance bound $\sin(d/2)$ from above through degree nine and $\cos(d/2)$ from below through degree ten by their alternating Taylor series. This contradiction proves the gap claim. The middle inequality of (4) works also for $d$ up to one radian when both meridians have monotone height.

## A rim sign suffices to control the positive cap

Return to the original length units. Write $n,m,k$ for the angular, mixed and meridian entries of $dN$ on the full northern quadrant. Use
$$
     u=Rn,\qquad v=R^2m,\qquad h(s,u,v)=\frac{R}{u}
                               \left(K+\frac{v^2}{R^4}\right).
$$
On the open positive cap $h=k$. The Codazzi equations are
$$
        u_s=R^{-2}v_\theta+R'h,\qquad
        v_s=R\partial_\theta h .
$$
Eliminate $u_\theta=(v_s/R-h_v v_\theta)/h_u$, where $h_u<0$. By differentiating the second equation in $s$ we get
$$
   v_{ss}=\frac{R'}R v_s+
        R\partial_\theta\left(h_s+h_u(R^{-2}v_\theta+R'h)+h_v v_s\right).
$$
Here $h_s$ is a partial derivative at fixed $u,v$. All remaining derivatives of the coefficients in $\theta$ are linear combinations of $v_s,v_\theta$ by the elimination. Thus on the given solution $v$ solves a linear equation with no zeroth-order term and principal part
$$
      v_{ss}-R h_v v_{s\theta}-R^{-1}h_u v_{\theta\theta},\qquad
      -R^{-1}h_u-\tfrac14R^2 h_v^2=K/u^2>0 .
$$
It is uniformly elliptic on compact interior subsets. We have $v=0$ on the two meridians by reflection, and $v\to0$ uniformly at the pole by bounded curvature. The rim assumption gives $v\le0$ on the remaining edge. A positive maximum in the interior is impossible by the strong maximum principle. This does not require uniform ellipticity at either end.

On each meridian the quantity
$$
                 \Phi_i=(R n_i)^2+(R')^2
$$
satisfies $\Phi_i'=2 R n_i\,m_\theta$ there, by Codazzi, $k_i n_i=K$ and $R''=-KR$. The sign just proved gives $\Phi_x'\le0$ and $\Phi_y'\ge0$. Both tend to one at the pole. In particular $n_x\ge n_y>0$ on this open cap, so $k_x\le k_y$. The angular gap cannot increase there. Its maximum is consequently attained on the closed negative belt. Integrating (2) from the waist proves (1) with the stronger right side $.62336$.

If $m\le0$ on the whole first quadrant of the negative belt as well, the same two monotonicities of $\Phi_i$ hold there. Take $C^4$ also inside that belt for this last test. Write $P_i=R(0)n_i(0)$ and $\rho=R'(s_*)$. Continuity gives $P_x\ge1\ge P_y>0$. The gap now increases weakly up to the rim, and the maximum occurs there. On this belt
$$
           -\alpha_i'=\frac{R''}{\sqrt{\Phi_i-(R')^2}}.
$$
Consequently $-\alpha_x(s_*)\ge\arcsin(\rho/P_x)$, and if $\rho<P_y$ then $-\alpha_y(s_*)\le\arcsin(\rho/P_y)$. This gives the quick necessary test
$$
              \arcsin\big(\min(1,\rho/P_y)\big)
                              -\arcsin(\rho/P_x)>.62336 .                    \tag{5}
$$
For $\rho\ge P_y$ it holds directly by (3) and the lower bound on the long-axis turn. Tests (1) and (5) use actual geometric signs and profiles. The unconditional turning claim above needs neither of these additional sign hypotheses.
