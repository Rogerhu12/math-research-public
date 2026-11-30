# A common diameter bound for all transverse sections of the translating turn

Take the actual material and the fixed initially folded metric of [the translating turn](R938-a-translating-complete-turn-with-two-rigid-caps-and-exact-longitudinal-length.md). For every $|u|<1/2$ the entire transverse stadium is a closed geodesic of this metric. Every exact isometric realization with reach at least $\tau=.066$ must send **each** of these circles to a curve of diameter at most
$$
2(w+\sigma)+\pi R-(\pi-2)\tau < .185 .
$$
At the README radius $\tau=.1D_0$ the same formula holds with that radius. This conclusion constrains all spatial registrations on the respective labelled circles.

In the central strip write the original domain as $(u,y(p),h(p))$, using the actual planar arclength $p$ of the transverse boundary $h^2+p_\sigma(|y|-w)=R^2$. This boundary is independent of $u$ and has unit speed. The metric in these coordinates is $A^2du^2+dp^2$, where $A=1+h(p)\alpha'(u)>0$. Thus both connection coefficients in the $pp$ direction vanish. The conclusion also includes the straight parts of the transverse stadium and their rounded joins. Reach at least $\tau$ bounds the two absolute principal curvatures by $1/\tau$; the spatial curvature of every one of these unit-speed closed geodesics obeys that same bound.

For completeness let $\Lambda$ be the length of one such spatial loop. Its initial transverse stadium is convex and lies inside the stadium of radius $R$ around $[-w-\sigma,w+\sigma]$, and contains the corresponding stadium around $[-w,w]$. Convex planar perimeter is monotone under inclusion by the integral of the widths over directions. Hence
$$
4w+2\pi R\le\Lambda\le4(w+\sigma)+2\pi R .
$$
Suppose a diameter is attained at a pair with distance $l>0$. In each orientation both endpoint tangents are perpendicular to the chord. On the subarc between them of length $s$, the projection on the forward unit chord of the tangent at arclength $z$ is at most $\sin(z/\tau)$ up to $z=\pi\tau/2$, using the initial tangent and the curvature bound. There is the same upper bound from the terminal tangent in the reversed arclength variable. For $s\ge\pi\tau$, integration on the disjoint end intervals yields $l\le s-(\pi-2)\tau$, as in the [two-end projection estimate](R917-a-two-tangent-length-obstruction-and-a-longer-tilted-ring-connector.md). If both subarcs have this length, adding their inequalities gives $l\le\Lambda/2-(\pi-2)\tau$. If instead one has $s<\pi\tau$, integrating the two projections to $s/2$ gives $l\le2\tau(1-\cos(s/(2\tau)))<2\tau$. This is again at most $\Lambda/2-(\pi-2)\tau$ when $\Lambda\ge2\pi\tau$, as here for both $\tau=.066$ and $\tau=.1D_0<.0655$.

An additional comparison is available at every point of the uncorrugated references. For $0\le b\le1$ use $v+b h\alpha(v)=u+b h\alpha(u)-d$ and $V=v+d$. Both sides have derivative between $1/2$ and $3/2$ in their own axial coordinates. All these registrations give precisely the same complete geometric image and retain the four displacement and diameter labels from the first paper. Writing $A_b=(1+h\alpha'(v))/(1+b h\alpha'(v))$, their spatial longitudinal differential is
$$
A_b\left[(1+b h\alpha'(u))du+b(\alpha(u)-\alpha(v))\,dh\right]T
$$
with the two other components $dy$ and $dh$. Thus $b=0$ gives exact transverse lengths and $b=1$ gives exact longitudinal lengths. At fixed material label the position derivative in $b$ is $(1+h\alpha'(v))T\,h(\alpha(u)-\alpha(v))/(1+b h\alpha'(v))$. It gives an actual spatial direction as well as a continuous choice of initial registrations.

The finite fit can include the attained diameter pair on each sampled transverse loop among its shape rows, alongside both relative Gram eigenvalues, both principal curvatures and all ordered ball pairs. The closed-geodesic assertion belongs to an exact realization of the fixed metric. A small pointwise Gram error alone does not control the connection of a finite candidate. The diameter bound is accordingly a design target for the exact limit. Finite corrected interfaces and the full continuum of side-wall pairs still need their own verification.
