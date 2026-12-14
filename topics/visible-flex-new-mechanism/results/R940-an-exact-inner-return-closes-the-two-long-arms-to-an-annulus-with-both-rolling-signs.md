# An exact inner return closes the two long arms to an annulus with both rolling signs

**Proved.** There is a second positive-width connection between the two [complete long sleeves](R940-complete-round-sleeves-from-590-and-two-variable-width-plates-leave-one-disk-to-fill-on-the-long-arm-sphere.md). Together with the connection through the axial pinch it gives a compact **embedded annulus**, with one exact metric for $0\le q\le .63$. The embeddings are $C^2$ and continuous in that topology. At every pose and for all distinct points of the entire annulus, in both orders,
$$
                    |X(P)+N(P)-X(Q)+N(Q)|>2.                            \tag{1}
$$
It contains both complete terminal sleeves from $x=5.90$ onward. Its initial diameter is below $9.9304$. The two tip marks give displacement above $3.052$ after any overall rigid alignment and unmarked Hausdorff discrepancy above $.487$ at the last pose. These discrepancy bounds would persist under any filling keeping the initial diameter below $9.9304$. The problem on a sphere is now to fill the two boundary circles by disks with the necessary common metrics and global tube.

We release the inward rectangles in the [three-distance obstruction](R940-a-geodesic-frame-bound-requires-a-new-inner-return-metric-on-the-long-arm-sphere.md). The new material geodesic between the two inner seats has exactly the length of the old limiting path around the slot. Its frame can turn out of that plane. The proof checks the signed rolling balls of the whole new passage against each other and against all parts retained on the old sphere.

## 1. A framed path with exact ends

Write $n_t=(\cos t,\sin t,0)$, $e_t=(-\sin t,\cos t,0)$, $E=(0,0,1)$. Use
$$
 H=2.4,\quad b=1.005,\quad h=H-b,\quad c=H+b,\quad
           k=c-\tfrac{\pi}{2}h,\quad x=5.80 .
$$
The upper seat is at $x n_q+hE$ with tangent $-n_q$ and normal $-E$. The lower seat is its half-turn image about $n_0$. The half length is $x-k$. We use the following two radii and a rolling radius $w$:
$$
               r=1.19+.65q^2,\qquad R=1.05,\qquad w=1.001 .
$$
Choose $p\in[0,.50)$ below and put $d=q+p$, $C=\cos d$, $S=\sin d$, $T=\pi/2$. Define the straight lengths
$$
          A=x-k-(T-1)r-h/C,\qquad B=h/C-r-Rp .                           \tag{2}
$$

On the upper half of a unit-speed path $Y$ write $U$ for the forward tangent, $N$ for the prescribed normal. Concatenate these four pieces in order.

| Piece | Length | $U$ | $N$ |
| --- | ---: | --- | --- |
| 0 | $A$ | $-n_q$ | $-E$ |
| 1 | $rT$ | $-C V(t)-S e_{-p}$ | $\sin t\,n_{-p}-\cos t\, E$ |
| 2 | $Rp$ | $-C E-S e_{v-p}$ | $n_{v-p}$ |
| 3 | $B$ | $-C E-S e_0$ | $n_0$ |

Here $V(t)=\cos t\,n_{-p}+\sin t\,E$, $t$ runs from zero to $T$ at speed $1/r$, and $v$ from zero to $p$ at speed $1/R$. The frames match. The derivative $U'$ is $aN$ with $a=0,C/r,S/R,0$, and $|N'|\le1/R<1/w$. In particular no sign change of $a$ is required.

The total vertical drop is $C(r+Rp+B)=h$. Vanishing of the final $e_0$ coordinate is equivalent by integration to
$$
 F(q,p)=-k\sin q+h(S-\sin q)/C
     +r[(T-2)C\sin p+S(\cos p-1)]+RS(\sin p-p)=0 .                        \tag{3}
$$
The final point is then $M n_0$ with
$$
       M=(x-A)\cos q-rC\cos p-S[rT\sin p+R(1-\cos p)].                    \tag{4}
$$
The second half of the path is obtained by the half-turn and reversing the parameter, using the half-turn of the normal. Its frame matches at the midpoint, and $a$ has the same sign on the two halves.

We have $F(q,0)=-k\sin q\le0$ and $F(q,.50)>0$. Moreover
$$
 F_p=h(1-S\sin q)/C^2-r[C-(T-1)\cos(d+p)]
                      -R[C(p-\sin p)+S(1-\cos p)]>.30 .
$$
Indeed the first term is at least $h$, the bracket multiplying $r$ is at most $\sqrt{1+(T-1)^2-2(T-1)\cos(.50)}<.58$, and the last bracket is below $.145$. Thus (3) has a unique continuous root. The following bounds will be used:
$$
 \begin{gathered}
 A>.51,\quad B>.06,\quad C>.42,\quad S<.91,\quad (M-w)\cos q>b,\\
 (x-A)\cos q>3w,\qquad M+w-(w-RS)(1-\cos p)>3w .                         \tag{5}
 \end{gathered}
$$
We collect the scalar interval checks including the sign at $.50$ in Section 6.

## 2. Separation along each half path

Write $P_\pm=Y\pm wN$. For two stations $s<t$,
$$
 |P_+(s)-P_-(t)|^2-4w^2
             =2\int_s^t\int_s^v P_+'(u)\cdot P_-'(v)\,du\,dv .           \tag{6}
$$
This follows by differentiation and the orthogonality to $N$ of both velocities. The reverse order interchanges the signs. We prove strict positivity on the upper half. Write $\alpha=w/r<.842$, $\beta=w/R<.954$. The velocities in pieces 1 and 2 are
$$
   P_\pm'=-(C\mp\alpha)V(t)-S e_{-p},\qquad
   P_\pm'=-C E-(S\mp\beta)e_{v-p},
$$
respectively. In each single piece all the integrands are nonnegative, strictly positive near the diagonal. For example in piece 1 they are $S^2+(C^2-\alpha^2)\cos(t-t')$.

For clarity we give the cross terms of (6).

* Between 0 and 1 the products are $S^2+C(C\mp\alpha)\cos t\ge0$. Between 2 and 3 they are $C^2+S(S\mp\beta)\cos(p-v)>0$. Between 0 and 3 the product is $S\sin q\ge0$.
* For $P_+'$ in 1 and $P_-'$ in 2 the product is
$$
 C(C-\alpha)\sin t+(S+\beta)
           [S\cos v-(C-\alpha)\cos t\sin v] .
$$
  This is nonnegative for $C\ge\alpha$ since the bracket is then at least $\sin(d-v)$. If $C<\alpha$, the first term is at least $-\alpha^2/4$ and the second at least $S^2\cos p>(1-.842^2)\cos(.50)$. The same reasoning works with piece 3 in place of 2, setting $v=p$ and changing $S+\beta$ to $S$.
* With $P_-'$ in 1 and $P_+'$ in 2, replace $C-\alpha$ by $C+\alpha$ and $S+\beta$ by $S-\beta<0$. Average over the part of 1 in the interval, which must end at $T$. The mean sine is at least $2/\pi$. Thus the product averaged in 1 is at least $(2/\pi)C(C+\alpha)-\beta^2/4>0$, using (5) and $\alpha>.69$. With $P_+'$ in 3 the corresponding average is at least
$$
            (2/\pi)(C+\alpha)(C-S\sin p)+S^2\cos p .
$$
  Indeed the mean cosine is at most $2/\pi$. This is positive for $C\ge .5$, and for $C<.5$ use $S^2>.75$ to dominate the possible negative term.
* From 0 to 2 the product with $P_-'$ in 2 is $(S+\beta)\sin(d-v)\ge0$. With $P_+'$ in 2 it is $(S-\beta)\sin(d-v)\ge-\beta^2/4$. In this last case the full piece 1 lies in the interval. Its contribution against each station in 0 is
$$
           r[C(C-\alpha)+T S^2]\ge r-w\ge .189 ,
$$
  greater than $Rp\beta^2/4<.120$.

Thus both orders in (6) have strict excess, including across the joins. The same holds on the lower half.

## 3. Across the midpoint

For a vector $Z$ denote its coordinates along $(n_0,e_0,E)$ by $(Z_1,Z_2,Z_3)$. Write $P_\pm=(X_\pm,Y_\pm,Z_\pm)$ on the upper half. All $Z_\pm$ are positive except at the midpoint, and $Y_-\ge0$. We check that the projections of every $P_+$ and every $P_-$ on the $(e_0,E)$ plane have nonnegative mutual scalar product.

Define
$$
 \begin{aligned}
 D&=C(B+Rp)=h-rC,\\
 U_*&=\frac{\max(0,(w-RS)p-BS)}{\min(D,h-w)},\\
 V_*&=\max\left(\frac SC,\frac{(w+RS)p+BS}{D},
                       \frac{rST}{rC+w},\frac{x\sin q}{h+w}\right).
 \end{aligned}
$$
Then $U_*V_*<.70$ by Section 6. On the open half before the midpoint,
$$
          -Y_+/Z_+\le U_*,\qquad 0\le Y_-/Z_-\le V_* .                  \tag{7}
$$
On 3 the second-coordinate to height ratios are $S/C$. On 2 with remaining angle $j=p-v$ the coordinates are
$$
         Y_\pm=BS+(RS\mp w)\sin j,\qquad Z_\pm=C(B+Rj).
$$
Use $\sin j\le j$ and maximize a ratio of affine functions at an endpoint. On 1 the height is $D+(rC\mp w)\cos t$ and
$$
       Y_\pm=BS+(RS\mp w)\sin p
           +rS\cos p(T-t)-(rC\mp w)\sin p(1-\sin t).
$$
For the plus sign the last two terms have nonnegative sum since $S\cos p\ge C\sin p$. For the minus sign use the upper bound $rS(T-t)$ and $\cos t\ge (T-t)/T$ for the height increment. Nonnegativity of $Y_-$ also follows directly from $Y\cdot e_0\ge0$ and $N\cdot e_0\le0$ along the upper half. On 0 both second coordinates are nonnegative and bounded by $x\sin q$. This proves (7).

Reflecting one of the centers in (6) by the half-turn increases the squared separation by $4(Y_+Y_-+Z_+Z_-)$, with each factor evaluated at its own station. The increment is strictly positive if both stations are before the midpoint, by (7). If one is the midpoint use Section 2. This proves the two signs for the entire return.

## 4. The axis and the outside connection

We compare to the limiting assigned curves in the [axial installation](R940-one-fixed-disk-from-tip-to-tip-of-the-long-radial-arms-with-a-saddle-strip-through-the-pinched-core.md). In the following comparisons it suffices to use the upper half of the return by symmetry. It satisfies
$$
   X_+>3w,\qquad X_-\ge M-w,\qquad P_-\cdot n_q\ge(M-w)\cos q>b .         \tag{8}
$$
Indeed both projections of $P_-$ in (8) decrease up to the midpoint by the displayed velocities. In piece 1 the minimum of $X_+$ is at one of its ends, since its derivative is $-(C-\alpha)\cos t\cos p-S\sin p$. On piece 2 the first coordinate increases by $(w-RS)(1-\cos p)$, and on 3 it is constant. Now use (5). The axial marks are $zE$ with normals $-n_{\theta(z)}$, $|\theta(z)|\le q$. Their minus centers have first coordinate at most $w$, and their plus centers have first coordinate at most $-w\cos q$. Thus (8) suffices, since $b/\cos q+w\cos q\ge2\sqrt{bw}>2w$.

Consider the outside straight meridian $z n_q+cE$ with normal $E$. The comparison of its plus centers to $P_-$ follows from $Z_-\le h+w$, giving height difference at least $2b$. We show
$$
              (c-w-Z_+)^2+(P_+\cdot e_q)^2\ge (2b)^2 .                  \tag{9}
$$
On 0 this is equality. On 1 put $u=1-\cos t$ and $g=w-rC$. The two terms before squaring are
$$
            2b-gu,\qquad -S[w\sin t+rC(t-\sin t)] .
$$
When $g\le0$ the height alone suffices. Otherwise use $\sqrt{1-u/2}\ge1-.293u$ and $t/(2\sin(t/2))\ge1+u/12$ from the arcsine series. The absolute second term is at least $S\sqrt{2u}(w-ju)$ where $j=.293g-rC/12$. After subtracting $(2b)^2$ we get the lower bound
$$
      u[L+Ju],\qquad L=2S^2w^2-4bg,\qquad J=g^2-4S^2jw .
$$
Here $L>.06$, $L+J>.03$ by Section 6. On 2 the height difference increases at rate $RC$ in the angular variable, from a value above $1.6$. The other term increases at rate $(w-RS)\cos(d-v)$ from a value of absolute size at most $1.84 S$, by $rC\le1.448$. Thus the increase of the first square dominates any decrease of the second, since $1.6 R C>1.84 w^2/(4R)$. At the end of 2 the second term is nonpositive. Indeed on 2 the increase from $-S[w+rC(T-1)]$ is at most $(w-RS)(\sin d-\sin q)\le wS$. On 3 both absolute terms are nondecreasing. This proves (9).

The upper root quarter circle about $b n_q+HE$ has normals $-\cos t\,n_q+\sin t\,E$. Its minus centers are within $b-w$ of the root center. By (9) the distance of $P_+$ to that center is at least $2b-(b-w)=b+w$, and is strictly greater: the axial drop comparison by $b-w$ can be an equality only in the absence of any transverse or radial difference, and $P_+\cdot n_q>b$ whenever the transverse difference is zero. For the last assertion, if $P_+\cdot e_q=0$, (8) gives $P_+\cdot n_q=X_+/\cos q>b$. The plus centers of the root are at radius $b+w$ with radial component nonpositive relative to the center and height component nonnegative. The vector to $P_-$ has the opposite weak signs by (8) and $Z_-\le h+w<H$. This suffices. Against the lower root arc and lower outside line both kinds of centers have height at most $-H$ on the arc and at most $-c+w$ on the line. Use $Z_\pm\ge0$.

## 5. Both full sleeves

For the upper sleeve the centers on the cylinder at abscissa $z\ge5.90$ fill the circles of radii $b\pm w$ about $z n_q+HE$, perpendicular to $n_q$. The tip contributes corresponding outward hemispheres about $(b+6.30)n_q+HE$. From a point of abscissa at most $5.90$, the closest point on such a hemisphere is on the equator. This follows by maximizing the scalar product with a unit vector of nonnegative axial component.

For $P_+$ use (9) to get transverse distance to the upper cylinder axis at least $b+w$. The inequality is strict unless the second term in (9) vanishes. In the equality case we need a nonzero axial gap to the sleeve. On 0 this is automatic. On 1 if $t>0$, either $q>0$ and the second term before squaring is nonzero, or $q=0$ and $rC>w$ so that (9) is strict. On 2 and 3 the height increases in the comparison, with strict (9) after piece 1. Thus the distance to the minus centers is strictly above $2w$. The same conclusion holds for the tip since its minus centers are within $b-w$ of its axial center. The lower minus centers have height at most $-H+b-w<-2w$.

For $P_-$ we give the details since the plus centers of the entire sleeve are required. By (7) the projection of $P_-$ on $n_{-q}$ is no greater than on $n_q$. Both are at most $x$. On 0 the upper transverse distance to the cylinder axis is $b-w$, so use the strict axial gap. The lower axis has height difference $2H-b+w$, which suffices after subtracting $b+w$. On 1 the axial gap on either side is at least
$$
       5.90-x+A+(r+wC)\sin t\ \ge\ .61+1.61\sin t .                    \tag{10}
$$
Indeed the decrease of the projection along $n_q$ is $(rC+w)C\sin t+rS^2 t$. At the end of 1 the axial gap already exceeds $2w$, and the bound persists through 2 and 3.

Put $u=1-\cos t$. On 1 the transverse coordinate of $P_-$ along $e_q$ is $S[w\sin t-rC(t-\sin t)]$. Its absolute value is at most $.91\sin t$ since $(t-\sin t)/\sin t\le T-1$ and $rC(T-1)<w$. The height relative to the upper axis has absolute value $b-w+(rC+w)u$. Thus the transverse distance to the plus circle is at least
$$
          \left(2w-\sqrt{(2.46u)^2+(.91\sin t)^2}\right)_+ .
$$
For the lower plus circle use just the height difference, at least $(2h-2.46u)_+$. Adding the square of each of these estimates separately to the square of the last expression of (10) gives lower bounds $4.06$ and $4.10$ respectively, both above $4w^2$. This finishes the checks against the terminal pieces.

## 6. Scalar verification

The [replay script](../scripts/r940_check_the_inner_return_frame_and_two_rolling_signs_on_the_radial_arms.js) uses no arguments. It checks only scalar bounds for the explicit guide. The point-pair comparisons are the inequalities above.

* Cover $[0,.63]$ by 8192 equal closed intervals. Check $F(q,.50)>0$ and enclose the root in each by 24 refinements. At the midpoint of a current bracket a strictly signed interval evaluation selects the next half. If $l\le0\le u$ is the evaluation, intersect instead with the interval from midpoint minus $u/.30$ to midpoint minus $l/.30$ by the derivative estimate. This gives the following bounds over the full clock.

| Quantity | Lower bound |
| --- | ---: |
| $F(q,.50)$ | $.0084$ |
| $A$, $B$ | $.5103$, $.0653$ |
| $C$, $.91-S$ | $.4293$, $.0068$ |
| First and second left sides on the second line of (5) | $3.2879$, $3.0894$ |
| $(M-w)\cos q$ | $1.0820$ |
| $1-U_*V_*$ | $.5069$ |
| $L$, $L+J$ in Section 4 | $.1086$, $.0580$ |

* The last two sums of squares in Section 5 are checked on 1024 equal subintervals of $[0,\pi/2]$, by bounding $\sin t$ and $u$ by endpoint values. The two minima of the lower bounds exceed $4.0700$ and $5.0372$.

The arithmetic uses binary64 with outward padding $10^{-11}$ at each scalar interval operation. All intermediate interval values have absolute value below 100 and all interval divisors exceed $.01$. Decimal constants are used to the displayed exact values, with the padding in the first operations more than covering their conversion. Sine and cosine use 13 Taylor terms on arguments up to $1.58$. The series tails are below $10^{-19}$, and the total roundoff is below $10^{-13}$, for example by charging $100$ unit roundoffs times the sum of absolute terms, which is below $3$ for either series. The tiny overshoots of monotonicity intervals at zero and $\pi/2$ cost less than $10^{-18}$ since they cross extrema. The additional scalar quotient in $U_*$ is padded by $10^{-11}$. For the final sums the extra allowance $10^{-9}$ covers all rounding of the displayed elementary operations and square root. Only the coarser bounds in Sections 1 through 5 are needed.

## 7. Going from the framed line to the annulus

We spell out the regularity and attachment because an arbitrary rounding of a framed path need not preserve its ends or the rolling comparisons.

First make the controls continuous. Use the equations $Y'=U$, $U'=aN$, $W'=mN$, $N'=-aU-mW$ with $W=N\times U$. The controls above have nonnegative $a$, norm at most $1/R$, a fixed finite number of jumps and continuous dependence in $L^1$, including $q=0$ where piece 2 disappears. Extend them by zero at the two ends and smooth in arclength at a small fixed scale. The frames and positions stay uniformly close by the integral equations, and the controls remain in the stated half disk.

To restore exact terminal poses use six independent variations supported where $a$ is bounded below inside the first bend. Such variations exist by Section 1 of [the turning and twisting geodesic construction](R940-turning-and-twisting-a-whole-geodesic-strip-with-prescribed-end-frames-at-unit-curvature-cost.md). In detail the infinitesimal rotations have both tangent-plane axes through each station of an open arc with $a>0$. A functional killing all of them would have a moment parallel to $N$ throughout the arc. Differentiating that identity and pairing with $U$ forces its normal coefficient to vanish, after which its force is parallel to the nonconstant $U$ throughout the arc and so vanishes. A smooth weight inside a fixed middle fraction of the arc therefore gives a full-rank Gram matrix, uniformly invertible over the clock. The small correction can be made continuous and uniformly small, with nonnegative $a$ and strict norm below $1/w$. This same correction allows terminal positions and frames perturbed by $o(1)$ while leaving the total length fixed, by using the prescribed initial frame and position and correcting at the other end.

For clarity the signed inequalities survive this preparation. For pairs a fixed parameter distance apart use strictness, compactness and first jet convergence. For pairs tending to the same station, consider the limiting controls visible from that station, including both sides of a jump. Every product of the two velocity signs at this station, using any two such control values in either order, is strictly positive. For equal controls use $1-w^2|N'|^2$. At a straight join with one zero control the bound is $1-w/R$. At the 1 to 2 switch the products are $1\pm(S\beta-C\alpha)>0$. These bounds apply also if the switch and the end of piece 2 coalesce, since only those two values and zero can occur. The reflected switches give the same bounds. At the midpoint there is a uniform straight interval by (5). The product is separately affine in the controls, so taking any convex combinations preserves the strict bound. This applies in particular to all limits of the smoothed controls near the station. The double integral (6) now excludes any shrinking violating pair.

Use [the two-sign version](R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md) of the cited geodesic construction with curvature cost $1/w$. It supplies a fixed positive width, an exact common metric and flat end seats at the prescribed poses. Its central geodesic has length $2(x-k)$. Position and frame errors can be made arbitrarily small over the strip. It has both strict signed inequalities and all principal curvatures less than $1/w$ in absolute value.

Use the two inward lines of the symmetric-plates construction only from $x=5.80$ outward to the two terminal disks. Release the other parts of the inward face. Also retain only a sufficiently thin neighborhood of the old **outside** meridian before the terminal disks, together with the axial passage. Take the old smoothing and strip scales sufficiently small first. At $5.80$ the flattening in Section 2 of the symmetric-plates proof gives true open planar patches of height modulus $H-b_*$, tending to $h$. Use these exact end data in the correction above. Both the new strip and the old patches are literally flat at each joint, with matching first frame and parameter directions after choosing the signs of the transverse coordinates. Their metrics agree with the Euclidean metric there.

Here are details of the sign check across the attachments. In the guide estimates extend the straight entrance from $5.80$ to $5.90$ on both ends. Equations (6) and the mixed product estimates apply for any increase of the initial straight length, with the new entrance abscissa increased by the same amount. In (7) its straight ratio is at most $5.90\sin q/(h+w)$, which increases $V_*$ by a factor at most $5.90/5.80$ and still gives $U_*V_*<1$. For contacts between the new path and the old passages beyond the seats this gives strict separation off the joints. All comparisons with old portions outside these short inward lines were already strict in Sections 4 and 5. At each seat the old line continues straight out. Uniform strictness for nearby pairs across the seat in the **prepared curve** follows from (6), as the curve controls vanish there.

Take the new width small enough that the strip and the inward tongue have a common constant-width parameter rectangle across the seat, with the old part planar there. On that rectangle the maps and metrics glue smoothly. The short-pair normal inequalities follow by the local argument of Section 3 of the two-sign construction. To see directly why its estimate extends across a flat seat, restrict to the portion of the old tongue with the same width as the new strip. In the proof by integrating the two center velocities along a parameter segment, the old subsegment has both velocities the ordinary constant parameter velocity in the seat frame. Its product against either velocity on the new subsegment, divided by the squared parameter speed, is at least $1-w'/w-o(1)$ for any fixed $1<w'<w$. This uses the bound $1/w$ on the differential of the normal, the near-Euclidean strip metric, and the uniform first-jet closeness on short segments to the seat frame. Thus the cross contribution is positive. The two unmixed subsegments satisfy the two-sign inequalities at $w'$ by the strip theorem and flatness. The same double-integral identity as (6) holds along the segment. For separated station pairs use the strict guide margins at $w'$, first shrinking the old adjustments and the frame preparation, then taking an accurate strip and a narrow tongue. One can truncate the old inward patches to a fixed short straight rectangle of common width at each seat, and widen only beyond that rectangle. Corners can be rounded inside the open common regions. The old pieces among themselves have the uniform strict tube of the symmetric-plates proof. These arguments prove (1), lowering the radius to one. In using a smaller radius, strictness follows as well by expanding the square and using the two orders.

The original common disk with the indicated trims is joined to itself along two separate arcs by this single positive-width strip. The normal is continuous with the original outward normals on both attachments. The result is an orientable annulus and (1) excludes distinct labels with the same image. The metric is exactly the old metric on the retained pieces and the common strip metric on the added one. The two flat overlaps make the material identification independent of the pose. The annulus can be taken with smooth boundary and the family continuous in spatial $C^2$.

At $q=0$ the limiting new path lies in the original radial plane, with $M\le Y\cdot n_0\le x$ and $|Y\cdot E|\le h$. Thus it is in the rectangle $[b,b+6.30]\times[-H,H]$ of that plane. The limiting old retained surfaces at zero are contained in this rectangle plus the closed $b$-ball: here we retained only the original meridians, axis and full terminal sleeves in the limit. The diameter bound and the two tip estimates of the axial installation therefore persist by uniform approximation with strict margins. Nothing about the unassigned disks is used to compute the common metric on this annulus.
