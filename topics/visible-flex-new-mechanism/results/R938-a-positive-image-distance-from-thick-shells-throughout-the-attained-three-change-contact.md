# A positive distance between the attained three-change image and every shell of the required thickness

Write $X_s$ for the actual coherent position with coefficient SHA-256 `c654845adb220b0ee0b78a5a83a1b0150dec3dbd270248d66800dcc4b6294d5c`, and set $\Sigma_s=X_s(M)$. Here $s$ is the geometric clock and $1-s$ is the physical clock. For the closed interval
$$
I=[0.7899847412109375,0.7900152587890625]
$$
there exists one $\epsilon_*>0$ with the following property. For every $s\in I$ and every compact embedded $C^2$ shell $S$ of reach at least $3/50$,
$$
\sup_{x\in\Sigma_s}\operatorname{dist}(x,S)>\epsilon_*.
$$
The same bound holds when the comparison permits arbitrary rigid motions, reflections, and relabellings. The numerical value of $\epsilon_*$ has yet to be evaluated. The proof gives a finite position test for a proposed value.

The qualitative compactness result for R940C concerns thick near-isometric paths on a fixed material with finite intrinsic symmetry group. The following application concerns the neighbourhood of one returned image and uses its specific failed ordered ball. It applies to comparison shells of any material, independently of their metric. [R940C, section on the uniform qualitative image gap](R940C-an-exact-reference-with-a-broad-cap-and-a-constricted-sleeve.md) · [Returned two-point enclosures and their underlying public calculation](R938-a-metric-and-a-reach-obstruction-for-the-attained-three-change-coherent-motion.md)

## Position constraints on every possible new normal

Fix $\tau>0$. At a point $p$ on the material choose finitely many other labels $p_j$ and let $d_j=X_s(p_j)-X_s(p)$. If the directed distance from the old shell to $S$ is at most $e$, take a nearest $y\in S$ to $X_s(p)$ and a nearest $y_j\in S$ to each $X_s(p_j)$. With $d'_j=y_j-y$, we have $|d'_j-d_j|\le 2e$. Both open normal balls at $y$ miss $S$ for every radius less than its reach. Passing to radius $\tau\le\operatorname{reach}(S)$ gives $|n\cdot d'_j|\le |d'_j|^2/(2\tau)$ for a common unit normal $n$ at $y$. Consequently
$$
 |n\cdot d_j|\le b_j(e),\qquad b_j(e)=2e+\frac{(|d_j|+2e)^2}{2\tau}.
 \tag{1}
$$
Each partner uses the same source normal. The nearest choices need no continuity, prescribed material labels or uniqueness.

For exact positions define the intersection of slabs $P_e=\{v\in\mathbb R^3:\ |v\cdot d_j|\le b_j(e)\ \forall j\}$. It contains zero. If the nonzero $d_j$ span $\mathbb R^3$, it is bounded. Discard any zero rows. The remaining widths are strictly positive, so $P_e$ is then full dimensional. It contains a unit vector precisely when some vertex has norm at least one. Indeed the norm at a convex combination is bounded by the largest vertex norm, and the whole segment from zero to a maximal vertex belongs to $P_e$. A vertex is an intersection of three independent signed supporting planes. One may therefore enumerate triples, solve for their intersection for all sign assignments and retain the feasible vertices. If the $d_j$ fail to span, there is a free normal perpendicular to them all and this particular finite list cannot exclude a shell. A list of exactly three independent chords already suffices whenever all eight inverse images of the box corners have norms below one.

If exact space chords are represented by rational centers $\widehat d_j$ and certified Euclidean errors $a_j$, use the outer slabs
$$
 |v\cdot\widehat d_j|\le 2e+a_j+
   \frac{(L_j+a_j+2e)^2}{2\tau},\qquad L_j\ge|\widehat d_j|.
 \tag{2}
$$
For unit $v$ this follows from (1) by two triangle inequalities. Rational upper choices of $a_j,L_j$ and rational $e,\tau$ give a rational vertex test. This formula also covers a whole time subinterval when the chord enclosures hold throughout that subinterval. Feasibility of the slab test is only a necessary condition for any surface realization.

## Finite witnesses for this returned image throughout the interval

Take $\tau=3/50$ and let $p$ be the actually tested material ray $(2,1,0.8037049589725231,0.5597708310739475)$, with the original binary values of its two coordinates. At every $s\in I$ the two material derivatives of $X_s$ at $p$ are independent. Their cross-product length is strictly greater than $.1909$. Write its unit normal as $n_s$. The published strict ordered-ball comparison for $q=(2,1,0.8037049589725231,0.5647708310739475)$ puts the largest allowed radius for this chord and this tangent plane below $1058/20225<.053$. Thus $|n_s\cdot d_q|>|d_q|^2/(2\tau)$ on $I$.

For each $(s,v)\in I\times S^2$ some actual partner violates (1) at $e=0$. Otherwise apply (1) to points on each of two independent material coordinate arcs through $p$. Divide by the positive arc-parameter increment and let it tend to zero. The right side tends to zero because the chord has size $O(h)$, while the left side tends to the absolute scalar product with the arc tangent. The putative $v$ is orthogonal to both tangents, hence $v=\pm n_s$. The already certified chord to $q$ rules out both.

A chosen violating label gives an open subset of $I\times S^2$ by continuity of the physical positions. Compactness supplies a single finite list of labels whose strict violations cover the product. Explicitly the minimum over that product of $\max_j(|v\cdot d_j(s)|-|d_j(s)|^2/(2\tau))$ is some $m>0$. All chord lengths for these finitely many labels are bounded above by a common $L$. Choose $\epsilon_*>0$ so that $2\epsilon_*+(2L\epsilon_*+2\epsilon_*^2)/\tau<m$. The same list then precludes (1) at $\epsilon_*$ uniformly for $s\in I$, proving the assertion. No estimate in this argument differentiates an error in the positions.

Finally the actual initial image at geometric time one contains a certified chord longer than $.65036$. If the directed distance from this initial image to a proposed new initial image is at most $1/40$, the new initial diameter exceeds $.65036-2/40>.600$. Its required radius, one tenth of that new diameter, therefore exceeds $3/50$. Every such proposed qualifying path must move the old image by more than $\epsilon_*$ somewhere in directed distance at each geometric time in $I$. In particular the old motion has positive uniform distance from the class of qualifying motions, including after time-dependent rigid changes of coordinates. This compares the indicated physical times; it imposes no regularity on a proposed correspondence of material points.
