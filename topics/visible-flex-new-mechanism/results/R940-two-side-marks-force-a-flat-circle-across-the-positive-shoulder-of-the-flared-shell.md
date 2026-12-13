# Two side marks force a flat circle across the positive shoulder of the flared shell

**Proved.** The [flared shell](R940-a-flared-twisted-shell-passes-every-cross-end-chord-test-on-the-twelve-moving-marks.md) passes all 36 cross-end chord tests in every order of the poses. Nevertheless, **just two of those marks** exclude $100$ ppm on the first and last reference surfaces. The conclusion persists for arbitrary $C^2$ replacements of reach at least $.97$ within Hausdorff distance $.000003$ at each pose. Each mark may move by $.01$ on either replacement. No registration is specified anywhere else, including on and near the middle cylinder.

The obstruction uses a *whole curve* of favorable local three-point configurations in one pose. Short paths at its two ends force some configuration to pass through an incompatible belt in the other pose. The points which witness the contradiction can depend on the proposed registration.

## 1. Two short paths to a flat circle

Retain row I with $s=\sigma$ at both ends and use the notation of the flared shell. In particular the core plateau half-height is $.804<h<.805$, $b=1.01$, $p=.094$, $\lambda=1.28$, $H=2.9$, $C=(0,-2.15)$. The axial coordinates of the marks are $\pm Y$ with $3.212<Y<3.213$. In the first pose $q=-T$ their transverse distances to $C$ are less than $1.70$.

In the last pose $q=T-.01$, take the upper core corner $E=Q_q(a,-b)$ and the transverse unit direction $n=Q_q(1,0)$. Define
$$
 A=3.85-(E-C)\cdot n,\qquad B_1=(E-C)\cdot J n
$$
where $J$ is the positive quarter turn. We have $.936<A<.94$ and $|B_1|<.8$. These numerical bounds and the preceding mark bounds follow by the sine and cosine series through degree twelve with the first omitted terms at $|q|<.588$.

Follow the upper corner in the core toward the plateau along the section support in direction $n$,
$$
 \xi=(1-w)E+w(C+3.85 n),\qquad
 y=H-v,\quad w=p(e^{\lambda v}-1)/\lambda,\quad t=dw/dv=p+\lambda w .
$$
The corresponding point of the outer shell adds $b(n,At)/\sqrt{1+A^2t^2}$, by the support cone calculation. To start at the mark add a preceding normal arc at the corner reducing slope from $.325$ to $Ap$. To finish on the plateau add the normal arc at its edge reducing slope from $A(p+\lambda)$ to zero. All are available by the same cone test.

With $U=\sqrt{1+A^2t^2}$, the speed of the sloping part per unit $v$ is
$$
          \sqrt{M^2+B_1^2t^2},\qquad M=U-b A\lambda t/U^2 .
$$
Indeed in the support plane the tangent before offset is $(At,-1)$, and the transverse component in direction $Jn$ is $-B_1 t$. Since $M\ge cU$ with $c=1-2b\lambda/(3\sqrt3)>.502$, the speed is at most $M+B_1^2 t^2/(2c)$. The offset term in the integral of $M$ is minus $b$ times the change in $\arctan(At)$ and cancels the corresponding arc terms. Using $U\le1+A^2t^2/2$ and integrating $t^2$ by $dw=t\,dv$ bounds the total length by
$$
       b\arctan(.325)+H-h+
            \left(\frac{.94^2}{2}+\frac{.8^2}{2c}\right)(p+\lambda/2)
                  <3.217 .
$$
Reflection of $x,y$ to $-x,-y$ gives the other path to the lower plateau edge.

Let $\Gamma$ be the entire circle $y=.315$ on the last reference shell. Continuing on cylinder generators therefore puts one point of $\Gamma$ within intrinsic distance $3.707$ of the upper mark and another within $4.337$ of the lower mark.

## 2. Every registration hits the upper rounding

Suppose both replacements have relative metric error at most $.0001$ to the same metric. From the last reference to the first reference compose nearest projection to the last replacement, the proposed transport and nearest projection to the first reference. This is a continuous map. Write
$$
 \delta=.000003,\qquad
 a_*=1-\delta/.97,\quad c_*=1-\delta/1.01,\qquad
 Q_*=\sqrt{1.0001/.9999}.
$$
The [projection and short return estimates](R940-a-four-point-test-on-the-twisted-face-rules-out-one-hundred-ppm-even-without-fixing-the-marks.md) apply. In particular a path of reference length $L$ from a last mark puts the image of its other endpoint within **Euclidean** distance
$$
      Q_*(L/a_*+.0101)+.01+\delta
$$
of the corresponding first mark. Indeed the projected mark differs from the replacement mark by at most $.01+\delta$ in space, hence by less than $.0101$ intrinsically by projecting their chord.

Thus one point of the image of $\Gamma$ is within $3.728$ of the upper mark and another within $4.359$ of the lower mark. Every first-shell point at $|y|\le h+.32$ has transverse radius about $C$ at least $3.85+\sqrt{b^2-.32^2}$ by inclusion of the parallel body of the plateau cylinder. Its distance to the upper mark is at least
$$
    \sqrt{(3.85+\sqrt{b^2-.32^2}-1.70)^2+(3.212-.805-.32)^2}>3.743 .
$$
At $y<-h-.32$ the axial distance alone exceeds $4.33$. Consequently the first of the two image points has $y>h+.32$. The second must have $y<h+.32$. Indeed at $y\ge h+.39$ the axial distance to the lower mark exceeds $4.40$, and for $h+.32\le y\le h+.39$ add in quadrature the transverse distance of at least $3.85+\sqrt{b^2-.39^2}-1.70$. By continuity there is $O\in\Gamma$ with image $O'$ exactly at $y=h+.32$.

## 3. The two local triangles cannot agree

On the first reference the region $.06<y-h<.58$ is the full rounded shoulder
$$
             \xi=C+(3.85+b\cos\alpha)n,\qquad y=h+b\sin\alpha,
             \qquad |n|=1,\quad 0<\alpha<\pi/2.
$$
Indeed for every $n$ the support gap on the core is greater than $3.85-3.04=.81$, so the normal at the plateau edge admits slope up to at least $(p+\lambda).81>1.11$, well beyond the one required here. The parallel cylinder rules out any smaller radius. No larger radius can occur either. The radial excess is at most $b(1-\cos\alpha)$ since the entire core has radius at most $3.85$ about $C$. That excess lies strictly within the outer normal ball of radius $1.01$, whose radial chord from the shoulder is $2.02\cos\alpha$. Thus throughout this region
$$
                  .16<K=\frac{\cos\alpha}{b(3.85+b\cos\alpha)}<1.
$$

On the last reference choose the three points at intrinsic radius $s=.25$ about $O$ separated by angles $2\pi/3$ in the flat cylinder development. Their mutual distances are exactly $\sqrt3\,s$. Any shorter path would stay in the cylinder since $.315+s+\sqrt3\,s/2<h$, and no wrapping could shorten these chords. Their images have distances from $O'$ at most $s_*=Q_*s/(a_*c_*)<.251$, and pairwise distances at least
$$
            a_*\left(c_*(\sqrt3\,s-2\tau)/Q_*-2\tau\right)>.43295,
                  \qquad \tau=.00000301 .
$$
The last inequality uses the cited return estimate $\delta/a_*^{3/2}<\tau$.

But the entire intrinsic disk of radius $s_*$ at $O'$ lies in the positive shoulder. Put $k=.16$. The angular Jacobi factor along each ray is positive there since $K<1$ and is at most $\sin(\sqrt k\,s')/\sqrt k$ at radius $s'$ by comparison of the scalar Jacobi equations. Take minimizing directions to the three images. Two directions have separation at most $2\pi/3$. The length of the spherical model segment between those polar vectors bounds the corresponding surface distance from above, by mapping the model segment through the exponential map. The segment stays in the model disk by convexity of a spherical disk of radius less than a hemisphere. The spherical cosine formula bounds its length by
$$
          \frac{2}{\sqrt k}\arcsin\left(\frac{\sqrt3}2
                                    \sin(\sqrt k\,s_*)\right)<.43288 .
$$
Indeed the greatest separating angle can be used first, after which increasing either radius only enlarges the model length. The last numerical comparison follows by taking sines and using the alternating series through degree seven. This contradicts the lower bound.

Thus merely bulging the lower and upper walls enough to block every cross-end chord does not settle transport through the middle. Constructions which keep the two short paths and supporting marks need to change the geometry of the intervening surfaces as well.
