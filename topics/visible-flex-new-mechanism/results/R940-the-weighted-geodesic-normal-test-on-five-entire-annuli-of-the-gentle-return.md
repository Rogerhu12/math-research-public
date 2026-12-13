# The weighted geodesic normal test on five entire annuli of the gentle return

**Proved.** For the [gentle return](./R940-a-thick-return-with-a-longer-gentle-bend-and-four-rigid-noncircular-crossings.md), with $r=.270$, one can retain open annuli about the whole waist and the four whole rigid sections such that **all pairs** on their union pass the [weighted normal test](./R940-weighted-normal-turning-along-a-geodesic-and-a-third-comparison-for-the-flat-spine-tube.md), including arbitrarily many iterations of the test. All times are simultaneous. The result holds also for the strictly negative waist. This is the test that excluded the previous wider uniform spine by more than 2400 ppm. It is stronger than the [length test alone](./R940-all-short-chord-comparisons-on-the-five-full-registered-annuli-of-the-gentle-return.md). It does not imply the separate section test or existence of the four missing isometric disks.

For clarity put $d$ equal to the chord in the testing pose and $D_*$ equal to the **largest** chord between the same labels in any pose. Write $n_1,n_2$ for consistent normals at the ends and $A_*=|(n_1-n_2)\cdot(X_1-X_2)|$ in the testing pose. Start at $U=2r\arcsin(d/(2r))$ if $0<d\le 2r$. Take the minimum of $U$ and
$$
 \sqrt{d^2+U^4\left[V(m)+U^2/(360r^2)\right]/r^2},\qquad
 V(m)=1/48+(m+m^2-m^3)/16,
$$
where $m$ is the maximum of $\min(1,rA_*/x+x/(12r^2))$ at $x=d^2,U^2$. The assertion is that even the limiting upper bound is at least $D_*$.

## A sufficient inequality with no iteration

Put
$$
 W(x,a)=x^2\left[V\big(\min(1,ra/x+x/(12r^2))\big)+x/(360r^2)\right] .
$$
It suffices to show for $x=D_*^2$ that
$$
                   r^2(x-d^2)< W(x,A_*) .                              \tag{1}
$$
Indeed $U$ initially dominates $D_*$ by the length test. If it still does, the parameter $m$ used in the test is at least the value at $x$ by convexity before clipping. Thus the new bound again dominates $D_*$.

Here is a convenient rule for enclosures. For a positive parameter $\sigma$ suppose
$$
        d^2\ge \sigma^2 d_0,\quad x-d^2\le\sigma^4 E,\quad
        A_*\ge\sigma^2 a .
$$
If $s\le\sigma$, set $L=d_0+\min(s^2 E,.45d_0)$. It suffices to check
$$
 \frac{r^2 E}{L^2\left[V(\min(1,ra/L+s^2L/(12r^2)))+s^2L/(360r^2)\right]}<1 .   \tag{2}
$$
To see this, the logarithmic derivative of $V$ with respect to its argument lies between zero and one since $V-mV'=(1-3m^2+6m^3)/48>0$. The logarithmic derivative of the denominator in $L$ therefore lies between one and three, also one-sided at clipping. Put $e=(x-d^2)/\sigma^4$. For fixed $e$ use the lower $a,s$, then reduce $x/\sigma^2$ to $d_0+\min(s^2 e,.45d_0)$. Finally increase $e$ to $E$ in numerator and denominator. The ratio increases, since $3(.45)/1.45<1$ before the cap.

## Waist against waist

Use the unmodified moving axes of the length test first. All its distant exclusions apply, so only arclength separations $0<\sigma\le .65$ require work. Use the notation $G,T,N,p,U_0,n_0,P,Q$ of that proof, with $n=\sin p\,G+\cos p\,N$ and $U=\cos p\,G-\sin p\,N$ along the curve. The subscript zero means evaluation at the starting point. One has
$$
       n'=k T+p' U,\quad U'=.83 T-p'n,\quad
       .5577<k<2.242,\quad |p'|<1.28,\quad |T'|<2.40 .
$$
These estimates include all reflections and the exchange through the round member. On $s\le\sigma\le t$ take $d_0=1-.48t^2$, $E=.40$ by the earlier length proof. Integrating $n'$ against the chord gives
$$
          a=\max(0,.5577(1-.96t^2)-.654t).
$$
Indeed the mean of $T(u)\cdot T(v)$ in $v$ is at least $1-2.40^2\sigma^2/6$ for every $u$. The absolute product $|U(u)\cdot T(v)|$ is bounded by $\sqrt{.83^2+1.28^2}\,|u-v|$, whose double average costs at most $\sqrt{.83^2+1.28^2}\,\sigma/3$. The ratio (2) is below .943 on the 130 intervals of length .005, as computed below.

## A waist point against a section

Start the waist arclength at the corresponding axis. As before we need only $0<\sigma\le .65$. For $\sigma=0$ the two points stay the same distance apart. Set $\Delta G=G(\sigma)-G(0)$ and introduce the scaled entries
$$
 \begin{aligned}
 |\Delta G|^2&=\sigma^2-c\sigma^4,&
 P&=-2U_0\cdot\Delta G/\sigma^2=.83-\lambda\sigma^2,&
 Q&=-2n_0\cdot\Delta G/\sigma^2,\\
 H&=2n(\sigma)\cdot\Delta G/\sigma^2,&
 B&=-n(\sigma)\cdot U_0/\sigma^2,&
 J&=n(\sigma)\cdot n_0 .
 \end{aligned}
$$
Write the meridian displacement as $\xi U_0+\eta n_0$ and its normal as $-\sin\phi\,U_0+\cos\phi\,n_0$. On the circular sides, $R=.272$,
$$
 \xi=\operatorname{sgn}(\phi)D+R\sin\phi,\qquad
 \eta=R(1-\cos\phi),\qquad
 D=.012\ \text{or}\ .028
$$
on the positive or negative side, respectively, with endpoint limits understood. On the lower straight take $\phi=D=\eta=0$ and $-.028\le\xi\le.012$. The upper straight has $\eta=.544$ so $d>2r$ by the next formula and the bounds on $P,Q,c$. With $z=\eta/\sigma^2$ the exact identities are
$$
 \begin{aligned}
 d^2/\sigma^2
   &=1+(\xi^2+\eta^2)/\sigma^2+.83\xi
                                  +\sigma^2(-c-\lambda\xi+Qz),\\
 A_*/\sigma^2
   &=\left|\tfrac12(H+\cos\phi\, Q-\sin\phi\,P)
                    +\xi B-(1+J)z-D|\sin\phi|/\sigma^2\right| .       \tag{3}
 \end{aligned}
$$
The second identity uses $\xi\sin\phi-\eta\cos\phi=D|\sin\phi|+\eta$. Both the tilt and the transverse normal are used.

## Profile bounds for (3)

Here are the enclosures in the function `profiles`. They use the long and short plateau estimates in the length test. In particular $.082<c<.48$, $0\le\lambda\le.88$ and $.38\le Q\le2.242$. We denote tested intervals by $[s,t]$.

First freeze the spherical curvature $\kappa$ at its initial value, put $x=1+\kappa^2$, $k=\sqrt{.3111+\kappa^2}$ and let $M=2(1-\cos(\sqrt x\,\sigma))/(x\sigma^2)$. The constant solution gives
$$
 c=(1-M)/\sigma^2,\quad \lambda=.83 c,\quad
 Q=H=kM,\quad B=.83 k M/2,\quad J=1-k^2\sigma^2M/2 .
$$
Use $1-x\sigma^2/12\le M\le1-x\sigma^2/12+x^2\sigma^4/360$ and the corresponding bounds on $c$. For $-\kappa(0)$ in the 32 equal intervals of $[0,2.172]$ these are the actual data on the long plateau up to $.354$.

For larger $t$, use $w=(t-.354)_+$. The curvature departure by arclength $u$ is at most $191(u-.354)_+^2/2$ by the inclination second derivative and $\kappa_p\le30$. The difference of the orthonormal frames is bounded in operator norm by the integral of this departure, by variation of constants. The position departure is at most $191(\sigma-.354)_+^4/24$. The resulting costs to the lower bounds on $c,Q$ are at most $191w^4/(12t^3)$ and $191w^4/(12t^2)$, using monotonicity of these ratios, and $|\Delta G|\le\sigma$. The upper bounds are $x/12$ for $c$ by $|T'|\le\sqrt x$ and $k$ for $Q$ by (4) of the length test. Also $0\le\lambda\le.48$ by its long plateau proof.

Use $0\le H\le2.40$. The upper bound follows by integrating the tangent from the final end. For the lower one reverse the spherical integral representation in the length proof. In that direction too $\kappa\le0$ and the angle turned by $N$ is below $\pi/2$, whence $N(\sigma)\cdot G(0)\le0$. To enclose $B$ write
$$
 n(\sigma)\cdot U_0=-\sin p(\sigma)\,P\sigma^2/2
           +\sin(p(\sigma)-p(0))
           -\cos p(\sigma)\int_0^\sigma \kappa(u) T(u)\cdot U_0\,du .
$$
The last term lies between $-2.172\sigma^2/2$ and zero, and the sine lies between zero and $3.17\sigma^2$. Thus $-3.18\le B\le1.51$. Finally $J\ge1-6.68t^2/2$ from the normal speed.

For the short plateau end, partition $k(0)$ into eight equal intervals $[x,y]$ of $[.5577,.8977]$. Indeed $\kappa(0)\ge0$ and $|\kappa|<.70$. Since $\kappa$ decreases and $p>.40$, one has $\kappa>-.24$ by substitution. Hence $|T'|^2\le\max(1.09,.83^2+y^2)$, giving the upper bound on $c$ on division by 12. The same comparison with frozen initial curvature, now with departure at most $1.57(4.90)u^2/2$, gives
$$
 x(1-.13t^2)-.646t^2\le Q\le y+.646t^2 .
$$
The lower bound can also be raised to $.51$ by the last estimate of the short plateau proof in the length test, since $.5577(1-.65^2/12)-.045(.65)^2>.51$.

One has $H\ge-1.23$ by the tangent speed. To give its upper bound let $c_0=2(1-\cos\sigma)$ and use the reversed spherical integral. At distance $u$ from the final end, the integrand factor $\kappa(\sigma-u)N(\sigma-u)\cdot N(\sigma)$ is at least $\kappa(\sigma)-.70^3 u^2/2$, since the curvature is monotone and $|N'|\le.70$. Thus
$$
 2N(\sigma)\cdot G(0)\ \ge\ \kappa(\sigma)c_0-.70^3\sigma^4/12 .
$$
Since $|\Delta G|^2\le c_0$, it follows that $H\le k(\sigma)+.04t^2\le\max(.636,y)+.04t^2$. For $B\ge0$, integrate $n'=kT+p'U$ against $U_0$. Here $T\cdot U_0\le0$ by the short plateau proof and $U\cdot U_0>0$ by the speed bound for $U$. In the formula for $B$ above the three terms cost at most $.83/2,4.90/2,.70(1.23)/2$ after division, so $B\le3.45$. The bound $J\ge 1-2.60t^2/2$ follows from the speed of $n$. This completes the 40 rows. The code stores lower and upper ends for $c,\lambda,Q,H,B$, and the lower end for $J$, in this order.

## Simultaneous check of the other pose and the section angle

If $Y=\sqrt{\xi^2+\eta^2}/\sigma\ge5$ one may use $d_0=.89Y^2$ and $E=3.8Y^2$ by (2) and (3) of the length test. In detail $1-.48\sigma^2+Y^2-.83\sigma Y\ge.89Y^2$ and $.40+.88\sigma Y+1.862Y^2/.544<3.8Y^2$. Even $L=d_0$ and $V=1/48$ in (2) give a ratio below .68.

On a circular side put $\omega=\sqrt{2R\eta}/\sigma\le Y$. Then with $f=\sqrt{1-(\sigma\omega/(2R))^2}$,
$$
 z=\omega^2/(2R),\quad |\xi|=D+\sigma\omega f,\quad
 |\sin\phi|=\sigma\omega f/R,\quad
 Y^2=\omega^2+D^2/\sigma^2+2D\omega f/\sigma .
$$
Run [the interval calculation](../scripts/r940_weighted_normal_test_on_the_entire_gentle_return.js) with Node in binary64. Use 130 cells in $\sigma$ and 200 in $\omega$ up to 5, separately for the two sides, plus one interval for the lower straight. The code skips only impossible square roots and intervals with $s^2d_0>.29161$. For each cell and each starting row do the following.

* Take the lower bound $d_0$ in the first identity (3), keeping $P$ in its interval in $P\xi$. For $a$ take the distance to zero of the interval inside the absolute value in the second identity. Use the full range for $J$ up to one, and the signs of $\xi,\sin\phi$. Where $s=0$ the upper estimate of $D|\sin\phi|/\sigma^2$ on a circular side is infinite so only the opposite inequality can improve $a$.
* Bound $E$ by the maximum difference of $-c-\lambda\xi+Qz$ between an arbitrary other row and the starting row. This accounts for the exact cancellation of $1+Y^2+.83\xi$. Take the maximum over **the same** endpoint of the $z$ interval in each pair of rows, testing both choices since the difference is affine in $z$. The arrays of maxima are evaluated before subtracting the starting row. All products of intervals of uncertain sign use the four corners. The calculation includes both ends of any quadrant without checking whether the two rows could occur for the chosen marks.

The largest ratio in this calculation is below $.889$. The waist calculation gives less than $.94241$. For rounding, a checked square residual below $10^{-13}$ gives error below $10^{-12}$ for roots above $.5$. For $f$ the absolute error in its radicand is below $10^{-13}$ by direct products ($\sigma\omega/(2R)<6$), so the added and subtracted $10^{-6}$ cover the root even at zero. With those endpoints taken as given, each profile bound costs below $10^{-10}$ in absolute error by the displayed formulas. In the departure terms the denominator uses $t>.354$, and the branch at $.354$ is separated from the .005 grid by .001. For (3), $z<46$, $D/t\le5.6$, all finite terms $D\omega f/(R s)<104$ when $s>0$. Products and sums before taking the absolute value or the difference use fewer than 100 further operations per row and propagate the profile errors by less than 300 in absolute factor. The code enlarges the two signed bounds by $10^{-6}$ and enlarges $E$ and lowers $d_0$ by $10^{-7}$. The final evaluation of (2) costs below $10^{-6}$ in the ratio, using $L>.56$, $V\ge1/48$ and positive summation with $1+m-m^2\ge1$. The same allowance suffices for the waist calculation. All stated comparisons have room for these allowances.

## From the central curves to five open annuli

Different meridians are excluded by distance and each meridian by itself is rigid. This completes the proof of (1) on the original central curves. For any compact set of distinct pairs, the strict tests persist under the smoothings and restores of the length proof by uniform convergence also of the marked normals. On the circular meridians the joins have continuous normal before smoothing. At the axes the changes preserve the frames and on the rapid reset the normal change is uniformly small by integration of bounded frame speeds over a shrinking interval. The later negative belt retains the central frame. As in the length proof the upper chord threshold includes equality.

For pairs tending to a diagonal point in a common chart, a common short geodesic of length $l$ suffices. Indeed in every pose its spatial curvature is strictly less than $1/r$. Hence $D_*\le l$ and $2r\arcsin(d/(2r))\ge l$ for small enough $l$. The proof of the weighted normal test along this very curve gives $r^2(l^2-d^2)<W(l^2,A_*)$, using the weight at $l^2$ itself. The inequality is strict because the normal speed has a strict upper bound below $1/r$ per unit arclength, giving strict room in the positive sixth-order remainder. Thus all iterations stay at least $l$. This argument requires no metric information outside that chart.

During the axis resets, mixed pairs approaching a crossing lie in a common fixed-size flat disk of the length proof. Close waist pairs have this property all along the flat seam. Indeed, before choosing a smaller retained width, the developed ruling map around the seam has the form
$$
       G_*(s)+v(U_*(s)+a(s)T_*(s)),\qquad
       T_*'=-.83 U_*,\quad U_*'=.83 T_* .
$$
The coefficient $a$ and its first derivative stay uniformly bounded by the ruling estimates of the gentle return. The switch smoothings have bounded second inclination derivative, the rapid reset has $a=0$, and the restorations are small in the required fixed norms. Available ruling length is uniformly positive on both sides by the positive edge widths and the transverse intersection bounds. Near a fixed seam foot the derivative matrix differs from its value at that foot by $O(|v|+|s-s_0|)$ uniformly, and at the foot the determinant has absolute value one. This gives a uniform local flat disk by the inverse function estimate. Work strictly inside the flat part, keeping the edge regularizations outside these smaller disks. The waist chord in the development therefore gives the required short geodesic. Two marks of the same rigid section need no local estimate.

Now fix these smoothings and resets. On inserting the negative belt all waist positions and normals remain unchanged, so every waist comparison is retained. At the crossings mixed pairs near the diagonal are in a rigid open piece of fixed smaller size, since that part of the input is already fixed in a moving frame. More explicitly one can keep a fixed smaller angular interval of the constant core with a fixed transverse interval on which all the new section marks are rigid, independently of the small cutoff width of the negative insertion. This follows by uniqueness on the core and use of the same cutoffs there in its rigid frame. The compact complement of these near-diagonal cases retains the strict bounds by smallness. Finally, if shrinking annular widths still gave violations, take a limiting pair on the five curves. Distinct limiting labels are excluded by the same argument, since a strict comparison at some $l\ge D_*$ with strict initial upper room persists (increase $l$ slightly when necessary). A single limiting label lies in a smooth common metric chart of the fixed final construction, so the short geodesic argument applies directly. This proves the assertion on open annuli.
