# Gaussian curvature distinguishes the complete strong turn and the translated turn under every material registration

Consider the analytic [strength-changing rounded strip](R938-a-smooth-closed-turned-strip-with-uniform-reach-and-large-material-and-image-displacements.md) and the independent [translation of a complete turn](R938-a-translating-complete-turn-with-two-rigid-caps-and-exact-longitudinal-length.md). A material diffeomorphism can change the assignment of positions to the whole shell, including its caps. Even with this freedom the respective terminal mother images are intrinsically different from their initial surfaces. The two families exhibit different obstructions. The conclusions concern these specified images; spatial corrections which deform their side walls and caps remain available.

Write $p$ for true arclength around the transverse rounded stadium $(y(p),h(p))$. On the full cylinder $|u|<L/2$ in the physical generator coordinate the induced metric, its curvature and area are
$$
g=A^2du^2+dp^2,\qquad
K=-A_{pp}/A,\qquad dA=A\,du\,dp,
$$
where $A=1+s\alpha'(u-d)h(p)>0$. The strength is $s$ and the axial translation of the turn is $d$. On either complete cap the generator is straight, and the cap is part of the boundary of a convex level body in a rigid frame. Its Gaussian curvature is nonnegative. These properties use the analytic position and its unit generating tangent. The finite implementations use their own position primitives and report their own derivatives.

## The integral of negative curvature changes when the turn strength changes

Here $L=.78$, $r=.212$, $R=.105$, $d=0$ and $s$ changes from $.03$ to $1$. The transverse curve is convex, oriented so its planar tangent makes one positive turn. Its signed height derivative $h'$ goes once from $-1$ to $1$ along the lower half and once from $1$ back to $-1$ along the upper half. The flat portions contribute zero change. Equivalently, integrate the positive derivative of the vertical component of the oriented unit tangent over one turn of its angle. Therefore $\int (h'')_+\,dp=2$. Since $\alpha'\ge0$ and $\int\alpha'\,du=\pi$, the whole closed surface has
$$
\int_M (-K)_+\,dA=s\int \alpha'(u)\,du\int(h'')_+\,dp=2\pi s.
$$
This intrinsic integral changes from $.06\pi$ to $2\pi$. Independent ambient rigid motions and material changes of coordinates preserve it. In particular, a genuine spatial correction to the strong terminal image must change its curvature distribution if it is to realize the fixed metric. An error bound on Gram values by itself does not give a pointwise bound on Gaussian curvature.

## A translated complete bend moves a negative-curvature patch toward a spherical cap

Here $L=1$, $r=.14$, $R=.07$, $e=.008$ and $s=1$ at both endpoints. The displacement increases from $0$ to $.27$. The total negative curvature is now $2\pi$ at both endpoints. Distinguish their complete intrinsic metrics by the distance
$$
I(g)=\inf\{d_g(x,z): K(x)<0,\ K(z)>150\}.
$$
Both sets are nonempty. Put $b=(\pi r+e)/2$ and $a=1/2-b$. On the cylinder positive $K$ can occur only on the upper half $h\ge0$, since on the lower half $h''\ge0$. On that upper half $A\ge1$, and $\alpha'\le1/r$. Every transverse section is a unit-speed geodesic, whose space curvature is at most $1/.066$ by the proven reach of the analytic mother family. Thus the positive curvature anywhere on the cylinder is bounded by $1/(.14\cdot.066)<109$. In particular $K>150$ requires an end cap, while $K<0$ requires the open axial turning interval.

At the centered initial time every path from the negative set to either cap crosses one of the complete flat tails $b\le|u|\le1/2$. There $ds^2=du^2+dp^2$, hence its length is at least the full change $a$ in $|u|$. In particular $I(g_0)\ge a>.275$.

At the terminal time define $R_c=\sqrt{R^2-\sigma^2/28}$ and $y_*=w+\sigma/2+R_c/2$, where $w=.02$ and $\sigma=2^{-30}$. At fixed $y=y_*$ take the lower transverse value $h_*=-\sqrt3R_c/2$. This is on the genuine lower circular arc and $h''>0$. Choose $u$ tending to $d+b$ from inside the turn. There $\alpha'(u-d)>0$, so each chosen point belongs to the negative set. The path with these same transverse coordinates to $u=1/2$ has length at most $1/2-u$ because $1+h_*\alpha'\le1$. Continue on the right cap, with $y=y_*$ fixed and negative $h$ determined by the level equation, until $u=1/2+2\sigma$. On this short path $|h|>.059$, while the smoothed axial squared-distance derivative has magnitude at most $4\sigma$, so $|h_u|<1$ and the added length is below $4\sigma$. At the endpoint both smoothed squared distances are on their quadratic pieces. In the rigid right-cap frame the surface is locally a sphere
$$
 (u-1/2-\sigma/2)^2+(y-w-\sigma/2)^2+h^2
 = R^2-\sigma^2/14 .
$$
Its curvature exceeds $150$. Passing to the infimum gives $I(g_1)\le a-d+4\sigma<.007$. This contradicts any intrinsic isometry between the two mother images, including one that interchanges the two caps or mixes every original material coordinate.

For either comparison, pure registrations of the two fixed images cannot have relative Gram error tending to zero. Otherwise the two compact Riemannian surfaces would admit diffeomorphisms with bilateral metric distortion tending to one. Taking a uniformly convergent subsequence of these maps and their inverses gives inverse distance-preserving maps. Gaussian curvature, its area measure and the distances of its strict level sets are intrinsic and therefore preserved. This is a qualitative positive gap for pure changes of labels. No numerical gap of $10^{-6}$ and no exclusion of a spatially corrected family is inferred.
