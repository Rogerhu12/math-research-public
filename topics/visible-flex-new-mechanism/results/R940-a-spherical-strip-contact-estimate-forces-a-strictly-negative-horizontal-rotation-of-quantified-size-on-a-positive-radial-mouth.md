# A quantified negative horizontal rotation is necessary at a positive radial mouth

Here is a stable version of the [one-sided height condition](R940-a-horizontal-sign-on-the-rim-alone-forces-a-diameter-violating-polar-height-on-the-424-positive-disk.md). Assume its two mirrors, outward sign and polar setup, $0\le q<1$ and the true normal graph of the mouth below the equator. Assume global support on the positive cap and $S\le r^{-1}I$ there. Put $D$ equal to an upper bound on cap diameter. Suppose only
$$
 \omega_y\ge-\eta\qquad\text{on the positive-$y$ half of the physical mouth.}
$$
For $l>0$ set $R_l=\sqrt{1+l^2}$ and
$$
 \Lambda_l=\frac{\eta R_l^3\pi D}{r l}.
$$
If $\Lambda_l<1-q$, then
$$
 a-C_0\le(q R_l+\eta l/4)(H-z_0)+\Lambda_l\, x_{\rm eq},
$$
where $x_{\rm eq}$ is the $x$ coordinate of the point with normal $e_x$. In particular $x_{\rm eq}\le D/2$ by reflection. The estimate uses no angular derivative of a curvature and no lower bound on the positive Gauss curvature at the parabolic edge.

## The mirror integral

In the Gauss chart $p=(1,u,v)$ write $h=p\cdot\omega$, $g=h-v$, $B=p\cdot X$. The two columns give $B_v=Z=X_3$, $B_u=X_2$ and $h_u=\omega_y$. On the positive $x$ mirror, $v=\tan\beta$, $dZ=\cos\beta\,ds$, $dx=-\sin\beta\,ds$. Since $\omega\cdot N=-C'$ and the pole has $C=0$,
$$
 \int g(0,v)\,dZ=C_0-a,\qquad \int v_+\,dZ=x_{\rm eq}.
$$
Thus the result follows if
$$
 g(0,v)\ge -qR_l-\eta l/4-\Lambda_l\,v_+
$$
at every interior point on that mirror.

## An area test on a whole strip

Assume $\eta>0$; zero follows by a limit. Restrict the upper Gauss disk to $-l\le u\le l$. The bottom is a continuous graph $v=b(u)<0$. By the [component theorem](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md), $h_u\ge-\eta$ for $u>0$, and $h_u\le\eta$ for $u<0$. Put $F=g+\eta u^2/l$. For $|Q|<\eta$, $0<t<1-q$ minimize
$$
 F(u,v)-Qu+t v .
$$
On the lateral sides the outward derivative is strictly positive. Near the pole $h(0,v)-v=o(v)$ uniformly in bounded horizontal coordinates (use continuity of $\omega$ with value $e_3$), so the objective tends uniformly to infinity. Along the bottom,
$$
 g+t v=-q\sqrt{1+u^2+v^2}-(1-t)v\ge -qR_l
$$
by $v<0$ and $1-t>q$. The quadratic minus the linear term costs at most $\eta l/4$.

If the claimed bound fails at $v_*$, choose $\Lambda_l<c<1-q$ with $g(0,v_*)+c(v_*)_+<-qR_l-\eta l/4$. All slopes $(Q,-t)$ in the rectangle $(-\eta,\eta)\times(-c,0)$ are then realized by interior lower contacts of $F$. Their area is $2\eta c$.

At twice differentiable lower contacts put $M=D^2F\ge0$, $A=\operatorname{cof}D^2B$. By the equation $A:D^2h=0$,
$$
 \det M\le \frac{(A:M)^2}{4\det A}
 =\frac{\eta^2}{l^2}\frac{B_{vv}^2}{\det D^2B}
 \le\frac{\eta^2}{l^2} B_{vv}|p|(1+u^2)/r.
$$
The first inequality uses the arithmetic-geometric mean on $A^{1/2}MA^{1/2}$. For the last one use $D^2 B\ge rD^2|p|$ by the radius bound. The $uu$ entry of the inverse of $D^2|p|$ in this chart is $|p|(1+u^2)$.

This determinant argument applies to the stated regularity. First restrict slopes to a compact inner rectangle. The set of minimizing points over those slopes is compact in the interior: the bottom, lateral sides and infinity have been excluded uniformly by compactness and the strict tests. Choose a bounded open neighborhood with closure in the interior and with boundary disjoint from these minimizers. Mollify $h$ in that neighborhood. Uniform convergence keeps the minima interior there, so the smooth gradient image of the points with nonnegative Hessian covers the inner rectangle. Its area is at most the integral of the determinant on those points by change of variables with multiplicity. In the preceding determinant upper inequality replace $2\eta B_{vv}/l$ by $2\eta B_{vv}/l+A:D^2h_\epsilon$.
 The last term tends to zero in $L^2$ by the proved local $W^{2,2}$ regularity; on this compact set $1/\det A$ is bounded. Integrate the squared upper bound on the entire neighborhood, take the limit and enlarge the nonnegative limiting integral to the full strip. Exhausting the slope rectangle justifies the use of its full area.

For fixed $u$, project the supported cap orthogonally onto the plane of the horizontal vector $(1,u,0)$ and $e_3$. The points with these normals trace part of a convex boundary of diameter at most $D$ (take the planar convex hull). The projected coordinates are $((B-vB_v)/\sqrt{1+u^2},B_v)$, so its arclength element is $|p|B_{vv}\,dv/\sqrt{1+u^2}$. The arc does not repeat since $B_{vv}>0$, and its length is bounded by the full perimeter, at most $\pi D$ by integration of planar widths. We obtain
$$
 2\eta c\le \frac{\eta^2}{r l^2}\int_{-l}^l(1+u^2)^{3/2}\pi D\,du
 \le 2\eta\Lambda_l ,
$$
a contradiction. In fact one may use the integral average instead of $R_l^3$, and any verified smaller uniform projected length instead of $\pi D$.

## The 4.24 reflected case

In the [4.24 input](R940-the-new-424-noncircular-shoulder-closes-to-a-thick-moving-sphere-with-equal-mirror-lengths-by-weighted-flow.md) take reflected upper and lower caps and keep both vertical mirrors on the caps. Let $D$ be the actual initial diameter, $D<2.949$ in the marked window, and $r=.1D$. All cap points have norm at most $D/2$ since their antipodes are present. By the [complete belt bounds](R940-the-424-seat-and-its-complete-negative-belt-cross-the-terminal-ramp-with-a-regular-Gauss-graph-and-strict-focal-and-flow-margins.md), every upper mouth height exceeds .229, its horizontal normal length exceeds .741, and its coordinate along the unit horizontal normal exceeds $.295(.741)>.218$ by the strict weighted flow at .295 and positive inward height. These bounds apply to the bottom of every strip ray.

The projected horizontal coordinate increases up to $v=0$ and decreases to zero thereafter. Its total variation is at most $D-.218$, while that of height is at most $D/2-.229$. Thus one may replace $\pi D$ above by $1.5D-.447<1.35D$. For $l=1/2$ the integral average is below 1.14 since $(1+x)^{3/2}\le1+1.68x$ up to $x=.25$ by the endpoint chord. With $\eta=.0025$ the improved $\Lambda_l$ is at most .07695. Using $q<.152$, $H-z_0<1.246$ and $x_{\rm eq}<1.475$, the right side of the test is below
$$
 (.152\cdot1.119+.0025/8)1.246+.07695\cdot1.475<.326 .
$$
But $a-C_0>1.342-1.008=.334$. Hence $\min_{y>0}\omega_y<-.0025$ is necessary for such a positive radial filling with the stated mirror correspondence. The signed bound is for this particular rim and geometry, not for every modified waist. It turns a test requiring a full one-sided sign all the way to the reflection axes into a test with a nonzero tolerance. No finite angular trace by itself certifies that last uniform inequality.
