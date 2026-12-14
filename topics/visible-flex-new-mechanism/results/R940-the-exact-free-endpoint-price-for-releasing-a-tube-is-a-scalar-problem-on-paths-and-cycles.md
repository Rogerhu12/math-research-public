# The exact free-endpoint tube price is a scalar problem on paths and cycles

**Proved.** Use the [one fixed metric and its exact thick poses](./R940-uniformly-finitely-many-long-contact-arcs-across-all-exact-poses-and-radii.md), $0<r\le .2987721$, without antipodes at $r$. Allow endpoints to move. For smooth compactly supported ambient fields raising the tube at unit rate, define
$$
 \begin{aligned}
       m&=\inf_{L(V)>1/r}\max\{\|V\|_\infty,r\|E(V)\|_{\rm op,\infty}\},\\
       E(V)&=\operatorname{sym}D_{\rm tan}V .
 \end{aligned}                                                     \tag{1}
$$
Here $L$ includes every signed focal record and every tight ordered chord. Then $m$ is also the infimum for just $\|V\|_\infty$, even just $\|N\cdot V\|_\infty$. The joint infimum is unchanged if one requires arbitrarily small uniform tangential velocities and arbitrarily small finite $L^p(dA)$ costs for both $V$ and $E(V)$. The strain can have either sign.

The contact graph has an edge for each genuine arc, labeled by sign $\sigma$ and angular length $\ell$. Vertices are the actual endpoints, identified when equal. Give each vertex $z$ a real number $q_z$. For edge $ij$ set
$$
 y_{ij}(t)=
   \frac{(1+\sigma q_i)\sin(\ell-t)+(1+\sigma q_j)\sin t}{\sin\ell}-1,
                     \qquad 0\le t\le\ell .
$$
Then the exact answer is
$$
      m=\min_{q}\ \max\left\{\sup_z|q_z|,\ \sup_{ij}\max_{0\le t\le\ell} y_{ij}(t)\right\} .         \tag{2}
$$
For an empty graph set $m=0$. The graph is at most countable with degree at most two, opposite signs at shared vertices, by the [arc geometry](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) and uniform finiteness above. Finite subgraph answers increase to (2) along an exhaustion. Thus even if short arcs accumulate, one need not model a fictitious continuous contact region.

If $d$ is the maximal angular length and $W=\sec(d/2)-1$, then
$$
             \tan^2(d/4)\le m\le W.                                 \tag{3}
$$
For disjoint closed arcs the lower bound is exact. For a nonempty graph the upper bound is exact **if and only if there is a cycle all of whose edges have length $d$**. Thus the previous [zero endpoint upper bound](./R940-the-sharp-pointwise-tube-release-profile-on-every-contact-arc-of-a-fixed-metric.md) is often strictly improvable even while paying for both position and strain.

## Lower comparison and compactness

For any admissible $V$, on each arc $y=\sigma N\cdot V$ satisfies $-y''-y>1$ by direct differentiation, where primes use the central angle. Take $q_z=N(z)\cdot V(z)$. Dirichlet comparison gives $y\ge y_{ij}$. Consequently the right side of (2) bounds the normal price from below. Notice that $y_{ij}$ itself is **not** enclosed in absolute value in the objective. Taking zero vertex values gives $W$, finite since $d<\pi$. We can restrict the variables to $[-W,W]$. Sequential compactness, or a diagonal argument for an exhaustion, gives a minimizer and convergence of the finite answers. Taking just the midpoint of a longest arc gives $M\ge (1-M)\sec(d/2)-1$ for any feasible cost $M$. This gives (3). On disjoint closed arcs choose both endpoints with $\sigma q_z=-\tan^2(d/4)$. This reaches the lower bound.

## Independent upward changes of boundary data on individual edges

Let $M$ be the graph minimum. On each arc separately there are modified boundary values of $1+\sigma q_z$, **at least the original values**, whose homogeneous sine interpolant $h$ satisfies
$$
                         1-M\le h(t)\le 1+M.
$$
Indeed the original interpolant $h_0=1+y_{ij}$ already satisfies the upper inequality and the endpoint bounds. Only an interior minimum below $1-M$ needs consideration. It cannot occur for $M\le1$ by the sum of the sine weights. Otherwise write the two endpoint values as $a,b$. If both are nonpositive, take $h=0$. If one is positive, say $a>0$, then $b<0$. The strict interior negative minimum implies $h_0'(\ell)>0$ since the interval has length less than $\pi$. Thus $b\cos\ell>a$, implying $a<|b|\le M-1$. Take $h=a\cos t$, whose right endpoint is at least $b$. The reversed case is identical.

Use these changes only to define a bounded Borel function $q$ on the contact set: on each **open** arc take $\sigma(h-1)$, and at a vertex retain the original common $q_z$. Put $q=0$ elsewhere. Thus $|q|\le M$. Its traces from different arcs need not agree at an endpoint. This construction is for evaluating measures, not a proposed discontinuous physical field.

## Upper bound including strain

Take any ambient pressure identity with $F\ge0$, symmetric tangent stress $T$ and vector load $\lambda$. Use the [individual scalar measures](./R940-a-gap-above-the-most-negative-curvature-splits-the-two-focal-pressure-operators-into-finite-measures.md) and their sum
$$
              H=\sum_\sigma(m_\sigma+\sigma\mu_\sigma/r).
$$
Each signed contribution is a sum over the countably many arcs of that sign. Restricted to a closed arc in its angle coordinate the corresponding measure is $\sigma(p''+p)/r$ including endpoint atoms, with $p\ge0$ the pressure density, Lipschitz and zero at the ends, extended by zero. This is equation (6) of the arc theorem. Both atoms have sign $\sigma$ or are zero. Hence on this arc, integrating $q$ against the corresponding measure gives at most the result of integrating $\sigma(h-1)$ continuously through the two endpoints, which is
$$
           r^{-1}\int p(t)\big(h''(t)+h(t)-1\big)\,dt=-r^{-1}\int p(t)\,dt .
$$
All sums are absolutely convergent by the finiteness of the individual measures and the uniform bound. Thus
$$
                             F(1)/r+\int q\,dH\le0 .                 \tag{4}
$$

On each open arc put $A=-\sigma q v\otimes v/r$, and put $A=0$ elsewhere. The [restricted stress formula](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md) shows
$$
             \int q\,dH=\int A:dT+\int q N\cdot d\lambda .
$$
Indeed $T$ has no atoms and $H-N\cdot\lambda$ is dominated by its variation up to a constant. In particular endpoints have no extra cost. Use the separation argument for the [bounded profiles](./R940-the-sharp-pointwise-tube-release-profile-on-every-contact-arc-of-a-fixed-metric.md), with record condition $L>1/r$, uniform position bound $M+\epsilon$, strain bound $(M+\epsilon)/r$, arbitrary positive bound on tangential position, and arbitrary positive finite $L^p$ bounds for both fields. A separating functional must have $F\ge0$ and annihilate the linear image. All field components, including those in $L^p$, contribute to $T,\lambda$. The pair $(A,qN)$ is strictly inside the uniform bounds and zero area-a.e. The pairing at the limiting record constant $1/r$ is nonpositive by (4).

To get strict separation failure when $F\ne0$, multiply the pair by a number slightly larger than one, keeping strict uniform slack. Equation (4) then gives a strictly negative pairing at $1/r$. Approximate these bounded Borel fields in integral against the variation measures **and** area by continuous fields, clamping in the uniform bounds as in the bounded-profile argument. Boundedness gives the required $L^p$ convergence. The record constant can now be taken slightly larger than $1/r$, a contradiction. If $F=0$, the remaining open conditions contain the zero pair, which already contradicts separation. This proves the full upper bound and (2).

## When zero endpoint data are optimal

On any cycle of length-$d$ edges, average the midpoint comparison. The endpoint terms cancel by the two opposite signs at every vertex, forcing cost at least $W$.

Conversely the edges of length $d$ are finite in number. In the absence of such a cycle they form disjoint finite paths. On each path choose vertex data $a_i$ successively from zero at one end so that $\sigma(a_i+a_j)=-1$ on every path edge. Set the remaining data to zero. At $q_z=\rho a_z$ with $\rho>0$ small each length-$d$ maximum decreases strictly: the original maximum was attained only at the midpoint, and the affine perturbation there is strictly negative and remains negative on a neighborhood. Use the strict old slack on the complement. The remaining edges have lengths uniformly below $d$ by finiteness above any positive threshold. All sine weight sums are bounded by $\sec(d/2)$, so sufficiently small $\rho$ preserves their uniform gap as well as $|q_z|<W$. This gives $m<W$ and finishes the proof.