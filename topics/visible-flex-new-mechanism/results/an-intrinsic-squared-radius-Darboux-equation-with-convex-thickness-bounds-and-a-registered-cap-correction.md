# An intrinsic squared-radius equation with convex full-thickness constraints

Fix an oriented smooth material sphere $M$ with a $C^2$ positive metric $g$ and Gaussian curvature $K$. Write $\nabla$ for its connection. Allow a $C^2$ real function $w$. Define
\[
 s^2=2w-|dw|_g^2,\qquad A=g-\nabla^2 w,\qquad
 E=\det(g^{-1}A)-Ks^2 .
\]
Always choose $s>0$. The scalar equation $E=0$ is the classical squared-radius Darboux equation. Tichy, McDonald and Miller give both the equation and the shape reconstruction, with their normal convention, in equations (4), (5) and (26). Unlike a Cartesian height, the radius here is referred to the same world origin on the whole sphere and both polar donors. [Primary article, pp. 3 and 7](https://arxiv.org/pdf/1411.0975)

For this problem, at fixed $g$ the complete pointwise constraints below are **convex** in $w,dw,\nabla^2w$:
\[
 2w<R^2,\qquad |dw|_g^2+\rho^2<2w,\qquad
 |dw|_g^2+\rho^2\|g^{-1}A\|_{\rm op}^2<2w.                 \tag{1}
\]
Here $R$ and $\rho$ are two positive prescribed numbers. The spectral norm of a selfadjoint endomorphism is the greater absolute principal value. Its square is convex, including at multiple eigenvalues. For a scalar linear expansion of $w$, all terms in (1) are affine or convex functions of its coefficients. This convexity is for a fixed metric. Searching over additional radial metric profiles changes the constraints.

## The one scalar equation suffices globally

There exists a marked $C^2$ isometric embedding $X:(M,g)\to\mathbb R^3$ with $|X|^2/2=w$ and $X\cdot\nu>0$ if and only if $s>0$ and $E=0$. For fixed $w$ the embedding is unique up to one orthogonal transformation about the given origin. If (1) holds, it also satisfies $D<2R$ and $\operatorname{reach}(X(M))\ge\rho$. The embedding automatically has one point on every radial ray.

For necessity use the convention $d\nu=B^\sharp dX$ for the outward shape tensor (equivalently $d\nu(Y)=dX(B^\sharp Y)$). Then $dw(Y)=X\cdot dX(Y)$, $\nabla^2w=g-(X\cdot\nu)B$, and $X\cdot\nu=s$. Gauss gives $E=0$. Conversely set $B=A/s$ on the material sphere. For representative orthonormal coordinates at a point, $s_i=A_{ij}w_j/s$. Commuting scalar Hessian derivatives with $\mathcal R_{ij}Z=K(\langle e_j,Z\rangle e_i-\langle e_i,Z\rangle e_j)$ gives
\[
 \nabla_i A_{jk}-\nabla_j A_{ik}
       =K(g_{jk}w_i-g_{ik}w_j).
\]
The two-dimensional determinant identity gives
\[
 (\nabla_i B)_{jk}-(\nabla_j B)_{ik}
      =-\frac{E}{s^3}(g_{jk}w_i-g_{ik}w_j),\qquad
 K-\det(g^{-1}B)=-E/s^2.                                    \tag{2}
\]
Both identities hold in distributions at the stated regularity. In the Hessian curl the distributional third derivatives cancel. The remaining terms are continuous. The product rule can be obtained by smoothing $w$ in the chart in $C^2$ and then passing to the limit in that formula. In particular no derivative of $E$ occurs.

On the metric bundle $\mathcal V=TM\oplus\mathbb R\nu$ define the orthogonal connection
\[
 D_Y(Z+\lambda\nu)=\nabla_YZ+\lambda B^\sharp Y+
                         [Y\lambda-B(Y,Z)]\nu .
\]
Its curvature components in any oriented orthonormal tangent frame are (2), up to the signs imposed by the order of the basis. For $E=0$ it is flat. This use of flatness is valid for the continuous coefficients here: in an orthonormal frame locally write the connection matrix $\Gamma$. Its distributional exterior derivative is $-\Gamma\wedge\Gamma$, continuous. Convolving the matrix in a smaller regular coordinate rectangle gives smooth skew matrices converging uniformly, with curvature uniformly tending to zero. The parallel transports along two sides of successive coordinate rectangles differ by at most the curvature supremum times the rectangular parameter area; orthogonal transports have norm one. This follows by differentiating one direction of transport for the smoothed matrix in the other coordinate direction and integrating the curvature. The transports converge by the ordinary differential equation with continuous coefficients. One obtains local path-independent parallel frames by transporting from a corner along first one and then the other coordinate, with either order giving the same frame at every point. These frames are $C^1$ because the coordinate transports give their first partial derivatives. Their transition matrices are constant; simply connectedness gives one global isometric trivialization $P:\mathcal V\to M\times\mathbb R^3$, unique up to one orthogonal matrix.

An actual position is obtained without a translational integration:
\[
 \mathcal X=\nabla w+s\nu,\qquad D_Y\mathcal X=Y,\qquad X=P\mathcal X .
\]
The middle identity follows directly from the definitions even when $E\ne0$. In a parallel trivialization it gives $dX(Y)=P Y$ and $X\cdot P\nu=s$. Hence $X$ is $C^2$, isometric, has the given radius, and admits the stated frame. A different realization of the same $w$ gives another parallel trivialization and so an orthogonal change only.

Positive support makes radial projection locally invertible. The resulting map between compact connected $M$ and the ordinary two-sphere is a covering, hence a diffeomorphism at the regularity in use. This gives embeddedness. Under (1), the two eigenvalues of $B$ have absolute value $<1/\rho$, and $s>\rho$. Every signed parallel for $|d|\le\rho$ is regular with positive radial support $s+d$. Its radial projection is again a single covering. At fixed unit direction $\omega$ the radius derivative with respect to $d$ equals $1/(\nu\cdot\omega)>0$. Thus different signed parallels are disjoint. A nearest point to a compact $C^2$ closed surface at distance $<\rho$ has a normal foot, which by this injectivity is unique. This proves the reach assertion.

## Interface conditions and the fixed-material operator

On a retained physical open collar carrying the chosen $g$, take $w=|X_{\rm donor}|^2/2$ with positive support there. In any regular material chart its raw jets are
\[
 w_i=X\cdot X_i,\qquad w_{ij}=X_i\cdot X_j+X\cdot X_{ij}.
\]
These are linear prescribed values and jets of the trial scalar, calculated in the donor from its actual six position jets. On a connected such collar a global exact solution recovers the donor by **one** orthogonal transformation about the origin. One donor fixes the common world frame. A second donor acquires its recovered rotation from the solution; if a particular relative world pose is an additional requirement it has to be checked. If any relative origin-preserving pose is permitted, the whole-sphere normal/diameter conclusions already cover it. The scalar and metric are regular tensors at both material poles in Cartesian charts. A calculation only on an open annulus needs its monodromy or the genuine prescribed closed left collar; no simply connected conclusion follows on an arbitrary annulus in isolation.

For $g=dt^2+p(t)^2du^2$ on the free bridge, the components of $\nabla^2w$ in the frame $\partial_t,p^{-1}\partial_u$ are
\[
 w_{tt},\qquad (w_{tu}-p'w_u/p)/p,\qquad
 w_{uu}/p^2+(p'/p)w_t .
\]
With $G=p''/p$, $E=\det(g^{-1}A)+G(2w-w_t^2-w_u^2/p^2)$. At fixed $p$ its exact differential in a scalar direction $h$ is
\[
 dE[h]=-\operatorname{cof}(g^{-1}A):g^{-1}\nabla^2h+
                         2G(h-\langle dw,dh\rangle_g).
\]
Here the contraction is in the orthonormal frame. At $K=0$ the formula divides by neither $K$ nor a particular normal curvature. Feasible pointwise constraints and a small squared residual on a finite grid still do not settle the equation on the continuum.

## A small uniform bridge residual gives a true closed-position Gram estimate

Suppose a complete smooth trial is exact on two open donor collars and beyond them, and its only residual occurs on a material bridge $[a,b]\times S^1$ of the above form, with $p_{\min}>0$. It suffices that (1) hold there with positive slack. Preserve a positive-width end collar on which $E=0$ and $w$ equals the actual right donor value. This paragraph uses smooth trials (or piecewise smooth ones with the requisite jets across each seam). Put $R_*=\max\sqrt{2w}$, $s_*=\min s$, $\varepsilon=\|E\|_\infty$. In the metric orthonormal frame the skew curvature rotation vector of $D$ has norm
\[
 |E|\sqrt{s^{-4}+|dw|_g^2s^{-6}}=|E|\sqrt{2w}/s^3 .
\]
Start a true Euclidean frame at the left closed collar. Extend $P$ separately by $D$ along each coordinate meridian. It is periodic even though $D$ need not be flat. The angular connection error in the resulting radial gauge is initially zero. Its norm at fixed $t$ is at most
\[
 M=\frac{R_*}{s_*^3}\varepsilon\int_a^b p(t)\,dt .
\]
This is the curvature integral in (2) with parameter area density $p(t)$ at fixed $u$. Orthogonal conjugation preserves its norm. Now $X=P\mathcal X$ has $X_t=P\partial_t$ and $|X_u-P\partial_u|\le R_* M$. The operator norm of the differential error on the unit metric frame is at most $R_*M/p_{\min}$.

On the exact right collar, let $P_D$ be the known donor trivialization. Radial parallelism implies $P=P(u)=Q(u)P_D$ in the sense that $Q$ depends only on $u$. Consequently $X=Q(u)X_D$, with $\|Q_u\|_{\rm op}\le M$. In one component of $O(3)$ choose $Q_*=Q(0)$; $Q_*^{-1}Q(u)$ is a proper rotation of angle $\le\pi M$ by using the shorter arc on the parameter circle. For $\pi M<1/2$, take its smooth principal rotation logarithm $L(u)$. The chart and its differential on this compact rotation ball are bounded by absolute constants, hence $|L|\le C M,\ |L'|\le C M$. Where the right donor equals the trial on an open collar, choose a smooth radial cutoff $\chi$ equal to one near its entrance and zero near its exit, and replace $X$ there by
\[
 Q_*\exp(\chi(t)L(u))X_D(t,u).
\]
This is identical to the true meridional development on the first open overlap. It is identical to a single rotated donor on the other overlap, so the right disk and regular pole glue exactly. No translational or per-meridian registration is inserted at the pole. Radius is unchanged. Using the formula for the differential of the matrix exponential on skew matrices gives a differential error relative to an orthogonal copy of the donor frame at most $C R_* M(\|\chi'\|_\infty+1/p_{\min})$. Together with the previous bound this gives some explicit finite $d=O(\varepsilon)$ for a fixed collar and metric. The actual closed-position relative Gram error then satisfies $\|g^{-1/2}(dX^TdX-g)g^{-1/2}\|_{\rm op}\le2d+d^2$ on the whole surface. Use the same construction on a second bridge if there are two, allowing the relative frame at its entrance as given by the actual retained region. For a mirrored half construction it suffices to reflect the entire assembly across its unchanged true waist. This argument pays the residual in uniform norm. It does not infer a curvature bound of the reconstructed approximate position from that single norm.

For an exact existence proof by compactness, one alternative is to fix the same $g$, require a uniform $C^{2,\alpha}$ bound for the scalars on the complete sphere for some $\alpha>0$, common positive slack in (1), the same true open donor data, and $\|E\|_\infty\to0$. A subsequence then converges in $C^2$, giving the exact equation and retained donor data by continuity. The first part of the theorem supplies the embedded limit and its whole reach, including both poles. For a full material rotation phase, a fixed rotational $g$ and its isometric shifts preserve that metric in the resulting family. If the marked waist is the [plateau waist](the-plateau-waist-realizes-a-thick-closed-marked-family-with-the-entire-polar-bridge-free-of-prescribed-rotation-rings.md), its own proper cylindrical marker arc can be transported rigidly as proved there. Neither such a feasible sequence nor a zero of $E$ with the prescribed terminal data has yet been established.
