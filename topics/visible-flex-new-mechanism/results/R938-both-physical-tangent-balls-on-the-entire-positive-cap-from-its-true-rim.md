# Both tangent balls on the entire developed round cap from its actual rim

Let $0<R<\pi/2,\ s=\sin R,\ c=\cos R$. Equip the closed material disk with $\sigma=dr^2+\sin^2r\,du^2$. Take a smooth positive second form $b$ satisfying the exact Gauss–Codazzi equations on the whole disk and let $X$ be its physical Gauss–Weingarten development. At $r=R$ use the orthonormal frame $(s^{-1}\partial_u,-\partial_r)$ and write $L=b_{11}>0,\ M=b_{12}$. In particular these are the traces of the same disk. The [Dirichlet and exact matching result](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md) supplies one way to obtain such a disk. The following two tests use the full rim.

1. The physical rim normals lie in one open hemisphere of the normal sphere. A sufficient test involving only the two shape traces is
$$
                  s\int_0^{2\pi}\sqrt{L^2+M^2}\,du<2\pi .
\tag{1}
$$
2. Around the actual rim,
$$
         c+\frac{LM'-ML'}{L^2+M^2}>0 .
\tag{2}
$$
Here a prime differentiates the material angular coordinate, without an arclength rescaling.

Then $X$ is an embedding on the closed disk. For every ordered pair of disk points $x,y$, including rim points, its two radius-$r_*$ tangent balls satisfy
$$
 |X(y)-(X(x)\pm r_*N(x))|\ \ge r_*,\qquad
 r_*=\left[\max_u\frac{T(u)+\sqrt{T(u)^2-4}}2\right]^{-1},
 \qquad T=L+\frac{1+M^2}{L}.
\tag{3}
$$
The sign of the chosen normal does not affect the pair of inequalities. The tests and $r_*$ depend only on the exact disk rim. Near the spherical shape $L=1,M=0$ both tests are strict at this $R$ and remain strict in a $C^1$ neighborhood. The bound covers all within-cap pairs of the physical immersion. Pairs involving the rest of a closed surface require their own estimates. In particular (3) by itself does not certify the reach of a surface with boundary in the sense that includes its boundary normal cone.

## The entire physical Gauss map is one convex sheet

Let $e=X_u/s,\ t=-X_r$ at the rim and $N=e\times t$, with the convention $dN=-dX\circ b^\sharp$. One can arrange the positively oriented development with this sign at the outset. The round connection and physical frame give
$$
 e'=ct+sL N,\qquad t'=-ce+sM N,\qquad
 N'=-s(Le+Mt).
\tag{4}
$$
In particular the rim normal curve is regular; its speed is the integrand in (1). The unit tangent is $-(\cos\alpha\,e+\sin\alpha\,t)$ with $\alpha=\arg(L+iM)$. Its oriented geodesic curvature times its speed is $c+\alpha'$, by (4). The orientation of the material disk with frame $(s^{-1}\partial_u,-\partial_r)$ is its usual polar orientation, with $u$ increasing on its positively oriented boundary. The Gauss map is orientation preserving and a local diffeomorphism up to the rim since $\det b^\sharp=1$.

For completeness, any regular closed spherical curve $\gamma$ of length less than $2\pi$ lies in an open hemisphere. Otherwise the origin belongs to the compact convex hull of its image. Write zero as a positive convex combination of finitely many of its nonzero points. Outside a set of axes $a\in\mathbb S^2$ of area zero the listed dot products with $a$ are nonzero, so have both signs. A generic perpendicular great circle is met transversely at least twice. The spherical averaging identity is
$$
 \int_{\mathbb S^2}\#\{v:\gamma(v)\cdot a=0\}\,da=4\operatorname{length}(\gamma),
$$
counting all intersections with parameter multiplicity. To see it, parameterize by arclength and apply the coarea formula to $a\cdot\gamma(v)=0$. At each $v$ the integral over $a\perp\gamma(v)$ of $|a\cdot\gamma'(v)|$ equals $4$; the spherical gradient in $a$ has length one there. The averaged lower bound $2\,\operatorname{area}(\mathbb S^2)$ contradicts length less than $2\pi$. This proves sufficiency of (1).

Rotate the verified hemisphere to $n_3>0$. For any value off $N(\partial D)$, all preimages are interior, form a compact discrete set, and their number is locally constant. Consequently it is constant on the connected component containing the closed lower hemisphere. If any point there had a preimage, the area of the Gauss map counted with multiplicity would be at least $2\pi$. Its exact area is instead the intrinsic area $2\pi(1-c)$ since $K=1$. The complete normal image therefore lies in $n_3>0$.

The gnomonic projection $G(n)=(n_1,n_2)/n_3$ maps this hemisphere diffeomorphically onto the oriented plane. The signed planar curvature of $G\circ N$ on the rim has the same sign as the signed spherical geodesic curvature there: the planar oriented determinant of the velocity and acceleration is $n_3^{-3}\det(n,n',n'')$. Thus (2) gives strictly positive planar rim curvature. Its tangent has winding number one. Indeed in any positively oriented global disk chart the derivative of $G\circ N$ is a continuous map from the whole disk to $\mathrm{GL}^+(2)$. Its restriction to the circle is null-homotopic, and application of this derivative to the boundary velocity preserves that velocity's degree one.

The rim is a strictly convex embedded Jordan curve. To verify this without any simplicity assumption, parametrize by its tangent angle, which increases exactly once by $2\pi$. Each fixed linear projection of the curve has a unique maximum and minimum, with strict monotonicity on the connecting open arcs. The normal to the curve at any chosen parameter can be signed so its corresponding projection has its unique maximum there. This precludes a double point and supplies a supporting line at every point. The turning orientation is positive, hence the bounded convex component has winding one and the exterior has winding zero. For $G\circ N$, each interior preimage has local degree $+1$. The degree away from the rim equals its winding number, so there is exactly one preimage over each point inside and none outside. No interior disk point can map to the rim, as it would cover an open neighborhood containing exterior points. Combining this with boundary injectivity shows $N$ is a diffeomorphism of the closed disk onto a convex spherical domain. Specifically, for any two of its values the unique shorter great-circle segment lies in the image, since $G$ takes that segment to their Euclidean line segment. This argument uses the physical Gauss map; the auxiliary gnomonic gradient for the prescribed-determinant equation plays no role.

## Integration of the two support inequalities

In physical normal coordinates $n=N(x)$ set $Z(n)=-X(x)$. Its differential is the positive symmetric endomorphism of $T_n\mathbb S^2$ whose eigenvalues are the two principal radii. Indeed the image tangent plane is $n^\perp$, and (4)'s Weingarten convention gives $dZ=dX\circ(b^\sharp)^{-1}\circ(dX)^{-1}$ on this plane. By the [whole-disk curvature maximum](R938-the-full-shear-determines-the-positive-round-disk-and-its-largest-curvature-is-on-the-rim.md), $dZ\ge r_*I$ everywhere with the value (3).

Take distinct normal directions $n_0,n_1$ and parameterize their shorter great-circle segment by arclength $\gamma(v)$, $0\le v\le\theta<\pi$, with $U=\gamma'$. We have $n_1=\cos(\theta-v)\gamma+\sin(\theta-v)U$ and $n_0=\cos v\,\gamma-\sin v\,U$. Because $dZ(U)\perp\gamma$, integration along the actual cap yields
$$
 \begin{split}
 (Z(n_1)-Z(n_0))\cdot n_1&\ge r_*(1-\cos\theta),\\
 (Z(n_1)-Z(n_0))\cdot n_0&\le -r_*(1-\cos\theta).
 \end{split}
\tag{5}
$$
The first inequality is strict relative to zero for distinct normals. Thus $X$ is injective and, being a smooth immersion of a compact disk, is an embedding. For the center $Z(n_0)+r_* n_0$, project the displacement to $Z(n_1)$ onto $-n_0$ to get a component at least $r_*$. For $Z(n_0)-r_* n_0$, project onto $n_1$ to get a component at least $r_*(1-\cos\theta)+r_*\cos\theta=r_*$. Reflection from $Z=-X$ gives (3), including equality at the point of tangency. Curvature at a rim maximizer is attained as a limit from interior points, so no larger uniform radius can hold in both inequalities for every ordered within-cap pair.
