# R938. A common Cartesian direction gives finite curvature and ordered normal-ball constraints on the complete bridges

Fix one R938 spatial field, its two-buffer material law, its two hard open Enneper collars and the stationary completion. Before rotating to a given phase choose one unit world vector $u$. Let $f$ be a real scalar function on the union of the free bridges, periodic in the material azimuth, with all value, first and second traces zero at the hard interfaces. The new physical position at each moving mark is $X+uf$. Put $f=0$ on the stationary piece and on any rigid moving piece. The moving displacement at phase $\beta$ is $R_\beta u$ times the appropriately registered scalar. This construction uses the same metric, material labels, marked stationary body and old angular registration. After a complete measured step one can recenter and choose a different world vector. The formulas below give **finite** one-step conditions for any number of scalar spatial coefficients.

## 1. The area vector and the complete numerator of the second form

Use any fixed independent linear combination of the two material directions at a given mark, with index variables $i,j=1,2$. Denote by $B=[X_1,X_2]$ the old tangent matrix in that frame and by $B_f$ the new one. A constant frame at the point is sufficient, since tangential connection terms make no contribution to the normal second form. With $W=X_1\times X_2$,
$$
 W_f=W+f_1(u\times X_2)+f_2(X_1\times u),\qquad W_f\cdot u=W\cdot u .
$$
In particular the two-index matrix of unnormalized second-form coefficients is exactly
$$
 H_{ij}(f)=W\cdot X_{ij}+(W_f-W)\cdot X_{ij}+(W\cdot u)f_{ij}.
$$
Every displayed term is affine in the new coefficients. These identities include the full finite step and do not require fixed tangent or principal directions on the new surface. At a moving mark after a rigid phase action use that same rotation in $B,B_f,u$ and the old Hessians. A stationary mark has fixed six-jet.

Choose $a>0$ and a fixed unit vector $n$ and impose $n\cdot W_f\ge a$. This guarantees regularity and $|W_f|\ge a$. One simple variant also imposes $\|B_f\|\le U$ and $-Ka^3 U^{-2}I\preceq H(f)\preceq Ka^3 U^{-2}I$. Indeed $\sigma_{\min}(B_f)\ge a/U$ and the absolute normal quadratic form divided by the true metric quadratic form is at most $K$. The vector $n$ is a choice of area direction. It does not freeze both tangent directions to their preceding polar frame. Different fixed $n$ can be tried in separate convex subproblems.

A sharper sufficient condition uses any *fixed* anchor tangent matrix $B_*$ and
$$
 G_*(f)=B_*^tB_f+B_f^tB_*-B_*^tB_*,\qquad
 B_f^tB_f-G_*(f)=(B_f-B_*)^t(B_f-B_*)\succeq0 .
$$
For prescribed $K>0,a>0$, the two affine matrix inequalities
$$
 -KaG_*(f)\preceq H(f)\preceq KaG_*(f)
$$
also imply $G_*(f)\succeq0$, by adding the two inequalities. For every real tangent coefficient vector $v$ these bounds give
$$
 |v^t H(f)v|\le Ka\,v^tG_*(f)v\le K|W_f|\,v^t B_f^tB_f v .
$$
Thus both true principal curvatures lie between $-K$ and $K$. With $B_*=B$, $a=|W|$ and $n=W/|W|$, the curvature test at the old field is exactly its two principal-curvature bounds. To make a convex program, $a,K$ are fixed when forming these matrix constraints. A search over several fixed $K$ or a scalar additive relaxation of each matrix is possible. The physical qualification always uses the actual chosen surface. In the target-orthonormal frame one may separately impose $G_*(f)\succeq l^2 I$ and $\|B_f\|\le U$ for independently chosen lower and upper stretch bounds, retaining the same material $g$.

## 2. Both signed inequalities for each ordered chord

Let ordered material marks $i,j$ have old difference $d=X_j-X_i\ne0$ and new difference $d_f=d+u(f_j-f_i)$. The normal here belongs to the **source** $i$. In the unnormalized source frame,
$$
 V(f)=W_{i,f}\cdot d_f=W_i\cdot d+(W_{i,f}-W_i)\cdot d+
              (W_i\cdot u)(f_j-f_i).
$$
This scalar is exactly affine. Let $d_*$ be any fixed vector and write $L(f)=2d_*\cdot d_f-|d_*|^2$. The identity $|d_f|^2-L(f)=|d_f-d_*|^2$ supplies a global affine lower bound on the squared chord. Given the source margin $n_i\cdot W_{i,f}\ge a_i>0$, it suffices to enforce
$$
 \phantom{-}2\tau V(f)\le C a_i L(f),\qquad
 -2\tau V(f)\le C a_i L(f),\qquad L(f)\ge l_d>0 .
$$
For $C=1$ these imply both actual radius-$\tau$ normal-ball inequalities at $i$ and a nonzero chord. The choice $C>1$ measures a finite intermediate excess without qualifying it at radius $\tau$. With $d_*=d$, $a_i=|W_i|$, the chord and area bounds are exact at zero displacement. The ordered pair $j,i$ uses the normal and area at $j$. A stationary source may use its fixed unit normal directly. A genuine collision of distinct material labels fails the test. Two equivalent material representations require the actual identification.

A rotating component and an unchanged stationary component satisfy the common-direction hypothesis at each individual phase since one of the two displacements vanishes. If two endpoints move in different nonparallel directions, the bilinear term $(W_{i,f}-W_i)\cdot(u_j f_j-u_i f_i)$ generally survives; those pairs must be observed directly or bounded separately. For a shell with a mirror, a world vector parallel or perpendicular to the mirror plane remains collinear on both halves, with its sign absorbed into $f$. Arbitrary oblique directions need the separate cross-half test. A swept-orbit point and an opposite-phase triangle are a different calculation: both full PL images, all opposite triangles, the actual diameter and both orderings remain in the observer.

## 3. The registered finite spatial class

Take the 144 original scalar radial/azimuthal modes on the two R938 bridges, keeping their actual compact supports, radial clock and finite trigonometric derivatives through order two. One directional sweep has 144 independent scalar coefficients. At any fixed $u$ this is a subspace of the original 432 Cartesian coefficients, so one can store its displacement in the old coordinates, preserve both hard-end two-jets, consume the previous whole-shell state, and add subsequent directions at that new state. The six affine jets used above are all obtained from the same physical position. A global $u$ may be chosen using an actually attained old normal or from fixed Cartesian directions. Directions are compared with the same nonlinear full shell on the original four grids. At a single regular mark the three coordinate directions span the full Cartesian perturbation over successive linearized sweeps; no such argument grants a whole physical solution, or a simultaneous feasible decrease in all constraints.

For a finite collection of marks, the displayed matrix tests reduce to linear inequalities indexed by a real test direction and the upper stretch to a spectral-norm bound. Violating eigenvectors/singular vectors give supporting inequalities; the proposed endpoint must be evaluated against the retained matrices themselves. The supplied finite solver records which physical supports were imposed and their margins. Extra independent points and both true ordered full-shell observers locate new witnesses. A proof over the continuous material and all phases still requires full-domain bounds.
