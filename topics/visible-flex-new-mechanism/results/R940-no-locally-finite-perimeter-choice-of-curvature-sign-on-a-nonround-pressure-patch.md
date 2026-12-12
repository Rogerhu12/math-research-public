# No locally finite perimeter choice of curvature sign on a nonround pressure patch

**Proved.** On the [selected sphere](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) let $E$ be a measurable set of locally finite perimeter in an open chart. If $S=dX^{-1}dN$ has eigenvalue $\sigma k$ a.e. on $E$ for one fixed $\sigma=\pm1$, then
$$
                          S=\sigma kI\quad\text{a.e. on }E .        \tag{1}
$$
In particular if on a connected open patch **any** measurable selection of the signed extreme has locally bounded variation, the entire patch lies on one radius $R$ sphere. This includes regions where both choices are allowed on a positive-area set. It does not require an open single-sign subpatch, regular interfaces, a curvature gap or any lower bound on pressure density.

The key is to produce a positive-length projection of actual double-contact centers from a finite-perimeter set, even when the set has empty interior. We give the slicing argument directly.

## A planar lemma for a rank-deficient map on a measurable set

Let $C$ be Lipschitz from a plane chart into $\mathbb R^3$, with $\operatorname{rank}DC\le1$ a.e. on a set $E$ of locally finite perimeter. Assume $\operatorname{rank} DC=1$ on a positive-area subset of $E$. Then there is an arbitrarily small closed rectangle $Q$ inside the chart such that the set of values of $C$ attained **at least twice** on $Q$ has a linear projection of positive length.

Choose a density point of $E$ at which $C$ is differentiable of rank one. Choose one component $F$ with nonzero derivative. After a planar rotation, translation and subtraction of $F(0)$ from this component, $F(x,y)=a x+o(|(x,y)|)$, $a>0$. On $Q=[-r,r]^2$ for small $r$ the left and right sides are strictly on opposite sides of every level in $J=[-ar/2,ar/2]$. Also $|Q\setminus E|=o(r^2)$.

Take smooth $0\le u_j\le1$ tending to $1_E$ in $L^1(Q)$ with $\sup_j\int_Q|Du_j|<\infty$, by mollifying on a larger chart. Indeed the distributional derivative is a locally finite measure, so convolution gives this bound. Approximate $C$ by continuous piecewise affine $C_j$ on finite triangulations of $Q$, uniformly and strongly in $W^{1,1}$ with uniformly bounded Lipschitz constants. For instance mollify first and use successively fine regular square meshes with diagonals for each smoothing. Take $F_j$ the associated scalar component. For all large $j$, all levels $t\in J$ except the finitely many vertex values have a polygonal arc crossing from top to bottom in $\{F_j=t\}$. The crossings on the upper side are odd in number, since the two corners have opposite signs relative to the level. No endpoint is on the left or right, and interior segments join in pairs.

Use length on the full polygonal level, and $\tau$ a unit tangent on each line segment. Uniformly in $j$,
$$
 \begin{split}
 \int_J\!\int_{\{F_j=t\}\cap Q}(1-u_j)\,d\ell\,dt
      &\le C_0 |Q\setminus E|+o_j(1),\\
 \int_J\!\int_{\{F_j=t\}\cap Q}|Du_j|\,d\ell\,dt
      &\le C_Q,\\
 \int_J\!\int_{\{F_j=t\}\cap Q}u_j |D_\tau C_j|\,d\ell\,dt
      &\longrightarrow0.                                          \tag{2}
 \end{split}
$$
The first two follow by integrating in parallel lines on each triangle, with factor $|DF_j|$. In the last the vector $|DF_j|D_\tau C_j$ consists up to common sign of the two-row minors with the row of $F_j$. Their norms converge in $L^1$ by the derivative bounds and strong convergence. They vanish a.e. on $E$ in the limit by the rank condition, which proves the last assertion. Constant triangles contribute nothing.

Fix $r$ small enough that the first integral is less than $r|J|/32$ for large $j$. For each such $j$ a set of levels of length at least $|J|/2$ has the first inner integral below $r/4$, the second bounded by a fixed $M<\infty$ and the last at most $\delta_j\to0$. Use Markov's inequality with $M$ sufficiently large and, for example, the square root of the third integral plus $1/j$ as $\delta_j$. The limsup of these sets has length at least $|J|/2$.

On a crossing arc for one of these levels the portion with $u_j\le1/2$ has length at most $r/2$. Among the components where $u_j>1/4$, at most $2+4M$ contain points with $u_j>1/2$, by variation along the arc. Their vertical projections together have length at least $3r/2$, since the whole crossing covers $[-r,r]$. Thus a single component contains two points whose vertical separation is at least $r/(2+4M)$. Their $C_j$ values differ by at most $4\delta_j$ by integrating along this component. For every level in the limsup take a convergent subsequence of both points. They stay distinct and have equal $C$ value, with component $t$ in the chosen translated coordinates. This proves the planar lemma.

## Application to the two offset maps

Set $C=X-\sigma RN$ in a small material chart with image diameter below $2R$. Then $DC=dX(I-\sigma RS)$ has rank at most one a.e. on $E$. If the rank were one on positive area, the lemma would give a positive-length projection of the set of centers of actual balls tangent at distinct points on this graph. Both points are contacts by the reach inequality, and their distance is less than $2R$. This contradicts the [zero-length center theorem](./R940-all-short-contact-centers-of-the-pressure-peak-have-zero-length.md). Therefore $DC=0$ a.e. on $E$, proving (1) by immersion.

For a binary selector of locally bounded variation the two sign sets have locally finite perimeter. Apply (1) to both. Now $dN=s k\,dX$ a.e. for a binary sign $s$. Commuting weak derivatives componentwise gives
$$
                  X_2\,\partial_1 s-X_1\,\partial_2 s=0
$$
with $X_i$ the tangent vectors. The Lipschitz tangent left inverse forces both derivatives to vanish. Hence $s$ is constant by connectedness, and $N-skX$ is constant. This proves the claimed roundness. In particular on a nonround disk the trace of $S$ cannot stay separated from zero in absolute value while being of bounded variation. Indeed where the trace is nonzero its sign selects the signed extreme, and a Lipschitz truncation would give the forbidden selector.