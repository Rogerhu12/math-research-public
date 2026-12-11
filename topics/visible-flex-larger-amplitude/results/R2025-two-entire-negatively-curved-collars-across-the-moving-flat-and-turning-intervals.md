# R2025 Two entire negatively curved collars across the moving flat and turning intervals

The four-turn belt can be continued through **both complete boundary circles**, with one common metric and the actual material registration for every phase. The extra collars have positive uniform width, strictly negative curvature in their interiors and spatial $C^2$ matching, including at labels where a turn arrives or leaves. No positive lower bound for the normal curvature of the rim is needed. The two flat ends of a panel must be treated together.

We use the R1997 sizes, choosing a $C^2$ rounding of the turns specified below. The collars also occur on closed thick embeddings with both witnesses. The remaining free regions are not given a common metric. In the full-circle version we release a short part of each outgoing arm. There is also a version retaining the arms and cutting gaps strictly inside the always-flat portions of the rims.

## The physical initial curves

Take x to be arclength along a rim and y transverse distance outwards in the material. On each turning interval the boundary second form with its overall sign chosen appropriately is
$$
 k(x)(dx-\sigma\,dy)^2
$$
with constant slope $\sigma$ there. This follows from the belt ruling coordinate $c(X-X_c)-sY$ of R1777, with $s/c$ equal up to sign to the inclination parameter. Between turns the full second form vanishes. Smooth the clipped turn angle by an even nonnegative unit-mass density of small support, smooth and positive inside its support and constant positive near each end on the inside, zero outside. Its convolution with the clipped angle is $C^1$ and gives a $C^2$ belt immersion. The resulting k is continuous, strictly positive inside each turn and precisely linear near each endpoint, $k=\Lambda$ times distance from that endpoint. All slopes, edge positions and positive ramp coefficients vary continuously. The turning and planar widths have positive minimum by the strict panel allowance of R2017. The ruling radius and angle speed bounds are unchanged.

We prove the extension for such data on a periodic x line. The tilt can differ between opposite ends of a panel. A common sign change of the resulting second form is harmless. Use the aligned original position and tangent frames along the rim.

## Equations

In R2013 replace t in the oscillator potential by $p=t^2$. Explicitly,
$$
 Z''+p^2 Z=0,\quad Z(0)=1,\quad Z'(0)=0,\quad
 A=1/Z,\quad dy/dt=A^2,\quad B=A_y/A=-ZZ'.
$$
Use $y(0)=0$, $g=A^2dx^2+dy^2$ for $y\ge0$, and the original Euclidean g behind the rim. Its new Gaussian curvature is $-t^4/A^4$. With $v=t^3/3$ and $b_0(v)=pB$ one has $b_0=O(v^{7/3})$, $b_0'=O(v^{4/3})$. In characteristic coordinates a,b the equations become
$$
 v_{ab}=b_0(v)x_a x_b,\qquad
 x_{ab}=-\frac{x_a v_b+x_b v_a}{3v}.                             \tag{1}
$$
For $J=x_a v_b-x_b v_a$, the second form entries are $A l,m/A,n/A^3$, where
$$
 (l,m,n)=J^{-1}(2v_a v_b,-p(x_a v_b+x_b v_a),2p^2 x_a x_b).     \tag{2}
$$
Alternatively take the negative of (2). The determinant and exterior derivative calculation of R2013 gives $ln-m^2=-p^2,\ l_t=m_x+B n,\ m_t=n_x$. In particular the two differential forms in that calculation have coefficients $p\,t_a,-p\,t_b$ and $-p\,x_a,p\,x_b$.

## Turning side of one edge

Translate and if necessary reflect x to put the edge at zero with active part $x>0$. Transform the tilt accordingly. Use $z=x-\sigma t$. Then
$$
 z_{ab}=-\frac{z_a v_b+z_b v_a}{3v}-\sigma v_{ab}/p.             \tag{3}
$$
Use the outer and inner triangles of R2013. Outside $0<b<a$, $D=a-b$, $r=a$ and inside $a,b>0$, $D=r=a+b$. Restrict r to be small. Set $v_0=D/2$. Outside let
$$
 z_0=\int_0^1\sqrt{2(ua+(1-u)b)/\Lambda}\,d\mu(u)
$$
with probability density proportional to $[u(1-u)]^{-2/3}$. Use the leading diagonal data, including first derivatives, as in R2013. Integration by parts verifies (3) at $v_0$ with last term zero. For the inner leading solution put $\xi=(a-b)/D$ and $z_0=C\sqrt D\,I(\xi)$ with
$$
 (w I')'=\frac{w I}{12(1-\xi^2)},\qquad
 w=(1-\xi^2)^{1/6},\quad I(-1)=0,\quad (wI')(-1)=1 .
$$
All coefficients of the first-order system in $I,wI'$ are integrable. Thus $1\le wI'\le C_1$, and substitution gives (3) at the leading order. Match C at $b=0$. Use the actual outer traces as the inner data on that edge and set $z=0,v=b/2$ on $a=0$.

Define $S_i=r^{-1/2}w_i$ for $i=a,b$, where $w_i=(r/i)^{1/6}$ in both triangles. The outer derivatives of $z_0$ are comparable to the respective $S_i$ by rescaling the integral at the endpoint. Inside their magnitudes are bounded by $C_1 S_i$ and their difference is $2C I'/\sqrt D$. Thus in both triangles $|J_0|\asymp S_a+S_b$, negative determinant outside and positive inside.

These problems have solutions satisfying
$$
 |(z-z_0)_i|\lesssim D^{4/3} S_i,\quad
 |(v-v_0)_i|\lesssim D^2 w_i,\quad |v-v_0|\lesssim D^3.          \tag{4}
$$
Here are the changes to the integral proof in R2013. Use those same integrations with the derivative weights in (4). The last estimate follows by integration from the traces. For v use $|x_i|\lesssim D^{-2/3}w_i$, so $|v_{ab}|\lesssim D w_a w_b$. For z the part left after removing the leading linear operator on $z-z_0$ is bounded by
$$
 C_2 D^{1/3} r^{-1/2} w_a w_b .
$$
Indeed $v_{ab}/p=O(D^{1/3} w_a w_b)$, and the derivative ratios $v_i/v$ differ from their leading values by $O(D w_i)$. Integrating each bound gives the displayed derivative weights. Outside use $\eta\ge a(\eta-b)/D$ in the b-derivative integral from b to a, and integrate the other edge power $1/6$ directly. Inside use $D^{1/3}r^{-1/2}w_a=(a)^{-1/6}$ and its swap.

For the z linear part the norm outside is at most $\max((3/4+6/5)/3,2/3)$ by integrating $(D^{1/3}/3)(S_a+S_b)$. Inside the analogous bound is $(1+6/5)/3$. The v estimates for differences gain a factor tending to zero with the upper bound on r in both derivative norms, since newly inserted corrections to $v_i$ and $z_i$ have relative weights $D^2$ and $D^{4/3}$. The remaining z terms have bounded dependence on the v norm and vanishing dependence on the z norm. Thus the weighted contraction of R2013 applies, including the edge traces after division of derivatives by $w_i$.

At points of the turn away from its ends use the regular version. Replace the square root by the inverse of a primitive of k, with leading data on the diagonal, all weights $S_i,w_i$ equal to one, and small D. The same integrations work there. The estimates overlap on subintervals of the linear parts away from zero, with equality of solutions by uniqueness of the integral construction. Reversal of x reverses and negates the characteristic parameters up to a common shift, as in R2013. This covers the full turn.

Inversion at fixed v is as in R2013, since the tilt does not change J. In (2) the replacement $x=z+\sigma t$ transforms the entries for z into $(l,m-\sigma l,n-2\sigma m+\sigma^2 l)$. The untilted entries have sizes $O(\sqrt r),O(p),O(p^2/\sqrt r)$ near the corner. This gives the required rim jets including their zero limit at the edge. The inner triangle ends on the moving characteristic $x=\sigma t$.

## Bridging the entire flat panel

Return to the original x direction. Take a new triangle $a,b>0$, $D=a+b$ small, $v_0=D/2$, $\xi=(a-b)/D$. Its two characteristic sides are to be the traces
$$
 x=x_R+\sigma_R t\ \text{on } b=0,\qquad
 x=x_L+\sigma_L t\ \text{on } a=0,\qquad v=v_0\ \text{on both}.
$$
Here L and R are the left and right ends of the same panel. At the origin the two x limits are **different**. Let $I_j$ be odd, equal to one at 1, with derivatives proportional to $(1-\xi^2)^{-2/3}$ for $j=0$ and $(1-\xi^2)^{-1/3}$ for $j=1$. Use
$$
 x_0=\frac{x_R+x_L}2+\frac{x_R-x_L}2 I_0(\xi)
 +(3D/2)^{1/3}\left(\frac{\sigma_R+\sigma_L}2+
                    \frac{\sigma_R-\sigma_L}2 I_1(\xi)\right).
$$
These two homogeneous terms solve the second equation of (1) with $v=v_0$. In fact for $D^\nu I$ it reduces to
$$
 (1-\xi^2)I''-2(2/3-\nu)\xi I'-\nu(\nu-1/3)I=0 .
$$
Set $w_i=(D/i)^{2/3}$. Then $|(x_0)_i|\lesssim D^{-1} w_i$ and $J_0\asymp D^{-1}(w_a+w_b)>0$ by the degree-zero term.

We solve (1) with
$$
 |(x-x_0)_i|\lesssim D^{1/3} w_i,\qquad
 |(v-v_0)_i|\lesssim D^{4/3} w_i,\qquad |v-v_0|\lesssim D^{7/3}.   \tag{5}
$$
Only the corrections are integrated from the axes and they have zero traces. Their mixed derivative bounds excluding the x linear operator are $C_3D^{-2/3}w_a w_b$ and $C_3D^{1/3}w_a w_b$ respectively. For v this follows from $b_0=O(D^{7/3})$ and for x from $v_i/v-(v_0)_i/v_0=O(D^{1/3}w_i)$. Integrating gives (5), using $\int_0^b \eta^{-2/3}d\eta=3b^{1/3}$, with the same difference gains as above. For example in the v equation the relative sizes of both derivative corrections and $v-v_0$ in their indicated scales are $O(D^{4/3})$.

For the remaining linear operator write $U=x-x_0$. Solve
$$
 U_{ab}+(U_a+U_b)/(3D)=f
$$
for each insertion of the nonlinear remainder. For $U_a$ put its own term on the left, use the integrating factor $D^{1/3}$ and insert the previous $U_b$ on the right. Use the exchanged equation for $U_b$. In the norm of (5) the cross term in the first equation has bound
$$
 \frac{\int_0^b (a+\eta)^{-1/3}((a+\eta)/\eta)^{2/3}d\eta}
      {3D^{2/3}(D/a)^{2/3}}
 \le (a/D)^{2/3}(b/D)^{1/3}<.54 .
$$
The other bound is identical with the indices exchanged. At the fixed point the two derivatives are compatible by the equation, and the integrals from the two axes agree since their mixed derivative is integrable and the corrections vanish there. This gives a bounded linear solver. Use it in the same weighted contraction as above, with large fixed weight on v. All derivative traces divided by $w_i$ exist on the open edges by the integrable bounds. In particular the construction never imposes a single x value at $a=b=0$.

For small D the Jacobian retains its leading sign and size and $av_a+bv_b$ is positive. Invert first on each ray at fixed v, then use strict increase of x with $\xi$ to fill exactly between the two prescribed traces. Now take the **negative** of (2). The three entries have sizes $O(D),O(p),O(p^2/D)$, all tending to zero, including the last one because $p=t^2$. Hence the entire flat boundary is obtained.

## Seam directions

The normalized transverse derivative direction is forced along each open characteristic seam, even though the singular exponents differ. Let $x=S(v)$ be the common trace. It has $S'=O(v^{-2/3})$. Multiply the pair of derivatives $(x_i,v_i)$ transverse to the seam by $i^{1/6}$ on the turning side, $i^{2/3}$ on the panel side, and denote its limiting vector by $(U,V)$. Taking limits in the mixed equations on compact subarcs gives
$$
 (v^{1/3}U)'=-S' V/(3v^{2/3}),\qquad
 V'=b_0 S' U .
$$
As $v\downarrow0$, V tends to zero and $v^{1/3}U$ tends to a nonzero constant on each side. This follows from the leading terms in (4),(5) and the scaled derivative traces. A possible tilt contribution $\sigma V/p$ is lower order. As in R2013 the pair is unique up to a multiple, since $|V|$ is bounded by $C v^{7/3}$ times the running supremum of $|v^{1/3}U|$, which makes the first right side integrable. This proves agreement of the transverse lines.

Formula (2) is unchanged by scaling either characteristic direction and is negated by their exchange. Within a turn its two triangles share a side of the same parameter type. At the right panel end the turning triangle ends on $a=0$ and the panel uses $b=0$, requiring the sign change just prescribed. At the left end the reflection of x in the turning construction supplies this same sign change after transforming the tensor back. Thus the actual second forms match at both ends.

## Full spatial realization

The continuous forms obey the weak Codazzi equations across all seams by their matching traces, as in R2013. Use the frame integration there, starting on the given belt. One can work on the universal cover. After a material period the returning frame and position on the original rim agree by the given hard data. Uniqueness of frame and position integration therefore gives equality after the period throughout the collar. This verifies the full holonomy and translation requirements. On overlaps along the turns the integral constructions agree before frame integration.

The estimates are uniform under the given compact variation of panel widths, tilts, linear coefficients and regular turn profiles, after restricting to a common small height. Continuous dependence follows from uniform contraction in the displayed weighted spaces and the edge bounds. In particular inversion near the singular corner causes no second-form jump because the entries there tend uniformly to zero. Thus the strip depends continuously on phase in spatial $C^2$. Apply the argument independently at both mouths.

Use the R1997 rounded body and signed-distance construction with this belt. The convolved angle may first be used with smooth compact kernels approximating the edge-step density in $L^1$. At **fixed** rounding width these angles converge in $C^1$ since the unrounded clipped angle has bounded derivative. Thus the belt positions converge in $C^2$. Equivalently keep the resulting $C^2$ belt itself on the enlarged hard neighborhoods in the R1929 gluing. The curvature bounds there use just the angle speed and all matching uses two spatial jets. The two shooting controls persist by the same endpoint derivatives. This gives the strict margins before attaching the extra collars. The small height extension has the same two jets at the rim. Interpolating back before twice its retained height changes the old closed surfaces by $o(1)$ in $C^2$, by the scaled-cutoff estimate of R2013. Thus the diameter, reach and strict marked test persist. A varying-radius witness patch away from the rim remains available.

In this version the common-metric region includes both full added collars but omits short sections of the old axial extrusions in their path. To keep the arms instead, interrupt the new collar in arbitrarily small fixed windows around the arm centres, by a further longitudinal cutoff within the permanently flat panel intervals, choosing the retained axial strips narrower first. Then every moving flat-to-turn transition is still crossed on a common metric, and both the arm and cap network and the strict geometric tests persist. Neither version imposes a common metric on the transition back to the surrounding free surfaces.
