# Two outgoing tangents force a sharp moving-chord bound

On a compact connected embedded $C^2$ surface with reach at least $r$, any chord shorter than $2r$ has intrinsic distance less than $\pi r$. Indeed nearest projection of the segment is a continuous path, since its points are within half the chord length. Its distance to the first endpoint never exceeds the chord length, by bounding the projection displacement by distance to the second. If intrinsic distance reached $\pi r$, a minimizing unit-speed geodesic to the first such point would have ambient curvature at most $1/r$ by the tangent balls. Integrating its velocity against the middle tangent gives displacement at least $\int_0^{\pi r}\cos((u-\pi r/2)/r)\,du=2r$, a contradiction.

Suppose two labels have difference $2s e$ with $|e|=1$ and outgoing unit tangents of difference $-2c e$, $0<c\le1$. Geodesics with the specified initial data exist by the continuous geodesic equation and compactness of the unit tangent bundle. At time $u$ their intrinsic separation drops by at most $2u$. If the initial distance is at least $(\pi+2c)r$, taking $u=rc$ and using tangent approximation errors at most $u^2/(2r)$ shows $s\ge r(1+c^2/2)$. Indeed initially $s\ge r$, and the chord then lies between $2r$ and $2(s-cu)+u^2/r$.

## A sharper circular case without a mirror

In units of a reference radius one assume $1/3\le r<1$, $c=\sqrt{1-s^2}$. Let $S=2r/(1+r)$ and $\alpha=\arccos S$. If the initial intrinsic separation is at least $(\pi+2\alpha)r$, then $s\ge S$.

At $u=r\alpha$ take the final chord direction $v$ and put $b=e\cdot v$. A velocity initially of component $z$ on $v$ has component at time $rt$ at most
$$
 g_t(z)=\cos((\arccos z-t)_+).
$$
This nondecreasing function is concave since it is $z\cos t+\sqrt{1-z^2}\sin t$ until it reaches one with zero slope. Apply it to the first velocity and the negative of the second, whose signed initial components average to $-cb$. Thus
$$
 r\le F_s(b)=s b+r\int_0^\alpha g_t(-cb)\,dt .
$$
For $r\le s<S$, $F_s'(0)=s-rc\sin\alpha>0$, so its maximum is at positive $b$ by concavity. There $F_s<F_S$. Writing $C=\sin\alpha$ gives
$$
 F_S'(1)=S-r C\big(\sin\alpha+(C/S)(1-\cos\alpha)\big)=S-r C^2/S\ge0 ,
$$
equivalent to $3r^2+2r-1\ge0$. Thus the maximum of $F_S$ is $F_S(1)=S-r(1-S)=r$, a contradiction.

## Off-axis spindle

Consider the disk centered at $(0,0)$ of intrinsic radius $l\in(\pi/2,\pi)$ on
$$
 X(x,y)=(\rho(y)\cos x,\rho(y)\sin x,Z(y)),\qquad
 \rho=\cos(y/R),\quad Z'=\sqrt{1-\rho'^2},\quad Z(0)=0.
$$
Assume both coordinate diameters lie in the chart. The metric is $dy^2+\cos^2(y/R)dx^2$. If labels $(\pm l,0)$ move to $(0,\pm l)$ up to rigid motion, their original intrinsic distance is at least $2Z(l)\sqrt{(1-\epsilon)/(1+\epsilon)}$ by comparing every material path at the two times, given relative Gram error $\epsilon<1$ from one metric. The initial data have $s=\sin l$, $c=-\cos l$. Whenever this lower bound reaches $(\pi+2\alpha)r$, the theorem requires $\sin l\ge2r/(1+r)$ on the original surface, with no symmetry assumption on its continuation. For $R=2.7,l=2.44,r=.608$ even $\epsilon=10^{-6}$ gives the required distance since $Z(l)\ge l\sqrt{1-1/R^2}>2.26$ and $\alpha<\pi/2$. Yet $\sin l<.646$ while $2r/(1+r)>.756$.
