# R3732. Strict descent through the simultaneous pressure updates

Use R3576's single clock with the first two levels of R3580, then take R3608 with R3632 on 61. On the latter apply all 23 cubics of R3552 scaled by $s\in[0,1]$ and at the same time patch 2 of R3620 scaled by $s/128$. Keep the pressure initial map $X$, labels and metric throughout. The family waits at $X$ on the initial insertion and at its own map of knot 61 through any pause there. On compressed arcs use local fractions of moving time. All join intervals stay fixed. Take the common refinement with the physical grids. In particular patch 2 uses 32 intervals from $.042$ to $.102$ in radius and 28 from $1.12$ to $1.32$ in angle before dilation. Thus only whole motions on a common domain are compared.

For every $s$ the geometry follows from R3532, R3552, R3608, R3620 and R3632. Scaling the compact patch only lowers its derivative hulls. Write $E(s)$ for the true supremum in ppb. Then
$$
 2.09587<E(0)<311,\qquad E(1)<1.369 .
$$
Indeed R3704, R3608 and R3664 give the first bounds. At one, R3692 covers 36 ordinary affine arcs below $1.0331$. For 24 cubic arcs use R3684, R3696 and R3664, below $1.369$. Use R3724 on 37 (its $.62626$ combines with $.367014$ on the shoulder by R3719, yielding below $.99328$ since the disk stays below $.348695$) and R3728 on 36, adding $8.158/128$ in B units on 36 since all the R3620 price estimates for the patch are linear or quadratic in its scale with nonnegative costs. Thus these two arcs cost below $1.071$ in pressure units. On each frozen chord the Gram identity charges at most the larger adjacent price plus the squared differential gap divided by four. On 36 the patch is zero at the endpoint. Use R3700's $.006376,.011676$ respectively and the R3580 denominator. The two neighboring cubic arc prices at 35 and 38 are below $.880, .99934$ respectively. Indeed 38 has rank 34 after deleting 20,21,36,37, hence file 10 in R3438 with old shoulder price $.272$. Use R3696's $.72733$ and the R3580 denominator there. The disk remains below $.322$. This proves the second bound, hence a strict drop with actual new spatial, angular and temporal fields.

There is also a whole interval of strict decreases. In the pressure metric the squared differential gap between the endpoint motions times $10^9$ is below $.088$ by
$$
 \frac{10^9(2.10\cdot10^{-6})^2}{.2247^2(1-2.2\cdot10^{-9})}
$$
and the disjoint supports with R3532, R3552 and R3620. By the Gram identity at R3704's arc 38 witness,
$$
 E(s)\ge(1-s)2.09587-s\cdot .99934-.088s(1-s).
$$
For $0\le s\le .21$ this exceeds $1.369+.088(1-s)^2$, since $(2.09587-.088)(1-s)-.99934s>1.369$. Given $s<t\le1$, $p=(t-s)/(1-s)$, apply the identity again to the straight interpolation of maps from $s$ to one. Taking the supremum gives
$$
 E(t)\le(1-p)E(s)+pE(1)+.088 p(1-p)(1-s)^2<E(s)
$$
for every such starting $s$. This does not prove a continuation down to $.01$.

One more simultaneous refinement follows. Between $s=0$ and $s=1$ insert the motion at $s=1/8$ with two changes. Leave 33 completely affine and use R3620 patch 1 in place of patch 2 with the same small coefficient. Geometry follows from the separate bounds. The omitted quarter refinement costs below $1.555$ on 33 by R3600. Arc 36 costs below $1.0$ by R3728 and the additional $7.933/1024$ in B units with R3580's denominator. The unchanged witness on 38 still gives above $1.65$ by the displayed lower bound. Thus the maximum of this inserted motion lies off both changed parts and is at most $E(1/8)<E(0)$, while $E(1)<1.369$ is strictly smaller. Take successive unions of spatial and angular grids. Patch 1 introduces 24 and 18 intervals in the two stated ranges, then patch 2 introduces 32 and 28. The first update adds 22 sets of cubic quarter data, the second adds the previously omitted set on 33. This comparison uses new fields at both steps.
