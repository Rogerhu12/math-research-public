# R1620. A cone-entry obstruction to the pole stroke on the matched sphere

Consider the exact finite parameter root and zero-time sphere of [R1594](R1594-one-thick-matched-sphere-and-the-waist-antipode-obstruction.md). In either hemisphere the first open flat cone has physical radii $a=1.25$ and $b=2.9561$, constant $p=r_s=1/\sqrt{1+(.6/2.0134)^2}$, proper width $L=(b-a)/p$, and material period $2\pi$. Suppose a $C^2$ isometric embedding has reach $\ge .1D_0$ and increases the distance of its two material poles by $4.71$ or more. For each inner circle denote its pole by $P$, the position by $X$, and the outward-from-pole material unit tangent by $U=X_s$. Bars below denote the uniform average in material angle.

**Proved.** If the normal curvature of the angular tangent is everywhere nonzero on both inner circles, the two independent entrance vectors must satisfy
$$
 \frac12\sum_{\rm hemispheres}\big|\bar X(a)-P+L\bar U(a)\big|>1.02577746. \tag{1}
$$
The rotational reference misses (1) by more than $.1406876$. At the six original finite terminal registrations of R1616 (three inputs, each at two independent angular resolutions), even after allowing all continuous interpolation consistent with the surface curvature, the corresponding upper bounds miss (1) by between $.06696$ and $.10083$. These bounds apply to an open neighborhood of each registered position-and-tangent input, with independent rigid poses. They leave open other entrance data and an angular normal curvature zero. The conclusion concerns the prescribed pole stroke; a material witness elsewhere has its own conditions.

## The full cone determined by a noncharacteristic inner circle

On the cone write $g=ds^2+r^2dq^2$, $T=X_q/r$, and use an arbitrary continuous normal $N$. Write $\ell,m,n$ for the entries of its shape tensor on the orthonormal pair $U,T$, with $dN=-dX\,S$. Where $n\ne0$, set
$$
 A=\frac{m/n}{\sqrt{1+(m/n)^2}},\qquad \rho=\sqrt{1-A^2},\qquad \kappa=n/\rho^2 .
$$
These letters on the right below always designate values at the inner circle. Zero Gaussian curvature makes $\kappa$ the signed nonzero principal curvature, and reach gives $|\kappa|\le C=10/11.386$ by the initial diameter bound.

We give the regularity detail underlying full coverage. When $dN$ has rank one, the constant-rank theorem gives $C^1$ coordinates with one coordinate $\lambda=e\cdot N$ and $N=N(\lambda)$. The level leaves have tangent perpendicular to both $N$ and $N_\lambda$ by symmetry of $II$; thus their tangents have a constant direction on each leaf. Taking $h=v\cdot X$ for a fixed direction transverse to the neighboring leaf normals and nonorthogonal to the central leaf tangent, one obtains $X=A_0(\lambda)+hB_0(\lambda)$ locally. The functions $A_0,B_0$ are $C^1$ by evaluation at two fixed $h$ sections. Along a continued central leaf these functions have identical first derivatives at its fixed $\lambda$ on every overlap in the same $(\lambda,h)$ coordinates. At finite $h$, $X_\lambda=A_0'+hB_0'$ therefore stays bounded while $d(e\cdot N)(X_\lambda)=1$. Along this leaf rank cannot fall to zero at an interior endpoint. Geodesic continuation and the same coordinates then extend the straight line to the boundary. At the inner boundary this argument starts in a one-sided rank-one neighborhood; the straight outward vector is transverse because $n\ne0$.

In the Euclidean development of the cone the unit outward ruling has material components $(\rho,-A)$ on $U,T$ at entry. Its signed angular momentum is $-aA$. At radius $r$ the components are $(\sqrt{1-k^2A^2},-kA)$ with $k=a/r$. It reaches the outer circle without a turn. Its material angle there, or at any intermediate radius, is
$$
 q_r=q_i+\frac{\arcsin(kA)-\arcsin A}{p}.
$$
This circle map has degree one. Distinct outward rulings cannot intersect: the shape is rank one along each such ruling and its kernel line there is unique; a common line going outward crosses the inner radius only once. Continuity and flat local geodesic uniqueness give full coverage. The local expression above for $B_0$ also shows that the line direction and hence $q_r(q_i)$ are $C^1$. Differentiating $N(q_i,a)=N(q_r,r)$ and using $N_{q_i}=-a(mU+nT)\ne0$ gives $J=\partial q_r/\partial q_i>0$. These claims do not require third spatial derivatives of $X$.

At the second circle $m/n=kA/\sqrt{1-k^2A^2}$. Preservation of the normal, differentiation in $q_i$, and the constant sign of the nonzero curvature along each ruling give
$$
 n(r,q_r)J=k\kappa\rho\sqrt{1-k^2+k^2\rho^2}. \tag{2}
$$
The angular frame equation $T_q=-pU+rnN$ integrates to $p\bar U=r\overline{nN}$. Consequently (2) gives the vector identity
$$
 \bar U(r)=\frac ap\left\langle \kappa N(a)\,\rho\sqrt{1-k^2+k^2\rho^2}\right\rangle_{q_i},\qquad
 \bar U(a)=\frac ap\langle\kappa N(a)\rho^2\rangle_{q_i}. \tag{3}
$$
The same entrance measure and the same vectors occur at every radius. Formula (3) allows both signs of $N(a)\cdot e$ for any chosen spatial direction $e$.

## Finite-width vector gate and the unprescribed rest of the sphere

Define
$$
 F(\rho)=\frac1{b-a}\int_a^b \rho\sqrt{1-(a/r)^2+(a/r)^2\rho^2}\,dr,\qquad
 E_\beta=\max_{0\le\rho\le1}|F(\rho)-\beta\rho^2|.
$$
Integrating (3) in proper length yields
$$
 |\bar X(b)-\bar X(a)-L\beta\bar U(a)|\le L(Ca/p)E_\beta . \tag{4}
$$
Let $s_b$ be the proper distance to the outer circle, $S$ the proper distance to the waist, $\nu$ the vertical speed of the rotational reference, and $z_0(b)=\int_0^{s_b}\nu\,ds$. The remaining material meridians each have length $S-s_b$. Both halves meet at the same material waist, so its centroid is shared. Applying the triangle inequality to these two still unprescribed halves bounds the final pole chord by $\sum |\bar X(b)-P|+2(S-s_b)$. The reference chord is $2\int_0^S\nu\,ds$. Combining with (4) gives, for every real $\beta$,
$$
 \frac12\sum|\bar X(a)-P+L\beta\bar U(a)|\ \ge z_0(b)+2.355-\int_{s_b}^S(1-\nu)\,ds-L(Ca/p)E_\beta. \tag{5}
$$
No assumption on the waist plane, registration across space, choice of the two pole normals, second flat cone, or sign of a meridian's height speed was used.

For the exact R1594 parameter box, the 384 radial interval cells and 160 entrance subdivisions give $z_0(b)+2.355-\int(1-\nu)ds>1.35326761$ and $E_1<.16058480$. Keeping the directed intervals together in (5) gives (1). The checker uses exact rational inputs including both root radii $10^{-8}$, 39-digit interval arithmetic, and monotonic ramp endpoint enclosures. It integrates the two nonconstant slope drops in physical $r$ and the last turn in its own proper coordinate. For fixed $\rho$ the kernel integrand is increasing in $r$, permitting left/right Riemann bounds. Its second $\rho$ derivative is $k(3t-t^3)$ with $t=k\rho/\sqrt{1-k^2+k^2\rho^2}$; at $k=1$ it is simply two. Linear interpolation of $F-\beta\rho^2$ on $M$ equal intervals thus costs at most $\max(\beta,|1-\beta|)/(4M^2)$ for the positive $\beta$ used. The independent 32/32 and 128/96 budgets and seven coefficient choices are retained with the final 384/160 budget.

## What is excluded at the finite physical registrations

The supplied samples are $X(q_j)-P$ and $U(q_j)$ on each inner circle $r=a$. For any exact realization with the stipulated curvature bound,
$$
 |X_{qq}|\le a\sqrt{p^2+(aC)^2},\qquad |U_q|\le\sqrt{p^2+(aC)^2}.
$$
The periodic trapezoidal bound for $X$ and the mean distance to the nearest node for $U$ give a total error at most $\sqrt{p^2+(aC)^2}\,[a\pi^2/(3Q^2)+L|\beta|\pi/(2Q)]$ in the combined vector from $Q$ uniform points. All saved binary64 components were converted to exact dyadic rationals before averaging. Independent rotations and reflections of the two registrations preserve the norms; translations disappear on subtracting each pole.

| R1616 terminal word | Points per entrance circle | Upper bound from the saved samples, including the whole continuous quadrature error | Strict gap in (1) |
|---|---:|---:|---:|
| Strong | 56 | .952553 | >.07322 |
| Strong | 88 | .924954 | >.10082 |
| Intermediate | 56 | .958366 | >.06741 |
| Intermediate | 88 | .930767 | >.09501 |
| Mild | 56 | .958814 | >.06696 |
| Mild | 88 | .931215 | >.09456 |

In particular, if the maximum pole-relative position and tangent errors on side $j$ are $e_j,f_j$ after its rigid registration, any admissible exact extension must pay $\frac12\sum_j(e_j+L f_j)$ at least the corresponding strict gap, unless it has an angular normal curvature zero on an inner circle. The original numerical fields need no claim of exact isometry or certified continuation for this neighborhood conclusion. The rotational reference has the exact combined norm $z_0(a)+L\nu(a)<.885090$ and the interval computation gives its stated strict gap. A closed motion with a different material witness, or with a truly different cone entrance, remains open.
