# Six alternating signs force a nonzero cubic at both actual cap poles

Use any regular solution or joint limit of the [two actual normal-region branches](R634-what-can-degenerate-on-the-actual-normal-domain-branches.md) at a sufficiently close fixed positive cut with $0<\lambda\le1$. Let $p$ be the corresponding axial pole on the sphere, $z=p\cdot n$ and $u=w_r$ in outward geodesic radius $r$, with $g=dr^2+w^2 d\theta^2$. Both signs reverse on the north from the original convention. The first nonconstant homogeneous term of $z-u$ at the pole is a nonzero harmonic cubic. In particular the traceless shape has a nonzero linear part. On any closed parameter interval bounded away from $\lambda=0$ the magnitude of this coefficient in material geodesic normal coordinates is bounded away from zero, without an assumed upper bound on the rim curvatures.

## Two solutions of the same equation

In joint flat disk coordinates both $u(x)$ and $z(n)$ solve
$$
 \mathscr L h=\operatorname{div}(c^{-1}\nabla h)+c^{-1}|dn|^2h=0,\qquad c=\sqrt{K(x)} .
$$
For $z$ this is the spherical equation of the compactness theorem. For $u$, $\nabla_g u=-K w\partial_r$ and
$$
 \nabla_g^2 u=-Ku g+d\log K\otimes du .
$$
Compose with $x$, use $\operatorname{tr}\nabla dx=-dx(\nabla\log c)$ and $|dn|^2=K|dx|^2$. The logarithmic derivative terms cancel exactly. These identities also hold through the limiting edge.

The difference $h=z-u$ has value and first derivatives zero at the pole. It is nonzero by the [six true crossings](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md). On the boundary there are exactly six alternating open intervals of strict sign, even in a joint limit. Multiplication by $\lambda>0$ preserves the crossings, and pullback by a nondecreasing degree-one boundary lift leaves each strict sign arc connected and nonempty.

In regular material conformal coordinates the coefficients are analytic near the pole by positive-disk interior elliptic regularity as in [the polar adjoint computation](R526-radial-metric-controls-detect-the-complete-even-polar-adjoint-modulo-axial-translation.md), taking a local origin on the spatial axis displaced from the pole for nonzero support. Unique continuation and analyticity give finite vanishing order $m$. The principal part at the center is isotropic since the shape there is scalar by threefold symmetry. Thus the first nonzero term is harmonic, a multiple of $\Re \xi^m$, $m=3j$, $j\ge1$, in complex coordinates with first mirror real.

## Counting sign components all the way to the rim

Take $2m$ short radial segments from the center in the alternating signs of this harmonic, one in each local sector. Work on the joint disk, transferring these segments by the interior diffeomorphism. For any segment let $B$ be the connected open sign component containing its punctured part.

Any sign component meeting at most one mirror ray lies in a sector of width at most $2\pi/3$. Its image by $n$ lies in the corresponding closed spherical sector by equivariance of the normalized diffeomorphic approximations. There is a positive solution $\phi=b\cdot n$ on the entire closure of that sector. Use the horizontal bisector plus a sufficiently small positive multiple of $p$, since the angular width is less than $\pi$ and the antipode of $p$ is excluded by a positive margin. The maximum principle for $h/\phi$ forces the closure of such a component to reach a rim point of its own strict sign.

The component $B$ cannot meet two different mirror rays. Otherwise join two consecutive rays by a simple path in $B$ inside their closed sector meeting its sides only at the endpoints. Indeed on a path to another ray take the portion from the last visit to the initial ray to the first encounter with a different ray, and simplify within the open component. By reflection this extends to a simple closed curve winding once about the pole inside $B$, since each successive reflected component meets the old one on the mirror. An opposite-sign component $B'$ of a neighboring central segment is trapped inside this curve. It cannot meet two rays itself, for then a second simple winding curve in $B'$ would separate points of $B$ near the center from the first curve, contradicting connectedness. Thus $B'$ meets at most one ray and must reach the rim, impossible. This proves the assertion for $B$, so every central segment has a sign component reaching the rim at strict sign.

Finally two segments of the same sign cannot belong to one component. Otherwise a simple joining arc within that component together with the two radial portions back to the pole makes a simple closed curve, after trimming at its last and first encounters with the two segments. In both angular intervals between those segments there are opposite-sign segments, so one is trapped and cannot reach the rim. This proves the claimed distinction. Different components cannot reach the same connected strict sign interval on the rim by continuity. Consequently $2m\le6$ and $m=3$.

## Shape derivative

At the pole in material geodesic normal coordinates $S=c(0)I$. Since $p=n(0)$ and $dn=-L S$ in these coordinates, the horizontal part of $n$ starts with a scaled orthogonal linear map. Its quadratic term would vanish if $\nabla S=0$, by parallelism and vanishing material connection coefficients there. Then $p\cdot n=\sqrt{1-|n_{\rm hor}|^2}$ would have zero cubic as does the smooth radial $u$, impossible. The trace derivative vanishes by rotation symmetry. This proves the assertion on the traceless part. The order and nonvanishing are unaffected by a regular conformal change of material chart. The proof applies also with smooth radial changes away from the center preserving the hypotheses. On the fixed disk a sequence along the branches with coefficient tending to zero and $\lambda$ bounded away from zero would admit a smooth joint limit with the same rim sign property and an interior material diffeomorphism. Smooth convergence in the material chart near the center contradicts the result just proved.
