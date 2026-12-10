# An exact representation by two spherical curves on a negative interval and a holomorphic quadric on a positive disk

Let $g=dr^2+w(r)^2 d\theta^2$, $u=w_r>0$, $K=-w_{rr}/w$. On an immersed region take $U=X_r$, $V=X_\theta/w$, $N=U\times V$, and the shape $S$ with $dN=-dX\,S$. Write $J$ for positive rotation by $\pi/2$ on the material plane. Wherever $K$ has constant nonzero sign $\epsilon$, put
$$
 Y=X_\theta,\qquad H=N/u,\qquad c=\sqrt{|K|},\qquad
 \mathcal J=JS/c,\qquad b=u^2/c.
$$
Here $\mathcal J^2=-\epsilon I$. The following equations are exact for arbitrary amplitude:
$$
 dY\circ\mathcal J=b\,dH,\qquad
 dX=dY\times H,\qquad
 Y\cdot H=0,\qquad |Y|^2=w^2,\quad |H|^2=u^{-2}.
 \tag{1}
$$
Indeed $dY(\xi)=u\,dX(J\xi)+ w\, II(\xi,e_\theta)N$ by the intrinsic rotation field, $e_\theta$ the material angular unit tangent. Since $SJS=KJ$, composition gives $-u\,dX(S\xi)/c +wK\,dr(\xi)N/c$, equal to $b\,dH(\xi)$. The cross-product identity follows directly. In a positive disk $(Y,H)$ are weighted harmonic conjugates in the second-form conformal coordinate. In a negative interval their combinations $Y\pm bH$ are constant on the respective opposite eigendirections of $\mathcal J$ when $b$ is constant.

## Reconstruction for constant $b$

Suppose $b>0$ constant. The metric identities integrate to
$$
 u^{-2}=C+\epsilon w^2/b^2 .
$$
Indeed $d(u^{-2})/dw=2Kw/u^4$. Set $Z=b H$, $l=|Z|=b/u$, so $l^2=C b^2+\epsilon w^2$.

For $\epsilon=-1$ take **any two curves** $A(s),B(t)$ on the sphere of radius $\sqrt C\,b$ and put $Y=(A+B)/2$, $Z=(A-B)/2$. For $\epsilon=+1$ take any holomorphic vector function $F=Z+iY$ on a complex parameter domain with $F\cdot F=Cb^2$ in the complex bilinear product. In each case $Y\cdot Z=0$ and $l^2=C b^2+\epsilon w^2$ where $w=|Y|$. Use regions where $l,w>0$, $u=b/l$, and define
$$
 V=Y/w,\qquad N=Z/l,\qquad U=V\times N,\qquad
 \omega=dU\cdot V,\quad \sigma=dU\cdot N,\quad \pi_0=dV\cdot N.
$$
Take $\mathcal J\partial_s=\partial_s,\ \mathcal J\partial_t=-\partial_t$ on the two-curve domain, and the standard positive quarter turn on the holomorphic domain. Thus $dY\circ\mathcal J=dZ$ by construction. This implies
$$
 dw\circ\mathcal J=-l\pi_0,\qquad w\,\omega\circ\mathcal J=l\sigma .
$$
Since $\det\mathcal J=\epsilon$, one obtains
$$
 d\omega=\pi_0\wedge\sigma=-\epsilon(w/l^2)dw\wedge\omega
    =d\log u\wedge\omega .
$$
Therefore $d\theta=\omega/u$ is closed. The vector differential $dX=dY\times Z/b$ is closed as well: on the negative chart $dZ$ has opposite signs relative to $dY$ on the two coordinate vectors, and in the positive chart the two columns of $dZ$ are the exchanged $dY$ columns with one sign. In either case $dY_s\times dZ_t-dY_t\times dZ_s=0$, writing the subscripts for evaluation of the differentials. Explicitly
$$
 dX=U\,dw/u+wV\,d\theta .
$$
Integrate on a simply connected chart where $dw\wedge d\theta\ne0$. The metric is precisely $dw^2/u^2+w^2d\theta^2$, with $K=\epsilon u^4/b^2$. The induced oriented normal for these coordinates is $N$. Conversely (1) supplies these charts for every such immersion: in the negative case use the two transverse local eigencurve foliations, and in the positive case use the second-form conformal structure with positive shape. For an annulus the angle and spatial periods are $\oint\omega/u$ and $\oint dY\times Z/b$, respectively. For one turn one needs absolute angular period $2\pi$ and zero spatial period. In the negative chart $dX$ has the elementary primitive
$$
 X=\frac1{4b}\left(\int dA\times A-\int dB\times B-A\times B\right).
$$
Direct differentiation verifies both columns.

## A whole pole and a disk criterion

For the positive case with a regular material pole, $C=1$ and the metric in radius $w$ is $(1+w^2/b^2)dw^2+w^2d\theta^2$. Suppose $F$ is smooth through the closed unit disk, holomorphic inside, $F\cdot F=b^2$. Assume $Y$ vanishes only at the center with rank two there, $|Y|=R>0$ on the rim and
$$
 Z\cdot(Y_s\times Y_t)>0
$$
everywhere in positive flat coordinates $s,t$. Then the formula above gives an entire smooth regular isometric immersion of this disk metric. Its normal and angular vector on the rim are exactly $Z/l$ and $Y/R$ in the reconstructed material angle. Conversely every whole regular positive immersion of this metric, normalized by a second-form conformal disk fixing the center, supplies these data.

Indeed $N\cdot(X_s\times X_t)=(l/b)^2 N\cdot(Y_s\times Y_t)$ and the integral for $X$ is regular also at zero. Thus $dw\wedge d\theta>0$ off the center and $w$ has no critical points there. The levels are simple circles from the small central ones by the regular level flow and the boundary condition. At zero $dZ=dY\circ\mathcal J$ and the two maps are tangent to the sphere there. The linear part of $Y$ maps the parameter circle to an oriented ellipse in the tangent plane. Consequently the period of $\omega$ on shrinking circles tends to $2\pi$, by the turning of $V$ and smoothness of $N$. Since $u\to1$ the period of the closed $d\theta$ is exactly $2\pi$. This proves degree one and gives global polar coordinates on the punctured disk. The isometry extends across the center: both smooth metrics have a single point in their puncture completion and intrinsic distances are unchanged by deleting that point for the purpose of infima. The distance isometry is smooth there by local geodesic normal coordinates. The normal sign is positive since at the center $dZ=dY\circ\mathcal J$ and the chosen orientation give $\langle-dN(\xi),dX(\xi)\rangle>0$ for $\xi\ne0$. In the converse direction, the rotational Killing field is smooth at the pole and has rank-two derivative there. Equations (1) apply at the center by continuity, and $dX$ guarantees the triple-product sign.

This gives a direct boundary test with no interior nonlinear curvature solve. Given $Y=wV,Z=lN$ on a prospective circular cut, one may vary a single increasing circle parameter. In that parameter all strictly negative Fourier coefficients of $Z+iY$ must vanish. For smooth data this suffices for a smooth holomorphic extension, and the quadric identity follows by the maximum principle applied to its holomorphic residual. Test the center and triple product as above after a disk automorphism if needed. If the original frames satisfy $dU\cdot V=u\,d\theta_{\rm given}$, the recovered angle is precisely the prescribed one up to a constant. For an angular frame and normal from the measured spatial data this recovers the entire position trace up to translation, since $dX=wVd\theta$ there. The metric slope and value must agree at the cut, with curvature also matching for the second jet.

## A restriction on negative strips

There is no closed regular curve of either characteristic family in a negative interval of this constant-$b$ model with $w,u>0$. For clarity suppose $A$ constant and $B$ varies around the closed curve. The tangent to the first spherical curve at that fixed value is one nonzero line throughout, by the constant rank theorem on overlapping charts. Neither differential can have rank zero by immersion. Use a fixed spatial rotation and write
$$
 A=D e_3,\quad B=D(\cos(2\alpha)e_3+\sin(2\alpha)e_r(\beta)),\quad
 D=\sqrt C\,b,\quad 0<\alpha<\pi/2
$$
along the curve, with the tangent line of $A$ chosen along the first horizontal axis and $e_r=(\cos\beta,\sin\beta,0)$. Then $w=D\cos\alpha$, $l=D\sin\alpha$, $U=-e_\varphi$. In a transverse coordinate $s$ with $A_s=e_1,B_s=0$ one has
$$
 w_s=\sin\alpha\cos\beta/2,\qquad
 \omega_s=-\sin\beta/(2w).
$$
For the tangent derivative along the closed curve, $w_t=-D\sin\alpha\,\alpha_t$, $\omega_t=\sin\alpha\,\beta_t$. Hence
$$
 (dw\wedge\omega)_{st}
  =\tfrac12\sin^2\alpha\tan\alpha\,
               \partial_t(\cot\alpha\sin\beta).
$$
This cannot stay nonzero since the scalar on the right is single-valued around the closed curve. Exchanging $A,B$ reverses the sign of $Z$ and gives the other case. The obstruction uses the full nonlinear characteristic geometry.

A finite positive $b$ forces $|K|=u^4/b^2$ bounded away from zero at finite regular-radius ends. The formulas do not cross an actual simple turning circle by taking opposite signs at a seam. Closing a mixed-sign sphere still needs transition regions and the full matching equations.
