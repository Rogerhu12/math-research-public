# All intermediate fields and the sharp cube-root exponent for the fixed-target sibling quotient

Use [one bounded preselection](R2119-one-bounded-preselection-for-all-high-line-levels-with-class-rank-at-least-a-constant-times-the-cube-root-of-the-degree.md) with a fixed sufficiently large original exceptional prime $p$, fixed $r=17$ or $19$ and fixed $n\ge1$. Put $W=M_nL_u$ and $G_u=\mathrm{PGL}_2(\mathbf Z/r^u)$. Let $\mathcal H_i=\mathbf P^1(\mathbf Z/r^i)$ denote the labels at depth $i$, and let $u\ge u_0\ge2$ as there. Take **any** intermediate field $M_n\subseteq B\subseteq W$ and view $H=\operatorname{Gal}(W/B)$ as a subgroup of $G_u$. It need not be normal. Put
$$
                t_i(H)=\#(H\backslash\mathcal H_i)
$$
using reduction of $H$ at earlier levels.

**Theorem.** After deleting the classes of all primes above $p$ and all true poles, $\mathrm{Cl}(B)$ has a quotient
$$
       (\mathbf Z/p^n)^{2(t_u(H)-t_{u_0-1}(H))}.                  \tag{1}
$$
The rank of this particular quotient is $O_{p,n}([B:M_n]^{1/3})$, uniformly even in the choice of the original curve. The exponent is sharp, being attained up to a constant at $B=W$. Thus passage to subfields of lower degree cannot improve this exponent for the inherited sibling quotient. This places no upper bound on other parts of the class group.

For example adjoining to $M_n$ the field of definition of just one cyclic subgroup of order $r^u$ gives at least $2(u-u_0+1)$ independent factors in (1). In fact the stabilizer of one line at level $u$ in the full projective group has $u+1$ orbits according to the length of common initial path. Its splitting of old orbits into new ones contributes at least one at every positive level, and the actual subgroup $H$ is contained in that stabilizer. More explicitly each fiber of the orbit map at consecutive levels has size at least one, and the one over the chosen prefix contains the singleton continuing that prefix and at least one other orbit.

The group estimate behind the upper bound is independent of the arithmetic application. For any fixed odd prime $r$ and **every** $H\le G_u$,
$$
                    t_u(H)\ll_r [G_u:H]^{1/3}.                   \tag{2}
$$
There is no logarithmic loss. The proof takes account of elements with a repeated residual fixed point.

## 1. Descent of the quotient

The extension $W/M_n$ has degree dividing $|G_u|$, prime to $p$. On the $p$-primary class groups modulo the indicated prime classes the usual extension and ideal norm maps identify the group for $B$ with the $H$-invariants of the group for $W$. Indeed the two composites are multiplication by $|H|$ and the sum of the conjugations, also on these quotients. Taking invariants is exact by averaging. The fixed elliptic torsion factor in the quotient over $W$ is trivial under $H$ since it lies over $M_n$. The duals of the augmentation layers from $u_0$ through $u$ contribute a total invariant rank $t_u(H)-t_{u_0-1}(H)$: the permutation module has one invariant generator per orbit, and the parent maps split equivariantly by averaging over their fibers of size prime to $p$. Dualizing gives the same count. This proves (1).

The index $[G_u:\operatorname{Gal}(W/M_n)]$ is at most $[M_n:\mathbf Q]$, bounded solely in terms of $p,n$. Thus (2) gives the claimed upper bound. For $B=W$ the orbit count is the full number of labels, giving sharpness as in the fixed preselection theorem.

## 2. Computing the orbits of a principal subgroup

For (2) replace $H$ by its intersection with the first principal subgroup $G_u(1)$. This only increases the number of orbits and costs at most $|G_1|$ in the index. Now write each element of $H$ uniquely as the class of $1+X$, with $\operatorname{tr}X=0$ and $X\equiv0\bmod r$, by normalizing the trace to two. Let $\mathcal L\subset\mathfrak{sl}_2(\mathbf Z_r)$ be the inverse image of the additive span of these $X$ modulo $r^u$. Denote its elementary-divisor exponents by
$$
                  1\le a\le b\le c\le u .
$$
Since the normalized matrices of $H$ are distinct,
$$
                    |H|\le r^{3u-a-b-c},
                \qquad r^{a+b+c}\ll_r [G_u:H].                    \tag{3}
$$

For a line with primitive lift $v$ put
$$
           d(v)=\min\big(u,\ \min_{X\in\mathcal L}
                                  v_r(\det(v,Xv))\big).
$$
It is the common initial length to which $H$ fixes the line. Its orbit has size **exactly** $r^{u-d(v)}$. The upper bound comes from the number of lifts of that prefix. For $d(v)<u$ a normalized element $1+X$ already realizes the minimum by linearity. In a basis beginning with $v$ the lower left entry of $X$ has valuation $d(v)$. For a lift with $X\in r M_2(\mathbf Z_r)$, the lower left entry of $(1+X)^r$ has valuation $d(v)+1$: the linear term gives it and the higher terms have valuation at least $d(v)+2$, using the binomial coefficients and $r\ge3$. Iteration gives the corresponding statement for every $r$-power. As the first principal group is an $r$-group this shows that this element alone gives the full orbit size. Consequently
$$
                    t_u(H)=\sum_{v\in\mathcal H_u} r^{d(v)-u}.      \tag{4}
$$
No equality between the group and its additive span has been used.

## 3. Two simultaneous sublevel estimates

The map $X\mapsto\det(v,Xv)$ identifies trace-zero matrices with the space of binary quadratic forms integrally since two is invertible. Thus for an integral basis $Q_1,Q_2,Q_3$ of these forms one has
$$
       d(v)=\min\{a+v_r Q_1(v),\ b+v_r Q_2(v),\ c+v_r Q_3(v),\ u\}.
$$
In particular $d(v)\le c$ since some form has unit value. Choose the line uniformly. We claim
$$
 \Pr(d(v)\ge t)\ll_r
       \min\{1,\ r^{-(t-a)/2},\ r^{-(t-b)}\}.                     \tag{5}
$$
For $t>a$ use $Q_1$ alone. If its residual roots are simple there are at most two lifts modulo $r^{t-a}$. For a repeated root choose an affine chart around it and complete the square using the unit quadratic coefficient. The condition becomes $z^2\equiv D\bmod r^{t-a}$. For $m=t-a$, when $v_r D\ge m$ it forces divisibility by $r^{\lceil m/2\rceil}$. Otherwise any solution has valuation $v_rD/2<m/2$ and division by that power leaves a unit square-root congruence with at most two choices modulo $r^{m-v_rD}$. Thus all solutions lie in at most two residue discs of depth $\lceil m/2\rceil$. This proves the middle estimate.

If $t>b$, the two independent residual forms $Q_1,Q_2$ must vanish on the same residual line. There is at most one such line, since two distinct prescribed roots leave a one-dimensional space of binary quadratics. Moreover at least one of the forms must have a simple root there, as the double-root space is again one-dimensional. That form has a unique lift of the root modulo $r^{t-b}$, proving the last estimate.

By (4)–(5),
$$
 t_u(H)\ll_r 1+\sum_{t=1}^c r^{\min((t+a)/2,b)} .
$$
If $a+c\le 2b$, the geometric sum is $O_r(r^{(a+c)/2})=O_r(r^{(a+b+c)/3})$. Otherwise put $l=a+c-2b>0$. The sum is $O_r((1+l)r^b)$, which is $O_r(r^{b+l/3})=O_r(r^{(a+b+c)/3})$ since $(1+l)r^{-l/3}$ is bounded. Combining with (3) proves (2).
