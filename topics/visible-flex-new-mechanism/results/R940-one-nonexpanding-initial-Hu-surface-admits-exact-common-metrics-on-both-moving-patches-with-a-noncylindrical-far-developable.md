# A nonexpanding initial Hu surface has two exactly isometric moving patches, one with spatially varying rulings

On the same two-slope Hu material annulus, a single alteration of the initial position produces a fixed metric for which both of the following patches are exactly isometric at every time. One contains the complete straight face and .072 of each adjoining shoulder at every longitude $-.4\le s\le.4$. The other contains the complete back face and both shoulders beyond their .97 material cuts. Its ruling directions genuinely vary along the finished back. These two patches and all contacts between them meet radius $R=.270259$. The initial annulus also satisfies every ordered rolling-ball inequality across its entire material domain. The intervening moving shoulders and two end caps remain part of the construction problem.

## The initial map and its complete rolling-ball test

Write $k=997/310$, $r_0=1/k$ and let $\rho=r_0-x(v)$ be the distance to the vertical axis of the actual convex-averaged initial meridian. Apply a horizontal radial map $\rho\mapsto\phi(\rho)$, preserving height and angular position. It has $0\le\phi'\le1$ and $\phi(\rho)\le\rho$, so the complete ambient map is 1-Lipschitz. This gives a diameter bound for the new initial image for any common original material domain. The straight face stays at its original world positions.

For $\rho\le r_0$ the radial map is the identity. It is constant at $r_0$ until $\rho=r_0+10^{-6}$. On the interval from that point to $r_0+10^{-4}$ its derivative increases from zero to one by the binomial tail $\sum_{i=8}^{15}\binom{15}{i}w^i(1-w)^{15-i}$ in the normalized radial coordinate $w$. The first possible nonzero term of $\phi'$ has degree eight, hence the new warping factor has no artificial cubic birth at that mouth. At material distance .072 the outward-rounded radial displacement of the original meridian is below $9.981773\cdot10^{-7}$, so the complete enlarged near patch is flat in this initial metric. The radial loss on the ensuing linear interval is exactly $.0000505$. At the two original radial values for .94 and .97 of the bend, decrease the derivative from one to zero by $1-3w^2+2w^3$. The remaining back is exactly cylindrical, at radius $r_c$. All original surface points have $\rho\ge r_0$, and the resulting meridian is $C^2$ at every join. Its largest radial movement is below $.000061665$.

With the original meridian written in arclength $l$, its new planar curvature numerator is
$$
\phi'(\rho)\kappa_{\rm old}+\phi''(\rho)x_l^2z_l .
$$
On the near transition $z_l>0$ and $\phi''\ge0$. Both are negative on the open far transition. The denominator is $(z_l^2+(\phi'x_l)^2)^{3/2}$. A directed 12,000-cell calculation bounds the curvature of the complete original mixed shoulder by $3.688326$, and the factorized signed numerator is nonnegative down to its flat birth. The unmodified circular shoulder has curvature at most $25/7$. The new near and far transition bounds are respectively $1.777611$ and $.237462$. On the two flat parts $z_l$ stays away from zero. The full planar cross-section is thus regular and convex. Its tangent turns once: the perturbation from the identity to $\phi$ preserves the nonvanishing tangent, and the two affine shelves occur on different edges of the original convex Jordan curve.

The whole closed convex planar section with $\kappa<1/R$ has its two tangent disks of radius $R$. The outer one follows from supporting half-planes. For the inner one, the inward parallel at distance $R$ still has a positive tangent speed multiplier $1-R\kappa$, a monotone tangent angle and total turn $2\pi$. Its closed convex body plus the radius-$R$ disk recovers the original convex body by equality of their support functions. This proof also covers straight segments. In the initial world, cylindrical projection $(X,Y,Z)\mapsto(\sqrt{X^2+Y^2},Z)$ about the actual vertical axis is 1-Lipschitz. Each tangent-ball center projects to exactly the corresponding disk center, since the initial radius is at least $1/k>R$. This proves all ordered feet throughout the original longitude interval and the entire new transverse section, including feet in different clipped or unchanged zones.

## The two moving patches

Freeze $g=F_0^*e$ for this new initial surface. The near patch has metric $ds^2+dz_0(v)^2$, plus its central straight face. Use the old unit-speed opening directrix $C_t(s)$ at the original positions on the face and the vertical product $C_t(s)+z_0(v)e_z$ on the shoulders. This is exactly isometric and joins with its full two-jet. The tangent directrix angle stays inside $(-\pi/2,\pi/2)$, with planar curvature at most $k$. Extending its ends by tangent rays yields a graph. Its signed parallels at all distances $|d|<1/k$ are graphs strictly ordered at each fixed horizontal coordinate. Thus both rolling tests hold on the whole near product.

On the entire far patch let $j=kr_c$ and take the rigid material coordinates $x=js$, $y=z_0(v)-z_B$. The fixed metric here is exactly $dx^2+dy^2$. For the first half of the opening use the planar centerline construction in the previous result, with speed $j$. Its vertical rulings give an isometry on the full back. After that half, prescribe the nonplanar unit tangent of an arclength-parametrized curve $C(\sigma)$:
$$
T=(\cos\psi\cos\theta,\cos\psi\sin\theta,\sin\psi),\qquad
\psi=e\theta^2,\qquad e=.002\max(0,2u-1),\qquad u=\min(1,t/.8).
$$
Here $\theta=\theta_u(\sigma/j)$ with the same polynomial $s[(1-u)k+u(1.520+2.207(s/.4)^2+.045(s/.4)^4)]$. The horizontal center at $s=0$ uses the new initial radius and the translation $-.304u-.26\sin(\pi u)$. Its starting vertical coordinate is $z_B$.

Let $N=T'/|T'|$, $B=T\times N$, $\kappa=|T'|$ and $\eta=\tau_C/\kappa=\det(T,T_\theta,T_{\theta\theta})/|T_\theta|^3$. Use the material equation and world position
$$
x=\sigma+y\eta(\sigma),\qquad Y=C(\sigma)+y[B(\sigma)+\eta(\sigma)T(\sigma)] .
$$
The complete rectangle is covered by the unique inverse, with $1+y\eta'>.9987406$. The Frenet equations give $(B+\eta T)'=\eta'T$, whence $Y_x=T$, $Y_y=B$. The signed second form, up to orientation, is
$$
\frac{\kappa}{1+y\eta'}(dx-\eta\,dy)^2 .
$$
This proves exact equality to the same fixed initial metric for every angle, every meridian point and every time. At the nonzero terminal lift $\eta=2e+(e-12e^3)\theta^2+O(\theta^4)$ near $\theta=0$. The ruling directions are not parallel. The transition from the planar to the spatial family is continuous in the spatial $C^2$ topology.

## Every back foot and both cross-patch orders

On the same Cartesian material rectangle compare to the planar centerline cylinder $Z$. Its chord length is at least $.61635$ times the material distance. For two longitudes of the same sign, project on the angular bisector. For opposite signs, project on the first horizontal axis and integrate $\cos\theta\ge1-\theta^2/2$, using the polynomial bound $|\theta(s)|\le\theta_{\max}|s|/.401$. The planar tangent rays can be extended as above, and the centerline curvature is bounded by $K<2.97589$.

Set $W=Y-Z$, $d_1=\|DW\|_\infty$, $d_2=\|D^2W\|_\infty$, and $d_n=\|N_Y-N_Z\|_\infty$. The directed bounds are respectively $.012439$, $.081408$ and $.007854$. They follow from the displayed exact two-jet, using $|\eta|<.008605$, $|\partial_\sigma\eta|<.018069$ and $|\sigma-x|<.000600$. For any material chord $v$, subtract the derivative at its initial foot; the first derivative of $Y$ is tangent. Taylor's formula along the material segment gives
$$
\frac{2R|N_Y\cdot\Delta Y|}{|\Delta Y|^2}
\le R\,\frac{K+(d_nK+d_2)/c^2}{(1-d_1/c)^2},\qquad c=.61635 .
$$
With unrounded directed constants the right side is below **.915371**. This formula is uniform for every ordered pair, including the focal limit. The moving near and far footprints have horizontal separation above **.54202741** in the full motion, compared to $2R=.540518$. The last spatial branch alone has separation above **.55277640**. This uses the 150 opening-time and 120 longitude cells on each side, with an extra horizontal displacement below $.001956$ for the varying rulings.

The complementary annulus is an explicit spatial $C^2$ field in the checker. Its physical Bernstein corrections and sampled three-entry metric and reach diagnostics are distinct from the preceding continuous proof. The fixed initial metric of this construction differs from the earlier clipped-width-free parent.

[Reproducible physical field and directed bounds](../scripts/r940_certify_two_exact_Hu_collars_on_the_clipped_initial_surface_and_roll_the_far_one_as_a_spatial_developable.js) · [Actual coefficients and measurements](../computations/20261212-the-clipped-Hu-surface-and-spatially-varying-rulings.json)

## A terminal curvature obstruction and a revised physical trajectory

The original back translation requires a definite metric error in any completion with reach $R=.270259$. Use the initial material path at $s=0$ from shoulder depth $.072$ to the start of the far plateau at $.97 B$. Initial radial contraction bounds its length by **1.146937950**. At the terminal phase the horizontal displacement in the direction $e=-e_y$ exceeds **.86892629**. The near tangent plane is perpendicular to $e$. At the far foot the normal differs by less than $.007854$ from the planar reference normal. At zero material longitude that reference normal is parallel to $e$, so the angle between $e$ and the far tangent plane exceeds $\pi/2-.009$.

A shortest geodesic on any complete surface with this reach has unit tangent that turns at speed at most $1/R$. Over the first $R\alpha_0$ and last $R\alpha_1$ of its length its displacement along $e$ falls short of arclength by at least $R\sum_i(\alpha_i-\sin\alpha_i)$, where $\alpha_i$ is the angle between $e$ and the corresponding end tangent plane. The two intervals are disjoint since the projected displacement exceeds $\pi R$. The turning cost exceeds **.3060933578**. Comparison with the preceding path gives relative spectral error **greater than .04956759** for the induced initial metric and **greater than .02418441** if both endpoints are compared to one arbitrary metric. In the last comparison the allowed length ratio is $\sqrt{(1+\epsilon)/(1-\epsilon)}$. With exact initial lengths the reach is at most **.24546483**. These estimates use the displayed absolute working radius.

A second moving back has terminal turning angle $s[1.520+.550(s/.4)^2]$ and center translation $-.160u-.130\sin(\pi u)$ relative to the same clipped initial surface, for opening parameter $0\le u\le1$. Its two patch metrics are again exact. With 200 time intervals and 160 longitude intervals on each side, the directed check gives separation above **.54816560** over the full motion and above **.63855156** on the lifted second half. The preceding curvature and variation bounds on the far patch apply componentwise because its new angular coefficients are nonnegative, bounded by the previous coefficients, and have the same linear term. Its two-sided rolling ratio remains below **.915371**. Run the source with `--repositioned` to reproduce these bounds.
