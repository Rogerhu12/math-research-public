# A material restriction on changing a closed surface's Gauss map by one map of the normal sphere

Let $X_0,X_1$ be $C^2$ isometric embeddings of a connected closed oriented surface in $\mathbb R^3$, and choose the material orientation so that $n_0$ points outward. Let $n_1$ be the equally oriented Gauss map of $X_1$. Suppose a single smooth map $\Phi:S^2\to S^2$ satisfies $n_1=\Phi\circ n_0$. At a regular value $\nu$ of $n_0$, the shape operators of its different inverse images can all be expressed in the **same** Euclidean tangent plane $\nu^\perp$. If three of these symmetric matrices span $\operatorname{Sym}(\nu^\perp)$, $\Phi$ agrees with a round rotation in a neighborhood of $\nu$. If $\Phi$ is real analytic on the sphere, the entire embeddings are congruent, allowing either component of $O(3)$.

This tests a common postcomposition acting identically on all occurrences of a given normal. A trial normal chosen as a function of the material or spatial point can vary separately on distinct inverse images. Repeated or close sampled normals require additional analysis to establish an exact regular fiber.

## Parallel transport and the common matrix on a fiber

Denote the round oriented area form by $\Omega$. The two Gauss area forms coincide at the stated regularity. To see this, choose one local $C^1$ positively oriented $g$-orthonormal material frame and push it forward by $dX_i$ to $(E_{i,1},E_{i,2})$. The continuous one-forms $\omega_i=E_{i,2}\cdot dE_{i,1}$ agree by the intrinsic tangential connection. In distributions $d\omega_i=dE_{i,2}\mathbin{\cdot\wedge}dE_{i,1}=-n_i^*\Omega$. The first equality follows by $C^1$ smoothing in the local chart; the second follows by resolving the derivatives into the two tangent vectors and their normal. The right-hand sides are continuous, so equality holds pointwise. Every direction is attained by the outward normal of $X_0$: maximize the height in that direction over the bounded enclosed region. For every regular value there is consequently an inverse image where $n_0$ is a local diffeomorphism. Pulling back $\Phi^*\Omega-\Omega$ at this point gives zero, so $\det d\Phi=1$ at the value. The regular values are dense by Sard's theorem for $C^1$ maps between two-dimensional manifolds. Thus $\Phi^*\Omega=\Omega$ everywhere, and $\Phi$ is an orientation-preserving local diffeomorphism of the compact sphere. It is a covering and hence a diffeomorphism.

Choose an orientation-preserving isometry $R_*:T_{\nu_*}S^2\to T_{\Phi(\nu_*)}S^2$. It extends to a parallel family $R(\nu)$ comparing the round connections on $TS^2$ and $\Phi^*TS^2$. Indeed the bundle of their oriented fiber isometries has structure group $SO(2)$. The curvature of its connection is the difference of the curvature forms, namely $\Phi^*\Omega-\Omega=0$ up to a common sign. Parallel transport from one initial fiber value is independent of path on the simply connected sphere. This argument uses no global frame on $S^2$.

The fields $dX_1$ and $R(n_0)dX_0$ are pointwise orientation-preserving isometries from $(TM,g)$ to $n_1^\perp$, and each preserves the tangent connections. For $dX_i$ this is the Gauss decomposition, with the tangential connection given by orthogonal projection onto $n_i^\perp$; for $R$ it is the parallel transport property. Their ratio is therefore a parallel rotation of the oriented material tangent plane. Its angle is constant on connected $M$, since $SO(2)$ is abelian and the quarter-turn commutes with the tangent connection. Absorb this single constant into the initially free $R_*$. Then
$$
 dX_1 = R(n_0)dX_0 .
$$
For each inverse image $p_i$ of $\nu$ write $S_i=-dn_0(dX_0)^{-1}:\nu^\perp\to\nu^\perp$. The new shape operator conjugated back to this same plane is
$$
 R(\nu)^{-1}[-dn_1(dX_1)^{-1}]R(\nu)=A S_i,\qquad
 A=R(\nu)^{-1}d\Phi(\nu),\qquad \det A=1.
$$
Every $A S_i$ is symmetric. In a common orthonormal frame write $S_i=(s_{ab}^{(i)})$. The skew equation is the scalar row
$$
 (s_{12}^{(i)},s_{22}^{(i)},-s_{11}^{(i)})
     \cdot(A_{11}-A_{22},A_{12},A_{21})=0.                              \tag{1}
$$
Three spanning $S_i$ give independent rows, hence $A=\pm I$. Regularity supplies three local inverse branches around $\nu$, and independence persists by continuity. Consequently $d\Phi$ is orthogonal throughout an open neighborhood. By the exponential map a local orientation-preserving round isometry agrees there with the unique rotation matching its value and derivative at $\nu$. If $\Phi$ is real analytic, equality extends over the connected analytic sphere.

In this last case compose $X_1$ with the inverse ambient rotation and call it $Y$. Its Gauss map agrees with $n_0$. The parallel comparison above now gives $dY=R_\alpha(n_0)dX_0$, where $R_\alpha$ turns each normal plane by the same phase $\alpha$. Symmetry of $R_{-\alpha}S_i$ requires $\sin\alpha\,\operatorname{tr}S_i=0$ at every point, as follows by writing the skew part in a principal frame. A compact closed immersed surface cannot have zero mean curvature everywhere, since each coordinate of its position would be harmonic and constant. Hence $\alpha=0$ or $\pi$ modulo $2\pi$. Integration gives $Y=\pm X_0+b$. For a merely smooth $\Phi$ the proved round-isometry conclusion is local to the open set of independent regular fibers.

## What a residual of three true fiber rows measures

Let $M_\nu$ have the rows in (1) on a selected true fiber, and let $\sigma>0$ be its smallest singular value. For a proposed area-preserving $\Phi$ and one parallel choice $R$, let $e_i=(AS_i)_{12}-(AS_i)_{21}$ and $d=\|e\|_2/\sigma$. Then
$$
 \left\|A-\tfrac12(\operatorname{tr}A)I\right\|_F\le d,\qquad
 \min_{\epsilon=\pm1}\|A-\epsilon I\|_F\le d+d^2/\sqrt2 .
$$
For the first estimate, the norm of the traceless part is bounded by the Euclidean norm of the three unknowns in (1). For the second, write $A=cI+Z$ with $\operatorname{tr}Z=0$. Then $1=c^2+\det Z$ and $|\det Z|\le\|Z\|_F^2/2$. Choosing the sign of $c$ gives the stated bound. These estimates concern the tangent-plane compatibility defect of a specified normal-sphere map. They do not give a strain exclusion for an arbitrary approximately isometric position.

For spatial continuation one may locate candidate sheets from the actual oriented two-jet. In material coordinates with tangent matrix $T$ (rows $X_i$), $h=TT^T$ and $B_{ij}=n\cdot X_{ij}$, the ambient operator restricted to $n^\perp$ is $T^Th^{-1}Bh^{-1}T$. Nearby sampled normals can be compared by shortest round parallel transport before forming (1). The normal separation, material separation and singular values of the sampled rows describe a numerical choice of new spatial controls. Those controls may assign distinct smooth scalar perturbations at different material inverse images and still define one global Cartesian field. The true source or corrected position supplies its two derivatives and its normal at each point. This numerical use requires no assertion of an exact repeated normal.

The area-preserving Gauss construction of R758 and the annular phase equations of R935 give the underlying normal and tangent constraints and their numerical implementations. Here the additional restriction comes from multiple inverse images of a single normal on one closed physical surface. [R758](R758-full-depth-symplectic-gauss-disks-and-one-normal-compatibility-equation.md) · [R935](R935-recovering-the-tangent-phase-of-a-prescribed-Gauss-map.md)

## A single normal-sphere map preserving a family of parallels is rigid on every closed embedded input

Under the assumptions of the first section suppose in addition that $\Phi$ preserves the height $q=a\cdot\nu$ for a fixed unit vector $a$. Then $\Phi$ is a round rotation about $a$, and the two labelled embeddings differ by a single Euclidean isometry. It suffices more generally that $\Phi$ sends every parallel about one fixed axis into a parallel about another fixed axis. No independence of three inverse-image shape operators or analyticity assumption is needed for this assertion.

Here is the additional global input. At every regular value $\nu$ of $n_0$, maximize the height $\nu\cdot X_0$ on the enclosed solid. The outward normal at a maximizing point is $\nu$, and the shape operator $S$ there is semidefinite with a common sign on the two principal directions. Since this is a regular value it is definite. The preceding parallel comparison gives a continuous endomorphism $A=R^{-1}d\Phi$ with $\det A=1$ such that $AS$ is symmetric. Put $H=S$ or $H=-S$ so that $H>0$. From $AH=HA^\top$, the matrix $H^{-1/2}AH^{1/2}$ is real symmetric. The two eigenvalues of $A$ are therefore real and have product one, so $|\operatorname{tr}A|\ge2$. Density of regular values for the $C^1$ Gauss map extends the inequality to every target direction. The sphere is connected, so the sign of the trace is fixed. Replacing the parallel comparison $R$ by its negative on the two-dimensional tangent planes if necessary gives $\operatorname{tr}A\ge2$ everywhere. This replacement merely carries one constant minus sign into the final position comparison.

Use spherical coordinates $(q,\phi)$ away from the poles about $a$. Because $\Phi$ preserves $q$ and the round oriented area form, its angular coordinate is $\phi+\theta(q)$, with a real smooth lift $\theta$ on $-1<q<1$. Write the parallel tangent comparison there as an ambient rotation about $a$ by $\theta(q)$ preceded by a turn about the original normal $\nu$ through $u$. The latter turn sends each oriented source tangent plane to itself. A local lift of its angle satisfies
$$
                  du=-q\,d\theta
$$
since the connection increment of the two turns is $du+q\,d\theta$ and the comparison is parallel. It follows that $u$ depends only on $q$ as a circle-valued angle, with a real lift on this open interval. This derivation also allows the constant half-turn used to choose the trace sign.

In the oriented orthonormal colatitude and longitude frame, the matrix of $d\Phi$ after undoing the axis rotation is $\left(\begin{smallmatrix}1&0\\k&1\end{smallmatrix}\right)$ with $k=-(1-q^2)\theta'(q)$. Indeed the colatitude derivative contributes $d q/d\vartheta=-\sin\vartheta$ and the length of the longitude generator is $\sin\vartheta$. Undoing the additional turn by $u$ gives
$$
 2\le\operatorname{tr}A=2\cos u+k\sin u,\qquad
 k=(1-q^2)u'(q)/q\quad(q\ne0).
$$
Put $v(q)=1-\cos u(q)$. On $0<q<1$ the inequality says $[(1-q^2)v]' \ge0$. The nonnegative function $(1-q^2)v$ tends to zero as $q\to1$ by boundedness of $v$. It must vanish on this whole half. On $-1<q<0$ it has nonpositive derivative and tends to zero as $q\to-1$, so it vanishes on the other half as well. Continuity gives $\cos u=1$ throughout. The connection identity then implies $\theta'=0$ for $q\ne0$ and by smoothness also at the equator. Hence $\Phi$ is a single round rotation on the punctured sphere and at both poles by continuity. The preceding same-normal argument yields $X_1=\pm QX_0+b$.

For the variant concerning two families of parallels, use a fixed round rotation to align the axes. The image of every nonpolar parallel is an entire nonpolar parallel: a diffeomorphism restricts to an injective immersion of the original circle, cannot map it to a pole, and its compact image is both open and closed in the receiving circle. Write the target height as $h(q)$. The area determinant gives $h'(q)\partial_\phi\Phi^\phi=1$. The winding of the circle diffeomorphism on each parallel is a single fixed sign. Integrating around one circle gives $h'=1$ everywhere or $h'=-1$ everywhere. Bijectivity gives $h=q$ or $h=-q$; in the latter case reverse the receiving axis by a fixed proper rotation before applying the proved case.

There is also a quantitative necessary condition for a proposed *smooth zonal normal-sphere map* and a given parallel lift, without asserting the existence of any spatial realization. If $\operatorname{tr}A\ge2-\epsilon$ globally, $0\le\epsilon<2$, the same derivative inequalities give $1-\cos u\le\epsilon/2$ at every point. Indeed for $q>0$ one has $[(1-q^2)v]'\ge-\epsilon q$; integrating from $q$ to $1$ yields $(1-q^2)v(q)\le\epsilon(1-q^2)/2$. The other hemisphere follows by integrating $[(1-q^2)v]'\le-\epsilon q$ from $-1$ to $q$. This is a bound on the parallel in-plane phase. A relative $C^0$ Gram tolerance alone does not imply a trace tolerance for this normal map.

The conclusion concerns a single global map of normal directions. Assigning different controls on distinct material sheets, composing noncoaxial maps which do not preserve any common family of parallels, or changing the entire spatial position allows other normals. The existing two-branch construction in [R935, Section 6](R935-registered-equatorial-Gauss-transport-from-the-whole-waist-to-the-folded-cap.md) illustrates the sheet distinction. The new curvature conclusion gives no exclusion for a general approximately isometric position with large labelled motion.
