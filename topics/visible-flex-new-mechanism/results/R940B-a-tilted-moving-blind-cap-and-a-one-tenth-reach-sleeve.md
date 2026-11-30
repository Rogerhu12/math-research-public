# R940B. A tilted moving blind cap and a long curved circular sleeve

This closed sphere has one stationary marked disk. Its opposite cap moves. This changes the spatial hard data of the western-path obstruction for R940. All constants below are in the new spatial units.

## The physical body

Write $L=6.5$, $b=1.18$, $r=1.19$, $a=b+r=2.37$, $h=.05$. Starting at the origin, follow the unit-speed planar spine
$$
 C'(s)=(\sin\theta(s),0,-\cos\theta(s)),\quad 0\le s\le L.
$$
The inclination is zero on the first $.1$, rises from zero to $\Theta=.84$ over length $\ell=4.65$, and is constant thereafter for length $1.75$. In the rising portion let $x$ be its increasing unit coordinate and use $\theta=\Theta F(x)$. Set $d=1/200$, $F(0)=0$ and
$$
 F'(x)=S_5(x/d)S_5((1-x)/d)/(1-d),\quad
 S_5(v)=10v^3-15v^4+6v^5
$$
with the usual constant extensions of $S_5$ at zero and one. The two end transitions have mean $1/2$, so $F(1)=1$. This gives $0\le \theta'<k=.182$ and $|F(x)-x|\le d/(1-d)$. The transverse orthonormal frame is $e_1=(\cos\theta,0,\sin\theta)$, $e_2=(0,1,0)$. Write $e=e_1\cos p+e_2\sin p$.

The central solid core is the union of closed radius-$b$ normal disks along the spine. Its lateral surface is $C+b e$. At the upper and lower ends, prolong along the fixed outward axial direction $u$ by an axisymmetric convex cap. Its meridian has transverse radius $R_c+(b-R_c)P$ and axial distance $h w$, with $P^6+w^6=1$ in the nonnegative quadrant. Use $R_c=1.16$ above and $R_c=.32$ below, then fill the terminal disk. The ends are flat to order six at the planar attachment and the circular side attachment. Take the outer $r$-parallel of this solid core. In particular the moving central sleeve is exactly $X=C+a e$. On a cap the offset normal components in its outward radial/axial frame are $(hP^5,(b-R_c)w^5)$ divided by their Euclidean norm. These explicit overlapping regular cap, sleeve and disk charts give a closed $C^2$ surface.

## Exterior balls for the nonconvex core

Each core cap and its adjoining *straight* half-cylinder constitute a convex solid. For a source point on the central tube an outward normal is a transverse unit vector $v$. Extend the spine straight by $h$ at both ends. For any two spine points at arclength separation $d_0\le6.6$, the angle of any two intervening tangents is at most $k$ times their arclength separation, and $k d_0<\pi/2$. Thus the squared chord is at least $2(1-\cos(kd_0))/k^2$ by integrating the scalar products of all tangent pairs. Its signed projection on $v$ is at most $(1-\cos(kd_0))/k$ by integrating the sines of the tangent angles. Every point of the extended spine is therefore at distance at least $b+2r<1/k$ from $C+(b+2r)v$. Every point of the core is within $b$ of that extended spine. This proves the exterior $2r$ ball for each central source.

For a source on one of the caps, use axial coordinate increasing *into* the curve from that end. At elapsed arclength $s$ from the end let $l$ and $h_1$ be the axial and unsigned transverse displacement of the centerline, and $\omega$ its inclination relative to the inward end tangent. Measured from either end $\omega$ increases from zero, stays below $\Theta$, and its speed is at most $k$. The central disk lies inside transverse radius $b+h_1$ and at axial distance at least $v=l-b\sin\omega\ge(1-bk)l$. Indeed $d(\sin\omega)/ds\le k\cos\omega$.

The transverse displacement obeys
$$
 h_1\le k l^2\frac{1+\cos\Theta}{4\cos\Theta}.
$$
To see this, integrate $dh_1/dl=\tan\omega$ using $\sin\omega\le kl$ and $\omega\le\Theta$. Up to $l_0=\sin\Theta/k$ the upper bound is $(1-\sqrt{1-k^2l^2})/k$; thereafter its tangent is $l\tan\Theta-(\sec\Theta-1)/k$. The maximum of the quotient of this affine part by $l^2$ is the displayed constant, and it also bounds the first part. Since $\cos(.84)>.667$,
$$
 \frac{2(1-bk)^2\cos\Theta}{k(1+\cos\Theta)}>2r .
$$
In particular $v^2\ge 2(2r)h_1$.

The center of an exterior $2r$ ball of the convex cap has outward axial coordinate $z_c\ge0$ and transverse radius at most $b+2r$. Its squared distance from the straight original end disk, $z_c^2+[(\rho_c-b)_+]^2$, is at least $(2r)^2$ by convexity. Enlarging transverse radius by $h_1$ reduces the latter squared radial term by at most $2(2r)h_1$. Moving the candidate disk axially away by $v$ adds at least $v^2$. This excludes the entire bent sleeve from this open ball. The opposite cap is also excluded: in the same axial direction its nearest possible coordinate is at least $L\cos\Theta-b\sin\Theta>2r$. The opposite terminal extension points further into this same half-space. This proves the exterior ball statement at both ends. Interior/exterior here refer to the closed filled core. Its normal-disk sections are simple: along each normal radius the preceding spine inequality makes the associated centerline point the unique nearest point; the caps are outside the end planes and separated from the remote sleeve by $v>0$.

Uniform exterior $2r$ balls imply the outer $r$-parallel has exterior and interior $r$ balls. Concretely $x+rv$ lies on the radius-$r$ ball about $x$ contained in the parallel solid, while the ball of radius $r$ about $x+2rv$ is disjoint from its interior. The strict larger exterior normal distance $2r$ gives uniqueness of the base foot, including the seams. The closed parallel has reach at least $r$.

## Marking, motion and an initial quantitative margin

On the upper terminal disk put all the stationary support within radius $1.13$. One can use the original three upper R926 distinct Hölder circles and the common R935 shallow relief on $\rho<.27$ there, extended by zero. Their graph over the plane has slope below $.05$ and Hessian norm below $.82$. Keep the whole disk $\rho\le1.13$ fixed pointwise. Near the outer upper rim one may add the R940 cylindrical hard fold with slope at most $10^{-5}$, turned on only for $|x|>1.132$, using a transition of width $.1$ and an axial cutoff of width $.4$ on the upper cap. Near the lower rim use the corresponding fold in its own coordinates, turned on for $|x|>.25$, with the same bounds. The two end bends have opposite side strengths $10^{-5}$ and $3\cdot10^{-5}/4$. The fold vanishes on a planar open overlap at the stationary upper disk. Central sleeve and the axis window outside the end neighborhoods are kept untouched by these end bends. A tiny independent radial perturbation on a compact central sleeve interval can likewise be used if its bounds are included; the following seed uses the unperturbed sleeve itself.

At phase $\beta$ use $Q_{-\beta}X(s,p+\beta)$ on the moving complement and the identity on the upper stationary disk. Here $Q$ is rotation about the original vertical axis through the origin. The lower blind cap has its own tilted local frame; its unbent part is intrinsically rotational. Its folded flat disk remains intrinsically planar. On the open planar upper overlap the two formulas and their first and second derivatives agree for every $\beta$. On every moving patch the Gram matrix is that of phase zero at the shifted label. All phases have a common $C^2$ reference manifold.

The core lies within radius $\sqrt{b^2+h^2}<1.182$ of the original spine. The resulting parallel diameter is at most $L+2(1.182)+2r<11.245$. Compare the modified shell to the rotated core parallel. The stationary relief is the only comparatively large second derivative and lies on a flat disk. The end folds have displacement below $.00003$, first ambient derivative below $.001$ and second directional derivative below $.004$ (use $|x|<2.4$ in end coordinates, $\max S_5'=15/8$, $\max|S_5''|<6$). In applying the upper cutoff away from the cap in its straight collar, the same estimates hold. Thus, including the relief, the whole position error is below $.002$, the length ratio is at most $1.002$ and the unsigned curvature bound is $K=.86$: for the folded part use $((1+.001)/1.19+.004)/(1-.001)^2$, and on the stationary cap use its graph Hessian bound. The slope $.05$ gives stretch $\sqrt{1+.05^2}<1.002$ on the flat disk. By the short-chord comparison in R919, $r_*=1.13$ suffices: $K r_*<1$, $(r_*+.002)/1.19<.96<\sin(5\pi/12)$ and $2(1.002)(1.19)(5/12)K<1$. The true diameter is below $11.25$, hence the all-phase reach exceeds $D/10$ and the fixed upper disk diameter $2.26$ exceeds $.2D$.

For the spatial separation take $e_*=(.8,0,-.6)$, so write $\cos\alpha=.8,\sin\alpha=.6$. On the opposite rotated spine the projection grows at rate $\sin(\alpha-\theta)$, reaching its maximum in the turning region. On the original spine it grows at rate $\sin(\alpha+\theta)$. Replacing the smoothed inclination there by $\Theta x$ costs at most $2\ell\Theta d/(1-d)<.04$ in the difference. The initial straight contributions cancel. The true spine projection difference, original lower end minus entire opposite spine, is therefore at least
$$
 \frac{\ell}{\Theta}\{.8(1-\cos\Theta)+.6\sin\Theta-(1-.8)\}
 +1.75(.8\sin\Theta+.6\cos\Theta)-.04 .
$$
The lower core rim adds $b(.8\cos\Theta-.6\sin\Theta)$ while the whole opposite core can add at most $1.182$. The isotropic $r$ addition cancels in the two support values. The bounds $.667<\cos(.84)<.668$ and $.744<\sin(.84)<.746$ follow from alternating Taylor polynomials. In sum the support difference exceeds $3.43$ before the tiny position perturbations and exceeds $3.42>.3D$ afterwards. The three separately identifiable upper Hölder circles fix three noncollinear centers. Their actual circles lie in the flat part outside the relief. A rigid congruence fixing the three centers is the identity or reflection in their common plane. The latter sends the large lower part above the stationary plane, away from the image; the former contradicts the computed support difference. Thus the rigid quotient separation is strictly positive as well.

## One fixed nonflat material

On the upper and lower shoulders fix the pullback of their axisymmetric straight-ended profiles, before the small nonambient end bends. On each folded planar hard wing the physical metric is exactly its planar metric. On the upper stationary disk use its actual graph metric. In the central spine coordinate, set
$$
 D_g(s)=a-\tfrac1{512}\sin^4(\pi s/L),\qquad
 E_g(s)=1+(a\theta'(s))^2+(D_g'(s))^2,\quad F_g=0,\quad G_g=D_g^2.
$$
At the joins the material matches through second order. The rotation-invariant target has strict negative curvature on a neighborhood of its middle, since $D'_g=0,D_g''>0$ there. In the true seed the central metric is $F=0$, $G=a^2$ and $E=(1-a\theta'\cos p)^2$ for the selected frame. The sign comes from $e_1'= -\theta' C'$. Thus new finite and continuous error estimates need only these explicit functions on the seed sleeve, plus the two true end patches. A changing fit to $E_g,D_g$ would constitute a different material. The surface, its reach, hold and rigid-quotient bounds are established at these seed data. Neither the seed nor a finite subsequent adjustment establishes an exact isometric flexible sphere.

## The original circular seed is far from the fixed metric

These two necessary estimates concern the original pair of pipe-end curves; the subsequent spatial family releases their positions and shapes.

For the original circular tube, the inside path $p=0$ has exact length $L-a\Theta=4.5092<4.51$, whereas the frozen central orthogonal meridian has length $L_g=\int_0^L\sqrt{E_g}\,ds\ge6.5$. Any boundary-preserving annular registration with relative spectral error $\eta<1$ satisfies $\sqrt{1-\eta}L_g\le4.5092$. Since $4.51^2<6.5^2/2$, the circular seed has $\eta>1/2$. Its two exactly correct components $F,G$ do not remove this defect.

There is also a hard-position obstruction that persists under arbitrary changes to the connector while both original end curves remain fixed. Let $p=(-a,0,0)$ be the western point of the upper pipe circle and $T_L=(\sin\Theta,0,-\cos\Theta)$ the lower axial unit vector. Every point $q$ of the original lower pipe circle obeys
$$
 (q-p)\cdot T_L=\int_0^L\cos(\Theta-\theta(s))\,ds+a\sin\Theta.
$$
The error from replacing the turning clock $F(x)$ by $x$ is at most $\ell\Theta d/(1-d)<.020$. Using the Taylor bounds above therefore gives
$$
 (q-p)\cdot T_L>
 .1(.667)+\frac{4.65(.744)}{.84}+1.75+2.37(.744)-.020>7.67.
$$
Meanwhile $|D'_g|\le4\pi/(512L)<.004$ and $a\theta'<.432$, so
$$
 L_g<6.5\sqrt{1+.432^2+.004^2}<7.09.
$$
The $g$-orthogonal meridian starting at $p$ must reach the lower circle, so its actual length is greater than $7.67$. Hence $\sqrt{1+\eta}L_g>7.67$. The exact decimal comparison $7.67^2>1.17(7.09)^2$ proves $\eta>.17$ for the original two end positions.

The actual new spatial solver therefore releases the blind cap's three translations and three rotations independently of the spine. It also deforms both pipe-end curves through genuine fields extending into the caps and keeps only the upper holding disk fixed. The entire sleeve can leave the circular-tube family. The two bounds above neither exclude that enlarged family nor establish that it contains an exact solution. Every accepted change must use the same frozen metric, and its global geometric conclusions must be established for its actual new shape.
