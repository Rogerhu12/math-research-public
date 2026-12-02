# A closed Whitney skin through an oriented ribbon and its whole-surface diameter and reach

An oriented compact ribbon supplies inward ball centers \(c=p-rn_p\) on its entire two-dimensional parameter domain. This note constructs a single compact implicit body directly from these centers. Its diameter attains the inward rolling-ball lower bound. For finitely many centers, filtering one Delaunay triangulation twice gives the whole-surface reach of the symmetric skin, including the necks between samples. The construction also works for all the centers of the continuous ribbon. Passing a numerical estimate from finite sites to that limit is a separate step.

## Construction and prescribed jets

Let \(C\subset\mathbb R^3\) be nonempty and compact, \(r>0\), and \(0<t<1\). For probability measures on \(C\), denote the barycenter by \(y\), and write \(v=\int |c-y|^2\). Define
\[
 2r F(x)=\min_{\lambda}\{|x-y|^2+t v-r^2\},\quad
 K=\{F\le0\},\quad S=\{F=0\}.
\]
Compactness gives minimizers. The body is the union over \(t v\le r^2\) of the closed balls with center \(y\) and radius \(\sqrt{r^2-tv}\). In particular
\[
 C+\overline B_r\ \subseteq K\ \subseteq {\rm conv}(C)+\overline B_r,\qquad
 {\rm diam}\,S={\rm diam}\,K={\rm diam}\,C+2r .
\]
Indeed pick two diameter points of \(C\) and take the two outer endpoints of their balls along their common line. These are support points of \(K\), hence belong to \(S\). The upper bound follows from convexification preserving the diameter. The same statement for a singleton is immediate.

Define \(H(y)=\min_{\bar c=y}\int|c|^2\), extended as \(+\infty\) off \({\rm conv}(C)\). This is closed convex, since the epigraph is the upward hull of the lifted compact convex hull. Apart from a term independent of \(y\), the objective equals \((1-t)|y|^2-2x\cdot y+tH(y)\). Thus the minimizing barycenter \(y(x)\) is unique and is the proximal map of \(tH/[2(1-t)]\) evaluated at \(x/(1-t)\). Differentiating the unique minimizer's value gives \(\nabla F=(x-y(x))/r\). A proximal map \(P\) is firmly nonexpansive: monotonicity of the subgradient at \(Pz,Pw\) gives \(\langle Pz-Pw,z-w\rangle\ge|Pz-Pw|^2\). Consequently \(I-2P\) is nonexpansive. Express \(x-P(x/(1-t))\) as a linear combination of the identity and this nonexpansive reflection, after the rescaling \(z=x/(1-t)\). The result is
\[
 {\rm Lip}(\nabla F)\le {1\over r}\max(1,t/(1-t)).
\]
At \(t=1/2\) this gives the symmetric optimal Whitney extension scale \(1/r\).

Suppose \(C=\{c_i=p_i-r n_i\}\), with \(n_i\) unit, where the index set may be the full continuous material ribbon. A necessary and sufficient interpolation test at site \(i\) is
\[
 t|c_j-c_i|^2-2r\,n_i\cdot(c_j-c_i)\ge0\quad\text{for every }j .
\]
It makes the Dirac measure at \(c_i\) a minimizing measure at \(x=p_i\). Indeed the full probability objective is convex, being the sum of a positive quadratic in its barycenter and an affine term. The directional derivative from the Dirac measure toward each other Dirac measure is exactly the displayed expression. Integrating these derivatives yields all feasible directions. Thus \(F(p_i)=0\) and \(\nabla F(p_i)=n_i\). Conversely these two jet values force \(y(p_i)=c_i\) and \(v=0\), so that the same first-order test is necessary. At \(t=1/2\) the test is exactly \(|c_j-(p_i+r n_i)|\ge2r\). It is also the equal-value/unit-gradient instance of the optimal \(C^{1,1}\) jet-extension criterion.

For the signed BM collar the data are \(p(s,u)=\gamma(s)+uB(s)\) and \(n(s,u)=(N(s)+uT(s))/\sqrt{1+u^2}\). A closed regular level which interpolates every point and normal of this true collar contains its interior as an open subset, by the inverse function theorem. Interpolating finitely many points does not give that conclusion.

## Global thickness

At every zero, \(r^2|\nabla F|^2=r^2-tv\) for its minimizing distribution; its variance is unique since its barycenter and objective are fixed. If \(g_0=\inf_S|\nabla F|>0\), the compact level is an embedded \(C^{1,1}\) hypersurface and
\[
 {\rm reach}(S)\ \ge\ r g_0\min(1,(1-t)/t).
\]
In fact Taylor's inequality gives \(|(q-p)\cdot n_p|\le {\rm Lip}(\nabla F)|q-p|^2/(2g_0)\) for every pair of zeros. If \(x\) had equal nearest points \(p\ne q\) at distance \(d< g_0/{\rm Lip}(\nabla F)\), the normality of \(x-p\) and the identity \(|q-p|^2=2(x-p)\cdot(q-p)\) would contradict that inequality. This proof includes distant self-approaches and different components.

## Every finite mixed cell

Take finitely many centers spanning three dimensions. The lower hull of their paraboloid lifts is their Delaunay subdivision; triangulate its flat cells consistently if needed. For a Delaunay simplex \(T\) write \(o\) for its circumcenter in its own affine span and \(R\) for its circumradius. The dual Voronoi face \({\rm Vor}(T)\) consists of all common nearest-center witnesses. On \(T\) the function \(H\) is given by \(H(y)=2o\cdot y+R^2-|o|^2\). The subgradient slopes that are active all along \(T\) are \(2z\), \(z\in{\rm Vor}(T)\): excluding all other lifts from below is exactly the empty-ball condition. Hence the mixed cell is \(x=(1-t)y+tz\), with \(y\in T,z\in{\rm Vor}(T)\). Boundary cells may have multiple descriptions, all giving the same \(F,\nabla F\). The vectors \(q=y-o\), \(w=z-o\) are perpendicular.

Write \(Z=R^2+|w|^2\) for the squared common Voronoi radius and \(v=R^2-|q|^2\) for the minimizing variance. The zero equation is
\[
 r^2=t^2 Z+t(1-t)v .
\]
The two variables vary independently over intervals. The interval of \(Z\) is \([A_T,B_T]\), with \(A_T\) the squared alpha filtration, and \(B_T\) the largest squared circumradius of incident Delaunay tetrahedra for a bounded dual face and \(+\infty\) for an unbounded one. This uses convexity of the squared norm to find its maximum at a dual vertex. A cell on the convex hull has an unbounded dual. The interval of \(v\) is \([0,M_T]\), where \(M_T\) is the squared radius of the smallest ball enclosing the vertices of \(T\), the Delaunay–Čech filtration value. To see this, project \(o\) to its closest point \(y_*\) in \(T\). It supplies the maximum \(R^2-|y_*-o|^2\). The projection inequality gives \(|y_*-c_i|^2\le R^2-|y_*-o|^2\) for every vertex, with equality at the supporting vertices with positive weight for \(y_*\). Every enclosing ball must cover at least that supporting barycentric variance, which proves the equality. Both intervals are filled by connectedness.

Thus the full zero patch appears precisely when the following interval is nonempty, and its active variance traverses that whole interval:
\[
 \left[\max\left(0,{r^2-t^2 B_T\over t(1-t)}\right),
       \min\left(M_T,{r^2-t^2 A_T\over t(1-t)}\right)\right].
\]
Let \(v_*\) be the largest upper endpoint over nonempty intervals. The global gradient minimum is \(\sqrt{r^2-tv_*}/r\).

For \(t=1/2\) the reach lower bound is an equality for a regular finite skin. On each open three-dimensional mixed cell the Hessian of \(F\) equals \(-I/r\) on the \(T\)-directions and \(+I/r\) on their orthogonal complement: this follows immediately by differentiating \(x=(y+z)/2\). At least one eigenspace has dimension at least two and intersects the level's two-dimensional tangent plane in a nonzero vector. Its normal curvature has absolute value \(1/(r|\nabla F|)\), which bounds reach from above by the focal/tangent-chord criterion at every interior patch point. Such points are dense in a regular zero surface. A two-dimensional part of a level cannot lie inside the plane of a mixed-cell boundary, since a nondegenerate quadratic form of signature \((k,3-k)\) in three dimensions has no two-dimensional totally isotropic subspace. Taking limits to a minimizer of the gradient gives the reverse inequality. In particular the symmetric-skin value concerns the continuous, piecewise quadratic embedded level, independent of any drawing mesh.

This is Edelsbrunner's skin with shrink parameter \(t\) and input squared weight \(r^2/t\). Under the nondegeneracy/regular-level hypotheses, the body is homotopy equivalent to the alpha complex at squared cutoff \(r^2/t\) by his Theorem 18. For a connected bounded regular body in \(\mathbb R^3\), \(b_2=0\) implies connected boundary by Alexander duality and separation. Then \(\chi(\partial K)=2\chi(K)\) shows that Betti numbers \((1,1,0)\) yield a single genus-one boundary. The code checks the threshold gap, persistence and the alternating simplex count. The witnesses use floating Frenet coordinates and floating returned filtration values; no directed rounding is asserted.

## Smoothing with a strict margin and the missing metric

For a continuous ribbon already interpolated in a regular skin with reach \(\rho>0\), a smooth compact subcollar can be kept exactly when smoothing the rest of the level, with reach approaching at least \(\rho\) from below. Here are details. The oriented signed distance \(d\) has a unique normal projection on every smaller tube \(|d|<\epsilon<\rho\). Its gradient there is the unit normal of the base point. At almost every point its spatial Hessian on parallel tangent directions is bounded by \(1/(\rho-\epsilon)\), from the normal offset formula \(S_z=S_0(I-zS_0)^{-1}\) and \(\|S_0\|\le1/\rho\); local Lipschitz regularity of \(\nabla d\) follows from the tubular projection. Locally convolve \(d\) in a fixed sub-tube by an ordinary ambient mollifier. Use a smooth cutoff keeping \(d\) on a smaller tube above the desired subcollar, with cutoff transition contained where the level and hence its signed distance are smooth. The resulting \(d_\sigma\) tends to \(d\) in \(C^1\). The derivative of the cutoff contributes \(o(1)\) to the Hessian bound since convolution converges in \(C^1\); the remaining terms are bounded by \(1/(\rho-\epsilon)+o(1)\). The zero surfaces are compact embedded normal graphs by monotonicity on the normal segments. For sufficiently short chords apply the Taylor inequality inside the tube, giving a tangent-chord radius at least \(\rho-\epsilon-o(1)\). For the remaining pairs the compact two-point set and uniform normal convergence preserve the original tangent-chord inequality up to \(o(1)\). Letting \(\epsilon\) decrease gives smooth relative approximation at each strict target radius below \(\rho\). A finite interpolant only fixes its finite jets and cannot invoke this argument to manufacture an unsampled open ribbon.

Global reach and diameter do not determine the intrinsic metric or provide a material action. In particular, a successful closed geometric seed would still require a new transverse metric solution or an independently measured full-surface near-isometric flow. The favorable band displacement alone cannot be claimed for the whole skin. Numerical tests should also distinguish finite-site skin geometry from control of the original continuous-center construction.

## Primary sources and computational definitions

- H. Edelsbrunner, *Deformable Smooth Surface Design*, Discrete & Computational Geometry 21 (1999), 87–115, especially §§6–7, Theorems 13, 16, 18. [Primary paper](https://www.cs.ucdavis.edu/~amenta/s09/edels-skin.pdf)
- E. Le Gruyer, *Minimal Lipschitz Extensions to Differentiable Functions Defined on a Hilbert Space*, Geom. Funct. Anal. 19 (2009), 1101–1118. [DOI](https://doi.org/10.1007/s00039-009-0027-1)
- H. Federer, *Curvature Measures*, Trans. Amer. Math. Soc. 93 (1959), 418–491, Theorem 4.18. [Primary paper](https://doi.org/10.1090/S0002-9947-1959-0110078-1)
- GUDHI 3.11.0, official Delaunay complex manual. The alpha value is the smallest empty squared radius, the Čech value is the squared minimal enclosing radius, and both are obtained from the very same triangulation. [Versioned manual](https://gudhi.inria.fr/python/3.11.0/delaunay_complex_ref.html) · [Versioned package](https://pypi.org/project/gudhi/3.11.0/)
