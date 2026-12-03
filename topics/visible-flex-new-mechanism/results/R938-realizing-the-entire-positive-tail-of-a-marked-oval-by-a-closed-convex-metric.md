# A convergent convex realization of the entire positive tail and its test against a registered physical rim

Let a genuine incoming band supply a marked space curve $q(u)$ and its oriented material frame $e,T,N=T\times e$ at its final latitude, $u\in\mathbb R/(2\pi\mathbb Z)$. The remaining fixed metric is $ds^2+p(s)^2du^2$ on a disk, with $s=0$ the latitude and $s=S$ its regular pole. Write $b=p(0)>0,\ a=p'(0)$. Assume $p\in C^2,\ p>0$ on $[0,S)$, $p(S)=0,\ p'(S)=-1,\ |p'|\le1,\ p''\le0$, with genuine positive Gaussian curvature on an open subset of the disk. Assume the incoming traces satisfy
$$
 q_u=be,\quad e_u=-aT+LN,\quad L=b\ell>0.
$$
For comparison choose a point $P$ and put $W=q-P,\ R=|W|$. Require the ruled disk $P+rW(u),\ 0\le r\le1$, to be an embedded part of the boundary of a convex cone with $P$ as its only vertex. Set
$$
 S_-=\frac{-W+(W\cdot e)e}{|-W+(W\cdot e)e|}.
$$
For the explicit mesh construction assume the following *strict* whole-rim inequalities:
$$
 |R'|<b,\qquad \Omega=\int_0^{2\pi}\frac{\sqrt{b^2-(R')^2}}{R}\,du<2\pi,\qquad
 \sigma(u)=(-aT+LN)\cdot S_- -a>0.                                  \tag{1}
$$
For the physical comparison also assume $N\cdot(P-q)>0$, so a locally convex positive upper cap with the given first jet meets the comparison cone at a convex edge. These are tests on the last actual outlet and the remaining material. A fit on a mixed-curvature surface need not supply an isometric incoming band, nor are (1) automatic at an arbitrary new exit.

The following construction realizes a unique **marked convex boundary** with the entire prescribed disk as one of its metric patches. The realization depends on the comparison cone through the one function $R$. Its realized rim can differ from the input space curve. The marked Euclidean distances, orientation, and regularity tests below determine when its upper patch actually gives a regular locally convex continuation of the incoming band.

## An explicit sequence of closed convex metrics

In the coordinates $(r,u)$ the comparison patch has first form
$$
 R^2 dr^2+r(R^2)'dr\,du+r^2 b^2du^2.                                 \tag{2}
$$
The two coefficients of the cross term each contribute $r(R^2)'/2$. The unit-direction curve $W/R$ has speed $\sqrt{b^2-(R')^2}/R$; thus $\Omega$ is the cone's developed angle. The boundary arclength of (2) is exactly $b\,du$. The sum of the two inward geodesic curvatures at the seam is $\sigma/b$: the upper meridian conormal is $T$, and the lower conormal is $S_-$. This gives an intrinsic interpretation of the last strict inequality without using a yet unknown upper embedding.

Take $N\ge3$ angular sectors of width $d=2\pi/N$, $u_i=id$, and any partition $0=s_0<\cdots<s_m=S$ whose mesh tends to zero. Set
$$
 p_j=p(s_j),\quad b_j=2p_j\sin(d/2),\quad
 h_j=s_{j+1}-s_j,\quad \nu_j=(p_{j+1}-p_j)/h_j.
$$
At each upper latitude use a regular $N$-gon of radius $p_j$. Join consecutive corresponding polygon edges by isosceles trapezoids of side length $h_j$; the polar row consists of triangles. This is an intrinsic metric specification. Its upper model can also be drawn using $N$-gons in parallel planes with successive separations $h_j\sqrt{1-\nu_j^2}$. On the lower disk use one triangle per angular sector with sides $R_i,R_{i+1},b_0$, where $R_i=R(u_i)$; all apex corners are identified. Glue the two polygons in their true label order. Uniform strictness of $|R'|<b$ and $\min R>0$ gives the strict triangle inequalities for all sufficiently fine angular meshes.

The angle defect of an interior upper latitude vertex is exactly
$$
 2\big[\arcsin(\nu_{j-1}\sin(d/2))-\arcsin(\nu_j\sin(d/2))\big]\ge0.
$$
Indeed the cosine of the lower angle of trapezoid $j$ is $-\nu_j\sin(d/2)$, and $p$ is concave. The polar defect is $2\pi-2N\arcsin(-\nu_{m-1}\sin(d/2))\ge0$. The comparison vertex's triangle angle is
$$
 2\arcsin\sqrt{\frac{b_0^2-(R_{i+1}-R_i)^2}{4R_iR_{i+1}}}.
$$
Their sum tends to $\Omega$, hence that vertex has positive defect for all sufficiently fine meshes.

At seam vertex $i$ the cosine of each lower triangle angle is
$$
 c_\pm=\frac{R_i^2+b_0^2-R_{i\pm1}^2}{2R_i b_0}.
$$
Put $H=R^2$. Uniform Taylor expansion gives
$$
 c_\pm=\mp\frac{H'}{2Rb}
       +d\frac{b^2-H''/2}{2Rb}+o(d).
$$
The strict derivative condition in (1) keeps both cosines uniformly inside $(-1,1)$. Consequently the lower signed boundary turning divided by $d$ converges uniformly to
$$
 \frac{\pi-\arccos c_+-\arccos c_-}{d}
 \ \longrightarrow\
 \frac{b^2-H''/2}{Rb\sqrt{1-(R'/b)^2}}
 =(-aT+LN)\cdot S_- .
$$
Here $H''/2=b^2+W\cdot q_{uu}$. The upper boundary contribution is $2\arcsin(-\nu_0\sin(d/2))/d\to-a$. By (1) every seam defect is strictly positive on all sufficiently fine joint meshes. The lower interior is flat. Thus each such *closed* polyhedral sphere has an intrinsic convex polyhedral metric. Alexandrov's theorem gives a convex polyhedron realizing it; the constructive theorem of Bobenko and Izmestiev applies to the polyhedral metric as a whole. The trapezoids and lower triangles specify intrinsic distances. A construction must recover the images of the prescribed material points even when the facets of the realized convex body differ from that chosen subdivision. [Bobenko and Izmestiev, Theorems 1.1 and 4.1](https://doi.org/10.5802/aif.2358)

## Marked continuum limit

Use linear interpolation on every angular edge between its two radial unit vectors, denoted $A_d(u)$. Then $|A_d|\to1,\ |A_d'|=2\sin(d/2)/d\to1,\ |A_d\cdot A_d'|\le \sin(d/2)$. With $p_h$ the piecewise linear meridian interpolation, the polygonal upper model is $(p_h A_d,z_h)$, $z_h'=\sqrt{1-\nu_j^2}$. Its $ss$ entry is $1-\nu_j^2(1-|A_d|^2)$; the other two entries are $p_h\nu_jA_d\cdot A_d'$ and $p_h^2|A_d'|^2$. The ratio $p_h/p\to1$ uniformly, including the last open cells: near the pole $p(s)\ge(S-s)/2$ and $|p_h-p|\le(S-s)\sup|p_h'-p'|$. Away from the pole $p$ is bounded below. The relative upper metrics converge uniformly in the meridian orthonormal frame.

Develop a lower triangular sector into the plane with boundary endpoints of lengths $R_i,R_{i+1}$ and edge length $b_0$. Write $Z_d$ for the linear interpolation of those endpoints and $y=(u-u_i)/d$. The position in this developed sector is $r Z_d$, with
$$
 |Z_d'|=b_0/d,\qquad
 |Z_d|^2=(1-y)R_i^2+yR_{i+1}^2-y(1-y)b_0^2.
$$
Thus $|Z_d|^2\to R^2$ and its $u$-derivative tends uniformly one-sided on cells to $(R^2)'$. In the scaled coordinate frame $(\partial_r,r^{-1}\partial_u)$ the lower Gram matrices converge uniformly to (2). Its uniform positivity follows from (1). These bounds are valid to the punctured tip, and comparison of lengths extends over the single completed vertex. They give distortion factors $1+o(1)$ for the glued marked length metrics, including paths crossing the seam.

Alexandrov's compactness, intrinsic metric convergence, and realization theorems now yield a convex realization of the limiting metric. A planar doubled convex set cannot occur: its flat open sheets form a dense open set, whereas the prescribed metric has an open set of genuinely positive Gaussian curvature. The limit body therefore has interior. More explicitly, translate the polyhedra to keep a marked point at the origin and use their bounded diameters to extract a Hausdorff-convergent subsequence. Marked realization maps have a common modulus of continuity by the length comparison and the Euclidean chord bound. For nondegenerate limiting bodies, intrinsic distances between convergent boundary points converge. This identifies subsequential maps with marked isometries onto the entire limiting boundary. The degenerate alternative has the intrinsic limit of a doubled planar convex set and was excluded above. Closed convex rigidity with the **prescribed** marking makes any two such limits congruent by an element of $O(3)$ and a translation. In particular the Euclidean two-point distance functions on the *marked rim* converge uniformly along the entire refining sequence. This argument supplies no numerical modulus for a prescribed finite mesh. [Alexandrov, *Intrinsic Geometry of Convex Surfaces*, Chapters III and VII](https://www.routledge.com/link/link/p/book/9780415298025) · [Pogorelov, *The rigidity of convex surfaces*](https://www.mathnet.ru/eng/tm1069)

## What the realized disk must match

Call the marked realization $Y$, its apex $O$, and its rim $\widetilde q(u)$. A useful one-sided necessary test is
$$
              |\widetilde q(u)-O|\le R(u).
$$
The model radial segment in (2) has length $R(u)$; its image is a curve of that length. Equality for every $u$ is equivalent to all those images being straight radial segments, by equality in the Euclidean chord inequality. If a physical locally convex cap matches the given outward band and the above convex edge condition, joining it to the **original** cone gives a closed locally convex sphere. Its strictly convex point, completeness and local convexity give an embedded closed convex realization. Prescribed-isometry rigidity identifies it with $Y$. In particular its radial deficit is zero and all marked rim distances match. A positive supremum of the deficit rules that case out. Equality of the radial lengths alone leaves the shape of the spherical link undetermined. [The closed convex comparison and its orientation](R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md)

To test the entire physical rim it suffices to compare its Euclidean squared-distance functions to $k+1\le4$ material anchor points spanning the affine hull of $q$, together with their mutually corresponding distances. Indeed these distances first align the anchors by a rigid motion. Subtracting the squared distances to one fixed anchor then determines the orthogonal projection onto their affine hull. One of the unsquared distances forces the orthogonal complement to have zero length since the target point is already in the hull. This proves marked whole-rim congruence even for a planar input. These are functions on the entire circle. An isolated set of mesh samples does not establish the continuum equality.

Suppose the realized upper patch is a regular $C^2$ isometric immersion up to the rim and across the pole, and align its rim with $q(u)$. Check the orientation after alignment: with $\widetilde T$ pointing into the disk and $\widetilde N=\widetilde T\times e$, require $e_u\cdot\widetilde N>0$ at one label. Its magnitude is $\sqrt{|e_u|^2-a^2}=L>0$, so its sign is constant. In the plane perpendicular to $e$ the relations
$$
 e_u\cdot\widetilde T=-a,\qquad e_u\cdot(\widetilde T\times e)=L
$$
determine $\widetilde T=T$ and $\widetilde N=N$ uniquely. Equality as functions on the whole rim and differentiation in $u$ now give equality of $X_u,X_s,X_{uu},X_{su}$, and match $m$ by $T_u=a e+bmN$. The Gauss equation recovers $n=(K+m^2)/\ell$ from the same $K=-p''/p$ and $\ell>0$, hence $X_{ss}=nN$ also matches. The incoming and upper maps therefore meet through their full $C^2$ jet. With a locally convex upper patch these are necessary and sufficient matching conditions in the indicated comparison class; a global normal tube for the resulting mixed surface, and quantitative $D$ and displacement, still have to be checked separately.

For the specific true outlet of the [registered negative oval shoulder](R938-a-fixed-true-negative-oval-outlet-and-the-complete-reset-angular-window.md), take $P=(0,0,-1)$. The established estimates give $1.08<R<1.9,\ 1\le b<1.000001,\ L>.028,\ |a|<.000011,\ N\cdot(P-q)>.27$. The known embedded pointed convex comparison and $N\cdot(P-q)>0$ imply $|R'|<b$; also $\Omega\le2\pi b/1.08<2\pi$. Around the whole rim,
$$
 \frac{\sigma}{b}\ \ge\
 \frac{.028(.27/1.9)-2(.000011)}{1.000001}>.0039 .
$$
Thus its unchanged nonnegative tail genuinely has the marked abstract convex realization constructed here. The [fixed-tail exclusion](R938-the-fixed-true-oval-outlet-forces-global-convex-cap-symmetry-and-rules-out-the-unchanged-positive-tail.md) shows that this realization cannot simultaneously have the regularity, marked physical rim and positive orientation needed to close that particular band. For a changed mixed-curvature input the construction starts only **after the last negative layer**, using its own full physical rim, its own $p$, and tests (1). The finitely many meridian controls in a fit do not by themselves establish the functional anchor equalities.

## References

- A. I. Bobenko and I. Izmestiev, *Alexandrov’s theorem, weighted Delaunay triangulations, and mixed volumes*, Annales de l’Institut Fourier 58:2 (2008), 447–505, Theorems 1.1 and 4.1; [author-hosted full text](https://page.math.tu-berlin.de/~bobenko/papers/2008_Bob_Izm_p.pdf). Flat vertices of a chosen development are ordinary marked points, not extra positive cone singularities.
- A. D. Alexandrov, *Intrinsic Geometry of Convex Surfaces*, original 1948, English translation 2006, Chapters III and VII.
- A. V. Pogorelov, *The rigidity of convex surfaces*, 1949, [original record](https://www.mathnet.ru/eng/tm1069).
