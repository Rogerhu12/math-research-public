# One live middle bridge and all hard chords on a rounded U with a curved tail

**Proved.** There are smooth closed carriers with two independent arm clocks and
$$
 D_0<9.98,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.023,\qquad\delta_{\rm E}>1.08.
$$
They have constant material area form, volume and integrated mean curvature. There is one exact metric on both terminal caps, two complete longitudinal wall passages and a **nonrigid central transverse annulus** attached to both passages. The axis curvature at the annulus varies by $.45$. For every prescribed $\epsilon>0$ these pieces simultaneously satisfy
$$
                |X_t(i)-X_t(j)|\le(1+\epsilon)d_{G_0}(i,j)           \tag{1}
$$
through both clocks, using the initial intrinsic distance on the whole closed sphere. The limiting input has zero loss in (1). The active bend moves through a tail with fixed positive curvature $.04$. Beyond each vertical wall of half height $.10$ the section is already strictly curved, all the way to the top. These two properties distinguish the input from the [earlier arm with forced vertical rulings](R940-flat-face-propagation-and-the-cost-of-cutting-both-rulings-on-a-variable-height-inward-arm.md).

Four disks remain to be given the common metric. One can release the high end-cap markings for that problem, retaining the two complete low passages and the nonrigid middle annulus. This gives the same count of four disks. Inequality (1) tests distances against chords. Geodesic directions and the metric inside each disk still have to be paid.

## Geometry

Use the axis and normal coordinates of the [rounded elliptical U](R940-a-rounded-elliptical-U-with-no-active-straight-tail-and-actual-framed-geodesics-at-every-station.md) with new dimensions and a different section. On one half in the horizontal plane start along the first coordinate and take successive length and curvature pairs
$$
       (P,0),\ (qL,k),\ (BF,1/B),\ ((1-q)L,k),\ (P,0),
        \qquad 0\le q\le1,
$$
where
$$
 P=1.21,\quad B=2.09,\quad F=1.82,\quad k=.04,\quad L=2.55,
 \qquad S=2P+BF+L,\quad T=F+kL=1.922.
$$
Use the reflected construction on the other arm. The motion bounds use both clocks going from zero to one.

In the section let $w$ measure arclength on the top half from the outer equatorial point to the inner one. Write $z(w)$ for the signed outward coordinate, $Y(w)$ for height. Use reflections for the lower meridian. Put
$$
 b=1.05,\quad A=250,\quad h_0=.10,\quad h=.095,\quad
 c=1.45,\quad t=(c-h_0)/A=.0054,
$$
$$
 a=\frac{b-A(1-\cos t)}{\cos t},\quad g=h_0+(A-a)\sin t,\quad
 W=2[c+a(\pi/2-t)].
$$
Start at $(b,0)$, travel vertically to $h_0$, then turn toward the center with curvature $1/A$ to $w=c$. Continue the turn at curvature $1/a$ to $w=W/2$. Complete by reflection. Thus for $0\le w\le W/2$,
$$
 (z,Y)=
 \begin{cases}
 (b,w)&w\le h_0,\\
 (b-A(1-\cos\beta),h_0+A\sin\beta),\quad \beta=(w-h_0)/A
                     & h_0\le w\le c,\\
 (a\cos\beta,g+a\sin\beta),\quad\beta=t+(w-c)/a & w\ge c .
 \end{cases}
$$
Here $1.04637<a<1.04638$, $g<1.44435$, $6.17596<W<6.17598$. Revolve the right half of the section at each terminal station as in the elliptical U.

The initial endpoint on the right has plane coordinates
$$
 \begin{aligned}
 X&=P+B\sin T+(1/k-B)(\sin T-\sin F)+P\cos T>2.06541,\\
 Z&=B(1-\cos T)+(1/k-B)(\cos F-\cos T)+P\sin T<6.17651 .
 \end{aligned}
$$
It moves right by $(1/k-B)(\sin(kL)+\sin F-\sin T)>3.02350$. The terminal outer point has final first coordinate above $6.0748$. To bound initial diameter, up to the end of each high turn use the hull of the disks of radius $B$ centered at $(\pm P,B)$. Along the remaining tail the squared distance to any other axis point or either disk center is convex. Its second derivative is at least $2-2k\cdot 12>0$ on both pieces, with continuous first derivative, using the coordinate bounds $|x|<3.31$, $0\le y<6.18$ in the plane. Thus one need only add the two endpoints to the disk comparison, also when both points are on tails. The resulting axial diameter bound is
$$
             \max\{2(P+B),2X,B+\sqrt{(P+X)^2+(Z-B)^2}\}<7.32718 .
$$
The section is contained in the vertical segment of half length $g$ plus the radius-$b$ disk. Up to height $g$ this follows from $|z|\le b$, and above it from the circular top of radius $a<b$. Hence $D_0\le\sqrt{7.32718^2+4g^2}+2b<9.98$. The claimed displacements follow from comparing the two marked separations and the two diameters with strict room.

The normal proof of the elliptical U applies through planar radius $2.056$. In each half the curvature radius is at least $B$ and the total turn is less than $\pi$. Through angle $\pi/2$ the first coordinate of any signed parallel of this radius range increases from zero. Beyond that angle the first coordinate of the axis is at least $X$ since the endpoint moves rightward. Thus the parallels and terminal normal cones remain on their own side. The section has rolling radius at least $a$, and all its normal offsets through $1.004$ use horizontal radii at most $b+1.004<2.056$. This gives the full normal margin, including the end revolutions, as in the cited construction.

## Distance tests on the limiting body

Use the two rims $M,V$ at the middle and terminal sections and the inner and outer walls $I,O$ through height $|Y|\le h$. Write
$$
 R=B+b,\quad r=B-b,\quad R_l=1/k+b,\quad r_l=1/k-b,
 \quad M_o=S+bT,\quad M_i=S-bT .
$$
The longitudinal labels are arclengths $m$ on the corresponding signed parallels. The general area label is $m=s+z(w)\theta(s)$ with $s$ the axis arclength and $\theta$ its tangent angle. The side metric in station coordinates is
$$
             (1+z(w)\theta'(s))^2ds^2+dw^2.
$$
A longitudinal wall label with signed radius $z_0=\pm b$ follows the parallel with successive curvature radii $\infty,1/k+z_0,B+z_0,1/k+z_0,\infty$ and the same angular increments as the axis. In local coordinates with the starting point of this parallel at zero its planar displacement is
$$
            C(m)=\int_0^m(\cos\alpha(x),\sin\alpha(x))\,dx .
$$
The starting plane mark on this parallel is $(0,-z_0)$ in axis coordinates.

We can split a path at visits to $M,V$ and use the invariant chords on the rigid middle meridian and on each rigid end cap. The intervening costs needed are those between walls, from a wall to a rim, and between the two rims in one arm. For instance the first and last visits to the rigid sections suffice if they are to the same section, and otherwise a full crossing between consecutive distinct sections must be made. A path wholly between two different end caps makes both arm crossings. This reduction includes arbitrary cap excursions and gives the closed intrinsic bound by the triangle inequality. Within the arm, paths to the walls may be cut at contacts with either wall after proving the wall-to-wall cases. Thus the remaining wall-to-rim test starts at the edge $h$ and ends at $v\in[h,W-h]$ in one free strip, using reflection and the last wall contact. Longitudinal clamping between the two endpoint stations decreases or preserves length by the displayed metric.

### Location of the largest chord

Here are elementary comparisons explaining which clocks the tests require. Measure from either rim toward a point of $O$. From the terminal end use local coordinates with positive turning again, reversing the order of the two low pieces. The equal straight lengths make the same calculation valid. Let $\tau$ be the length of low parallel before the high turn. It ranges from $0$ to $kLR_l$. The squared planar chord is
$$
                      |C(m)-\sigma e_2|^2,\qquad 0\le\sigma\le2b .
$$
Here $\sigma=b-z(v)$ from the outer side. Its maximum occurs at the **latest** high turn. To see this, at fixed longitudinal label the angular derivative in $\tau$ is $-(1/R-1/R_l)$ inside the high arc and zero outside. For a nonempty portion of the high arc inside the chord interval, let $\phi$ be the mean of its endpoint angles. Then the derivative of squared chord is a positive multiple of
$$
   (C(m)-\sigma e_2)\cdot(\sin\phi,-\cos\phi)
                 = \int_0^m\sin(\phi-\alpha(x))\,dx+\sigma\cos\phi .
$$
The high portion contributes zero. A high arc clipped at the right endpoint gives nonnegative derivative since $\phi\le F/2+kL<\pi/2$. When the full arc is inside, this expression is increasing in $\tau$. The preceding and following integrals increase by their moving endpoints and by $\phi'=1/R_l$, with angular gaps at most $F/2+kL$. The entering boundary alone contributes $\sin(F/2)$, greater than $2b/R_l$. Hence the maximum is at an extreme placement.

For comparison of the extremes, if $m$ includes the full high arc at the earliest placement, write $\lambda=\min(kLR_l,m-P-RF)$, and $e=(m-P-RF-\lambda)_+$. Compare first $\tau=0$ with $\tau=\lambda$. The curved piece of length $RF+\lambda$ is reversed in curvature order, so its two chords are reflections of each other in the tangent at half its total angle $\gamma/2$. The second chord has the larger first coordinate by pointwise angular order, and the chord difference is a nonnegative multiple of $(\sin(\gamma/2),-\cos(\gamma/2))$. Its scalar product with the extra displacement $P e_1+e(\cos\gamma,\sin\gamma)-\sigma e_2$ is nonnegative since $P\ge e$. This proves the comparison, and any further delay clips the high turn at the right. The partially turned case at the earliest placement already has nonnegative derivative. Thus from $V$ the initial chord pays, and from $M$ it suffices to check the final one.

Two $O$ labels also need only the extreme clocks. Use the same integral over their interval with $\sigma=0$. Clipping at the left gives nonpositive derivative, at the right nonnegative, and clipping at both gives zero. With the full high interval present, the sign changes at most once from negative to positive by the preceding moving-endpoint argument. For the chord from $M$ to $V$ at arbitrary transverse values $v,u$, apply the full-turn calculation along the axis. The extra normal terms in the scalar product are $-z(v)\cos\phi+z(u)\cos(T-\phi)$. Their total derivative has magnitude at most $2bk<\sin(F/2)$. Again only the final chord needs checking beyond the invariant initial lower bound.

### Three compact comparisons

The [script](../scripts/r940_check_the_initial_distances_on_the_curved_tail_U_with_one_live_middle_bridge.js) uses 128 uniform intervals per variable in each of these tests.

* From $M$ to $V$ write $u,v$ for unsigned transverse arclengths and $Q\ge\max(u,v)$ for the largest such value on the path. The longitudinal cost is at least $S+T z(Q)$. The transverse variation is at least $2Q-u-v$ for the same signs. For opposite signs use $2Q-|u-v|$ if the path visits zero, and $2W-u-v$ with $Q=W$ if it visits $W$. Take the norm of the two costs and compare with the final chord. The grid on $[0,W]^3$ has gap above $.2919$. Rounding to nearest costs at most $(4+\sqrt{4+T^2})W/256<.164$.
* From $O$ at $m$ to $I$ at $n$ use the product lower bound with entries $m-2b\alpha_0(m)-n$ and $W-2h$, where $\alpha_0$ is the initial outer angle. Compare with the moving plane distance combined with $2h$. The grid in $m,n,q$ over the full ranges gives gap above $.4251$. Both bounds are 1-Lipschitz per label. At fixed parallel label, the absolute velocity in $q$ is bounded by $LF(1-kB)$, by integrating the angular velocity only on the high arc, whose parallel length cancels the parallel curvature denominator. Thus rounding costs at most $(M_o+M_i+LF(1-kB))/128<.172$.
* Between two $I$ labels the product along the inner parallel and the transverse circle suffices. Between two $O$ labels, cut at any intervening $I$ by the previous comparison. The case staying on $O$ has its product metric. Each remaining excursion off $O$ returns to the same height edge and has largest transverse coordinate $Q$. For labels $m_1\le m_2$ use the norm of
$$
 \big(m_2-m_1-(b-z(Q))(\alpha_0(m_2)-\alpha_0(m_1)),\ 2(Q-h)\big).
$$
For $Q\le c$, $b-z(Q)\le (Q-h)^2/(2A)$ and $\alpha_0(m_2)-\alpha_0(m_1)\le (m_2-m_1)/R$. Thus the norm is at least $m_2-m_1$ since $M_o^2/(AR)<4$. For $Q\in[c,W]$ the grid compares against the larger of the two extreme plane distances combined with $2h$. The gap exceeds $.7040$ against rounding loss $(4M_o+\sqrt{4+T^2}(W-c))/256<.221$. One can also cut just at the first and last wall contacts surrounding an excursion and apply the estimate to the whole path between them if it has a fixed height sign, or sum the excursion bounds by continuity and rectifiability.

## The inner wall and either rim

Now measure $v$ from the inner side, $d=v-h$, $\sigma=b-z(v)$. The section symmetry gives the same height and positive displacement magnitude as from $O$, but the transverse contribution **increases** the second plane component of the chord from the rim to the inner parallel. Define
$$
 S_v=d^2-\sigma^2-(Y(v)-h)^2,\qquad
 D_m=m^2-|C(m)|^2,\qquad V_m=C(m)\cdot e_2 .
$$
The product of inner arclength and transverse arclength pays if
$$
                         D_m+S_v\ge2\sigma V_m.                    \tag{2}
$$
Both deficits are nonnegative. We verify (2) for all placements, including reversed curvature order.

When $v\le c$, let $\ell=(v-h_0)_+$. On the weak circular part use $2(1-\cos u)\ge .999 u^2$ for $|u|\le .0054$. Integrating this angle-difference bound over ordered pairs of points on the arc gives $S_v\ge .999\ell^4/(12A^2)>.32\sigma^2$ when $\ell>0$, with the weak inequality at zero. For $m\le P$ the test is immediate. Write $m=P+u$ for $u>0$. By the triangle bound on the remaining length $u$,
$$
                       D_m\ge (P/u)V_m^2 .
$$
Indeed $|C(m)-P e_1|\le u$, and $2P(u-\sqrt{u^2-V_m^2})\ge(P/u)V_m^2$. This pays up through $u=.36$. Thereafter
$$
                  D_m'\ge2P(1-\cos\alpha(m)),\qquad
                  V_m'=\sin\alpha(m)
$$
by the initial straight. The angle is at least $.36/r_l$, and $P\tan(.36/(2r_l))>.009>\sigma$. Thus (2) persists to the end.

For $v\ge c$ stop first during the initial low turn or the high turn. With angular amounts $\beta,\gamma$ traversed in the two parts,
$$
 \begin{aligned}
 m&=P+r_l\beta+r\gamma,\\
 C_1&=P+(r_l-r)\sin\beta+r\sin(\beta+\gamma),\\
 V_m&=(r_l-r)(1-\cos\beta)+r(1-\cos(\beta+\gamma)).
 \end{aligned}
$$
Take the entire rectangle $0\le\beta\le kL$, $0\le\gamma\le F$. Both $D_m$ and $V_m$ increase in each variable. For $D_m$ use its ordered-pair integral of $2(1-\cos(\alpha(x)-\alpha(y)))$. Increasing $\beta$ inserts a low arc before the high one, increasing all old cross-angle differences, while increasing $\gamma$ appends an arc. The angles stay below $\pi$. Also $S_v$ is nondecreasing by unit speed. The script bisects the product of the angular rectangle and $v\in[c,W-h]$, bounding the left side of (2) at the lower corner and the right side at the upper corner. It covers the domain with 2031 leaves and gap above $3.03\cdot10^{-7}$. After completing the high turn, the derivative of $D_m$ is at least
$$
             2P(1-\cos F)+2r(F-\sin F)>4.7>4b,
$$
from the initial straight and the full turn. This pays all remaining increments in (2).

## From the outer wall to the middle section

Use $v$ again from the outer edge and the same $d,\sigma,S_v,D_m,V_m$ with the **outer** terminal-clock displacement $C$. Now the target squared chord is
$$
                   m^2+d^2-D_m-S_v-2\sigma V_m.                    \tag{3}
$$
It suffices to treat $m=P+u>P$. Travel along the initial arm starting at the wall. Up to the first entry into the middle straight at longitudinal label $P$, let $Q$ be the maximum transverse coordinate visited. Clamp the rest to that straight. The outer longitudinal coordinate $x$ has coefficient $1-(b-z(w))\kappa_o(x)$ where the initial parallel curvature satisfies $0\le\kappa_o\le1/R$.

### Near the vertical segment

Suppose $Q\le c$ and let $j$ be the transverse coordinate minus $h$ at entry to the middle straight. Then $0\le j\le1.355$. The initial part of the metric dominates
$$
                 dw^2+\cos^2((w-h)/\rho)\,dx^2,\qquad \rho^2=780,
$$
since $1-(w-h)^2/(2AR)\ge\cos((w-h)/\rho)$ here, by the fourth degree upper polynomial. This is a spherical metric. Its endpoint distance is $\rho f$ where $\cos f=\cos(u/\rho)\cos(j/\rho)$. We have
$$
            \rho^2 f^2\ge u^2+j^2-\mu u^2j^2,\qquad \mu=.38/780 .    \tag{4}
$$
In fact $f\le\sqrt{u^2+j^2}/\rho<.35$ by the straight line in the coordinate rectangle. In the variable $v_1=j/\rho$, differentiation gives
$$
       \tfrac12(f^2)''=1-
         \frac{\sin f-f\cos f}{\sin^3 f}\sin^2(u/\rho).
$$
The fraction is below $.38$ since its numerator is at most $f^3/3$ and $\sin f\ge f(1-f^2/6)$. Integrate twice from zero to get (4).

Write $U=u\sqrt{1-\mu j^2}$. The total length is at least
$$
               \sqrt{U^2+j^2}+\sqrt{P^2+(d-j)^2}.
$$
Its square is at least $(P+U)^2+d^2$, with loss from $m^2+d^2$ at most $1.001\mu m u j^2$. For $u\ge4.1$ this loss is below $.093$ whereas the terminal high arc has turned by at least $.45$, giving $D_m\ge2PR(.45-\sin .45)>.114$. For $0<u\le4.1$ every tangent difference in the curved part dominates that of a uniform radius $R_l$ turn of the same length. Using the cosine lower deficit as above, and $\alpha\le4.1/R<\pi/2$, gives
$$
 D_m\ge .997(P/3+u/12)u^3/R_l^2,\qquad V_m\ge .997 u^2/(2R_l).
$$
For $d\ge1.7$ we have $S_v>.018$ by substitution and monotonicity. The loss is below $.012$ for $u\le3$, and below $.020$ through $u=4.1$, with $D_m>.025$ for $u\ge3$.

For $d\le1.7$ retain the extra term from the two-vector norm inequality. The squared sum exceeds or equals
$$
       (P+U)^2+d^2+\frac{(.9995 m j-u d)_+^2}{9.1}.
$$
Indeed the excess over the first two terms is at least the squared determinant divided by the product of the two norms, by rationalizing. That product is below $9.1$ here, and $(P+U)j-Ud\ge .9995mj-ud$. Maximizing the remaining possible loss over $j\ge0$ gives at most
$$
 \frac{1.001\mu u^3d^2}{.9995^2 m-9.1\cdot 1.001\mu u}
                         \le 1.01\mu u^3d^2/m .
$$
This is smaller than the bound for $D_m$ alone when $d\le .5$. For $.5<d\le1.7$ we also have $\sigma\ge .485 d^2/A$. Indeed the profile turns at least as fast as the radius-$A$ arc after $h_0$ and its angle is below $\pi/2$ here, so $\sigma\ge A[1-\cos((d-.005)/A)]$. The desired estimate follows from
$$
 \frac{1.01\mu u}{P+u}
   < \frac{.997P u}{3R_l^2\,1.7^2}+\frac{.997\cdot .485}{R_l A}.
$$
After multiplication by $P+u$ the difference has positive leading coefficient and discriminant below $-4\cdot10^{-8}$. This proves the near comparison.

### Excursions above the weak arc

Use $Q\ge c$. The finite calculation is a modification of the [long-bar comparison](R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md). We give the details of the new low-curvature part. Put
$$
 f=(u-RF)_+,\quad \gamma=\min(u/R,F),\quad
 U=f-(b-z(Q))\min(f/R_l,kL),\quad V=\gamma(B+z(Q)).
$$
These are projected longitudinal costs in the outer tail and the high turn. In the path up to the first arrival at the middle straight project each of these two sections at its minimum coefficient over $w\le Q$. The path can be split at the last entry into the high turn before reaching the middle straight, with earlier high-turn excursions clamped to its outer endpoint. If $f=0$ use just the turn. Each longitudinal clamping preserves all $w$ variation.

The norm of $(U+V+P,\max(d,2j-d))$ with $j=Q-h$ is a lower bound. Also define
$$
 B_*(a,b',j,j')=\min_{0\le x\le a}
       \{\sqrt{x^2+j^2}+\sqrt{(a+b'-x)^2+j'^2}\},\qquad j'=(j-d)_+ .
$$
Use $B_*(U+V,P,j,j')$ at any visit to $Q$, and $B_*(U,P+V,j,j')$ if the visit occurs in the projected tail. These bounds follow by splitting there. They increase weakly with each input and equal the norm of $(a+b',j+j')$ unless $jb'\ge a j'$, when the endpoint $x=a$ works.

For a visit to $Q$ in the high turn take $0\le p\le B+z(Q)$ and
$$
                  G(w)=\int_w^Q\sqrt{1-p^2/(B+z(t'))^2}\,dt'.
$$
The length on that turn is bounded below by integrating $p|d\theta|+|dG|$ and splitting at $Q$. Together with the two legs the bound is
$$
 \gamma p+
 \min_{h\le w\le Q}\{\sqrt{U^2+(w-h)^2}+G(w)\}+
 \min_{h\le w\le Q}\{\sqrt{P^2+(w-v)^2}+G(w)\}.
$$
If $f=0$ use $G(h)$ for the first minimum. When the tail is present take the smaller of this bound and the preceding tail-visit estimate.

The program uses $4096$ intervals each in $v,Q$ on $[h,W-h]$ and in $m$ on each of $[P,P+RF]$ and $[P+RF,M_o]$. It bisects the three ranges together where necessary. The target is its center value plus half the two endpoint-label widths. For lower bounds use the lower ends for $f,\gamma,j,d$ and the upper end of $Q$ for $z(Q)$, taking the upper end of $d$ in differences $j-d,2j-d$. For each of up to 32 fractions of $B+z(Q_{\max})$ the primitive uses the right sum through $Q_{\max}$ at step $\Delta=(W-2h)/4096$, subtracting its value at $Q_{\min}$. This gives a piecewise linear 1-Lipschitz minorant through $Q$, nonpositive past $Q_{\min}$. The leg minima use the distance to the entire endpoint interval and subtract $\Delta$ on nearest grid rounding. The leg cost is convex in the grid index since the primitive has increasing differences, so binary minimization suffices. All retained bounds exceed target by more than $.001$ before floating point allowances.

## Reproduction and arithmetic

Running the linked JavaScript with no arguments in V8 gave the single line

```
{"gaps1e5":[29197,42519,70409],"innerBoxes":2321,"innerLeaves":2031,"innerLow1e9":303,"n":4096,"boxes":756014,"leaves":656313,"packets":2266,"low1e6":1000}
```

SHA-256 including LF is `84943fc47e35a02cad28c422ef45f9c3feadd5a61fb1c4be068a49622e9ed425`.

Here are conservative binary64 allowances. All trigonometric arguments have magnitude below two. Truncation at degrees 24 and 25 costs less than $10^{-18}$. For exact arguments the sum of absolute terms is below 8, so 100 successive elementary roundings give less than $10^{-13}$ error. At arguments through $.00541$ the cosine sum starting with 1 has total subsequent absolute terms below $.000015$ and the sine sum is below $.00542$. The recurrence and at most 13 additions there cost less than $3\cdot10^{-15}$ including the leading term. Hence even multiplication by $250$ in $a,g,z,Y$ is harmless. In the small-angle branch the argument uncertainty from a transverse input error $e$ is bounded by $e/250+10^{-16}$. The elementary operations in $a,g,W$ give respective errors below $10^{-12},2\cdot10^{-12},4\cdot10^{-12}$. Using unit-speed continuity at the joins gives errors below $2\cdot10^{-11}$ for profile values and grid radii. In the parallel formula there are five clipped steps with input and unspent lengths below 11, and $r\ge1.04$. The unspent length is the positive part after each subtraction, so angle errors stay below $10^{-11}$ and coordinate errors below $10^{-8}$. For (2) the two angles are formed by direct multiplication without clipped steps, with errors below $10^{-13}$, giving errors below $10^{-10}$ in $m,C_1,V_m$. Even $5\cdot10^{-8}$ on the squared box comparison suffices there.

The square root residual checks allow a squared error in the equation of $2.1\cdot10^{-14}(1+x)$ for radicand $x$. This gives root errors below $3\cdot10^{-7}$ even close to zero. Use $10^{-5}$ for ordinary norm comparisons. In the branch of $B_*$ the sign comparison uncertainty is below $10^{-8}$. If $j>0$ it is at least $\Delta$ on the lower grid, so the endpoint evaluation differs from the unrestricted minimum by at most $2\cdot10^{-8}/\Delta$ if this sign was misclassified. If $j=0$ then $j'=0$.

In the primitive calculation substitution in $1-(p/(B+z))^2$ costs below $2\cdot10^{-10}$ including the errors in $p$ and the radii. This permits $1.6\cdot10^{-5}$ error in each slope even at zero. The monotone running maximum used in reverse preserves this bound. Freeze the resulting slopes to form an exact convex piecewise linear primitive. Summing 4096 terms of total size below 6 costs less than $10^{-11}$ on this surrogate. For a leg norm the zero case is exact and nonzero lengths have at least one component above $.0008$, giving errors below $3\cdot10^{-10}$ including input changes. Each selected discrete index passes both available neighbor checks to $10^{-10}$, hence a true surrogate neighbor improvement is below $3\cdot10^{-9}$. Convexity bounds the missed minimum by $4096\cdot3\cdot10^{-9}$. The four uses of primitives cost below $4\cdot6\cdot1.6\cdot10^{-5}$ for slope changes. Together these errors and the arithmetic above cost less than $.0006$, within the $.001$ threshold.

## Smooth insertion of the live bridge

First smooth the two axis curvatures as in the elliptical U, keeping each integral exactly $T$. At the central station add an even smooth curvature bump constant near zero, of height $.02+.45q_{\rm right}$ with arbitrarily small support. Use the same height on the left half. Subtract its half-integral times a fixed nonnegative smooth unit-integral bump on each arm, supported in the common interior of all high arcs. This is possible since $BF>L$. The curvature stays between zero and $1/B+o(1)$, with the entire moving high-turn region uniformly positive. The central germs are analytic in station and have strictly positive axis curvature throughout the clocks. The first-coordinate offset derivative argument still applies and all strict endpoint and diameter margins persist. Smooth the section curvature and the rigid terminal joins as in the cited ellipse construction. The small-curvature part of the section begins immediately after the surviving vertical segment. Its curvature is positive, giving nonzero intrinsic curvature of opposite signs on the two sides over every moving bend until the horizontal tangent. The initial rise thus also lacks the [flat forced ruling](R940-flat-face-propagation-and-the-cost-of-cutting-both-rulings-on-a-variable-height-inward-arm.md) on the low tail.

The area label $m$ gives exact longitudinal registrations at $|Y|\le h$. The total turn and lengths are fixed, so the material area form, volume and integrated mean curvature are constant before adding the central bridge by the same separation of variables as for the ellipse. The meridian at zero is fixed and both longitudinal principal curvatures change there. We use the construction in [the physical insertion of two nonrigid transverse bridges](R940-two-live-transverse-metric-bridges-across-a-closed-four-clock-sphere-with-a-true-moving-wall-on-each-side.md), now at just this station. Here its parameters $J,\Theta,\lambda$ are all zero in the central coordinate. We spell out why the hypotheses still hold.

* The meridian from the inner wall at height $h$ to the outer one is planar, common, of fixed length, with constant longitudinal conormal and nonnegative curvature below $.97$. There are flat intervals at both ends. Near the two feet the true wall curvatures are analytic in longitude, bounded away from zero with opposite signs and strictly below one in magnitude, since $B-b=1.04$. The common negative-curvature collars with an arbitrarily small outer incidence can thus use exactly the stopping and eigenvalue interpolation of the linked proof.
* Use the same middle Fermi metric $dz_1^2+\cosh^2(m_0 z_1)\,ds_1^2$ with $s_1$ transverse meridian length and $m_0>0$ small. The centerline first row of the second form can approach the original $(\kappa_{\rm section},0)$ uniformly, with strict spectral margin. Three distinct points near the strictly curved top give the two triples of independent rotation controls used there. The inverse bound is uniform since the limiting meridian and both end frames are fixed. Thus the same implicit-function and hyperbolic continuation arguments yield one exact strip on a fixed positive width after the small choices, with open overlaps on the walls. The changing curvatures on the unchanged open overlaps preclude rigid placement of the annulus.
* The original material coordinate across the bridge is $m$ itself. The first-order extension, logarithmic interpolation and local and distant normal estimates in the linked proof apply on a fixed material chart about this station. In particular the preliminary displacement can be made small in $C^2$ on the closed carrier and the last interpolation arbitrarily small in $C^1$ with strict curvature margin. The latter follows from matching the two first jets on the centerline before applying the cutoff. This gives a true closed insertion at normal radius above one, including its interactions with the opposite arm. Reflect for the lower bridge.
* On each upper arm there is now only one free disk. Correct the area of each disk and the changes in volume and integrated mean curvature relative to the pre-insertion family by the independent normal bumps of that proof. For instance use three bumps on each upper arm, supported well inside the active bend at all clocks. At symmetric tilted section values in the weak circular parts the transverse curvature is the same and nonzero, the two longitudinal curvatures have strict opposite signs, and at the horizontal top tangent the transverse curvature is different while the longitudinal curvature vanishes. Thus the three first-variation rows $(1,k_1+k_2,k_1 k_2)$ are independent uniformly, also after small smoothings. Use fixed labels strictly between the parallel endpoints of the active interval at each of these three profile values. Before the central bump the endpoint labels of the active range are fixed by the common total angle. The extra central curvature integral and the smoothing errors are arbitrarily small. One may therefore take the middle of each common active range with a strict buffer. The errors in the local integrals tend to zero by first-order convergence and shrinking area of the last interpolation with bounded curvature. The small normal corrections preserve all strict bounds. Reflecting the changes and applying the relative area registration separately on each disk restores all three invariants while fixing the open metric collars. The volume and mean equations for each arm can use the integrals of the local changes split at the fixed material centerline. They sum to the two closed identities.

Finally the passage of (1) to smooth carriers is uniform. Shrink the exact bridge widths and the designated end collars in a sequence of smoothings, taking the insertion and correction errors to zero after each smoothing. The interior area registration has no effect on intrinsic distances between fixed hard labels. For pairs with different limiting points, compactness of initial minimizing paths and lower semicontinuity give the limiting comparison above. The surfaces in the original material charts converge in first jets before the interior area registration. In particular on the sides the pre-insertion metric is
$$
                       (dm-z'(w)\theta(s)\,dw)^2+dw^2
$$
with inverse station derivative bounded by the positive lower bound for $1+z\theta'$. This formula also gives uniform metric comparison on lengths shrinking to any of the hard labels. Indeed $z'$ vanishes at the walls, the limiting angle is zero at the middle and is the same $T$ at the terminal section for all clocks. The cap changes are rigid and the insertion errors are small in first jets. Thus for coalescing pairs one may follow the same initial short path at every clock with ratio tending to one, splitting at the rigid seams when needed. These two cases prove (1) for any prescribed loss on some smooth family. The common metric on the designated passages and annulus is exact on each family. No convergence of the full metric on the four free disks is established here.
