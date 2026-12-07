# A normal-cone inequality controls both normal directions of the complete maximal visible offset

Let $O$ be strictly inside a closed ambient ball $\overline B(M,H)$, let $\mathcal B$ be a compact set of prescribed exterior centers, and suppose $\min_{b\in\mathcal B}|b-O|>2R$. Define
$$
 \Omega=\{a\in\overline B(M,H):\operatorname{dist}(b,[O,a])\ge2R\text{ for all }b\in\mathcal B\},\qquad K=\Omega+\overline B(0,R).
$$
Fix $0<r\le R$. At $a\in\partial\Omega$ let an exterior center $b$ be active if $\operatorname{dist}(b,[O,a])=2R$. Its unique segment foot is $O+t_b(a-O)$ with $0<t_b\le1$. Write
$$
 n_b=\frac{b-O-t_b(a-O)}{2R}.
$$
The following is a sufficient criterion. At every such $a$ there is a vector $e$ with $|e|\le1$ satisfying
$$
 e\cdot n_b\ \ge\ \frac{R+r}{2R}t_b
$$
for all its active $b$. If $|a-M|=H$, require also $e\cdot(a-M)\ge -(R+r)$. Then $\Omega$ has reach at least $R+r$ and the complete surface $\partial K$ has reach at least $r$.

## Scaled exterior balls at a point of the center domain

For each active $b$, the open ball with center $a+(2R/t_b)n_b$ and radius $2R/t_b$ lies outside $\Omega$. Indeed it is the homothetic image of $B(b,2R)$ under the scale factor $1/t_b$ about $O$. Any point in that open ball has a segment to $O$ meeting $B(b,2R)$. This gives, for every $a'\in\Omega$,
$$
 n_b\cdot(a'-a)\le \frac{t_b}{4R}|a'-a|^2 .
$$
For an active ambient sphere its outward normal $n_H=(a-M)/H$ instead satisfies $n_H\cdot(a'-a)\le-|a'-a|^2/(2H)$.

## All proximal normals are covered

Near this center the smooth active inequalities can be written $2R-\operatorname{dist}(b,[O,a])\le0$. The segment foot is unique and stays away from $O$ for the active compact set because $|b-O|>2R$ uniformly. Differentiation of the squared distance at the minimum gives the gradient $t_b n_b$. This formula is continuous across the endpoint case $t_b=1$. The optional ambient inequality has gradient parallel to $n_H$.

There is a strict common feasible direction for the active differentials. Take $-e-c(a-O)$ with $c\ge0$ large. At an active shadow $n_b\cdot(a-O)\ge0$ by the closest-point condition, while $e\cdot n_b>0$ uniformly on the compact active set. At an active ambient sphere $n_H\cdot(a-O)>0$ because $O$ lies strictly inside the original ball. The strict common direction implies that the positive hull of the active normals is closed. It also gives the usual description of every proximal normal here by a direct separation argument. If a proximal normal lay outside this positive hull, a separating direction plus a small multiple of the strict common feasible direction would have positive dot product with the proximal normal and strictly negative dot product against all active gradients. Compactness makes the strict descent uniform for constraints near activity. A short straight step would then lie in $\Omega$, contradicting the proximal inequality for that normal. When the ambient sphere alone is active this is the standard convex-ball case.

Accordingly any unit proximal normal $n$ at $a$ is a nonnegative combination $n=\alpha n_H+\sum_i\beta_i n_{b_i}$, omitting the ambient term when inactive. Since $e\cdot n\le1$, the hypotheses give
$$
 \frac{\sum_i\beta_i t_{b_i}}{4R}-\frac{\alpha}{2H}\le\frac1{2(R+r)}.
$$
Adding the corresponding true point inequalities gives $n\cdot(a'-a)\le |a'-a|^2/[2(R+r)]$ for every $a'\in\Omega$. If a point has nearest center $a$ at distance $0<s<R+r$, its unit direction towards that point is a proximal normal. Every distinct $a'$ has squared distance exceeding $s^2$ by at least $(1-s/(R+r))|a'-a|^2$. Thus the nearest center is unique.

The distance-$R$ surface of this positive-reach set is $C^{1,1}$. Each normal from its nearest center extends uniquely through every distance below $R+r$, by the same point inequality. Its inward ball of radius $R$ and its outward balls of radii approaching $r$ from below have disjoint open sides. The two ordered ball inequalities give the required surface reach. The kernel contains $\overline B(O,R)$ because $\Omega$ is star-shaped about $O$.

## Physical scope

In the mounted saddle problem $R=.49$, $H=1.920$, and $r=.482$ suffices for the initial diameter bound $4.820$. The active inequalities involve all directions and all continuous exterior hard sites. A failure to certify a common $e$ on an interval enclosure leaves that enclosure open. Even a failure for the exact active normals would refute only this sufficient test. The necessary exterior-ball obstruction uses a complementary direction of implication. If $B(z,s)$ is a known exterior ball with $0<s<r$ and the surface has reach at least $r$, there must exist $c$ with $|c-z|\le r-s$ and $\operatorname{dist}(c,\Omega)\ge R+r$. To see this, take $c=z$ if $\operatorname{dist}(z,K)\ge r$. Otherwise extend the outward normal through the unique foot of $z$ up to distance $r$ and pass to the limit. In an integer box test the latter implication rejects a radius only if it covers all possible $c$ by strict contradictions.
