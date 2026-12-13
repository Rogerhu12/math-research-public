# R3402. Control the parabolic kernel for spatially C2 limiting isometries

**Proved.** Drop the Dini hypothesis in R3394. In the resulting uniform small-error descent criterion the limiting isometries need only be spatially $C^2$. This applies to the two fixed metrics there. Keep compactness, geometric margins, symmetry, strict chamber support, simplicity on the two closed projections, orthogonality at double marks and rank one wherever a null mark occurs on the parabolic set, including on open arcs. See R3406 for a weakening and the scope correction. No modulus of the second form or of either marked direction is needed.

The issue in R3394 is the passage from a transversely averaged slope to the actual slope. Near a parabolic tangency use narrower and narrower rectangles until the curvature has a fixed sign on the next rectangle. Then stop and use just one interior estimate. If there is no stopping scale the series converges geometrically.

## An interior estimate for either sign

On the unit square centered at zero let $u\in C^1$ solve
$$
 u_{ss}+\partial_t(bu_t)=0
$$
in distributions. Assume $b$ has one sign, $c\le |b|\le C$, Lipschitz norm at most $C$ and $|u_t|\le C$. For a fixed smooth transverse averaging kernel of integral one supported in the middle half of the transverse interval, write $\bar u(s)$ for this average. Then
$$
 |u_s(0,0)-\bar u'(0)|\le C_1 .                                \tag{1}
$$
One can use any fixed smaller square and rescale the kernel accordingly.

Indeed subtract $\bar u(0)+s\bar u'(0)$. The equation, bound on $u_t$ and differentiated kernel give bounded $\bar u''$. Hence $u$ itself is now bounded.

If $b>0$, freeze $b_0=b(0,0)$ and write the constant elliptic equation with right side $\partial_t((b_0-b)u_t)$. The flux in parentheses is $O(|(s,t)|)$. Use a smooth cutoff equal to one near zero. The terms from the cutoff can be written as bounded functions and divergences of bounded functions supported away from zero, by moving derivatives off $u$. The constant operator has the logarithmic fundamental solution after a fixed linear scaling. Its first and second derivatives off zero are bounded by $C/r,C/r^2$. In the differentiated representation the central flux therefore costs at most $C\int_0^1 r^{-2}r\,r\,dr$. More explicitly, average the representation against a derivative of a smooth approximate identity at scale $\epsilon$. The regularized second kernel is $O(\epsilon^{-2})$ within $2\epsilon$ by scaling and $O(r^{-2})$ farther away. The resulting uniform bound passes to $u_s(0,0)$ by continuity.

If $b<0$, put $q=\sqrt{-b}$. In particular
$$
 (\partial_s-q\partial_t)(u_s+q u_t)=(q_s+q q_t)u_t .
$$
The right side is bounded. The continuous transported quantity varies at bounded speed on the characteristic through zero. For Lipschitz $q$ this follows directly by convolution on a smaller square. The commutator of $q\partial_t$ with convolution on a bounded continuous function is bounded uniformly by its sup norm times the Lipschitz constant of $q$, and tends uniformly to zero locally by subtracting the function's value at the convolution center. Thus the characteristic bound after passing to the limit uses only the right side. Along this characteristic the derivative of $u$ is $u_s-q u_t$, differing from the transported quantity by a bounded amount. Integrate along a fixed short segment staying in the square. Boundedness of $u$ proves (1) also for this sign.

## A bound that improves its own scale

Use $T,\gamma,a$ in the graph construction of R3394 and put $b(x,z)=a(x,T(x,z))$. Then $T_{xx}+\partial_z(b T_z)=0$, with $T_z$ continuous and bounded away from zero in absolute value. Translate a tangency to $(x,z)=(0,0)$. Put
$$
 \lambda(r)=\sup_{|x|\le r,\ |z|\le r^2}|T_x-\gamma'|,\qquad
 A=r+\lambda(2r).
$$
All constants below are uniform on smaller boxes of the open arc. Throughout $|x|\le2r,\ |z|\le4r^2$ one has
$$
 |T-\gamma|\le CAr,\quad |b|\le CAr,\qquad
 |b_z|\le C,\quad |b_x|\le CA                                  \tag{2}
$$
with weak derivatives. The first estimate follows by integrating in $x$ and comparing at zero. For the last estimate the curvature, written in graph coordinates on each side, is the given analytic function composed with a $C^2$ coordinate change. It vanishes on the $C^2$ curve $v=\gamma(x)$. Its derivative in the direction $(1,\gamma'(x))$ is consequently $O(|v-\gamma(x)|)$, by the bounded one-sided second derivatives. The extra graph factor is $C^1$ with bounded derivatives and multiplies a vanishing function. The remaining change of direction costs $C\lambda(2r)$. At an analytic seam use both one-sided bounds and continuity. As in R3378 work only on open subarcs, subdividing at intersections.

Let $T_w$ denote convolution in $z$ with an even smooth probability kernel at radius $w$. Use $\omega$ for a common modulus of $T_z$. At the largest width $w=r^2$, by differentiating the averaged equation and subtracting a constant in the flux,
$$
 |(T_w)_{xx}|\le C(1+Ar\,\omega(w)/w).
$$
For fixed $x$, the averaged slopes at $|z|\le r^2$ differ from the averaged slope at $z=0$ by at most $C(r+A\omega(r^2))$. Indeed use differences of length $r$ in $x$ and the bound $|T_z|\le C$. Integration in $x$ gives the same comparison with the averaged slope at $(0,0)$.

We claim on the inner rectangle
$$
 |T_x-(T_{r^2})_x|\le C\sqrt{Ar}.                                \tag{3}
$$
At a given point let $m=|b(x,z)|$. At dyadic widths $w=r^2 2^{-j}$ with $w\ge m^{3/2}/A$, compare the slopes at widths $w$ and $w/2$ by a difference in $x$ of length
$$
 \ell=(w^2/A)^{1/3}\le r .
$$
Along the segment $|b|\le m+CA\ell+Cw\le C A\ell$ on the kernel supports. Thus the two second derivatives in $x$ are bounded by $CA\ell/w$. The difference of averages of values costs at most $Cw$, so the slope difference costs
$$
 C(w/\ell+A\ell^2/w)=C(Aw)^{1/3}.
$$
The series costs at most $C(Ar^2)^{1/3}\le C\sqrt{Ar}$. For $m=0$ this already proves (3).

For $m>0$ stop at the first width strictly below $m^{3/2}/A$, possibly the starting width. Take $\rho=c_* w$ with a fixed sufficiently small $c_*>0$. Use $x$ scale $\rho/\sqrt m$ and $z$ scale $\rho$. The first scale is bounded by $c_*r$ since $w\le r^2$ and $w<m^{3/2}/A$ imply $w/\sqrt m\le(w^2/A)^{1/3}$. Also $A w/\sqrt m\le m$, and $w/m\le\sqrt m/A\le C$ by (2). Thus on the scaled square $b/m$ stays of one sign, is separated from zero and has bounded Lipschitz norm by (2). Apply (1) to $T$ divided by $\rho$ in these coordinates. Its transverse derivative is $T_z$, so the actual slope differs from its average at width $\rho/4$ by at most $C\sqrt m$. Passing from this width back to $w$ costs the same by the finite difference estimate with length $w/\sqrt m$. On these larger rectangles $|b|\le Cm$ suffices, giving second-derivative bound $Cm/w$ with constants allowed to depend on $c_*$. This proves (3).

Since the central slope is $\gamma'(0)$, combining the largest-width estimate with (3) gives
$$
 \lambda(r)\le C\big(\sqrt{Ar}+A\omega(r^2)\big).
$$
By Young's inequality and continuity, for all sufficiently small $r$ this is at most $C' r+\lambda(2r)/4$. Iterating outward up to a fixed small radius gives $\lambda(r)=O(r)$.

## Accumulating tangencies

We need the nonvanishing of the intrinsic geodesic curvature at accumulation points used in R3394. Suppose another tangency is at $x_i$, $r=|x_i|\to0$. Its transverse coordinate $z_i$ satisfies $|z_i|=O(r^2)$ since $T(x_i,0)-\gamma(x_i)=O(r^2)$ by the preceding estimate and $|T_z|$ is bounded below. On any fixed multiple of the rectangle of radii $(r,r^2)$, (2) now reads $|b|\le Cr^2$, $|b_x|\le Cr$, with constants depending on the multiple.

At each of the two tangencies the slope differs from its width-$r^2$ average by $o(r)$. To see this repeat the nonstopping dyadic comparison with
$$
 w_j=r^2 2^{-j},\qquad \ell_j=\delta r 2^{-2j/3}
$$
for fixed small $\delta>0$. The error of values is at most $C w_j\omega(w_j)$ by evenness. On the rectangle at that step $|b|\le C(r\ell_j+w_j)$ from its zero at the center. Thus the two second derivatives cost at most $C(1+r\ell_j/w_j)$. Summing the differences of the slopes costs at most
$$
 Cr\big(\delta^{-1}\omega(r^2)+\delta+\delta^2\big).
$$
Send $r$ and then $\delta$ to zero. At either endpoint moving the averaging center to $Lr^2$ for a fixed signed $L$ costs $o(r)$ as well. Indeed compare the two averaged slopes by a difference of length $\delta r$. The difference in their values changes by $o(r^2)$ along that segment by continuity of $T_z$. The averaged second derivatives are bounded by $C_L$. This gives the same order of limits.

Choose $L$ so the translated kernel stays entirely on the chosen regular side along the connecting interval, using $|T(x,0)-\gamma(x)|\le Cr^2$. Exactly as in R3394, replacing $T_z$ by its central value under the differentiated kernel costs $o(1)$ since $|b|\le C_L r^2$. Thus $(T_{r^2})_{xx}(x,Lr^2)$ converges uniformly there to $-a_v(0,\gamma(0))T_z(0,0)^2$. The averaged slopes at the two ends differ from the corresponding $\gamma'$ by $o(r)$, proving (3) of R3394 with its nonzero right side. Isolated tangencies need no curvature test.

Finally $\lambda(r)=O(r)$ and the bound for $T-\gamma$ give (4) of R3394 by the same change back to arc coordinates. These and the preceding accumulation test are the only uses there of the Dini condition. Its square-integrability argument, trace test, and R3382's complementary sign proof therefore give the stated conclusion.

This addresses the regularity of the limiting immersions. It gives neither a lower bound for the size of the certified descent neighborhood nor the remaining geometric and contact hypotheses along a refining sequence.
