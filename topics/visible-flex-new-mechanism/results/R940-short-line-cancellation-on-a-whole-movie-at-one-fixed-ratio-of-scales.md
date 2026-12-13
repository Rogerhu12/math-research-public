# Short-line cancellation on a whole movie with a fixed ratio of scales

**Proved.** The following selection lemma permits a normal correction at scale $h$ to have uniformly small fluctuating metric averages on **all** short straight tests, including tests in a continuum of directions. The averaging length is $Lh$ with $L$ independent of $h$ and of the number of time subdivisions. This independence is useful when stretch directions have only a common modulus of continuity.

Fix a bounded ball in three-space and a finite orthogonal group $G$. Write $t$ for a parameter in a compact interval. At each $0<h<1$ suppose there is a finite array of independent random variables with spatial sites $z_k$, organized in independent identical copies indexed by a time label $a$. We only require the following locality, boundedness and continuity properties.

* At a spatial point $z$ a basic random field in the variables of one label, or two adjacent labels, depends only on variables whose sites lie within distance $Dh$ of one of $gz$, $g\in G$. Here $D$ is fixed. Only finitely many variables are needed on the ball.
* The fields are centered, bounded by $M$, and Lipschitz in space with constant $M/h$, for all outcomes and $t$. Use a fixed finite list of scalar fields for a single label and a fixed finite list for a pair of adjacent labels. The same rules apply to all labels. At fixed $h$ the dependence on $t$ is continuous uniformly on the ball and over outcomes. The list size is independent of $h$.
* Outside the ball extend the fields by zero, retaining these bounds. The random variables may take values in arbitrary finite sets.

Given $\epsilon>0$, one may fix an arbitrarily large $L$ depending just on $D,M,G$, the list sizes and $\epsilon$. For every sufficiently small $h$, take a sufficiently fine finite partition of the time interval, with one independent label per vertex. On each time cell the fields of its two endpoint labels and their pair can simultaneously be made to satisfy
$$
        \left|\frac1{Lh}\int_0^{Lh} E_t(z+s u)\,ds\right|
                         \le\epsilon,\qquad z\in\mathbb R^3,\ |u|=1 .    \tag{1}
$$
One choice of all variables works throughout the movie. No bound on the number of time cells or on their aspect ratios is imposed. If the rule does not depend on time the analogous assertion for just one label holds. A time-dependent linear combination of these fields, with uniformly bounded scalar multipliers, immediately inherits the estimate with the sum of the multiplier bounds as factor.

## The separated test estimate

It suffices to prove this for $M\ge1$ and $0<\epsilon<1$. Work at one fixed time, line segment and field. Take $L$ to be a large integer. Split the segment into $L$ portions of length $h$. Each normalized portion average is centered and bounded by $M$. Two collections of portions are independent if their variable sets are disjoint. Join two portions when the spatial neighborhoods specifying their variables could meet. For each pair of group elements this requires one transformed segment of length $h$ to come within $2Dh$ of the other. As the portions on either transformed line are consecutive, each portion meets at most a constant number of candidates per group pair, bounded by $4D+6$ after rounding up. Thus the degree is bounded independently of $L,h$ and of the segment. Greedy coloring gives at most a fixed $q$ colors, with independence within each color.

For independent mean-zero variables $Z_i\in[-M,M]$, convexity gives $\mathbb E\exp(\gamma Z_i)\le\cosh(\gamma M)\le\exp(\gamma^2M^2/2)$. Multiply, use the exponential Markov bound and optimize $\gamma$ for both signs. If the complete normalized average exceeds $\epsilon/2$ in absolute value, one color sum exceeds $\epsilon L/(2q)$ in absolute value. Using at most $L$ terms per color gives the failure probability bound
$$
                   p\le 2q\,\exp(-\epsilon^2 L/(8q^2 M^2)).            \tag{2}
$$
This uses the spatial locality of the actual random variables. Independence of different averaged lines is not assumed.

## All positions, directions and adjacent times

Take a fixed mesh of start points of covering radius $\epsilon h/(16M)$ on a ball enlarged by two, and a separated net of unit directions of covering radius $\epsilon/(16 M L)$. We may suppose $Lh<1$. The Lipschitz estimate bounds the loss from replacing an arbitrary test by this net by $\epsilon/8$. At each time cell use its left endpoint as representative. Take the partition so fine that passing to any other time in the cell costs at most $\epsilon/4$ in sup norm over all the single and paired rules. This can be done before any choices of variables, since the rules are independent of the number of identical labels. On each time cell use as bad events the violations of the $\epsilon/2$ bound at its representative time on the finite net.

Connect events when they can use a common variable. For one event there are at most three relevant cell indices. Spatially the possible start points of a dependent event lie within $(2L+2D)h$ of a group image of the given start point. The packing estimate for the spatial mesh is $O((1+L)^3)$ and that for the direction net is $O((1+L)^2)$. Hence the degree is bounded by $d=C(1+L)^5$ rounded up, with $C$ independent of $h$ and of all time subdivisions. The graph gives independence from any collection of nonneighbors. For large $L$, (2) is below $1/[4(d+1)]$.

For completeness let $x=1/(2(d+1))$. Then $p\le x(1-x)^d$ since $(1-x)^d\ge1-dx$. Each bad event conditional on avoiding any set of other events has probability at most $x$. Induct on the size of the conditioning set, first conditioning on the nonneighbors by independence. The additional conditioning on at most $d$ neighbors divides the bound by at most $(1-x)^{-d}$ by the induction hypothesis and the product formula. Positivity of each required conditioning probability follows from the same product formula at the previous stage. Success on the finite list thus has positive probability. With the net and time errors this proves (1). When the random variables are finitely supported this also gives finite exhaustive selection on the representative tests with a strict margin, using the extra slack in the tolerances. No feasible speed estimate for exhaustive selection is claimed.

The conclusion controls moments on lines, not pointwise maxima. Its intended use is to remove the oscillatory part of a metric perturbation by a tangential primitive of length $Lh$ with small endpoint average and with derivatives controlled independently of higher spatial derivatives of the original poses.
