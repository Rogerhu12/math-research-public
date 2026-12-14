# Sharp common spectrum on the three mirrors under arbitrary material changes

## Optimal simultaneous comparison on the entire mirror network

**Proved.** On a material sphere take the three coordinate reflections. Their fixed circles cut one another at the six axis points, dividing the union $E$ into twelve quarter-arcs. Let $X_t$ be a continuous family in spatial $C^2$ of immersions over a compact time interval. Assume that the induced metrics $g_t$ are invariant under all three reflections. Let $L_e(t)$ be the physical length of edge $e$. Define
$$
 A_e=\max_t L_e(t),\qquad B_e=\min_t L_e(t),\qquad
 \rho=\max_e\frac{A_e^2-B_e^2}{A_e^2+B_e^2}.
$$
Then
$$
 \inf_{h,\Phi}\ \max_{t,\ p\in E}
 \left\|h^{-1/2}\big(\Phi_t^*g_t-h\big)h^{-1/2}\right\|_{\rm op}
 =\rho .                                                               \tag{1}
$$
Here $t$ ranges over the time interval, $p$ ranges over $E$, $h$ is a single smooth metric on the whole sphere, and $\Phi_t$ are material diffeomorphisms continuous in spatial $C^2$ commuting with the reflections and fixing the six axis points. The matrix norm uses both directions of the tangent plane at each point, including the transverse direction on an open edge. There is no condition off $E$ in (1). For any prescribed strict tolerance greater than $\rho$, one can achieve it also on some open neighborhood of $E$ uniform in time.

### Lower bound

Each material change maps every edge onto itself. If the error is at most $\epsilon<1$, then for each fixed edge
$$
  (1-\epsilon)L_h(e)^2\le L_e(t)^2\le(1+\epsilon)L_h(e)^2 .
$$
This follows by comparing the length elements pointwise and then integrating. Elimination of $L_h(e)$ proves the bound. This part only needs the same edge at each chosen time and the stated tangential comparison. The common metric need not be symmetric.

### A simultaneous material diffeomorphism on the sphere

On each edge use the original round arclength coordinate $s\in[0,\ell]$ with $\ell=\pi/2$. Let $d_{e,t}(s)$ be physical arclength from the first endpoint. The strictly increasing map
$$
              f_{e,t}(s)=d_{e,t}^{-1}\big(s L_e(t)/\ell\big)
$$
has fixed endpoints and is continuous in spatial $C^2$. At either endpoint the speed function for the original coordinate has an even $C^1$ extension by the other incident reflection. Thus the displacement $f_{e,t}(s)-s$ extends oddly in the coordinate centered at either endpoint, with spatial regularity $C^2$. Reversing the ordering of the edge simply conjugates the formula by $s\mapsto\ell-s$. The maps are compatible with all reflections.

Interpolate from the identity by $f_{e,t,\lambda}=(1-\lambda)s+\lambda f_{e,t}(s)$ for $0\le\lambda\le1$. The velocity $(f_{e,t}-{\rm id})\circ f_{e,t,\lambda}^{-1}$ on each edge has the same odd extension at the endpoints. Near an axis point take round exponential coordinates based on the two crossing tangent lines. If the velocities along the two coordinate axes are $u(x),v(y)$, the field $(u(x),v(y))$ extends them in this chart. Away from the crossings extend each velocity using a product chart along its open edge. Patch by a smooth partition of unity, extend away from the network and average by the reflection group. Every local field restricts to the prescribed velocity where defined on $E$, so the average retains that velocity. The resulting field is continuous in $t,\lambda$ with spatial $C^2$ regularity. Its flow over $0\le\lambda\le1$ gives diffeomorphisms $\Psi_t$ continuous in spatial $C^2$, agreeing with all the required edge maps at once.

### Transverse derivatives and one global comparison

The round unit tangent on $e$ now has squared length $L_e(t)^2/\ell^2$ in $G_t=\Psi_t^*g_t$. Assign it the common squared length
$$
                   D_e=\frac{A_e^2+B_e^2}{2\ell^2}.
$$
The edge reflection makes the off-diagonal entry of $G_t$ zero in the round tangent and transverse frame. Choose the comparison transverse entry smoothly positive along $e$, equal near each endpoint to the constant assigned to the crossing tangent there. Choose it equivariantly. The two diagonal entries so prescribed are restrictions of a smooth positive metric on the sphere. Indeed near a vertex the round exponential chart admits a smooth orthonormal frame by radial parallel translation of the two axes. Along each incident ray this frame is the tangent and transverse frame up to signs and order. Use constant diagonal entries in it. Extend in the product charts on the remaining edges, then use a partition of unity and reflection averaging. Call the resulting metric $h$.

Fix $\epsilon>\rho$. At each crossing both entries already pass the comparison strictly. By compactness the transverse comparison still passes with uniform slack near all crossings. On the remaining part of each edge let
$$
             w_t=\frac12\log\frac{h_{\perp\perp}}{(G_t)_{\perp\perp}}.
$$
Multiply by a smooth cutoff that is zero near the vertices and one outside the uniform good neighborhoods. Multiplying the transverse length by the exponential of the cut-off function would bring its squared ratio between the old value and one, passing the bound everywhere along the edge. Approximate the cut-off functions uniformly by smooth spatial functions depending continuously on $t$ in spatial $C^2$, supported off smaller vertex neighborhoods. A fixed small convolution in each edge coordinate suffices by compactness. Preserve reflection symmetry by averaging. The strict comparison retains uniform slack.

Realize the resulting factors by a second diffeomorphism $\Theta_t$ fixing every edge point. For the approximated function $w_t^*$ use the time-one flow of
$$
                w_t^*(s)\,\chi(y)y\,\partial_y
$$
in a round normal product chart about that edge. Here $y$ is signed transverse distance and $\chi$ is an even smooth cutoff equal to one near zero. The nontrivial supports can be made disjoint, away from corners. This multiplies the transverse derivative on the edge by $\exp(w_t^*)$, leaving the tangential derivative unchanged. Then $\Phi_t=\Psi_t\circ\Theta_t$ supplies the full comparison with one smooth $h$. Compactness and strictness give an open neighborhood independent of time, completing the proof. There is no specified lower bound on the width of this neighborhood.

## The cost of changing the physical arcs

Suppose two actual embeddings $X,Y$ are equivariant for the same material and world reflections and their reaches are both at least $b>0$. Let $a$ bound the pointwise physical distance between corresponding points on one quarter-arc, allowing any regular orientation-preserving correspondence that matches the two ends. Then
$$
              \frac{\min(L_X,L_Y)}{\max(L_X,L_Y)}
                    \ \ge\ 1-\frac{a}{b}.                              \tag{2}
$$
The mirror curve is a geodesic of each surface. Indeed its acceleration at unit speed lies in the mirror plane and is orthogonal to its tangent, and a transverse surface tangent is orthogonal to that plane. Its curvature is at most $1/b$. If $X$ gives the longer curve, parameterize both using its arclength. With $T=X'$,
$$
 L_Y\ge\int T\cdot Y'
     =L_X+[T\cdot(Y-X)]_{\rm ends}-\int T'\cdot(Y-X)
     \ge L_X-a L_X/b .
$$
The endpoint term vanishes because the marked axis displacement is parallel to the axis and perpendicular to the arc tangent. Interchanging the roles proves (2). If a new family satisfies a common spectral tolerance $\epsilon<1$ on this edge and the previous lengths ran from $B$ to $A$, application at the two extremal times gives the necessary bound
$$
           a\ge b\left(1-\sqrt{\frac BA}
                         \left(\frac{1+\epsilon}{1-\epsilon}\right)^{1/4}\right).       \tag{3}
$$
For $a<b$ use $(1-a/b)^2 A/B\le\sqrt{(1+\epsilon)/(1-\epsilon)}$. For $a\ge b$ the claim is automatic. This estimate does not require bounds on derivatives of the change.

## Actual quarter-arcs on the forty-span closed motion

**Proved by interval arithmetic.** Use the [forty-span, 142-link family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), including all 123 compact corrections, the polar corrections and the indicated spatial scale. Denote the positive $xz$ and $yz$ meridians from the waist to the north pole by $e_x$ and $e_y$. The axis exchange gives $L_{e_x}(142)=L_{e_y}(0)$. The following numbers have error less than $2\cdot10^{-16}$ in physical units.

| Time | Arc | Length |
|---:|---|---:|
| 0 | $e_x$ | 2.2867391993649558 |
| 0 | $e_y$ | 2.2866933531016837 |
| 37.5 | $e_x$ | 2.2866723776695394 |

Consequently even with **arbitrary** material changes preserving the marked arcs and any common metric, the true endpoint positions alone require strictly more than $20.04895130$ ppm. For the entire motion the two times $0,37.5$ already require strictly more than $29.22181582$ ppm. In particular any additional physical modification leaving the two endpoints unchanged, followed by such material changes, still faces the first bound. This includes the endpoint-fixed ambient cubics and two-component material maps described below. These assertions constrain the retained marked arcs. They do not impose a lower bound for unrestricted changes of the images.

If new true images retain the coordinate reflections and reach at least $.298$ and attain one ppm, (3) shows that the maximum physical discrepancy on the retained $e_x$ correspondence at the two endpoints must exceed $.0000028382$. On the pair of times $0,37.5$ it must exceed $.0000042050$. These estimates allow a different correspondence on each edge at each time.

### Integral enclosure

The [arc verifier](../scripts/r940_certified_intrinsic_arc_lengths_for_all_mirror_preserving_material_charts_of_the_closed_motion.py) at bafef84338ff9c9aa8bde02c3c624b41db3e3ed8 is run in [49261566946](https://github.com/Rogerhu12/math-research-public/actions/runs/49261566946), job 151556587943. Its time ticks are hundredths of a link. It evaluates at $x=-1$ on the first angular cell and $x=1$ on the last angular cell. On each of the 102 radial spans let $X_i$ be the unscaled Cartesian quintic Bernstein controls of the physical curve in the local variable $u\in[0,1]$ after evaluation of the affine or cubic time polynomial. Use the quartic derivative controls $5(X_{i+1}-X_i)$ to form
$$
            R(s)=|\partial_u X((1+s)/2)|^2,\qquad -1\le s\le 1 .
$$
The notation $\partial_u X((1+s)/2)$ means the derivative with respect to $u$ evaluated at the indicated argument. Its norm averaged over $[-1,1]$ is the unscaled length of the span. Put $m=R(0)>0$ and $T=R/m-1$. Subdivide by halves in $s$ until an interval bound $d$ on $|T|$ is below $1/16$. Average the first fourteen terms of $\sqrt m(1+T)^{1/2}$ by the monomial means $1/(j+1)$ for even $j$ and zero for odd $j$. Every binomial coefficient in absolute value is at most one, so the error in the average is bounded by $\sqrt m\,d^{14}/(1-d)$. Use the same physical scale as for the positions. Both ratios are evaluated directly from the interval integrals.

## An explicit material family in this test

The [material program](../scripts/r940_two_component_material_diffeomorphisms_and_ambient_cubics_with_the_axial_labels_fixed.py) at d7b76c53d6f08533a0d8934d702e3f0b703504d5 uses radial coordinate $v$ and angle $\phi$ on the positive quarter and maps
$$
                   (v,\phi)\longmapsto(v+\xi,\phi+\eta).
$$
These are two tensor product cardinal cubic fields with knot steps $.032$ and $\pi/60$. Extend $\xi$ oddly and $\eta$ evenly at $v=0$. At the azimuth endpoints use even reflection for $\xi$ and odd reflection for $\eta$. Keep only radial centers of index at most 23 and their negative reflections, giving identity on $v\ge.8$. Thus polar charts are unchanged. Every axis point is fixed. For each link interpolate the two fields quadratically at times $0,1/2,1$ within the link. Require the center to be invariant under the angular exchange, with $\xi$ even and $\eta$ odd about $\pi/4$. The second half uses the exchanged fields with time reversal.

For any such array with node coefficients bounded by $161\cdot10^{-6}$ in absolute value, the field defines genuine $C^2$ diffeomorphisms continuous in spatial $C^2$. Indeed the absolute Lagrange weights sum to at most $5/4$, so put $a=201.25\cdot10^{-6}$. By the derivative formula for uniform cubic splines the coordinate Jacobian of the displacement has operator norm at most
$$
             2a\sqrt{2\left(.032^{-2}+(60/\pi)^2\right)}<.021.
$$
This holds on the reflected charts as well. Extending the displacement by zero past its radial support gives an injective plane map, since the displacement is Lipschitz with constant below one. The map is onto by contraction applied to the inverse equation. It respects the angular periods and reflections and is the identity near both poles, so it descends to the marked sphere. Reparametrization leaves reach and the physical diameter unchanged and preserves the axial displacement test. The endpoint-fixed ambient cubics applied before this reparametrization cannot remove the endpoint obstruction above. Subsequent changes of the axial positions or of the interior of the marked physical arcs can address it.