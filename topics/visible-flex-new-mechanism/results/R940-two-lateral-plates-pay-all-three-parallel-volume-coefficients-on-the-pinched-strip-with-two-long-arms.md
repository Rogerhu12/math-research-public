# Two lateral plates pay all three parallel volume coefficients on the pinched strip with two long arms

**Proved.** On the shorter clock $0\le q\le .63$ of the [pinched strip with two long radial arms](R940-a-twisted-strip-with-two-long-radial-ends-and-a-true-tube-has-over-six-units-of-tip-chord-gain.md), the central set can be enlarged so that the entire family of radius-$s$ volumes, $0<s<2.01$, is independent of $q$. The new shell at $s=b=1.005$ is an embedded $C^{1,1}$ sphere with reach at least $b$. The initial diameter and the actual tip locations are unchanged. Thus the two endpoint displacements at $q=.63$ are above $3.052$ marked and $.487$ unmarked. The contact axis, two outside arm meridians and both terminal caps from $x=6.61$ are preserved. This is an integral construction. The remaining surface still needs a common metric.

## 1. Where the two extra plates go

Use $b=1.005$, $H=2.4$, $L=6.30$ and the frame $n_\theta,e_\theta,E$ of the cited proof. The original core in $F(x,y)=x n_{\theta(y)}+yE$ has inner radius $b$ and outer radius $b+H-\sqrt{H^2-y^2}$ for $|y|<H$, with terminal rods $b\le x\le b+L$ at $y=\pm H$. Here
$$
        \theta'(y)=k(1-.55y^2/H^2),\qquad
        k=\frac{q}{H(1-.55/3)},\quad \theta(0)=0,\quad \theta(H)=q .
$$
On each rod add the following plate, with $\sigma=\pm1$:
$$
         x n_{\sigma q}+\sigma v e_{\sigma q}+\sigma H E,
 \qquad x_L=3.415\le x\le x_R=6.595,\qquad 0\le v\le F_q(x).           \tag{1}
$$
In particular $x_L>b+H$ and $x_R<6.61$. The extra transverse direction at the upper end is **positive** $e_q$, and at the lower end negative $e_{-q}$. This sign will be useful in excluding separated normal contacts.

Set $l=1.59=(x_R-x_L)/2$. Use two parameters $r,m$ with
$$
      2.028\le r<2.51,\qquad R=r-m>2.015,\qquad m>0 .
$$
Write $t=\arcsin(l/r)$. Starting at $x_L$, the graph of $F_q$ on its first half consists of two arcs with common tangent at slope $\tan t$. The first is given by
$$
      (x-x_L,F_q)=(R\sin z,R(1-\cos z)),\quad 0\le z\le t.
$$
The second is given by
$$
 (x-x_L,F_q)=(l-m\sin z,r(1-\cos t)-m(1-\cos z)),\quad t\ge z\ge0.
$$
Reflect in the midpoint to finish the graph and extend it by zero along the rest of the rod. In particular $0\le F_q<.8$ and $|F_q'|<1.27$. Its increase over the original straight boundary length and the area of one plate are
$$
 \begin{aligned}
   E(r)&=2r\arcsin(l/r)-2l,\\
   \mathcal A(r,m)&=P(r)+m E(r),\\
   P(r)&=2lr-l\sqrt{r^2-l^2}-r^2\arcsin(l/r).
 \end{aligned}                                                          \tag{2}
$$
Indeed the width of the material on the core is integrated against $dx$ on each arc. Doubling the two contributions gives
$$
  2(R^2-m^2)\int_0^t (1-\cos z)\cos z\,dz+2ml(1-\cos t).
$$
Substitution gives (2). An important identity is $P'=-E$.

## 2. Paying area and boundary length at every angle

Count each zero-width line portion twice in the boundary length of the central set. Adding (1) replaces one copy of a straight segment by the graph arcs and retains the other copy as the straight edge of the plate. For the old helical part compute the increases in area and boundary length **per half** over $q=0$. With $v=\sin z$, $u=\cos z$, $X=b+H(1-u)$, $w=k(1-.55v^2)$, define
$$
\begin{aligned}
 A(q)&=H\int_0^{\pi/2}u\int_b^X \big(\sqrt{1+x^2w^2}-1\big)\,dx\,dz,\\
 D(q)&=H\int_0^{\pi/2}\left[u\big(\sqrt{1+b^2w^2}-1\big)
                         +\sqrt{1+X^2u^2w^2}-1\right]dz .
\end{aligned}                                                          \tag{3}
$$
The first integrand uses the area density of the original strip. The two boundary terms are the straight source edge at $b$ and the semicircular edge respectively.

On this whole clock one has
$$
     0\le D<.211,\qquad .25D\le A\le .31D .                             \tag{4}
$$
Here are verifiable low-order moment bounds. In (3) set $q=.63$ and integrate the following expressions **including the factor $H$** over $0\le z\le\pi/2$.

| Expression before multiplication by $H$ | Integral |
| --- | --- |
| $u w^2(X^3-b^3)/6$ | $(.06130,.06132)$ |
| $u w^4(X^5-b^5)/40$ | $(.00173,.00175)$ |
| $w^2(ub^2+u^2X^2)/2$ | $(.21082,.21085)$ |
| $w^4(ub^4+u^4X^4)/8$ | $(.00453,.00456)$ |

These are polynomial integrals in $u$ since $v^2=1-u^2$. One can reproduce them by expanding powers of $b+H-Hu$ and $k(.45+.55u^2)$ and using $I_0=\pi/2$, $I_1=1$, $I_j=(j-1)I_{j-2}/j$ for $\int\cos^j z\,dz$ on this interval. It suffices to use $3.14159265358979<\pi<3.14159265358980$. With $\lambda=(q/.63)^2$ the first two moments scale by $\lambda,\lambda^2$ respectively, as do the last two. Apply $s/2-s^2/8\le\sqrt{1+s}-1\le s/2$ to prove (4).

Start at $r_0=2.028,m_0=.006084$. For any $q$ choose
$$
 E(r)=E(r_0)-D(q),\qquad
 m=\frac{P(r_0)+m_0 E(r_0)-P(r)-A(q)}{E(r)}.                           \tag{5}
$$
This construction keeps both totals fixed. We verify the available radii. With $t=\arcsin(l/r)$ as before, $E'=2(t-\tan t)<0$ and $E'$ increases with $r$. Direct substitution gives

| $r$ | $P(r)$ | $E(r)$ |
| --- | --- | --- |
| $2.028$ | $(.7413618,.7413619)$ | $(.4749495,.4749496)$ |
| $2.51$ | $(.5717361,.5717363)$ | $(.2638433,.2638435)$ |

These bounds and $-E'(r_0)<.725$ can be checked by squaring for the square roots and bracketing the angles by the sine series through degree 15 with the next term on $[0,1]$. Thus $r$ in (5) exists uniquely and remains below $2.51$. Also $P(r_0)-P(r)=\int_{r_0}^r E>.263(r-r_0)$ for $r>r_0$, whereas $A\le .31\cdot .725(r-r_0)$. This gives $m>0$ including the start.

For $R>2.015$ it suffices to prove positivity of
$$
 (r-2.015)E(r)-[P(r_0)-P(r)]+.25[E(r_0)-E(r)]-m_0E(r_0).
$$
Its derivative is $(r-2.265)E'(r)$, so the minimum is at an endpoint of $[2.028,2.51]$. The displayed table gives lower bounds $.0032$ and $.0108$ at the endpoints, respectively. All parameters depend continuously on $q$.

## 3. The tube of the enlarged core

Use the local upper bound on
$$
                     \frac{2N\cdot(Q-P)}{|Q-P|^2}                       \tag{6}
$$
and the exclusion of short chords admissible in both directions, as proved in Sections 3 and 4 of the pinched strip proof. Here a unit direction at a core point is admissible if it pairs nonpositively with all one-sided tangents. It is enough to prove a local upper bound strictly below $1/(2b)$ in (6) and exclude double admissibility at lengths at most $4b$.

Locally on the newly changed parts one has a planar region between zero and $F_q$, with the zero-height line continued at both ends. At the graph an admissible normal has planar component a nonnegative multiple of the upward graph normal where $F_q>0$. The signed curvature in this direction is bounded above by $1/R$ since the second arc bends the other way. This is an upper bound on (6) in the limit as points coalesce. For details, the chord from a graph point to a point below the graph has no greater pairing than the chord to the graph at the same new horizontal coordinate. If the limiting direction is tangent and the planar normal component stays nonzero, the graph arclength and the original chord length have ratio tending to one. Integrate the signed graph curvature bound in arclength for this comparison. The velocity is Lipschitz and the normal varies uniformly continuously, so the error in the second order coefficient is $o(1)$ also across the tangent joins. For nontangent directions the first order contribution is strictly negative, and for vanishing planar normal component the quadratic upper bound tends to zero. On the lower straight edge with positive width the pairing is nonpositive. From a zero-width point on the straight line near an attachment one has $F_q\le(\Delta x)^2/(2R)+O((\Delta x)^4)$, which covers unrestricted normal sign there. The old local bounds still apply elsewhere, including at the original pinch, since there is a fixed positive gap along each rod before the new plate begins.

For the separated-pair check, the planar pieces and their straight continuations at the same end do not have a doubly admissible chord. At a point with positive transverse coordinate a double contact to a point of the same end would require an upward planar normal on the graph. The other point must then have still larger transverse coordinate, and it cannot have the opposite planar normal. This also rules out pairs with just one positive transverse coordinate. Two zero-height points on the same straight segment cannot form such a pair by radial variation. Opposite ends are separated by $2H>4b$.

It remains to check an upper plate point $Q=Xn_q+v e_q+HE$ with $v>0$ against $P=F(x,y)$ on the old part with $y<H$. We have
$$
 (Q-P)\cdot F_y(P)=H-y+x\theta'(y)\big[X\sin(q-\theta(y))+v\cos(q-\theta(y))\big]\ge H-y .
$$
Here $F_y(P)$ denotes the derivative at the parameters of $P$. The inequality uses $0\le q-\theta(y)\le 1.26<\pi/2$. Thus admissibility at $P$ alone implies that a positive axial variation at fixed radius is forbidden. Apart from the opposite end this requires a point on the lower curved boundary with $y=-H\sin t$, $0<t<\pi/2$. Its edge tangent in the axial direction is $F_y-\tan t\, F_x$, so $(Q-P)\cdot F_x\ge (H-y)\cot t$. Using the orthogonal unit directions $E,F_x$, we get
$$
           |Q-P|\ge (H-y)/\sin t\ge 2H.
$$
The lower plate has the reflected estimate. Together with the original proof this gives a normal radius for the enlarged core strictly larger than $2b$.

For clarity, the distance levels are topological spheres even with the zero-width joins. One may shrink the plates in height by a common factor $0\le a\le1$ to see this at level $b$. The separated-pair proof is unchanged. At positive curvature the ratio of the new curvature to the old one is
$$
             \frac{a(1+p^2)^{3/2}}{(1+a^2p^2)^{3/2}},
                       \qquad p=|F_q'|\le1.27 .
$$
This is below $1.7$. Indeed $a(1+p^2)/(1+a^2p^2)\le1.03$ by maximizing first in $a$, and $\sqrt{1+p^2}<1.62$. Negative curvature keeps its sign and the zero-width estimate persists. Thus even in this deformation the local radii exceed $b$ uniformly. The unique projections and gradients on regular levels depend continuously by compactness. Small transverse graph identifications preserve the topology from the original sphere. With the full plates we may then move the level through $0<s<2b$ in the same way.

## 4. Parallel volumes and actual hard locations

Let $A_*$ be total area of the enlarged core and $P_*$ its boundary length with the multiplicity above. With $\mathcal K$ denoting that core,
$$
        \operatorname{Vol}(\mathcal K+\overline B_s)
                =2 A_*s+\frac{\pi}{2}P_*s^2+\frac{4\pi}{3}s^3,
                              \qquad 0<s<2b .                           \tag{7}
$$
Here is a verification. On any fixed level in the interval the two-sided normal coordinates give the area density of the nearby level as the product $(1+\tau k_1)(1+\tau k_2)$ at normal displacement $\tau$, using the principal curvatures of $dN$. This holds almost everywhere on the $C^{1,1}$ surface, by the ordinary Lipschitz area formula. The quadratic coefficient integrates to $4\pi$. For instance the outward normal map of the sphere has degree one by approximation in $C^1$ by smooth embedded spheres and Gauss-Bonnet there, so its signed area by the degree formula is $4\pi$. Thus the area is a single quadratic polynomial throughout the interval. To find its lower coefficients, use nearest feet as $s\downarrow0$. Interior surface patches contribute $2A_*+O(s^2)$ by adding their two signs. Smooth boundary arcs contribute $\pi s$ times their length to first order since their normal directions fill a semicircle, and single line pieces contribute $2\pi s$ times their length. These estimates follow by differentiating the arc plus the radius-$s$ normal in arclength and angle. The first vector differs from the tangent by $O(s)$ and the angular derivative is perpendicular to the tangent with length $s$. All quantities are bounded on each of the finitely many smooth pieces. The finite set of junction points contributes $O(s^2)$. The admissible normal coordinates are single-valued in the required direction by Section 3. Integrating the areas gives (7), since the core has volume zero. Equations (2) through (5) make both $A_*$ and $P_*$ independent of the motion.

The shell at $s=b$ has reach at least $b$ by the two-sided coordinates of the earlier proof. At $q=0$ any core chord involving a new plate point has transverse length at most $\sqrt{(6.595-b)^2+1.6^2}<L$. Thus the original diameter formula at zero persists. The middle plane section is unchanged, and so are the actual tip locations, since the extensions are confined to the heights $\pm H$ on proper subintervals of the rods. In particular the tip change and diameter comparison in the installation at $.63$ give the displacements asserted above. On the outside meridian of either arm the direction $\sigma E$ remains admissible at the affected rod points. The other meridian portions and the whole normal cylinder beyond $6.61$ use the old local cones. Consequently the prescribed hard points on these sets retain their exact positions and normals. The changing lateral plates leave a one-sided cylindrical region along the outside meridian. Smoothing that region while keeping a common open passage requires an additional step.
