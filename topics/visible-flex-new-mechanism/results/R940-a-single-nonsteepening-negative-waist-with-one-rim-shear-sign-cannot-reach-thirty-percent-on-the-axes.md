# A single negative waist with bounded radial acceleration and one rim shear sign cannot reach thirty percent on the axes

**Proved.** Consider the three-mirror sphere of the [turning angle test](R940-a-minimum-turning-angle-gap-for-a-large-displacement-on-the-planar-waist.md). Thus the metric on its upper half is $ds^2+R(s)^2d\theta^2$, $0\le s\le L$, from a planar equatorial waist to the north pole. The two vertical mirrors are at material angles $0,\pi/2$, with $\theta=0$ on the longer waist axis. The sphere is a $C^2$ embedding with reach at least $r=D/10$ where $D$ is its diameter. Suppose $K=-R''/R<0$ from the waist up to $s_*$, and $K>0$ from $s_*$ to the pole, with $K(s_*)=0$. Assume $C^4$ inside the positive cap. Write $m$ for the mixed entry of the exterior normal derivative in the ordered orthonormal frame pointing north and in the direction of increasing $\theta$.

The following two inequalities suffice to force a strict upper bound on the two half-widths $a\ge c$ at the waist:
$$
 \begin{gathered}
             R''(s)\le R''(0) \qquad(0\le s\le s_*),\\
             m(s_*,\theta)\le0\qquad(0\le\theta\le\pi/2)
 \end{gathered}
 \qquad\Longrightarrow\qquad
                             a-c<.3D .                                    \tag{1}
$$

In particular the first condition covers the cosine profile and a subsequent transition to zero in which the magnitude of the negative block coefficient only decreases. In the usual coordinate $R=1/f$, $ds/dx=\sqrt{1+f_x^2}/f^2$, $f_{xx}=B_{\rm prof} f$, we have $R''=-B_{\rm prof} f^3/(1+f_x^2)^2$ and $f_x(0)=0$. So $|B_{\rm prof}|\le |B_{\rm prof}(0)|$ throughout the negative interval suffices. The whole positive cap is free, subject to the stated regularity and curvature. There is no shear sign assumption in the open negative belt.

This excludes the opposed axes as a witness to the desired marked movement in this class. When curvature of the planar waist is nonincreasing in the first quadrant, the [rotating-frame disk bound](R940-the-entire-shift-of-a-monotone-curvature-waist-is-controlled-by-its-two-axes.md) then puts the entire waist below this threshold in the counterrotation registration for every phase. Other parallels, and profiles violating either hypothesis in (1), still need separate investigation.

## 1. Turning on the positive cap

Measure all lengths in units of $r$ and write $U=R(0)$, $S=s_*$, $p=R'(S)$, $B=|K(0)|$. Use $a,c$ now in these same units. Assume for contradiction $a-c\ge3$. Write $H$ for the pole height and
$$
       X=a-1,\qquad Y=c-1,\qquad M=B^{-1}-1.
$$
The argument with interior tangent balls and their central reflections gives $X\le4$, $Y\ge0$, $H\le5$ and every inward center of radius one lies in the ball of radius four about the origin. In particular $X\ge3+Y$.

In the plane of the long meridian, use outward horizontal coordinate and height. Its tangent is $(-\sin\alpha,\cos\alpha)$ with $\alpha(0)=0$. Put $k=\alpha'$ and write $n$ for its angular principal rate. By the cited turning test, $k<0$ on the first belt, $k>0$ on the cap, and $\alpha(L)=\pi/2$ in the continuous lift. Write $\epsilon=-\alpha(S)$. The inner center has coordinates at least $X+2(1-\cos\epsilon),\,2\sin\epsilon$ up to a first turn of $\pi/2$, so $\cos\epsilon\ge13/20$. In particular the height is increasing all the way up.

The same test gives $m\le0$ on the entire positive quadrant by the elliptic maximum principle. At $\theta=0$ we thus have $m_\theta\le0$. Put
$$
             A=R n\cos\alpha-R'\sin\alpha .
$$
Using $(Rn)'=m_\theta+R'k$ and $R''=-Rnk$ along this axis, one obtains $A'=m_\theta\cos\alpha\le0$ on the cap. Since $A(L)=1$, the following quotient is nonincreasing there:
$$
       Q=\frac{\sin\alpha+R'}{\cos\alpha},\qquad
                   Q'=\frac{k(1-A)}{\cos^2\alpha}\le0 .
$$
We also have $(Rn)^2+(R')^2\ge1$ by the turning test. For clarity, $p\le1$ follows from the **short** axis, where $(R n_y)^2+(R')^2$ increases weakly to one by the opposite sign of $m_\theta$. On the open cap $R'$ decreases strictly to $-1$. Thus
$$
       k=\frac{-R''}{R n}\le \frac{-R''}{\sqrt{1-(R')^2}} .
$$
Integrating shows $\epsilon\le\arcsin p$. We conclude
$$
  0\le C=\frac{p-\sin\epsilon}{\cos\epsilon},\qquad
          \sin\alpha+R'\le C\cos\alpha\quad (S<s<L).                       \tag{2}
$$
The estimate uses the boundary value at $S$. It does not depend on how the positive curvature is distributed toward the pole.

## 2. The outward turn on the negative belt

Set $u(s)=-\alpha(s)$ here, and $t=p/U$. For $0\le s\le S$ the long meridian's inner center has coordinates
$$
  X_s=X+1-\cos u+\int_0^s\sin u,\qquad
  Z_s=\sin u+\int_0^s\cos u .
$$
The subscripts label points. By monotonicity of $u$ and the bound $X_s\le4$,
$$
 \begin{aligned}
 Z_s&\ge s+\sin u-\tan(u/2)\int_0^s\sin u
      =s+(2-X_s+X)\tan(u/2)\\
    &\ge s+(X-2)\tan(u/2).
 \end{aligned}                                                              \tag{3}
$$
In particular $S\le\sqrt{J}$ with $J=16-X^2$.

The first assumption in (1) gives $0\le R''\le BU$. With $p_s=R'(s)$ we have $p_s/U\le Bs$. Reach gives $u'\ge |K|=R''/R$. Cauchy's inequality with weight $R''$ yields
$$
  u(s)\ \ge\ \int_0^s\frac{R''}{R}
     \ \ge\ \frac{p_s^2}{\int_0^s R R''}
     \ \ge\ \frac{p_s/U}{1+s p_s/(4U)} .
$$
The last estimate follows from the exact identity
$$
      \int_0^s (R-U)R''=\int_0^s R'(p_s-R')\le s p_s^2/4 .
$$
It follows, with the limiting interpretation at zero, that
$$
       \sin u(s)\ge\lambda\, p_s/U,\qquad
                 \lambda=\frac{1-J B^2/6}{1+J B/4}.                       \tag{4}
$$
Indeed the lower angle on the preceding line is at most $B\sqrt J$, and one uses $\sin v\ge v-v^3/6$. Below we have $B\le2/19$.

Write $V=t/B$. We have $0<V\le S$ and
$$
    \frac{U t^2}{2B}\le R(S)-U\le U\left(tS-\frac{t^2}{2B}\right).          \tag{5}
$$
These are the two triangle bounds from $0\le R''\le BU$ and the endpoint slopes $0,p$. At $s=S$, (3)–(5) imply
$$
      X_S\ge X+\tfrac12(\lambda^2+\lambda/B)t^2,\qquad
      Z_S\ge S+(X-2)\lambda t/2 .
$$
Substitute these bounds into $X_S^2+Z_S^2\le16$, drop only a nonnegative fourth-order term, and use $S\ge V$. Then
$$
               V^2\le\frac{J}{X((\lambda B)^2+\lambda B)
                           +(1+(X-2)\lambda B/2)^2}.                       \tag{6}
$$

## 3. One bound for the whole meridian

The two horizontal displacements to the pole give
$$
               a-U=\int_0^L(\sin\alpha+R')\,ds .
$$
On the belt use (4), on the cap use (2), and reserve at least $S\cos\epsilon$ of the vertical displacement for the belt. We obtain
$$
        X+1-U\ \le\
      (1-\lambda/U)(R(S)-U)
       +(p-\sin\epsilon)(5/\cos\epsilon-S).
$$
Here $U>1$ by the waist length bound below. In the last term one can replace $\sin\epsilon$ by its lower bound $\lambda t$. In fact its derivative with respect to $\epsilon$ is
$$
                S\cos\epsilon-\frac{5(1-p\sin\epsilon)}{\cos^2\epsilon}<0 .
$$
Use $p\le1$, $S\le\sqrt7$ and $\cos\epsilon(1+\sin\epsilon)\le3\sqrt3/4$. The upper estimate in (5) now cancels the remaining term in $S$, giving
$$
     0\le U-X-1+(U-\lambda)B
                    \left(\frac{5V}{\sqrt{1-(\lambda B V)^2}}
                                         -\frac{V^2}2\right).               \tag{7}
$$

## 4. The waist length and the two remaining parameters

Let $W$ be the speed of the waist with respect to outward normal angle $\eta$. Its two principal rates at the waist are $1/W,-BW$. Thus $v=W-1$ satisfies $0\le v\le M$ and
$$
     X=\int_0^{\pi/2}v\sin\eta,\qquad
     Y=\int_0^{\pi/2}v\cos\eta,\qquad
             \mu=\int_0^{\pi/2}v=\pi(U-1)/2 .
$$
In particular $Y>0$ and $U>1$. The [waist moment bounds](R940-a-negative-belt-length-limit-for-the-two-opposed-waist-markers-on-a-mirror-sphere.md) give
$$
             X^2+Y^2\le 2MY,\qquad
       \sin(\mu/M)\le\frac{X+Y}{M}-\frac{X^2+Y^2}{2M^2}.                   \tag{8}
$$
For the first inequality, maximize $X$ with $Y$ fixed by taking the density $M$ at the end next to $\pi/2$. For the second, with $\mu$ and $X-Y$ fixed, the minimum of $X+Y$ is attained by putting the density $M$ on two end intervals. This uses concavity of $\sin\eta+\cos\eta$ as a function of $\sin\eta-\cos\eta$, comparing with the chord through the two cuts. At this minimum
$$
       \left(1-\frac{X+Y}{2M}\right)^2+
                       \left(\frac{X-Y}{2M}\right)^2=1-\sin(\mu/M)
$$
by adding the two interval integrals. Since $X+Y\le2M$, increasing the sum preserves the required inequality.

Set $y=X-3\in(0,1]$. Since $Y\le y$, we have
$$
       M\ge\frac{X^2+y^2}{2y}\ge\frac{17}2,\qquad 0<B\le \frac2{19}.
$$
The second right side of (8) increases with $Y$ in this range. Write
$$
     \xi=\frac{X^2+y^2}{2My}\in(0,1],\qquad
     B=\frac{2\xi y}{X^2+y^2+2\xi y},\qquad
     H_0=X+(1-\xi)y,\qquad z=\frac{B H_0}{1-B}.
$$
With $Y$ replaced by $y$ the right side for $\sin(\mu/M)$ is $z$. Thus
$$
               U\le 1+\frac2\pi H_0\,\frac{\arcsin z}{z}.                    \tag{9}
$$
Here $\mu/M\le\pi/2$, $z\le10/17$, and the quotient takes its limiting value one at zero.

## 5. Integer verification

The [short verification script](../scripts/r940_bound_the_waist_width_from_the_long_meridian_and_the_positive_cap.js) runs in Node without dependencies. It proves that the right side of (7) is **less than $-.006$** on the entire square in $y,\xi$, contradicting (7). Its steps are given here to specify the rounding and the directions of every substitution.

Divide both axes into 256 equal intervals. On each rectangle use $X=3+y$ and $J=16-X^2$. The formula for $B$ increases with each variable, since the sign of its derivative in $y$ is given by $9-2y^2$. Use both endpoints. An upper bound for $H_0$ uses the upper $y$ and lower $\xi$, while (4) is bounded below by upper $J,B$. For (9) use $\pi>3.1415$ and
$$
              \frac{\arcsin z}{z}\le
                 1+\frac{z^2}6+\frac{3z^4}{40(1-z^2)}
$$
from the decreasing positive power series coefficients. For the upper value of $V$ in (6) use upper $J$ in its numerator and lower $X,B,\lambda$ in its denominator. This value is less than three. The bracket in (7) increases with $V$ on $[0,3]$ and is nonnegative. Replace $\lambda$ by one **only inside the square root** and use
$$
        \frac1{\sqrt{1-T}}\le 1+\frac{T}{2(1-T)},\qquad
                               T=B^2 V^2<1 .
$$
The inequality follows by squaring. Use upper $U,B$ and lower $\lambda,X$ in the remaining expression.

All bounds are in integer units of $2^{-44}$, with products and quotients rounded outwards. The upper square root uses the integer root plus one unless exact. The maximum upper bound over all 65536 rectangles occurs at indices $(147,255)$ starting with zero, and is $-118807948689/2^{44}$. This completes (1).
