# An installation circle bounds the polar height, and the shortened collar permits a reference of height 2.95

Consider a closed embedded sphere whose upper cap is a single graph $z=z(r)\geq0$ over the disk $0\leq r\leq R$, with $z(0)=H$ and an open horizontal installation collar at height zero. The bounded side is below the collar. Denote the diameter by $D$.

## A necessary constraint, independent of the lower shell

If reach is at least $\rho$, the closed ball of radius $\rho$ centered at $(Re,-\rho)$ lies in the closure of the bounded component for every horizontal unit vector $e$. For radii $t<\rho$ the inward normal ball misses the surface in its interior and lies on the bounded side by the tubular projection theorem. Taking $t\uparrow\rho$ proves the assertion at equality. The same assertion follows by taking limits from inside the open collar if $r=R$ is its endpoint. The bounded region is contained in the convex hull of its boundary, so its closure has diameter $D$. The farthest point in that ball from the top at the opposite azimuth gives, at each graph radius,
$$D\ \geq\ \rho+\sqrt{(R+r)^2+(z(r)+\rho)^2}.$$
In particular $R=1.18,H=3.15,\rho=.4$ forces $D>4.14$. Even the pole alone gives $H\leq\sqrt{3.6^2-1.18^2}-.4<3.00112$ when $D\leq4$.

## A sufficient diameter bound using the original rising and falling ramps

Use the outward reference shell of result 30c32d7b. Its points are within $\rho=.4$ of a core of horizontal radius $R+.001$ and depth in $[.4,.41]$. The original source is c6d048d634038f0ee6d3f8881309b76d9f445862, with the regular polar addition in d73c4183. Take $R\leq1.18$, $H\leq2.95$, and let $z'=-w$, $w=\nu/\sqrt{1-\nu^2}\geq0$. Put $k=2.4$, $p=.995$, $l=.02+p/k+.001+.00001$, $u=.998-p/k-.001-.00001$. The immutable rising ramp gives $\nu(r)\geq k(r-.0211)_+$ up to $l$. This follows by integrating its increasing zero-to-one step, whose primitive lies between $0$ and its argument, and using the affine middle of the ramp. The tiny regular-pole addition is nonnegative. Suppose $\nu\geq.85$ on $[l,u]$ and $z(u)\leq.5$. These are explicit conditions on the new profile. The last follows, for example, if the original falling ramp through $r=.985$ is preserved and the new outer tail adds less than $.10$ in height. Its two short smoothed endpoints contribute less than $.002p/\sqrt{1-p^2}$ beyond the linear-height bound $(1-\sqrt{1-p^2})/k$.

For $r\leq l$ the drop is at least $A(r)=(1-\sqrt{1-t^2})/k$, $t=k(r-.0211)_+$. By the triangle inequality in the radial-height plane the distance to every shell point is at most
$$.4+\sqrt{(R+.0221)^2+(H+.41-1/k)^2}+1/k<3.99602.$$
Indeed the remaining vector has coordinates bounded by the vector $(t,\sqrt{1-t^2})/k$, of length $1/k$. This uses the upper class height $2.95$ in the monotone bound, so no positive lower bound on $H$ is needed. On $[l,u]$ replace the cap height by the affine upper bound $2.95-A(l)-(.85/\sqrt{1-.85^2})(r-l)$. The norm is convex along this segment. At its endpoints the full distance bounds are $3.79538$ and $3.66593$. At $r\geq u$ every cap-to-shell distance is at most $.4+\sqrt{(2R+.001)^2+.91^2}<2.931$.

For two graph points, the three cases with both, one, or neither of their radii at most $u$ give respectively $\sqrt{(2u)^2+2.95^2}<3.172$, $\sqrt{(R+u)^2+2.95^2}<3.437$, and $\sqrt{(2R)^2+.5^2}<2.413$. Two shell points are at distance at most $.8+\sqrt{4(R+.001)^2+.01^2}<3.163$. The closed reference therefore has $D<3.99602$. For $R\leq1.14$ the first bound improves to $3.98112$ and still dominates the other six. When a profile also passes the outward graph and shell pipe hypotheses at $\rho=.4$, it has reach greater than $D/10$. This gives a geometric class for the shortened installation. The closed nonlinear movie, the two matched modes on that new installation, and machine-precision refinement remain separate questions.

## Translating the falling ramp outward allows a longer active platform

Keep the rising ramp, take $u=.88240666667\ldots$ by translating the outer falling ramp by $.30$, and install a shorter filter outside its new $.03$-slope cut at $1.285$. The following whole-class bound uses $R\leq1.49$, $H\leq2.78$, $\nu\geq.45$ on $[l,u]$, and $z(u)\leq.50$. The prescribed fall through the cut costs less than $.40$ in height, so the last condition leaves a further $.10$ for the new external tail. Each distance is evaluated in the preceding proof with the new endpoints and slope floor.

| Pair | Upper bound |
|---|---:|
| Rising cap and shell, $r\leq l$ | 3.975437 |
| Platform and shell, two endpoint bounds | 3.811846 and 3.913504 |
| Falling cap or tail and shell | 3.516804 |
| Two cap points, both in $r\leq u$ | 3.292866 |
| Two cap points, one in $r\leq u$ | 3.654684 |
| Two cap points, both in $r\geq u$ | 3.023 |
| Two shell points | 3.782017 |

Thus $D<3.97544$ on this whole height-$2.78$ class. A verified reference of reach $.4$ has $\rho-D/10>.002456$. At the smaller height cap $2.55$ the same entries give $D<3.78202$ and $\rho-D/10>.021798$. Its new physical filter, fixed radial metric, and nonlinear motion must be evaluated on the new data. Changing only the number of controls in the former short platform preserves its endpoints and gives a different problem.
