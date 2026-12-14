# The focal bound closes the tangential exception for all single rotation modes

**Proved.** Let $X$ be a smooth rotation sphere with polar arclength $t$, radius $r>0$ and height $z$ on the open meridian. Write
$$
 r'=\cos\alpha=c,\qquad z'=-\sin\alpha=-s,\qquad 0<\alpha<\pi,\qquad k=\alpha'.
$$
In the cylindrical orthonormal frame take a smooth infinitesimal isometry of a single integer frequency $m\ge2$,
$$
 V=(u\cos m\theta,-(u/m)\sin m\theta,w\cos m\theta),\qquad
 u'=s f,\qquad w'=c f,\qquad r f=m^2 w-Ju c/s,\quad J=m^2-1 .
$$
Assume the two opposite poses $Y_\pm=X\pm eV$, $e>0$, satisfy the necessary [elliptic sign condition](R940-an-elliptic-sign-reversal-excludes-the-eleventh-connection-and-bounds-the-ordinary-affine-mode-by-one-quarter.md)
$$
         \frac{J e |u|}{r s^2}\le 1+e^2 f^2\qquad (k<0).                       \tag{1}
$$
If the initial pose $Y_+$ has diameter $D$ and absolute principal curvatures at most $10/D$, then
$$
                 2e\max |V| < .298 D .                                          \tag{2}
$$
In particular the registered marked distance cannot reach $.3D$. The proof covers a purely vertical displacement at a waist, an off-waist tangential maximum, and either equatorial parity. No symmetry relating the north and south halves is needed. A two-sided reach of $.1D$ implies the required curvature bound.

Any continuous exact isometric connection of these two oriented end maps has (1) by the Gauss equation. The same holds for a vanishing-strain limit with uniform positive reach and these limiting end maps at their common smooth metric, by the [sign theorem](R940-a-critical-curvature-density-point-locks-its-sign-through-every-exact-thick-sphere-motion.md). This excludes the entire displayed class as opposite ends of such a solution. The proof does not require smallness of $e$ or a curvature bound on $X$. It makes no claim for general nonrotational midpoints, superpositions of modes, or an isolated finite strain tolerance.

## Two mirror curvatures

Scale lengths by $10/D$, so the initial diameter is $10$ and its curvature bound is $1$. Write $B=5$ for even $m$ and $B=5/\cos(\pi/(2m))<5.78$ for odd $m$. The initial pose contains a regular $m$-gon of radius $r+e|u|$ in one horizontal plane at every interior $t$. For $m=2$ this means a pair of diametrically opposite points. The largest chord gives
$$
                               r+e|u|\le B .                                   \tag{3}
$$
The two meridians of the initial pose with $\cos m\theta=\pm1$ have tangents $(c\pm e s f,-s\pm e c f)$ in their vertical planes. These planes are mirrors, so the plane curves are geodesics. The tangent angles are $-\alpha\pm\arctan(e f)$ and the speeds are $\sqrt{1+e^2 f^2}$. Differentiation of the mode equations gives $f'=Jku/(rs^2)$. Applying the curvature bound to both meridians gives
$$
         |k|(1+\mu)\le\sqrt{1+e^2 f^2},\qquad
         \mu=\frac{J e|u|}{rs^2(1+e^2 f^2)} .                                 \tag{4}
$$
The sign condition is $\mu\le1$ wherever $k<0$.

## Reduction to an increasing interval

Suppose $H=e\max\sqrt{u^2+w^2}=e\max|V|\ge1.49$. A maximizing latitude is interior since the smooth mode vanishes at the poles. There
$$
                           f(su+cw)=0 .
$$
First consider a maximum with $f=0$. We may use one such maximum in the closure of $\{k<0\}$. Indeed on any interval of zero $f$ through the point, $u,w$ are constant, $u\ne0$ and $k=0$. At the right endpoint of the maximal such interval (possibly just the point), $su+cw$ has the sign of $u$, since $w=(J/m^2)u c/s$. If $k\ge0$ nearby to its right, the equation for $f'$ would force $\sqrt{u^2+w^2}$ to increase past the maximum unless $f$ stayed zero. This endpoint cannot be the pole. By (1) and (3) we now have
$$
 H\le e|u|/s \le B s/(J+s^2)\le B/m^2\le 1.25 ,
$$
a contradiction.

Thus consider $su+cw=0$ with $f\ne0$ at a maximum. Reverse the meridian convention if necessary so $c_0\ge0$ there. In this reversal reflect the height too, so $c,w,f$ change sign and $u,s,k$ are preserved. An azimuthal shift by $\pi/m$ allows either sign of $V$. Set
$$
     U=e u,\qquad W=-e w,\qquad F=-e f,\qquad
     U_0=H c_0,\quad W_0=H s_0,\quad F_0=(m^2-c_0^2)H/(r_0 s_0)>0 .
$$
The subscript $0$ denotes the chosen maximum. Travel from there towards the first pole, using distance $x$ increasing opposite to $t$. Stop at the first zero of $F$, with subscript $b$. Such a zero occurs before the pole because $U_x=sF$ while $U$ must vanish at the pole. On this closed interval put
$$
                 q=c/s,\qquad d=\arctan F,\qquad v=\sin d .
$$
Directly,
$$
 \begin{gathered}
    U_x=sF,\qquad W_x=-q U_x,\qquad r F=m^2 W+J U q,\qquad
    c_x=sk,\qquad d_x=\mu k,\\
    U_x\ge v(1+\mu)|c_x|.                                                       \tag{5}
 \end{gathered}
$$
The inequality uses (4). In particular $U$ increases from a nonnegative value. Since $d$ falls to zero through positive values, $k<0$ arbitrarily close to $b$. By (1), (3) and the mode equation,
$$
 U\le U_b\le\frac{B}{m^2+Jq_b^2}\le1.25,\qquad W_b=-\frac{J}{m^2}U_b q_b .         \tag{6}
$$

## The running maximum of the direction cosine

Set $\beta=.76$, $C(x)=\max_{0\le y\le x}c(y)$ and $T(Q)=\sqrt{1+Q^2}$. We claim that at every point where $c=C$ one has $v>\beta$. To check this, consider a possible first failure on this closed set. Up to that point the Lipschitz function $C$ has derivative zero almost everywhere off the set and $0\le C_x\le |c_x|$ almost everywhere on it. Thus $U_x\ge\beta C_x$ by (5) up to the proposed failure. This also covers a first failure at $0$, with empty integrations.

At any running maximum up to and including that point write $Q=q\ge0$. Then $U\ge\beta C$ and
$$
 \begin{aligned}
 W+Q U
 &=H(s_0+Q c_0)+\int_0^x (Q-q)U_x\,dx\\
 &\ge H(s_0+Q c_0)+\beta\int_{c_0}^{C}\left(Q-\frac{y}{\sqrt{1-y^2}}\right)dy\\
 &=(H-\beta)(s_0+Q c_0)+\beta T(Q) \\
 &\ge H+\beta(T(Q)-1)=:A(Q).
 \end{aligned}                                                                \tag{7}
$$
Here $Q\ge c_0/s_0$ and $s_0+Q c_0\ge1$. The middle bound uses $q\le C/\sqrt{1-C^2}\le Q$ along the preceding interval. By (3) and (5),
$$
                       F\ge\frac{m^2 A(Q)-Q U}{B-U}.                           \tag{8}
$$
The numerator is positive throughout the ranges used here. For $m=2$ the right side is fractional linear in $U\in[0,1.25]$. At $U=0$ it is at least $4(1.49)/5=1.192$, and at $1.25$ it is at least
$$
       \frac{4(1.49-\beta)+\sqrt{(4\beta)^2-1.25^2}}{3.75}>1.5 .
$$
For $m\ge3$ use $[9(1.49-\beta)+\sqrt{(9\beta)^2-1.25^2}]/5.78>2$. These estimates follow by minimizing $a\sqrt{1+Q^2}-b Q$ for $a>b>0$. Consequently $v\ge1.192/\sqrt{1+1.192^2}>\beta$, ruling out the failure.

Let $Q$ now be the largest $q$ on the whole interval. Formula (7) holds with $W_b+Q U_b$ on its left by the same integration, or because this expression is nondecreasing after a maximum of $q$. With $a=J/m^2$, (6) implies
$$
           A(Q)\le (Q-a q_b)U_b
              \le \frac B{2m^2}\left(Q+\sqrt{Q^2+a}\right).                   \tag{9}
$$
The last inequality maximizes $(Q-a y)/(1+a y^2)$ over real $y$. For $m\ge3$ this is impossible since $B/m^2<.76$. For $m=2$ it forces $Q>1.65$. Indeed $(5/8)(Q+\sqrt{Q^2+.75})-\beta T(Q)$ is increasing on $Q\ge0$ by differentiation. At $1.65$ the right side of (9) is below $2.1960$ and the left is above $2.1963$.

## The cost of returning to zero slope

Only $m=2$ remains. At the initial point $c_0\le1.25/1.49$ by (6), hence $q_0<1.65$. At the first point $*$ with $q=1.65$ we have a running maximum, so
$$
   U_*\ge .76(1.65)/T(1.65)>.649,\qquad
   F_*\ge\frac{4A(1.65)-1.65 U_*}{5-U_*}>1.77 .                              \tag{10}
$$
The quotient is increasing with $U_*$ and the bound follows already at $.649$.

At each later point with $d_x<0$, $k<0$ and $0<\mu\le1$. Equations (1), (3) and (5) give
$$
   s\ge\sqrt{\frac{3U}{5-U_*}}\cos d,\qquad
   U_x\ge s\sin d\,(1+\mu)|k|
       \ge 2s\sin d\,(-d_x).
$$
It follows that
$$
      (\sqrt U)_x\ge-\sqrt{\frac3{5-U_*}}\,\sin d\cos d\,d_x .
$$
The last inequality also holds for $d_x\ge0$ because $U$ is increasing. Integrate to $d_b=0$ and use (10) to obtain
$$
 U_b\ge
 \left(\sqrt{U_*}+\frac12\sqrt{\frac3{5-U_*}}\frac{F_*^2}{1+F_*^2}\right)^2
 >
 \left(\sqrt{.649}+\frac12\sqrt{\frac3{5-.649}}\frac{1.77^2}{1+1.77^2}\right)^2
 >1.255 .
$$
This contradicts (6), including in the vertical-waist case $c_0=0$. Thus $H<1.49$ in the scaled units. Identity registration gives (2) after undoing the scale.
