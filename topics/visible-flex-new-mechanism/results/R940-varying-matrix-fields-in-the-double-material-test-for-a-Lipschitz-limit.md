# Varying matrix fields in the double material test for a Lipschitz limiting position

**Proved.** In the [two-sided test](./R940-a-two-sided-test-of-limiting-frames-with-no-alignment-of-upper-or-lower-jets.md) one can drop $C^1$ regularity of $X$ and even allow discontinuous changes of the two reference axes. Here is a criterion and an explicit application to mean oscillation. Use the same signed peak data $(p,A,v,r,w,\sigma)$, simultaneous-sign feet $D$ and uniform strict geometric margins. The assumptions below, separately on each graph, suffice for zero infimum.

In an invariant open region around $D$ suppose there are smooth positions $X_j$ converging uniformly to $X$, with bounded $H_j=dX_j$, and bounded smooth fields $P_j:T_pM\to\mathbb R^3,\ C_j:\mathbb R^3\to\mathbb R^3$. Take them equivariant, with
$$
        \|X_j-X\|_\infty\,(1+\|DP_j\|_\infty+\|DC_j\|_\infty)\to0.       \tag{1}
$$
Local uniform bounds on compact subsets suffice. Write $L=(H,P,C)$ for any cluster value of the triple $(H_j,P_j,C_j)$ over points approaching $p$, with $j\to\infty$. These sets have closed graph. For each $L$ and every peak at $p$ require
$$
 b_L=\sigma\left\langle Pv+C^*w/r,\ rw-Hv\right\rangle\ge0.            \tag{2}
$$
The following two conditions concern only zeros.

* Put $D_0\subset D$ equal to the set where each sign has some zero for some cluster value, possibly **different** values for the two signs. On a neighborhood of $D_0$, at a fixed $(p,L)$ the zeros must use at most two distinct spatial lines in all. One can exempt any $(p,L)$ with no lower zero.
* At each point of $D_0$ there must be at least one cluster value for which no probability on its zeros balances all four moments
$$
 \int\sigma w\otimes w,\quad \int\sigma v\otimes v,\quad
 \int\sigma r w\otimes v,\quad \int(\sigma/r) w\otimes v.                \tag{3}
$$
Balance means all four vanish. The condition holds, for example, if that value has no common line for the two signs, by the first condition and equality of the spatial squares. Another sufficient test on each common line is an open semicircle for the oriented material preimages of at least one sign, by the [reciprocal moment argument](./R940-reciprocal-material-displacement-separates-the-two-mixed-peak-moments-on-a-sphere.md).

There is no bound on the number of lines over the collection of cluster values at a single point.

## Separating measure

Take the linear tests, reciprocal costs with their normal penalty and mirror squares of the [mirror theorem](./R940-tangential-squares-through-a-mirror-remove-the-wall-exception-in-the-sphere-tests.md), with squares confined to the neighborhood in the first condition. Shrink this invariantly if necessary. The set $D_0$ is compact by closedness and compactness over $D$. If strict separation fails take the invariant probability $\tau$ as in the reciprocal proof.

Let $\chi\ge0$ be smooth with compact support in the given region. Use the two fields
$$
 V_j=\chi P_j^*(z-X_j),\qquad B_j=-\chi C_j(z-X_j).
$$
Contributions of derivatives of the prefactors vanish uniformly by (1). The normal penalty is $o(1)$, so the integral against $\tau$ of $\chi b_{L_j}$ tends to zero, applying both signs of these fields. Here $L_j=(H_j,P_j,C_j)$ at the same point. By (2) the negative part tends uniformly to zero on the tested region of compact support. A test with no cluster zero has a strictly positive lower bound for $b_{L_j}$ on a neighborhood for all large $j$ by compactness. Thus the measure is supported on slots having a cluster zero in this region.

Near $D_0$ the spatial tensor $T$ is positive semidefinite by the squares and mirror argument. Elsewhere it locally has a single sign by the support just proved and closedness. Hence $T=0$ as in that argument. The material equilibrium and reciprocal identities give all four zero measures of (3), with the base retained. In particular the conditional probability at almost every foot has these four zero moments and the foot lies in $D_0$. At such a point one can use **any one** cluster value $L$ in (2) for all slots of the probability. Its integral is zero by expansion against (3). Therefore this probability is supported on the zeros for that specific $L$. Choosing the value in the second condition gives a contradiction. This argument does not exchange a weak limit of directions and a varying frame under an integral.

## Actual short primitives and the moving frames

Fix the resulting strict finite choice with margin $8d$ including the full reciprocal penalty. Take the small spatial factor $\rho$ for the tube allowance. Let $K$ be the compact set of pairs $(p,L)$ over the square incidences with at least one lower zero. Choose a cutoff $\chi=1$ on a neighborhood of all square incidences, compactly supported in the region of (1). The next steps use the order of constants in the [material smoothing proof](./R940-smoothing-the-material-test-allows-arbitrary-branching-of-spatial-peak-lines.md).

Fix the short-line tolerance for error less than $\rho d l^2/(100u^2)$ on the selected lines. At a point of $K$ take its one or two zero lines and use the [dual pair construction](./R940-on-a-sphere-the-two-peak-pressures-and-their-mixed-moment-can-vanish-only-with-oriented-cancellation.md), completing a single line by a perpendicular one. Its finite gradient bound fixes an angular tolerance at that pair. There is a neighborhood of $(p,L)$ and a number $\beta>0$ so that **all peak tests with $b_{L'}\le2\beta$ at nearby pairs $(p',L')$** lie in those cones. This follows by closedness and (2) at the central pair, even allowing nearby triples outside the cluster set. Take a finite cover, shrink it with room to spare, and use the least tolerance in cost. This gives a uniform bound $C_1$ for the normalized costs on arbitrary directions for the original construction including the primitive gradients. It works for any fixed smooth attenuation in $[0,1]$ of the chosen square amplitudes. The smallness condition on $h$ can depend on that attenuation and the final spatial partition, as in the cited proof.

For all large $j$ every incidence with a lower test of cost $b_{L_j}\le 2\beta$ is in the smaller cover, decreasing $\beta$ once if necessary by compactness. If $K$ is empty take the cover empty. Multiply square amplitudes by a smooth spatial cutoff in $[0,1]$, one at incidences with a lower test of cost at most $\beta$ and supported on the image only within the cover over $p\mapsto(p,L_j(p))$ at the incidences. This uses compactness, continuity of the fixed fields and the homeomorphism $X$. Average the cutoff over the mirrors. Use an invariant cover by adjoining all translates to begin with. On the retained supports use a smooth spatial partition in the larger cover and the associated frozen dual pairs. The partition is possible by the same homeomorphism, and the primitive correction can be averaged as in the mirror proof. No derivative of a moving singular basis occurs.

For clarity, fix $M$ with $M\beta>C_1+10\rho d$ before choosing the final $j$. Choose $j$ so large that the losses in (1), the normal penalty and the negative allowance of $\chi b_{L_j}$, all multiplied by the needed fixed factors including $M$, cost less than $\rho d l^2/(100u^2)$. Fix the cutoffs and partition for this $j$. Add the pair $V_j,B_j$ at size $h^2 M\min(1,K_1\alpha)$, with the previous strict fields at the delayed weight $\max(0,(K_1\alpha-1)/(K_1-1))$ as in the two-sided test, $K_1>100u^2/l^2$. For the reciprocal displacement add both terms before projecting, using subadditivity of its penalty. On any attenuated lower test the new strict gain dominates arbitrary-direction losses whenever the delayed weight is positive. The same holds on a retained support for a test of cost at least $\beta$. At cost at most $\beta$ the primitive accuracy holds where required. Removed squares help upper tests. Outside the incidence region the additional loss is arbitrarily small. The overlap between $\beta$ and $2\beta$ permits the same estimates on close graphs and sufficiently high tests, using a slightly smaller cutoff threshold for the domination estimate if necessary and doubling $M$ at the outset. Terms differentiating the fixed spatial partition are $o(1)$ in the normalized coefficient. The two-sided estimate and [two passes](./R940-two-passes-in-time-for-local-descent-rules-without-common-frames.md) now give the contradiction.

## Application

Suppose $dX$ has uniformly vanishing mean oscillation on compact subsets near $D$ in smooth charts, with singular values in $[l,u]$ almost everywhere. Use smooth local convolution at scale $\delta\to0$ and a partition of unity, averaged over the mirrors. Then
$$
 \|X_\delta-X\|_\infty=O(\delta),\qquad
 \|D^2X_\delta\|_\infty=o(1/\delta).
$$
The second estimate follows by subtracting the mean of $dX$ on the kernel ball in the derivative convolution, whose kernel has integral zero. Chart and partition derivatives contribute bounded terms. The convolved first derivatives differ uniformly by $o(1)$ from some actual derivative nearby in common coordinates, since all the kernels have density bounded by a fixed multiple of reciprocal ball area and terms from chart changes cost $O(\delta)$. Thus the singular values of each cluster $H$ lie in $[l,u]$ and its range is tangent to the limiting image. Use $P_\delta=H_\delta(H_\delta^*H_\delta)^{-1}, C_\delta=I$. Condition (1) holds. Apply the inequality and strictness clause of the two-sided test to every cluster $H$. All zeros then require $HH^*w=r^2w$. The second condition follows for every cluster value. The first holds provided no cluster at $D_0$ has both speeds $l$, by compactness. Indeed a repeated speed $u$ has no lower zeros and all other allowed speeds either select at most two lines or no lines. This gives a criterion without continuity of $dX$ or of a limiting polar frame.
