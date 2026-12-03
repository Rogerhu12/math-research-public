# Injectivity of the rim normal strip suffices for all signed parallels of the expanding disk

Use the [whole-disk support theorem](R938-a-common-radial-center-through-three-tenths-of-the-rim-radius-on-the-whole-expanding-Smyth-cap.md) at $r=0.30P$. Suppose that for every $|d|\le r$ the rim of $X+dN$, projected radially from its common center $O$, is a regular longitude graph of winding one around the true pole direction. Assume the physical map of the rim cylinder
$$
                     (u,d)\longmapsto X_{\rm rim}(u)+dN_{\rm rim}(u)
$$
is one-to-one. Then the normal map on the *entire closed disk* times $[-r,r]$ is one-to-one. Neither the latitude nor the distance of the moving rim at a fixed longitude needs to be monotone. The two hypotheses in this statement are tests on the genuine boundary. The positive support and curvature estimates in the cited theorem already apply to the entire disk.

For a fixed $d$, the radial projection is a local diffeomorphism on the disk and identifies its rim once with a Jordan curve. The boundary gluing argument in the support theorem identifies its image with the spherical side containing the true pole direction. At a fixed nonpolar longitude $\varphi$, the rim point is unique and depends smoothly on $d$. Represent the point in the half-plane of that longitude by $(R_b(d),\eta_b(d))$, where $R_b>0$ is its distance from $O$ and $\eta_b$ is the sine of latitude. These are regular plane coordinates away from the two longitude poles. The physical injectivity of the rim cylinder implies that this plane curve is simple. It is regular: its spatial derivative is the sum of the explicit $N$ and a vector tangent to the parallel disk, so its dot product with $N$ equals one. The same identity gives a stronger direction statement at every horizontal tangent:
$$
                  \eta_b'(d)=0\quad\Longrightarrow\quad
                  R_b'(d)=1/(N\cdot\omega)>0,
$$
where $\omega$ is the current radial unit direction.

Fix a ray at the chosen longitude, with sine of latitude $\eta$. The feasible offsets form a closed subset of $[-r,r]$; it is $\{d:\eta\ge\eta_b(d)\}$. Consider any complementary interval $(a,b)$ between two feasible offsets. Its endpoints satisfy $\eta_b(a)=\eta_b(b)=\eta$ and its interior lies strictly above that latitude. Necessarily $R_b(a)<R_b(b)$. Equality violates injectivity of the rim cylinder. To exclude the opposite order, join this simple plane arc to the horizontal segment going from its final point back to its initial point. The resulting Jordan curve encloses its bounded component above the segment. If $R_b(a)>R_b(b)$, the segment runs to the right and the curve is positively oriented. At any highest point on the arc the tangent is nonzero and horizontal, with the interior lying below it. Such a tangent in the positive orientation points to the left, contrary to $R_b'>0$ there. This also covers a horizontal interval at a highest level.

On each feasible ray its physical radius has derivative $1/(N\cdot\omega)>0$ at interior offsets. This is the derivative of the local smooth inverse branch even at a boundary offset, using a regular chart extended across the rim. On a closed interval between two feasible offsets interpolate the radius linearly on each intervening gap. Every such slope is strictly positive by the preceding paragraph. This extension is Lipschitz: compactness and uniqueness identify the feasible radii locally with the regular smooth inverse branch, and the endpoint values of each gap are those of the single smooth rim function $R_b$. On the feasible set its derivative is that of the local smooth branch almost everywhere, by differentiability at density points of their equality set. It has strictly positive derivative almost everywhere on the whole interval and is therefore strictly increasing by absolute continuity. On the pole ray all offsets are feasible, and the opposite ray belongs to none of the disk images. Thus distinct signed offsets cannot coincide. This argument also applies when the moving rim has more than one turning point in latitude.

## A boundary test with no offset variables

The rim-cylinder assumption follows if the smooth closed rim is embedded and its normal chord quotient exceeds $r$ for each ordered pair of distinct labels:
$$
       \frac{|X(v)-X(u)|^2}{2|(X(v)-X(u))\cdot N(u)|}>r .
$$
A zero denominator for a nonzero chord is assigned $+\infty$. Here $N$ is just the actual disk normal along the rim; it lies in the normal plane of the rim curve. For $|d|\le r$, the point $X(u)+dN(u)$ has strictly greater distance to $X(v)$ than to $X(u)$, by squaring the two distances and using the displayed inequality. If the same point belonged to the normal fiber based at $v$, interchanging $u,v$ gives the opposite strict inequality. This also shows why an ordinary tubular radius for the boundary curve larger than $r$ suffices.

The long-chord test can be localized. Using unit arclength on the rim, its ambient curvature vector is the sum of its perpendicular intrinsic and surface-normal components. Their magnitudes are $|V|/P$ and $|\ell|$. Thus the whole rim satisfies the explicit upper bound
$$
 B_\gamma=\sqrt{1+2.294^2}/P<2.503/P .
$$
Two labels whose shorter rim arclength is at most $\pi/B_\gamma$ already have quotient at least $1/B_\gamma>0.30P$. Indeed on a unit-speed space curve with curvature bounded by $B_\gamma$, integration of its tangent correlations gives chord norm at least $2\sin(B_\gamma L/2)/B_\gamma$, and the chord makes angle at most $B_\gamma L/2$ with its initial tangent, as in the [short-disk chord estimate](an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md). For the endpoint $B_\gamma L=\pi$ use continuity or the chord lower bound alone. The same estimates guarantee that such a chord cannot vanish. For the remaining pairs a strict distance $>2r$ suffices, or one can check the sharper ordered quotient directly together with distinctness. These are checks on two boundary labels; they require neither whole-disk point pairs nor two independent offsets. Cross-pairs with a future bridge, and reach of the fully joined closed surface, are separate questions.
