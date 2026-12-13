# A common disk of area over 28 on the long arms with both inner returns and all parallel volumes

**Proved.** Reverse both [lateral plates](R940-two-lateral-plates-pay-all-three-parallel-volume-coefficients-on-the-pinched-strip-with-two-long-arms.md) on the long-arm sphere. There is a continuous $C^2$ family for $0\le q\le .63$ with the following simultaneous properties.

* $D_0<9.9304$, uniform reach greater than one, marked discrepancy above $3.052$ and unmarked discrepancy above $.487$ at the last pose.
* The material area form is stationary, as are the enclosed volume, area and total mean curvature. These have the same values as in [the construction with fixed parallel volumes](R940-all-parallel-volumes-the-whole-area-form-and-the-exact-tip-to-tip-disk-on-one-smooth-long-arm-sphere.md).
* A single disk of area greater than $28.37$ has one exact metric for the whole clock. It includes both complete terminal caps, two half cylinders, substantial parts of both faces of each plate and a saddle strip through the central pinch.
* On every pair in this disk the actual intrinsic distance $d_0$ of the whole first sphere and every actual moved chord $c_q$ satisfy
$$
       c_q\le d_0,\qquad d_0\le 2\arcsin(c_q/2)\quad(c_q<2).              \tag{1}
$$

The additional area comes from retaining the **inside return** as well as the outside of each arm. The proof of (1) uses the whole excluded slot of the first object. Its axial middle section alone gives a weaker estimate. The free complementary disk still needs control of both metric eigenvalues.

## 1. Reversing the plates

Use $H=2.4$, $b=1.005$, $L=6.30$, $c=H+b$, $h=H-b$. With the notation of the plates proof insert
$$
   x n_{\sigma q}-\sigma v e_{\sigma q}+\sigma HE,\qquad
   x_L=3.415\le x\le6.595=x_R,\quad 0\le v\le F_q(x),\quad \sigma=\pm1 .
$$
All plate profiles and their area and length equations are unchanged. The local radius estimates are identical, and so are the separated-pair estimates within one end or between the two ends. We supply the changed check against an old point.

Suppose $Q=X n_q-v e_q+HE$ with $v>0$ and $P=x n_{\theta(y)}+yE$ with $-H<y<H$ have a chord admissible at both points in the sense of Section 3 of the plates proof. Put $\Delta=q-\theta(y)\in[0,1.26]$. In the upper plate the two components of $P-Q$ along $(n_q,-e_q)$ are
$$
               (x\cos\Delta-X,\ x\sin\Delta-v).
$$
The first is negative since $x\le c<x_L$. Thus $Q$ must be on the graph and the second component strictly positive, by its graph normal. In particular $X\sin\Delta-v\cos\Delta>0$. With $F$ denoting the old helical parametrization, we obtain
$$
 (Q-P)\cdot F_y=H-y+x\theta'(y)(X\sin\Delta-v\cos\Delta)\ge H-y .
$$
As in the plates proof this forces $P$ onto the lower curved boundary and gives $|Q-P|\ge 2H>4b$. Reflection gives the lower-end check. This argument works also during the shrinking of plate widths used for the topology check. It follows that the parallel spheres have the same uniform tube, volume polynomial and initial diameter estimates. The tip positions are unchanged.

## 2. Data to retain

In each end frame use coordinates
$$
          x n_{\sigma q}+\sigma u e_{\sigma q}+\sigma y E .
$$
Here $y$ is positive. All data until Section 5 refer to the limiting sphere at distance $b$ from the core. We will take arbitrarily small inner trims when necessary. The outside meridian $M$ has $u=0$ and is (2) of [the connected disk comparison](R940-the-true-initial-distance-passes-both-chord-tests-on-an-entire-connected-disk-from-one-radial-tip-to-the-other.md). Write $T$ for its normal angle as there.

Define
$$
 d=\min(x-x_L,x_R-x),\qquad
 f(d)=2.51-\sqrt{2.51^2-d^2}.
$$
The common width of a plate is at least $f(d)$. On the first increasing arc the radius $R$ is at most $2.51$. On the next arc the graph is concave and the model convex, with the endpoint comparison at the center following from $r<2.51$ in (2) of the plates proof. Reflect on the second half.

Retain the following on both ends.

1. $F$ consists of the outside face $y=c$, $-f(d)\le u\le0$ over the plate. Its normal angle is $T=0$.
2. $I$ includes the inside face $y=h$ with the same width, from $x=4.20$ to $x_R$. It also includes the narrow inside cylinder
$$
       y=H+b\cos\lambda,\qquad u=b\sin\lambda,\qquad
       \pi-.06\le\lambda\le\pi,\quad 4.20\le x\le5.90.
$$
3. $O$ includes the full half cylinder with the same formula, $0\le\lambda\le\pi$, $5.90\le x\le6.61$, and the whole terminal cap from $6.61$ to $L+2b$. For the comparisons all these points satisfy
$$
             5.90\le x\le8.31,\qquad (y-H)^2+u^2\le b^2.
$$

The normal cones along the rod contain the full indicated semicircle since the plate is on the other side. Both planar faces come from normal directions of the same central plate. The radius and terminal hemisphere statements therefore hold on the actual parallel sphere.

## 3. Initial distances past the open slot

For two points in opposite arms, write their data as $(x,y,u),(X,Y,v)$. The squared chord at angle $q$ is
$$
 C_q^2=(y+Y)^2+x^2+X^2+u^2+v^2
                  -2(xX-uv)\cos(2q)+2(Xu+xv)\sin(2q).                  \tag{2}
$$
Here $xX-uv\ge0$, since $M$ has $u=0$ and the new regions have $x\ge3.415$ and $|u|\le b$. The maximum on the clock occurs at $0$ or $.63$, as seen by dividing the derivative by $\cos(2q)>0$. For every new opposite pair the initial chord is strictly shorter than the initial distance. A point in $F$ has vertical normal and this chord is not tangent. Two points in $I\cup O$ have their chord crossing the middle plane beyond $2b$ in the radial coordinate. Against $M$ the same holds for $I$ since $4.20H/(H+h+.002)>2b$, and for $O$ since $5.90H/(H+c)>2b$. The straight segment cannot lie on the sphere. It remains to check $.63$.

Use the initial projection to the $(n_0,E)$ plane. Every projected point of the core is at distance at least $H$ from $(c,0)$. Hence the limiting initial surface misses the open disk of radius $h$ there. It also has first coordinate $\rho\le 2b=c-h$ on the middle plane. A path from a point with $x\ge c$, $y>0$ to its first middle-plane crossing has projected length at least
$$
                   D_a(x,y)=(x-c)\sin a+y\cos a+h a,\qquad
                         0\le a\le\pi/2 .                               \tag{3}
$$
In fact its polar angle about $(c,0)$ measured from the left ray must pass through $a$. Up to such a crossing use the linear projection along $(\sin a,\cos a)$. On the remainder project radially onto the circle of radius $h$ to get at least $ha$. Reflect for the lower arm. Thus if both points are in $I\cup O$, use the first and last middle-plane crossings and the full transverse change to give
$$
             d_0^2\ \ge\ (D_a+D_{a'}')^2+(u+v)^2                        \tag{4}
$$
whenever the sum of the two supports is nonnegative. This follows by applying the triangle inequality to planar speed and signed transverse speed. In particular extra middle crossings cause no loss.

For $M,F$ use the earlier tangent projection at the endpoint
$$
 J_a(x,y,T)=y\cos a+(x-2b)\sin a+g-\sin g,\quad
 g=\big|\pi/2-|T-a|\big|,\qquad -\pi/2\le a\le\pi/2 .
$$
The height is at least $H$, so the last length $g$ is available on which to use curvature at most one, as in the connected disk comparison. For a pair in $M\cup F$ the length is bounded below by $J_a+J_{a'}'$ when $a+a'\ge0$, by using the same crossing. Against $I\cup O$ use $J_a+D_{a'}'$ for $a,a'\ge0$. If $a<0$ use instead $J_a+B_{a'}'$ with $a'\ge-a$ and
$$
                 B_{a'}'=Y\cos a'+(X-2b)\sin a',
$$
again using one crossing in this last case. These inequalities pass to smooth approximations with vanishing error. One can take convergent subsequences of shortest paths for (3) and (4) or use the same projection with the excluded radius decreased by $o(1)$. In the tangent bound apply the curvature argument directly to the smooth approximants.

## 4. Finite checks

Here and below write $C=C_{.63}$. For two slot points ($I$ or $O$), compare the sum in (4) to $\sqrt{C^2-(u+v)^2}$. The radicand increases separately in $u,v$, since the half derivative in $u$ is $X\sin(1.26)-v(1-\cos(1.26))>0$. Therefore one can replace each $u$ by an upper bound at its height. For a mixed pair with $M$ or $F$ first and $O$ second we compare to $C$ itself. There we can also use the positive upper envelope for $v$ since $x\sin(1.26)+u\cos(1.26)\ge0$. No sign simplification is needed for a mixed pair ending in $I$.

Use the following vertices, cutting every new $x$ interval from its left end in steps of $.55$, with a final shorter step if needed.

* For $M$ use the eight, 48 and eight subdivisions of the two arcs and line in the connected disk comparison.
* For $F$ use the rectangle of transverse values $-.8,0$ at $y=c$.
* For $I$ use $4.20\le x\le6.60$. Use $(y,u)=(h,-.8),(h,.061),(h+.002,.061)$. These cover the inside face and the small cylinder in their convex hull. Indeed for $\lambda=\pi-t$, $0\le t\le .06$, the ratio $(y-h)/(u+.8)$ is at most $.002/.861$, by $y-h\le b(.06)^2/2$. For two slot points only the last two vertices are needed by monotonicity.
* For $O$ use the positive boundary of the circumscribed polygon of the transverse disk. In order use $(c,0)$, then
$$
       (H,0)+\frac{b}{\cos(\pi/24)}(\cos\alpha_j,\sin\alpha_j),\qquad
       \alpha_j=(2j-1)\pi/24,\quad j=1,\ldots,12 ,
$$
  then $(h,0)$. Take each successive edge separately.

For each pair of cells, a single pair of angles on the $\pi/36$ grid in the ranges above gives the following excess at every pair of vertices. For $M$ against $M$ use the connected disk comparison.

| Pair | Cell pairs | Excess above |
| --- | ---: | ---: |
| $MF$ | 384 | $.0249$ |
| $FF$ | 21 | $.0169$ |
| $MI$ | 320 | $.0729$ |
| $FI$ | 30 | $.2859$ |
| $MO$ | 4160 | $.0629$ |
| $FO$ | 390 | $.0749$ |
| $II$ | 15 | $.2039$ |
| $IO$ | 325 | $.0659$ |
| $OO$ | 2145 | $.0729$ |

The [short integer check](../scripts/r940_check_the_reversed_plates_and_inner_returns_of_two_long_radial_arms.js) exhausts these 7790 cell pairs with no arguments. It tests the positive support minus the tabular excess increased by $.0001$, squaring against the indicated radicand. All fixed-point steps truncate in units of $10^{-14}$. The value for $\pi$ is within one unit. Sines and cosines use the first sixteen terms on $|a|\le\pi$, with truncation at each recurrence. The series tails are below $10^{-18}$ and after the first step the ratio of successive absolute terms is below $.83$. This costs less than $10^{-12}$ per function at the supplied argument. Propagating through the listed formulas (the only trigonometric divisor exceeds $.99$) gives coordinate errors below $10^{-10}$, support errors below $10^{-8}$ and squared chord or radicand errors below $10^{-6}$. The squared tests with the extra $.0001$ cover these errors since the true radicands exceed one, also at the polygon vertices.

For the linear comparisons to $C$, the difference is concave in each affine cell coordinate or transverse triangle separately. On a circular meridian coordinate its second derivative is bounded above by $2b+1$ as in the connected disk comparison, so the interpolation loss is less than $.015$. For two slot points square the support sum and subtract $C^2-(u+v)^2$. In each of $x,X$ the quadratic coefficient is nonpositive, and along a transverse edge it is $-\sin^2(a)(dy)^2$ in the first coordinate, or its counterpart in the second, since the remaining dependence on $u$ or $v$ separately is affine. Thus positivity follows from the vertices. The supports themselves are positive. This proves uniform strictness for the last pose. Together with (2) and the initial strictness, it gives strict slack for all the new opposite comparisons.

## 5. Installing one smooth disk

Use the construction with fixed parallel volumes linked above, without the optional interruption of the cylindrical generators. In the rigid end frame the available round half now has $0\le\lambda\le\pi$. Change the small rotation at the outside meridian to move the positive-$\lambda$ part back over $\lambda=0$. Near $\pi$ make the opposite rotation. Use disjoint fixed angular cutoffs and the same axial cutoffs there. The resulting cylinder is rigid in a whole neighborhood of the closed angular interval $[0,\pi]$, since the part used before rotation stays at angular distance at least a constant times $\epsilon$ from each potentially varying edge, whereas the convolution radius is $o(\epsilon^2)$. As before the rotations go to zero in the gaps beyond the plate interval. The outside meridian is exactly the one used in the installation.

On the two planar regions use compact inner trims of the indicated widths, keeping $u=0$ and joining across the edge to the cylinder. To be explicit, shorten the plate intervals by arbitrarily small fixed amounts at the tapering ends, and replace $f$ by $(1-\tau)f$ with fixed arbitrarily small $\tau>0$. On these compact subintervals the full edge at $u=0$ and all the retained part of the planar face are a fixed positive distance in parameter from the variable graph boundary. The local core there is the same half plane for all poses in the rigid frame. Its distance function on the retained part and an ambient neighborhood thus agrees in all poses by the strict radius result. This remains true across the plane-cylinder join. Consequently convolution and the small common rotations give identical smooth pieces in the rigid frame. The attached flat portions can be carried along by these rotations.

Use the volume corrections off the retained portions. For the planar correction use the inside face at $x=4.00$, $u=-.03$, where $f(.585)>.06$ and the inside assigned face has not started. Use the cylindrical correction at $x=5.005$, $\lambda=\pi/2$, and the old spherical correction away from the arms. All have fixed small neighborhoods free of assigned points. The same three independent variation columns therefore restore all three coefficients.

On either arm the assigned outer face adjoins the outside meridian and the inner face adjoins the narrow inside cylinder. Both passages meet the half cylinder at the distal end, and its far edge attaches along a single arc to the complete terminal cap. Before the half cylinder the two passages are separate. This is a disk on each end, and the original axial strip connects the two along single arcs. One can round the corners in the open rigid neighborhoods, with arbitrarily small area loss. The slacks proved above allow these choices. The comparison to the contact axis uses the nonzero pairing of the initial chord with the axial normal, and the chord is longer than two there for each added part. New opposite chords are above two by $2h>2$. On any single rigid end use the initial reach for (1). The comparisons involving only the old passage and axis persist exactly as in Section 4 of the construction with fixed parallel volumes. In particular the narrowing axial argument is unchanged. This yields (1) throughout the chosen closed disk with one exact metric on an open collar. The relative area correction on its complementary disk now applies without moving the prescribed marks.

Finally, with $G(t)=\int_0^t f(d)\,dd$, a lower limit on the attainable area, omitting the narrow connecting strip, is
$$
 2\left[\pi b(2\cdot1.70+.71)+1.70 b\cdot .06+4G(1.59)-G(.785)\right]
                   >28.379 .
$$
Indeed $G(1.59)>.28586$, $G(.785)<.03262$, by the elementary circular segment integral. The terminal caps supply the first $2\cdot1.70$, the half cylinders the $.71$, and the inside and outside plates give the last two terms. Take fixed small trims and then sufficiently large fixed $N$ in the installation to obtain the stated bound.
