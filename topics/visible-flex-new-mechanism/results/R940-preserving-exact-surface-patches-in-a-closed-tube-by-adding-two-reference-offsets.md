# Preserving exact surface patches in a closed tube by adding two reference offsets

**Proved.** Let $S$ be a compact embedded $C^{1,1}$ boundary in $\mathbb R^3$, with outer unit normal $n$ and reach greater than $R+\eta$. Let $R>0$, $0\le\eta/R<\sqrt2-1$. Write
$$
         C_\pm^0(t)=\{p\pm t n(p):p\in S\}.
$$
For compact oriented data $(p,N_p)$ with unit normals, put $C_\pm=\{p\pm RN_p\}$. Assume
$$
 \begin{split}
 &{\rm dist}(C_+,C_-)\ge2R,\\
 &{\rm dist}(c,C_\pm^0(R))\le\eta\qquad(c\in C_\pm).
 \end{split}                                                              \tag{1}
$$
The second line is a one-sided test for each of the two signs. In particular there is no requirement to cover the reference by donor points.

There is a $C^{1,1}$ boundary $M$ through the data with those normals, a graph along the reference normal fibers at heights of absolute value at most $\eta$, with
$$
 \operatorname{reach}(M)\ge R\alpha,\qquad
 \alpha=1+\eta/R-\sqrt{4\eta/R+2(\eta/R)^2}>0 .                             \tag{2}
$$
If the data contain a $C^2$ embedded surface on a working portion and an open collar beyond it, the boundary can be smoothed to $C^2$ keeping the working portion exactly, with arbitrarily small positional error and any strict lower reach bound below (2). These conclusions apply simultaneously to continuous families over a compact time interval as specified in Section 3. No bound on the derivatives of the curvatures of the new patches in terms of the positional tolerance is needed.

## 1. The two mixed tests and the extension

Use the reference signed distance $d_0$, positive outward. It is globally 1-Lipschitz, by the segment crossing argument for points of opposite signs. The reference offsets in the stated tube have signed distance equal to their signed parameter. Therefore
$$
   {\rm dist}(C^0_\pm(R+\eta),C^0_\mp(R))\ge2R+\eta .
$$
By (1), for each of the two orders the distance from a **new** center to the **opposite** reference offset at $R+\eta$ is at least $2R$. Also the two offsets at $R+\eta$ are at distance at least $2(R+\eta)$ from one another. Thus the augmented center sets
$$
                  A_\pm=C_\pm\cup C_\pm^0(R+\eta)
$$
satisfy the full opposite-center test with radius $R$. There is no enlargement of the new normal segments.

For convenience recall the [bounded gradient extension](R940-the-two-signed-center-sets-have-an-optimal-gradient-extension-and-their-second-moments-constrain-every-closed-tube.md). Set
$$
 l(x)=\max\{-R/2,R/2-d_{A_+}(x)^2/(2R)\},\qquad
 u(x)=\min\{R/2,-R/2+d_{A_-}(x)^2/(2R)\}
$$
using ordinary distances here. The opposite test gives $l\le u$ by adding the two squared distances. The function $l+|x|^2/(2R)$ is convex, while $u-|x|^2/(2R)$ is concave. Take the greatest convex minorant of $u+|x|^2/(2R)$ and subtract $|x|^2/(2R)$ to obtain $F$. This gives
$$
          l\le F\le u,\qquad F\in C^{1,1},\qquad {\rm Lip}(\nabla F)\le1/R .
$$
Indeed translating a nearly minimizing convex combination by the two opposite increments passes the upper second difference bound of $u+|x|^2/(2R)$ to its convex minorant. This and convexity give the claimed two Hessian bounds. At the augmented centers $F=\pm R/2$ with zero gradient. At every prescribed point the two supporting quadratics force $F(p)=0$, $\nabla F(p)=N_p$.

## 2. A quantitative regular component

Each reference normal segment $y+s n(y)$, $|s|\le R+\eta$, has at least one zero of $F$ by its opposite end values. A zero is at distance at least $R$ from every center, by the two obstacles. Applying this to the ends of the segment places every such zero in $|s|\le\eta$.

At a zero $x$ on the segment choose the nearer end, at distance $d=R+\eta-|s|\in[R,R+\eta]$. Write $c=\nabla F(x)\cdot n(y)$. For the positive end take $F$ along the segment to that end, and for the negative end take $-F$ along the segment directed toward the negative end. Either resulting function starts at zero with derivative $c$ and ends at $R/2$ with derivative zero. Its derivative at distance $t$ is at most
$$
               \min\{c+t/R,(d-t)/R\}.
$$
Since $|c|\le d/R$, integration gives
$$
          R/2\le d^2/(2R)-(d-Rc)^2/(4R),\qquad
          c\ge d/R-\sqrt{2(d^2/R^2-1)}\ge\alpha .
$$
The last expression before the bound is decreasing in $d/R\ge1$. Every zero crosses in the positive direction, so it is unique on that normal segment.

The chosen zeros form a regular $C^{1,1}$ level in the open reference tube and a continuous graph over $S$. Compactness follows by uniqueness of the fiber zeros and compactness of $S$. No other portion of the zero set outside the tube is needed. The graph bounds the negative side, using the original interior beyond the negative end of the tube. Each donor point has $|d_0(p)|\le\eta$, since $d_0$ at its positive center is at least $R-\eta$, at its negative center at most $-R+\eta$, and each is at distance $R$ from $p$. Thus every donor belongs to this graph and its orientation agrees with the prescribed normal. Taylor's inequality for $F$ at two points of the graph gives
$$
              |N_p\cdot(q-p)|\le |q-p|^2/(2R\alpha).
$$
Comparing squared distances from a point on a normal to any other surface point proves (2) for the entire graph.

## 3. Time and relative smoothing

Assume the reference positions and normals vary continuously on a compact material surface and time interval, the prescribed jet sets vary continuously in Hausdorff distance, and the estimates above are uniform. The augmented compact sets then vary continuously. The upper obstacles converge uniformly under small changes of these sets, since squared distance is truncated at a fixed radius. Taking the convex minorant is nonexpansive in supremum differences. Thus $F$ varies continuously in uniform norm and its gradient does also by the fixed Lipschitz bound and finite differences. The regular graph component varies continuously in local $C^1$ charts by the uniform transverse derivative. In particular the signed distances $d_M$ are continuous in local $C^1$ on a common smaller tube, by uniqueness and continuity of projection, the converging positions and the converging normals.

Suppose now that the data contain a continuous family in $C^2$ of embedded surface charts on a compact working portion and an open collar beyond it, with a common material description of these enlarged pieces. In the graph each chart interior is relatively open by invariance of domain. On a fixed small spatial neighborhood of the working portions the signed distance $d_M$ is $C^2$ and depends continuously in $C^2$ on time. Here are the uniformity details. A small graph near a working point projects diffeomorphically onto its tangent plane, with one local sheet, by the uniform regular level description. The enlarged donor projects onto a smaller disk there by the inverse function theorem. Both graphs on that disk coincide by inclusion and uniqueness. These facts persist in a time neighborhood by the stated continuity. A finite cover gives one positive neighborhood size. Projection of sufficiently close points stays in those enlarged charts. The usual normal coordinate inversion on each chart is $C^1$ in space with continuous time dependence, and $\nabla d_M$ is its projected unit normal, giving the assertion through order two.

Fix a desired radius $r<R\alpha$ and a small $a>0$ such that $R\alpha-a>r$. In $|d_M|<a$ the signed distance has almost everywhere Hessian norm at most $1/(R\alpha-a)$ by the normal tube formula. Use a smooth spatial cutoff $\chi$ equal to zero near the working portion and one outside the regular neighborhood just obtained. It can be chosen continuously in time through every finite spatial derivative by taking a fixed scalar cutoff of ordinary distance to the compact working set and convolving at a sufficiently small fixed spatial scale. Keep a positive neighborhood on each side of the transition. Replace $d_M$ by
$$
                d_M+\chi(d_M*\varphi_\epsilon-d_M)
$$
in a smaller tube, with a standard nonnegative smooth convolution kernel. This is the [relative smoothing construction](R940-relative-signed-distance-smoothing-preserves-an-open-donor-collar-and-the-strict-thickness-of-a-compact-wells-level.md). It is $C^2$ in space and continuous in that topology in moving charts. In the support of $1-\chi$ the original distance was already $C^2$. Everywhere the convolution converges in $C^1$ uniformly in time. The Hessian bound is $1/(R\alpha-a)+o(1)$, since the terms with differentiated cutoffs tend uniformly to zero and the two principal Hessians enter as a convex combination. Thus the resulting nearby zero level is a graph in the old tube, identical to the donor in a neighborhood of the working set. On sufficiently short chords Taylor's inequality gives the strict radius $r$ by the derivative and Hessian estimates. On longer chords it follows by compactness from the strict old margin in (2). All comparisons are uniform over the family.

Finally these closed surfaces admit continuous $C^2$ material registrations. On short time intervals project a starting surface to the nearby graphs along a smooth transverse vector field. These registrations can be adjusted to coincide with the prescribed ones on the working pieces. In a fixed material chart the required corrections on the slightly enlarged donor are $C^2$ close to identity. Extend them by cutting off their displacement in smooth coordinates within that collar, or use short exponential coordinates of a fixed auxiliary smooth metric. The extension remains a diffeomorphism by $C^1$ smallness. Equivalently one can do these local registrations on overlapping time neighborhoods, compose with the inverse at the beginning of a subinterval, and concatenate along a finite subdivision. The smoothness of the induced metric on the unprescribed part and its dependence on time are not asserted beyond what these $C^2$ embeddings give.
