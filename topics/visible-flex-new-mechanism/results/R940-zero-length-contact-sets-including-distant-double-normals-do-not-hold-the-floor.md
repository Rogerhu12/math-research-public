# Zero-length contact sets, including distant double normals, do not hold the floor

**Proved.** Use the same minimizing sequence, joint limiting records and strict initial diameter and displacement margins as in the [isolated focal point theorem](./R940-isolated-focal-points-can-be-released-even-at-the-tube-threshold.md). Write $A$ for the union of both endpoints of all entries of price $a=1$ in **one** limiting record. Include coincident endpoints. This is a compact subset of the $C^{1,1}$ limiting image $S$. Replace the finiteness and no-long-contact hypotheses there by the single condition
$$
                              \mathcal H^1(A)=0
$$
in each limiting record. Retain separation by a quadratic form of the opposite extremal signs at each point of $A$ if $e_*>0$. Then again $e_*=0$.

In particular, under precompactness of the individual parametrizations in $C^1$ and strict observation margins, a positive infimum would require **positive one-dimensional measure** of the contact sites in a single limiting record. Neither the union over times nor the union over all limiting records is used. The contacts may be arbitrarily numerous, and may include two-sided pinches at the actual limiting reach.

## Long chords are antipodal

If $x\ne y$ is tight, orient $n$ so $n\cdot(y-x)>0$. The open ball centered at $o=x+Rn$ with radius $R$ misses $S$ and its boundary contains both endpoints. This follows from the reach of the limiting surface. Put $d=|x-y|\le2R$. For $0<d<2R$ their intrinsic distance in $S$ is at most $2R\arcsin(d/(2R))$ by [short chord comparison](./R940-exact-thick-components-from-finite-chord-and-ball-tests-with-no-distances-to-integrate.md). The same estimate holds on the limit by taking endpoints on the approximants and passing short paths of bounded speed to the limit. Radial projection away from $o$ onto the sphere of radius $R$ does not increase lengths on the exterior, and the spherical distance is exactly that upper bound. Hence the whole minimizing path stays on the sphere. Indeed in an open region of radius greater than $R$ radial projection is strictly length decreasing on a nonconstant path with a uniform excess in radius. The path contains the shorter great arc. Every point of that arc except $x$ supplies a tight chord from $x$ with normal $n$ in the limiting record, by approximating that point on the images of the very same subsequence. This contradicts $\mathcal H^1(A)=0$. Thus $d=2R$, and $u=(y-x)/d$ is a unit normal at both endpoints, by tangency of the ball at $y$ as well.

## Linear tests for releasing the record

Suppose $e_*>0$. For a smooth ambient vector field $V$ define
$$
 \begin{aligned}
       S_V(x,w)&=2w\cdot DV(x)w,\\
       L_V(x,n,u)&=-n\cdot DV(x)n+2u\cdot DV(x)u
                             -R\, n\cdot D^2 V(x)[u,u],\\
       B_V(x,y)&=u\cdot(V(y)-V(x))/d .
 \end{aligned}
$$
On the compact diagonal tight set use **both** normal signs, including their two possible Hessian signs. $L_V$ controls the negative of the first change of the price at such a contact, by expanding the chord formula of the isolated point theorem. On the compact separated tight set the negative of the first change is $B_V$. Indeed at a double normal the unit-normal differential drops out against the chord and differentiating the denominator subtracts twice the relative chord increment.

Seek one field satisfying the following strict inequalities, omitting empty sets:
$$
 \begin{array}{rl}
 -S_V>0 &\text{on every upper test }z=e_*,\\
  S_V>0 &\text{on lower tests }z=-e_*\text{ based in }A,\\
  L_V>0 &\text{on the tight diagonal},\\
  B_V>0 &\text{on the separated tight set}.
 \end{array}                                                         \tag{1}
$$
A solution, multiplied by a sufficiently large constant, gives the ambient correction required before heating. For clarity, the derivative of the nonzero price under $\operatorname{id}+\sigma V$ has a continuous extension to the signed diagonal after orienting the initial numerator positively. On a sequence with $a\to1$ and $d\to0$ this follows by Taylor expansion with remainder $o(d^2)$ for the field. The coefficient of the denominator is $-n\cdot DV n+2u\cdot DV u$ and the extra normalized numerator has coefficient $R n\cdot D^2V[u,u]$. The remainder in $\sigma$ is uniformly $O(\sigma^2)$ at prices above $1/2$, since the subtracted affine Taylor term in the numerator is $O(d^2)$. Thus near all tight chords the first change is strictly negative, uniformly in a neighborhood of the record, whether or not $V$ is affine. Both endpoints of a near-tight chord have the required lower-sign neighborhood by compactness. All these differential bounds are linear in $V$ and so pass to the finite continuous mixtures in that proof, with the same choices of constants after scaling. Its switch grid protects **both** endpoints of every near-tight chord, which suffices for separated ones since only the points and normals enter the price. Therefore the entire uniform decrease argument there applies if (1) holds at each limiting record.

## Excluding a dual measure on a thin set

If (1) fails, separate the linear space of four outputs on the compact test sets from the open cone of strictly positive functions by Hahn–Banach. The positive functional is represented by finite positive measures $P,Q,F,D$ on the four sets in order, not all zero. For every smooth field,
$$
       -\int S_V\,dP +\int S_V\,dQ+\int L_V\,dF+\int B_V\,dD=0 .       \tag{2}
$$
All except $P$ are based on $A$.

Fix a unit vector $e$. The projection $K=e\cdot A$ has Lebesgue measure zero. For almost every $e$,
$$
         P\{(x,w):x\notin A,\ e\cdot x\in K\}=0 .                    \tag{3}
$$
Indeed for each fixed $x$ off $A$ cover $A$ by balls of total radii arbitrarily small with centers in $A$. Directions producing a match lie in a union of spherical strips of total area at most a constant times the sum of radii divided by $\operatorname{dist}(x,A)$. Apply Fubini to the closed projection condition restricted off $A$.

Choose smooth functions $f_j$ on the line with $0\le f_j'\le1$, derivative identically one near $K$, derivative zero outside its $1/j$-neighborhood and $\|f_j\|_\infty\to0$. They are primitives of smooth cutoffs. Let $\rho$ be a smooth function constant locally near each point of $A$, with the constants allowed to differ. For a constant vector $v$, apply (2) to
$$
                    V_j(x)=v\rho(x)f_j(e\cdot x).
$$
On $A$, $DV_j=\rho v\otimes e$ and $D^2 V_j=0$ exactly. On the complement the upper term tends to zero in integral by (3) and bounded convergence. The separated chord term tends to zero by $d=2R$. Consequently
$$
 -2\int_{x\in A}\rho\,w\otimes w\,dP
 +2\int\rho\,w\otimes w\,dQ
 +\int\rho\,(2u\otimes u-n\otimes n)\,dF=0 .                           \tag{4}
$$
Indeed the contraction with $v\otimes e$ vanishes for every $v$ and almost every $e$. The matrix does not depend on $e$.

Such $\rho$ restricted to $A$ are dense among its continuous functions. Slice space by a sufficiently fine rectangular grid avoiding $A$ on its grid planes, possible since each coordinate projection is null. The finitely many occupied compact pieces have positive separation, permitting arbitrary piecewise constants by smooth cutoffs. Thus (4) is an equality of matrix measures on $A$.

Contract with the continuous normal projector on $S$. Both $w$ and $u$ on the diagonal are tangent. Hence $F=0$. The two remaining matrix measures in (4) now coincide. They both vanish by the separation hypothesis. In detail, at each site extend the separating form constantly to a small spatial neighborhood where it still has the required strict signs on all the tests based in $A$, by compactness. Use a finite cover and continuous partition of unity on $A$. Pairing the resulting matrix field with (4) forces $Q=0$ and $P\{x\in A\}=0$.

## Removing the separated forces

It remains to justify why positive upper stress based **off** $A$ cannot balance a distant contact. The measure of chord forces
$$
             \int V\cdot d\lambda=\int B_V\,dD
$$
is finite, supported on $A$ and normal to $S$ because both ends of every chord in $D$ are normal ends. Test against any smooth field $W$ on a ball containing the images. Let $\Pi$ be the normal projector of $S$, extended Lipschitzly to a smaller tube by nearest projection. This regularity follows from $C^{1,1}$ and positive reach. Choose smooth cutoffs $\chi_j$ equal to one on $A$, between zero and one, supported in its $1/j$-neighborhood, with derivative at most $Cj$ (mollify neighborhoods on scale $1/(5j)$). Approximate $\Pi$ there by smooth matrix fields $\Pi_j$ with uniformly bounded first derivative and error at most $j^{-2}$ by convolution. Use $V=\chi_j\Pi_j W$ in (2), extended by zero.

The integral of $S_V$ against $P$ tends to zero. Terms without a cutoff derivative have bounded size and shrinking support of mass tending to zero. In the remaining term $w\cdot\Pi_j W$ is $O(j^{-2})$ by tangency, so its product with a cutoff derivative is $O(j^{-1})$. On the other hand $\int V\cdot d\lambda$ tends to $\int W\cdot d\lambda$ since $\Pi\lambda=\lambda$. Thus $\lambda=0$. Testing with $W(x)=x$ gives $\int 1\,dD=0$. Then (2) tested with the same field gives $P=0$. This contradicts separation and proves (1), hence the theorem.

The argument uses the null length to localize first derivatives without any Hessian cost on the contact set. No estimate of the actual contact length along minimizing sequences, or of the endpoint margins there, has been assumed proved for the starting movie.
