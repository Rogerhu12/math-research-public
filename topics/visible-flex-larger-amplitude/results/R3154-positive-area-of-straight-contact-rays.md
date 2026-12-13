# R3154. Positive area of straight rays joining opposite and repeated contacts

**Corrected in [R3202](R3202-singular-transverse-force.md).** Assume also that the double set at each peak frame contains no open arc of an active line with nowhere-zero geodesic curvature and both active normal curvatures zero throughout. Without this additional hypothesis the proved conclusion is the alternative in R3202. In R3114 assume the strict support inequality on the double contacts at every positive peak time. If no strictly descending first variation exists, there is a frame and a sign for which the union of the **interiors** of the indicated straight segments from $K$ to $I_\sigma$ has positive area. In particular a countable list of exceptional rays cannot obstruct descent, even in the presence of open patches of double contacts. The statement uses the fixed initial metric, spatial $C^2$ and the actual full-time maximum.

Write $I=I_+\cup I_-$. Take the nonzero equilibrium at one frame, as in R2902. Use its two positive tensor masses with opposite signs, and let $D$ be their common ambient divergence. This nonzero measure is supported on $K$ by R2906.

## Removing the singular parts up to the repeated contacts

On the open set outside $I$ take only the parts of the two tensor measures absolutely continuous with respect to area. **Both still have divergence $D$ there.** Away from $K$ this follows from the product decomposition of R3114 on the simple lines. In fact in any regular flow box the singular part of a product with Lebesgue flow time is just the product using the singular part of the transverse measure.

At $K$ use R2942's simultaneous coordinates, positive continuous speeds $a,b$ and scalar measures $m,n$. On a rectangle,
$$
 \partial_s(am)=k_v n,\qquad \partial_r(bn)=k_u m,\qquad h_{uu}m=h_{vv}n ,
$$
where the last coefficients are normal curvatures. Locally the $r$-projection of $n$ is absolutely continuous by the second equation, using an $s$ cutoff and the one-dimensional BV argument. Likewise the $s$-projection of $m$ is absolutely continuous.

Disintegrate $am$ and its $s$ derivative in $r$, against the sum of their projected total variations and Lebesgue measure. On almost every fiber the second disintegration is the derivative of the first. This follows by product tests and a countable dense set of one-variable tests on compact subintervals. Thus the first has a BV density in $s$. Its part over an absolutely continuous transverse base is area-absolutely continuous, and over the singular base its fiber derivative vanishes since $k_v n$ projects absolutely continuously. Hence the singular part of $m$ is carried by a null set of $r$ values and $\partial_s(am_{\rm sing})=0$. The analogous assertions hold for $n$ after interchanging the coordinates. The two singular parts are mutually singular, which gives the two normal cancellations. The tangential cancellations require the additional hypothesis above, by R3202. A transverse derivative of the area density can otherwise charge a singular leaf. Thus under the corrected hypothesis we have
$$
 k_u m_{\rm sing}=h_{uu}m_{\rm sing}=0,\qquad
 k_v n_{\rm sing}=h_{vv}n_{\rm sing}=0.
$$
This proves the divergence assertion, including the normal component.

## Cutting at both ends of every ray

Keep the absolutely continuous masses on $K$. Off $K\cup I$ they are carried by maximal simple rays with endpoints in $K\cup I$, by R3114. They decompose along these open rays into ordinary physical arclength times a transverse measure, for each sign separately. Here is a precise way to use this fact. Cover by countably many smaller flow boxes with transverse sections, in unit physical time. Both endpoint times are measurable by continuation on the open simple region, equivalently by testing compact rational flow intervals. Only trajectories on the straight support are used. Assign each to the first section it meets, taking sections in sufficiently small world graph patches by cutting with planes transverse to the lines. A straight trajectory hits that plane at most once. Follow the product measures from the chosen section to each compact interior subinterval using overlapping boxes. On overlaps the flow times differ by a label-dependent translation or reversal, so the same transverse measure works. A countable exhaustion and the measurable restriction by the chosen index give the asserted integration formula.

Suppose both kinds of $K$ to $I$ rays together have area zero. Delete also the rays with both ends in $I$, retaining only the $K$ to $K$ rays and the masses on $K$. Extend the retained masses by zero on $I$. Their divergences on the **whole** sphere are still $D$. Indeed, in the old absolutely continuous equation off $I$, test with an arbitrary variation times a smooth cutoff identically one near $K$ and zero near $I$. The integral on a straight ray is the difference of the two endpoint values dotted with its constant unit direction. On $I$ to $I$ rays this is zero, and on $K$ to $K$ rays the cutoff can be removed. On $K$ neither the derivative nor the values are changed. The integrals are legitimate even for arbitrarily short rays since the differences are bounded by a constant times length. The retained signed stress is therefore a nontrivial equilibrium.

## Excluding an accumulation of retained rays at $I$

Apply the averaging proof of R2962 to this equilibrium. Its uniform smooth-line estimate away from $K$ requires an extra argument near $I$, as the support closure could meet $I$ even though the retained mass there is zero.

In a fixed sufficiently small world graph chart near $I$ only one sign can occur. In a smaller patch each retained straight segment extends at least some fixed positive distance in **both** directions inside the graph, since both endpoints are in $K$. Two of the projected segments cannot cross transversely. A crossing lifts to the same point of the graph, where the active line is simple. On a plane, if the base points are distance $d$ apart and each line extends at least $\ell$ both ways, the absolute sine of the angle is at most $d/\ell$, by intersecting the two lines. Projection here preserves a uniform positive lower bound on speeds. Lifting back by the graph with Lipschitz derivative gives distance $O(d)$ between the unoriented unit directions. The same estimate holds in material charts. The constants are uniform after a finite cover, and only pairs from the retained masses are used.

Thus for averaging scale $h$ the two alternating factors for like signs in R2962 are each $O(h)$ everywhere, with no support condition at $I$. Their total contribution is $o(1)$ by nonatomicity. Opposite pairs can approach only $K$, where the strict support sign gives a uniformly negative coefficient. Their averaged mass product has integral bounded away from zero by the last argument of R2962, as the common divergence is still nonzero. This contradicts the integrated identity there and proves the assertion.

Consequently, in a regular transverse section one can select a positive one-dimensional measure set of initial labels for such segments. This follows by countably many flow boxes and the change of variables in each. The obstruction and the compact-family descent alternative of R3114 can be tested with this stronger requirement. A lower bound on the total gain before a geometric constraint becomes active remains open.
