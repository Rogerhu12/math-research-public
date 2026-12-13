# A full sphere of positive curvature must survive complex continuation of a closed isometric bending

**Proved.** Let $M$ be closed, connected and oriented of genus $g_0$, with a fixed smooth metric $g$. Suppose real isometric immersions in $\mathbb R^3$ are given on a real parameter interval and their oriented second forms admit a common holomorphic continuation $h$ in the parameter, as continuous tensors on $M$. At **every** point of that continuation, $\operatorname{Re} h$ must be definite somewhere. More precisely, the positive and negative parts of its determinant pay for at least $4\pi$ and $4\pi g_0$ respectively, with an explicit weight given below. There is also a directional test.

For the [two-way Goursat crossing](R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md) this rules out closing a whole product of conjugate directions with a strict common separation between the two scalar ranges. Even distinct conjugate charts and varying principal directions are allowed in the more general test. It suffices that a regular cut separate the two scalar values at almost every point of positive Gaussian curvature. If only one connected region of real second form supplies the remaining positive curvature, its own unweighted positive mass must be at least $4\pi$ and its normals must already cover all unoriented directions up to closure.

These tests concern **exact** closed isometric immersions. They apply before imposing the size targets. There is no rationality, normalization or angle restriction on the trajectories in space.

## Continued position and frame, including all periods

Use any connected complex continuation domain containing a real interval of the given data, or the corresponding connected parameter surface. The only real-family regularity required here is spatial $C^2$ with the stated continuation of second forms. The oriented frame and position are normalized to a fixed real orthonormal frame and the origin at one material base point.

Along any piecewise smooth material path, use a $g$-parallel oriented tangent frame $e_1,e_2$. Solve for the spatial frame $F=(T_1,T_2,N)$ and the spatial position $X$ by
$$
 T_i'=h(\dot p,e_i)N,\qquad
 N'=-\sum_i h(\dot p,e_i)T_i,\qquad
 X'=\sum_i g(\dot p,e_i)T_i . \tag{1}
$$
The system is linear after including the position. Its coefficients have continuous path dependence and are holomorphic in the parameter. Successive integration with factorial bounds on compact subsets gives holomorphic endpoint data. For two paths to the same point, express both final frames in the same oriented tangent basis by the fixed intrinsic basis change. The frames and positions agree on the real interval by the original immersions, hence at every continued parameter. This proves path independence for both rotations and translations, even for noncontractible loops. It also permits any fixed real base frame at any chosen base point.

Extending any path by short coordinate segments now gives the differential equations in tangent charts. In particular $X$ is $C^2$, its frame is $C^1$, $F^\top F=I$ and $\det F=1$, all with the complex bilinear scalar product. The covariant Hessian satisfies $\nabla^2 X=hN$. Neither the original positions nor their periods have to be supplied at nonreal parameters.

## A genuine real closed immersion and its curvature

Put $Y=\operatorname{Re}X$, $A=\operatorname{Re}F$, $B=\operatorname{Im}F$ and $R=\operatorname{Re}h$. In the equations below $e_3=(0,0,1)^\top$ denotes the third coordinate vector of the frame. Since
$$
 A^\top A=I+B^\top B,\qquad AB^\top+BA^\top=0,
$$
$A$ is invertible with positive determinant by continuity from the base point. In fact $Y$ is an immersion and $Y^*e\ge g$. Set
$$
 c=1/|A^{-\top}e_3|,\qquad \nu=cA^{-\top}e_3 .
$$
The unit normal to $Y$ is $\nu$. The matrix $A^{-1}B$ is skew, so $\nu\cdot Be_3=0$. Taking the real part of the Hessian and projecting onto $\nu$ gives
$$
 \mathrm{II}_Y=c R,\qquad
 dA_Y=\frac{\det A}{c}\,dA_g,\qquad
 K_Y\,dA_Y=w\,\det_g R\,dA_g,\qquad
 w=\frac{c^3}{\det A}. \tag{2}
$$
This uses the ordinary area of the parallelogram formed by the first two columns of $A$. In particular $R$ is definite at some point since $Y$ is compact and has an elliptic point. Also $\det_g R>0$ can occur only where $K_g>0$. Indeed $\det_g h=K_g$ continues by the holomorphic identity. Where $R$ is definite, the imaginary part of this equation makes $\operatorname{Im}h$ trace-free relative to $R$, giving $\det_g\operatorname{Im}h\le0$ and $K_g\ge\det_g R$.

Write $r_+=\max(r,0)$ and $r_-=\max(-r,0)$. For every continuous nonnegative **even** function $\phi$ on the unit sphere,
$$
 \begin{aligned}
 \int_M \phi(\nu) w(\det_g R)_+\,dA_g &\ge \int_{S^2}\phi\,d\omega,\\
 \int_M \phi(\nu) w(\det_g R)_-\,dA_g &\ge g_0\int_{S^2}\phi\,d\omega . \tag{3}
 \end{aligned}
$$
For almost every direction $n$, both $n$ and $-n$ are regular values of the Gauss map. The maximum and minimum of the height along $n$ are distinct and both occur at positive curvature points with normals among $n,-n$. The area formula proves the first inequality. The signed count at each regular value equals the degree, which is $1-g_0$ by Gauss–Bonnet. Subtraction gives the second inequality. These statements use multiplicities and allow self-intersection. In particular $\phi=1$ gives the two stated mass tests.

## Cost of reaching each material point

Let $J(p)$ be the infimum over paths from the base point to $p$ of
$$
 \int |\operatorname{Im}h(\dot p,\cdot)|_{g^{-1}}\,ds . \tag{4}
$$
Then
$$
 0<w(p)\le \|A(p)\|\le\cosh J(p).
$$
For the first bound, $A^{-1}B$ is a real skew matrix of size three. From $AA^\top-BB^\top=I$ the singular values of $A$ are thus $1,L,L$ with $L\ge1$. In detail $A(I-(A^{-1}B)(A^{-1}B)^\top)A^\top=I$ and the middle factor has eigenvalues $1,1-\mu^2,1-\mu^2>0$. Hence $c\le L$ and $\det A=L^2$.

For the second bound, the Hermitian part of the angular coefficient matrix in (1) has operator norm $|\operatorname{Im}h(\dot p,\cdot)|_{g^{-1}}$. The row-vector norm inequality gives $\|F\|\le\exp J$. In the above singular value notation $\|F\|=L+\sqrt{L^2-1}$. Indeed $F=A(I+iA^{-1}B)$, and on the two-plane of the skew matrix its second factor has eigenvalues $1\pm\mu$ while $A$ acts there by a scaled isometry of scale $L$. Thus $L\le\cosh J$. The freedom of choosing the base point in (1) applies in all these estimates.

## A cut through reciprocal second-form multipliers

Suppose the real family near $t=0$ is covered by finitely many charts, on each of which
$$
 h_t=\rho_t U+\rho_t^{-1} V,\qquad
 \rho_t=\sqrt{\frac{1+t b}{1+t a}},\qquad
 \det_g U=\det_g V=0 . \tag{5}
$$
The real tensors $U,V$ are continuous and the two real scalar fields $a,b$ are smooth. Work on smaller relatively compact charts still covering the surface. The tensors can vanish and the two fields can coincide. The chart data need not arise from one global coordinate grid. For example in conjugate coordinates one may take the two rank-one diagonal terms of the original second form. A common real change of parameter is immaterial if (5) holds after the change.

Put $t=-1/\zeta$ and extend the square root of $(\zeta-b)/(\zeta-a)$ from value one at infinity into the upper half-plane. For each fixed point the branch is single valued there. The chart formulas agree on overlaps by continuation from the real data. Together they give the required holomorphic tensor family, including a real interval near infinity. In this family
$$
 \det_g \operatorname{Re}h
 =K_g\cos^2(\arg\rho).
 \tag{6}
$$
This follows by taking the product of the two real multipliers in (5).

Take a real number $\sigma$ regular for both scalar fields on each chart wherever they take that value. A value disjoint from the ranges is permitted. Define the surviving set $D$ by
$$
 (\sigma-a)(\sigma-b)>0.
$$
Only $D$ on $K_g\ne0$ matters. There it is unambiguous off the level sets by (6). As $\zeta=\sigma+i\epsilon$, $\epsilon\downarrow0$, the squared cosine tends to $1$ on $D$ and to zero where $\sigma$ strictly separates the two values.

There is a common bound $J(p)\le J_*$ for all $p$ and $0<\epsilon\le1$. To justify this even on the level sets, the operator norm of $h$ on each smaller chart is bounded above by a fixed constant times
$$
 1+|a-\sigma|^{-1/2}+|b-\sigma|^{-1/2}.
$$
At each point choose a coordinate direction transverse to every one of the two levels through it. In a small box and an open cone about this direction the absolute directional derivatives of these functions are bounded below, for unit directions in the cone. Functions whose levels miss the center stay away from the level on that box. Every point sufficiently near the center can be connected to the center by two segments in the cone and its opposite. One can take an intermediate point a fixed short distance from the center in the chosen direction and make the neighborhood smaller. Integrating along either segment costs a bounded amount by substitution in the inverse square roots. A finite cover by such neighborhoods and fixed joining points in overlaps give the uniform bound by connectedness. All of this can be done with the base point specified in advance.

It follows by (3), (4), (6) and dominated convergence for the squared cosine that
$$
 \cosh J_* \int_D (K_g)_+\,dA_g\ge 4\pi,\qquad
 \cosh J_* \int_D (K_g)_-\,dA_g\ge 4\pi g_0 . \tag{7}
$$
In particular **no regular cut can separate the values at almost every positive curvature point**, even when the levels themselves cross the surface. On positive genus the same holds separately for negative curvature.

## If only one region survives

Suppose all surviving positive curvature, up to zero mass, lies in a connected open region where the ratio in (5) has a finite strictly positive real limit, locally uniformly in the charts. The same argument works if $h$ simply has a locally uniform real limit on this region. Normalize at a base point in the region. To any one of its points take a fixed path within it. Equation (1) converges along this path to a real frame, so $w\to1$ and $\nu$ tends to the normal $\nu_0$ of that real limiting development. On the rest of the surface (6) and the preceding uniform bound still apply. Dominated convergence in (3) now gives
$$
 \int_D\phi(\nu_0)(K_g)_+\,dA_g\ \ge\ \int_{S^2}\phi\,d\omega ,
 \qquad
 \int_D (K_g)_+\,dA_g\ \ge\ 4\pi . \tag{8}
$$
In this integral $\nu_0$ is needed only on the surviving positive part. Thus large multiplicity concentrated in a proper set of unoriented normal directions also fails. One may make the analogous single-region test for the negative part using $g_0$. When the fields are separated by a uniform strict gap on the entire closed surface there is an even shorter proof. Continue directly to a point of that gap, where the second form is purely imaginary. In (2) the real immersion would have identically zero second form.

## Consequence for a proposed closed crossing

In the [two-way crossing equations](R940-an-exact-two-way-crossing-for-perpendicular-goursat-and-translation-bends.md), the coordinate second form is $pk\,du^2+ql\,dv^2$. Its two terms scale exactly as (5) with the functions $a(u)$ and $b(v)$ of those equations. On a full product of two periodic variables, $a(u)<b(v)$ everywhere implies $\max a<\min b$. Such data cannot give an isometric closed immersion for an interval of the bending parameter. The same exclusion holds for any gluing of those patches with a common gap. In particular a closure using flat buffers alone cannot supply the lost positive mass, since they have $K_g=0$. In applying this last observation the continued second form on the buffers must still exist, with the global bound used in (7) if a singular cut is taken.

A viable closure by these laws therefore needs positive curvature away from every such cut in the sense of (7) and (8), or pieces outside the continuation hypotheses. The tests leave general smooth deformations and the shear of the eight remaining disks on the [five-face torus](R940-a-fifth-face-carries-a-translating-transverse-round-and-real-distances-through-the-corner.md) open.
