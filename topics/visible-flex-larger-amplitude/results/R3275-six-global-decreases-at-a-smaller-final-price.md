# R3275. Six global decreases on the B sphere with final price below 1.348765 ppb

For the specified numerical motion $Y_*$ of R3179 and R3227, with all geometry, amplitude and time interval unchanged,
$$
 1.20<M(Y_*)<1.348765\quad\text{in ppb}.
$$
The true decrease from $Y_R$ exceeds $1.754729$ ppb. The decrease for every constant positive mixing step $s\le1$ from $Y_R$ toward $Y_*$ exceeds $s(1.697729+.057s)$ ppb by the same variance bound as in R3227. The mixing estimate concerns the original motion without the R3234 modifications at the thirteen prescribed clocks. Only the shoulder of piece 13 needs a new upper bound. Its disk is below $.34$ by R3179 and the other 25 whole intervals are below $1.156$ by R3227.

The 767 retained shoulder cells have maximum below $1.345065$ and the other 214 maximum below $1.348765$. The largest certified bounds occur at cells 160 and 19 respectively, both zero based. This is a tighter reading of the same measurements.

**Reading the same measurements.** Use both shoulder reports of piece 13 in R3179. On each radial cell choose degrees $l,k$ in place of R3203's $22,32$, retaining the same tail tolerances. For local ellipse parameter $R$ let $h,c$ be the half width and center in the global Chebyshev variable. Inflate $h,|c|$ by $10^{-13}$ for boundary exports. With
$$
 x=|c|+h(R+1/R)/2,\qquad y=h(R-1/R)/2
$$
the sum of distances to the global foci is bounded by
$$
 D=\min\{2+h(R+1/R-2),\sqrt{(x+1)^2+y^2}+\sqrt{(x-1)^2+y^2}\}.
$$
The first bound is R3203 on the original cell. The second follows by convexity on the enclosing rectangle. Use $s=(D+\sqrt{D^2-4})/2$ in each R3203 test separately. Thus for $L=\max(10,5+l,k)$ on that shoulder the ordinary spatial multiplier becomes
$$
 f=\sec(L\pi/224)\sec(294\pi/1728).
$$
There is no disk denominator.

**The 767 original cells.** Use $f$ in both numerator and denominator of R3179. In addition to the old time bound, put $V=Y_*-Y_R$. On 13 the R3179 jet reports give $|dV|<1.29\cdot10^{-6}$ in ordinary shoulder coordinates. Thus on a $g_B$-unit direction $10^9|dV|^2\in[0,.0331]$ by the $.22477$ lower stretch. In the R2618 surrogate error in ppb replace this one term by $.01655$. The new numerator degree over the same denominator squared is at most $37+80=117$, from the old derivative of degree $21+16$ and the new one of degree $64+16$.

Write $\phi_n=n\theta-4\arg q(e^{i\theta})$ with the R2686 outer factor. Bound $\phi'_{160}$ above by $B$ by direct interval evaluation on 8192 equal subintervals of $[0,\pi]$. Specifically, if $p=q(e^{i\theta})$ and $r=e^{i\theta}q'(e^{i\theta})$, use $160-4\Re(\bar p r)/|p|^2$. Since $\phi'_{117}=\phi'_{160}-43$, the phase gaps at degree 117 are at most
$$
 (1-43/B)(160\pi/384+2\cdot10^{-6}).
$$
The derivative cap is below $707.606$. Use R2686 with the secant of half this gap and its factorization allowance. The resulting multiplier is below $1.224094$. Add $.01655$ each way as well as the original $.000201$ each way.

**The other 214 cells.** For the six-point branch one can replace $4.066$ multiplying the measurement error $.013$ by $1.935$. Perform the interpolation of the measured values by R3138, then use the original Lagrange weights on the raw errors separately. The two negative weights in one variable sum in absolute value to $z(6+z)/8$ for $z=s(1-s)$ on a unit grid interval. Thus the tensor Lebesgue bound is $(1+25/64)^2<1.935$ including ample slack for the filter arithmetic. To check the same $1.013$ approximation multiplier in this version, put $e_j=(5/1024)(d_jh_j)^6$ for the two degrees and mesh steps of R3179. The tensor remainder is bounded by $e_1+e_2+e_1e_2$ times the norm by
$$
 I-PQ=(I-P)+(I-Q)-(I-P)(I-Q)
$$
for the two interpolation operators. Indeed the error of the second interpolation is still a trigonometric polynomial of the first degree bound in the other variable. The reciprocal of one minus this total is below $1.013$.

The stored nodal bound $S$ in ppb is the **minimum** of the old ordinary and six-point prices, including the $.002$ before division by the initial lower bound, but excluding time costs. Increase $S$ first by $10^{-9}$ ppb for the stored arithmetic. With $\rho=f/1.32$, use
$$
 \max\{\rho S+(1-\rho).0023,\ S-.0276\}.
$$
Indeed the ordinary branch improves by the factor $\rho$ before adding the spectral tail, whose divided cost is below $.0023$. The six-point branch saves more than $.0276$ ppb by the preceding error estimate, since the divisor is at most one.

Finally use the two adjacent upper bounds $a,b$ after adding $.000201$. Put $\delta=\pi/6+2\cdot10^{-6}$. If one bound is below the other times $\cos\delta$, take the larger bound. Otherwise take
$$
 \sqrt{a^2+((b-a\cos\delta)/\sin\delta)^2}.
$$
In fact if a maximum occurs between the nodes, the strong Bernstein bound of R2558 gives the maximum times the cosine of the phase distance as a lower bound at either node. The two upper envelopes are $a/\cos x$ and $b/\cos(\delta-x)$, $0\le x\le\delta$, after allowing the actual gap to increase to $\delta$. Their intersection gives the displayed value. The factorization allowance of R2686 is common, so apply it after this comparison, then restore the $.000201$.

**The same bound with all thirteen R3234 positions, without modifying the motion.** Only the support at $.703125$ needs a sharper comparison. This is the rightmost cosine node of piece 15. The R3227 shoulder measurements satisfy $\max(m,m_q,m_r,m_{rq})<.282348$, $k<.013412$ and clock mass below $4.537$. Thus the $.013$ reserve gives the frozen error below
$
 \frac{(.282348+1.563\cdot.013)/.948+.002}{1-1.32(.013412+2\cdot10^{-7})}<.328 .
$
The disk costs below $.291$ on the whole piece. The other frozen endpoint, the R2718 position, costs below $.01$. Retain $B=9.30,C=4.65$ of R3234. The cutoff implies $m(t)\le10^{-12}(1-s)$ in R3230 notation. Thus the displacement of the entire frozen chord to the live chord costs at most $.02(1-s)$ ppb in squared length, since the frozen speeds are below $1.000001$ by convexity and the differential change is at most $2m(t)/.22477$ in every material unit direction. The resulting price is bounded by
$
 \frac{.348(1-s)+.01s+4.65s(1-s)}{.999999998}<1.348 .
$
R3234 bounds all other supports by $1.26$ and preserves the lower witness off them. Consequently $1.20<M<1.348765$ holds here too.

[Run 49082227289](https://github.com/Rogerhu12/math-research-public/actions/runs/49082227289) and [source](https://github.com/Rogerhu12/math-research-public/commit/c313efc3e8a255d5a700246fadb2ee15c5d28d21), 192-bit arithmetic.
Report SHA-256

    189846507c856fa84bc379b1bc367326307bee468dd65aa116d8d8f45f6f6f14
