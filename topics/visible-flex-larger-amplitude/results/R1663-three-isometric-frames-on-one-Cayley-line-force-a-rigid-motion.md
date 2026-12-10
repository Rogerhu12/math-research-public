# Three finite isometric frames cannot share one scaled Cayley rotation field on a closed surface

**Status: proved within the stated scope.**

Let $M$ be a connected compact oriented surface without boundary. For two $C^2$ isometric immersions in $\mathbb R^3$, the oriented extensions of their tangent differentials determine one relative rotation $Q(x)\in SO(3)$ at each material point. When $Q$ avoids rotation angle $\pi$, write
$$
 Q(Z)=(I+[Z]_\times)(I-[Z]_\times)^{-1},\qquad [Z]_\times v=Z\times v.
$$
Suppose $F_0,F_1,F_2$ induce the same full material metric and
$$
 dF_1=Q(Z)dF_0,\qquad dF_2=Q(cZ)dF_0
$$
for a single $C^1$ spatial vector field $Z$ and a single real constant $c\notin\{0,1\}$. Then $Z$ is constant, and all three immersions differ by ambient rigid motions. No temporal derivative, positive support, curvature sign or bound on the size of the finite displacement is required.

There are two related tests. A single pair of isometric immersions whose relative rotation has one spatially constant angle strictly below $\pi$ is rigid. Also suppose $F(t)=P+A\cos t+B\sin t$ with $P,A,B$ of class $C^2$ on $M$. Five distinct marked phases modulo $2\pi$ with one common induced metric of rank two force the entire circle of positions to consist of rigid motions. These statements concern the positions or the material relative rotation. The earlier [R1510](R1510-single-temporal-harmonic-second-form-rigidity.md) treats a single harmonic in the *second fundamental form* and supplies the rank-one generator argument used below.

## A closed-surface differential lemma

Let $X:M\to\mathbb R^3$ be a $C^2$ immersion. For a $C^1$ field $W:M\to\mathbb R^3$ suppose $dW\times dX=0$ as a vector-valued exterior two-form. In any positively oriented orthonormal tangent frame the identity $W_1\times e_2-W_2\times e_1=0$ makes both $W_i$ tangent and gives a trace-free endomorphism $C$, defined by $dW=dX\,C$. Assume $C$ is self-adjoint wherever its rank is two, and every rank-two neighborhood has zero mean curvature for $X$. Then $W$ is constant.

To see this, a rank-one point cannot be a limit of rank-two points. Self-adjoint trace-free real matrices of order two have rank zero or two, and self-adjointness is closed under limits. The rank-one set is therefore open. On it $\operatorname{Im}C=\ker C$. The line continuation of R1510 applies without any condition on the other connected components of the rank strata. In detail, choose a noncritical component $s=W_j$. In a constant-rank chart write $W=\gamma(s)$ with $\gamma'_j=1$. A level of $s$ maps by $X$ to a line parallel to $\gamma'(s)$. For a fixed vector $e$ with $e\cdot\gamma'(s)\ne0$, use $t=e\cdot X$ as second coordinate. Then $X=P(s)+tV(s)$, with $P,V$ of class $C^1$ obtained from two constant-$t$ sections. Overlaps along a fixed leaf retain the same germs of $P,V,\gamma$ in $s$. Hence on that leaf
$$
 \|dW\|\ge \frac{|\gamma'(s)|}{|P'(s)+tV'(s)|}.
$$
At any finite endpoint of the $t$ interval the generator has finite material length. The induced metric is complete, and the displayed lower bound keeps the limiting rank positive. Rank two at the limit is impossible because rank two is open. The rank-one chart therefore extends. An unbounded generator contradicts boundedness of $e\cdot X$. There is no rank-one point.

So $C$ is self-adjoint everywhere. The continuous covariant form $B=g_X C$ is trace free and Codazzi in distributions. Indeed, $d(dW)=0$ and $dW=dX\,C$ yield the covariant Codazzi equation by projecting onto the tangent plane and using the metric connection. In oriented isothermal coordinates $B_{11}=-B_{22}=a$, $B_{12}=B_{21}=b$. The two Codazzi equations cancel all conformal-factor terms and give the Cauchy--Riemann equations for $a-ib$. With a $C^1$ induced metric the isothermal changes are locally $W^{2,p}$ for finite $p>2$, by the uniformly elliptic isothermal-coordinate equations. Equivalently one can use a harmonic coordinate and its local conjugate, obtaining $W^{2,p}$ coordinates with nonvanishing Jacobian on a small disk. These changes allow the preceding identities in distributions: the Christoffel terms are locally $L^p$ and multiply continuous coefficients. Weyl's lemma makes $a-ib$ holomorphic. The surface has an open elliptic patch. At a farthest point from any fixed point of the image, $X-O$ is nonzero and normal, and
$$
 g_X + ((X-O)\cdot n)\,II_X\le0
$$
as quadratic forms at that maximum. Thus $II_X$ is definite nearby. Rank two is excluded there by the zero-mean-curvature assumption. The holomorphic form vanishes on this open patch, hence on the connected surface. This proves the lemma.

## Three material frames

For $i=1,2$ put $U_i=D_i Z$ in an oriented orthonormal frame of $dF_0$. The axial vector of $Q(Z)^{-1}dQ(Z)$ is $2(dZ-Z\times dZ)/(1+|Z|^2)$. Applying $d^2F_j=0$ first at scale one and then at scale $c$, multiplying out the scalar factors and subtracting gives
$$
 dZ\times dF_0=0,\qquad (Z\times dZ)\times dF_0=0.
$$
The first equation furnishes the trace-free tangent matrix $C$. Write $z_i=Z\cdot e_i$. The second is exactly
$$
 z_2U_1-z_1U_2-Z(U_1\cdot e_2-U_2\cdot e_1)=0.
$$
At a rank-two point with $Z\cdot n\ne0$, the normal component forces $C$ self-adjoint. Independence of $U_1,U_2$ then gives $z_1=z_2=0$. At a rank-two point with $Z\ne0$ and $Z\cdot n=0$, choose $e_1=Z/|Z|$. Taking the $e_2$ component yields $U_2\cdot e_2=0$; the $e_1$ component gives $U_1\cdot e_2=0$. Trace zero now yields $U_1=0$, a contradiction. Consequently on the entire open rank-two set $Z=f n$, including at possible zeros. Since all derivatives of $Z$ are tangent, $df=0$ there. On each component $f$ is nonzero, $C=-fS_{F_0}$ is self-adjoint and $\operatorname{tr}C=0$ gives zero mean curvature. The closed-surface lemma proves $Z$ constant. Integration of the two constant relative rotations gives the claimed congruences.

## One pair with constant rotation angle

For isometric $F_-,F_+$ with relative angle $\theta<\pi$, let $X=(F_-+F_+)/2$, $V=F_+-F_-$. The matrix $(I+Q)/2$ is invertible, so $X$ is an immersion and
$$
 dV=W\times dX,\qquad W=2Z,\qquad |W|=2\tan(\theta/2).
$$
If this last quantity is spatially constant and positive, $dW$ is tangent by the cross identity. At every rank-two point its image spans the tangent plane, and $W$ is perpendicular to this image. Thus $W=f n_X$ with constant nonzero $f$ on each rank-two component. The same lemma gives $W$ constant. The congruence follows by solving the Cayley relation. If $\theta=0$, the two differentials already agree.

More generally the same conclusion holds if the finite midpoint rotation field lies on one fixed nondegenerate ellipsoid. Write it as $|L(W-a)|=r$ with $L$ invertible. For $X'=LX$, $W'=L(W-a)$ the exterior cross equation is preserved, since $(Lv)\times(Lw)=\det(L)L^{-T}(v\times w)$. The preceding constant-length differential argument makes $W'$ constant. It uses the induced metric of $X'$ for the lemma and returns to the original Euclidean metric for the conclusion.

The strict upper cutoff on the angle has content. Start from a smooth embedded closed surface with an open flat disk in the plane $z=0$. In a smaller subdisk insert a small one-sided smooth bump vanishing on a neighborhood of its rim. Call the resulting embedding $F_-$. On the complement of the subdisk define $F_+=-F_-$. On the subdisk define $F_+=-J F_-$, where $J(x,y,z)=(x,y,-z)$. The two formulas agree on the flat overlap including all derivatives. Both induce the original material metric; their oriented frame rotation on the complement is the half turn about the local normal, and on the subdisk is the half turn $-J$ about the fixed vertical axis. By choosing the bump small the two maps are embedded. Negating the second image reflects just the bump relative to the first, changing the enclosed volume by twice its nonzero signed volume. The images are incongruent.

## Five phases of a position harmonic

At a material point every Gram component of $dP+dA\cos t+dB\sin t$ has Fourier degree at most two. Equality to one fixed component at five distinct phases makes it constant for all phases. In particular, for every real material tangent $v$,
$$
 |dA(v)|=|dB(v)|,\quad dA(v)\cdot dB(v)=0,\quad
 dP(v)\cdot dA(v)=dP(v)\cdot dB(v)=0.
$$
Polarization makes the complex span of the image of $dA+i\,dB$ totally isotropic for the ordinary complex bilinear dot product in $\mathbb C^3$. A totally isotropic subspace has complex dimension at most one since it sits inside its orthogonal complement. At an active point pick $v$ with $dA(v)\ne0$. Then $n=dA(v)\times dB(v)/|dA(v)|^2$ is independent of the choice: multiplication by a nonzero complex scalar on the isotropic line rescales the cross product and its denominator by the same positive number. Thus $dB=n\times dA$. For active directions $dP(v)$ is parallel to $n$, and density gives this for every direction at the point. The active set is closed as well as open: at a boundary point one would have $dA=dB=0$ and $\operatorname{rank}dP\le1$ by continuity of minors, contrary to the common positive metric. On a connected surface either the position oscillation consists of translations or the relations hold globally. In the latter case
$$
 dF(t)=\operatorname{Rot}_{n(x)}(t)\,dF(0).
$$
The single-pair result for any fixed $0<t<\pi$ makes $n$ constant, because the oriented rotation with this angle has a unique signed axis. The entire circle consists of rigid motions.

## Consequence for full-amplitude searches

Any three exact frames in a nonrigid compact closed fixed-metric construction must escape the stated common-scale half-angle relation whenever two of their images are incongruent. The spatial Cayley axis and length can both vary in the theorem. For a movie represented by the one temporal position harmonic, five marked exact metric checks suffice to exclude it. These tests use exact equality of the three Gram entries and provide no numerical lower bound for a nearly collinear rotation field. The unrestricted closed fixed-metric movie remains open.
