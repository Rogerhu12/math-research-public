# No mixed ball failure on either first turn of the even rolling return

Use the [closed-circuit and covering hypotheses](./R940-a-continuous-family-of-exact-closure-roots-and-global-separation-from-small-transverse-boxes.md) and the [flat-wing reduction](./R940-all-mixed-normal-ball-tests-of-the-even-roll-reduce-to-two-flat-graphs.md). For every $R\le .92$ the two ordered normal-ball tests hold between **every** point of the core and **every** point of the first flat connector and first curved portion on either side of the return. This includes the large wings outside the constant-width strip. It does not require the curvature to have the same sign on the two sides of an interface, nor a sign assumption on the selected first arc.

## The two planar ray comparisons

In a Euclidean plane let $w,n$ be orthogonal unit vectors. Consider
$$
 Z(l)=\int_0^l(\cos\theta\,w-\sin\theta\,n)\,ds,\qquad
 \nu(l)=\sin\theta(l)\,w+\cos\theta(l)\,n,
$$
where $\theta(0)=0$ and $0\le\theta'\le 1/R$, with $\beta=\theta(l)\le\pi/2$.

First, the points $Z(l)$ and $Z(l)\pm R\nu(l)$ have nonnegative $w$ coordinates. The first is at least distance $R$ from both $\pm Rn$ and each of the last two is at least distance $R$ from the origin. These assertions persist if the $w$ coordinates are increased. Thus the tests are also valid against the whole ray $-\mathbb R_+w$ instead of just the origin.

Indeed, with $D(\theta)=\cos\theta\,w-\sin\theta\,n$,
$$
 Z(l)=R(\sin\beta\,w+(\cos\beta-1)n)+
 \int_0^l(1-R\theta')D(\theta)\,ds.
$$
The first vector after adding $Rn$ is $R\nu(l)$, with nonnegative dot product with every excess direction since $\sin(\beta-\theta)\ge0$. For subtraction of $Rn$ the height already suffices. For $Z(l)-R\nu(l)$ the initial vector is $-Rn$ and for $Z(l)+R\nu(l)$ it is $2R\nu(l)-Rn$. Both have length at least $R$ and nonnegative dot product with each excess direction. This proves all assertions including the coordinate signs.

A second comparison is needed because the core is a *large planar wing* and the turn may begin on a slanted ruling. Write $T,V$ for the two material directions in its plane, $n$ for a choice of normal, $q$ for the constant slope of a cylindrical turn, $p=\sqrt{1+q^2}$, and $w=(T+qV)/p$. At a fixed $v$ start at the initial ruling point $B$. After longitudinal length $\ell$ the transverse distance along the directrix is $l=\ell/p$. Project onto the $T,n$ plane centered at $B$. The projected $n$ coordinates of the three points considered above are unchanged. Their $T$ coordinates are
$$
 \frac{\int_0^l\cos\theta\,ds+q^2l+\sigma R\sin\beta}{p},
 \qquad \sigma=0,1,-1 .
$$
This follows by resolving $T$ along $w$ and the unchanging ruling direction $(V-qT)/p$. These coordinates are at least the $w$ coordinates from the first comparison. In fact the difference times $p$ is
$$
 q^2l-(p-1)\left(\int_0^l\cos\theta\,ds+\sigma R\sin\beta\right)
 \ \ge\ (p-1)^2l
$$
using $R\sin\beta\le l$. Consequently both ball tests hold against **every** point $A$ in the initial plane with $(A-B)\cdot T\le0$, with arbitrary displacement along $V$. For the other sense of turning reverse $n$ in these formulae. This second comparison is useful even for points lying past the initial ruling in its $w$ projection.

## Applying the comparisons to the actual wing

Consider the right exit. The first flat connector lies in that plate. Take $q$ equal to the first curved portion's ruling slope. At given $v_B$ the initial ruling point has
$$
 u_B=4.11/\cos t+f_0-qv_B,\qquad |v_B|\le .24,\qquad
 f_0=.24\sqrt{.04^2+(q+\tan t)^2}+.002 .
$$
The directrix has one sign of curvature through the two ramps and the plateau, and absolute curvature at most $1.078$. The angle through the whole first portion is at most $1.078L/p\le1.078(.71)<\pi/2$, since $L\le(21-8.22)/18=.71$. The first comparison applies to plate labels $A$ with $|v_A|\le.24$ because
$$
 u_A+qv_A\le4.11/\cos t+(q+\tan t)v_A<4.11/\cos t+f_0 .
$$
They lie behind the initial ruling when projected onto $w$. Dropping the component parallel to that ruling only decreases the distances in the four tests.

For the other plate labels the smooth graph gives $u_A\le4.05$. However
$$
 u_B\ge4.11/\cos t-.24|\tan t|+.002
 \ge\sqrt{4.11^2-.24^2}+.002>4.05.
$$
The middle inequality follows by squaring or by minimizing over the hyperbolic parametrization of $(\sec t,\tan t)$. The **second** comparison now applies. These arguments cover the entire adjacent plate, and on the preceding flat connector this conclusion follows directly from coplanarity.

It remains to check the opposite plate because its normal is different. Use the unit vector $n_*=\sin\gamma\, e+\cos\gamma\,H$ normal to the left plate with $\gamma=(3.88/18)(7\cdot .9995+.18)$. At the right exit the signed distance to the left plane is $2X_0\sin\gamma>2.128$, where $X_0$ is the projection of the right endpoint on $e$. To see the numerical bound, with $h=3.88/18$ and $a=7h(.9995)$ use
$$
 X_0=\sin a/.9995+(\sin\gamma-\sin a)/.18+(4.11-8h)\cos\gamma+\eta,
 \qquad |\eta|\le 10^{-9}.
$$
The two completed smoothing transitions on this half cost at most $2(.00002)^2$. The Taylor series through degree 18 with remainder bounded by $1.55^{19}/19!$ give $X_0>1.06477$, $\sin\gamma>.99971$. The initial longitudinal tangent has projection $\cos t\sin(2\gamma)>0$ on $n_*$. The projection cannot decrease along the flat connector and the signed distance loses at most $1.078(.71)^2/2$ through the turn by the acceleration bound. Hence the distance remains greater than $1.84$ on both portions. This excludes both orders and signs on the opposite plate. The curved core is already separated by the flat-wing reduction. The half turn proves the result at the other exit.

## Further local reduction for the return itself

Whenever a straight material segment lies on the annulus and has length $s\le\pi R$, both ordered ball inequalities follow from the absolute curvature bound $1/R$. For completeness let $T$ be the unit tangent of its image and put $\alpha=s/(2R)$. The chord length is at least $2R\sin\alpha$ by projection on $T(s/2)$. If $\theta(z)$ is the angle of $T(z)$ from $T(0)$, then $0\le\theta(z)\le z/R$. For any unit $n$ normal to the initial tangent,
$$
 (\sin\alpha\,T(0)-\cos\alpha\,n)\cdot T(z)
 \ge \sin(\alpha-\theta(z))\ge\sin(\alpha-z/R).
$$
The last inequality uses $-\pi/2\le-\alpha\le\alpha-\theta\le\alpha\le\pi/2$. The right side integrates to zero. Thus the chord makes angle at most $\alpha$ with the initial tangent (at $\alpha=\pi/2$ the length estimate alone suffices). Its absolute normal projection is no larger than the chord length times $\sin\alpha$. This gives the ball inequality. Interchanging endpoints proves the reverse. In particular for $R=.92$ this covers every return pair within longitudinal separation $2.81$ as $\sqrt{2.81^2+.48^2}<.92\pi$ and the full strip is available. All smaller radii follow by monotonicity. No boundary reach of the annular subset is asserted.
