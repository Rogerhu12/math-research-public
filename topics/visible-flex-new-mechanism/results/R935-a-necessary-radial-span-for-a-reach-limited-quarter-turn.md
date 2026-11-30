# A necessary radial span for a reach-limited quarter turn

Let an open angular sector of a $C^2$ surface coincide with a regular surface of revolution, and suppose one normal meridian in the sector starts with horizontal tangent and ends with vertical tangent. Assume its cylindrical radius is nondecreasing in the chosen direction. If this sector belongs to a closed embedded surface of reach at least $\tau>0$, then
$$
r_{\rm end}-r_{\rm start}\geq\tau .
$$

Indeed, parametrize the meridian by Euclidean arclength, with unit tangent $(\cos\theta,-\sin\theta)$ in its vertical plane. Its unit normal to that plane of motion is the azimuthal tangent to the surface. Its acceleration is therefore normal to the surface, including at points with zero acceleration. The normal-ball inequality at either sign, applied to this meridian and divided by the squared parameter increment, gives $|\theta_s|\leq1/\tau$. Since $\cos\theta\geq0$ throughout,
$$
1=|\sin\theta(s_1)-\sin\theta(s_0)|
\leq\tau^{-1}\int_{s_0}^{s_1}\cos\theta\,ds
=\tau^{-1}(r_{\rm end}-r_{\rm start}).
$$
The curve may have stationary radial speed, and the angle need not change monotonically.

On the unshifted full-amplitude narrow physical shoulder tested in public runs 46336333253 and 46338432454, take the meridian $p=\pi/2$. On an open interval of angles about this meridian $|r\cos p|<.31$ and the Cartesian fold is the identity. On the whole selected turning interval the meridian runs from radius $R_j$ with horizontal tangent to radius $D_{\rm plateau}$ with vertical tangent. The blend from the remaining core has reached one on this interval. The real descriptor gave $R_j=1.3343850424900119$ and $D_{\rm plateau}=1.3571859065403675$ to the printed precision. The two logged numbers are the direct binary64 conversions of the rational entries, with round-trip decimal output. Hence the original entries satisfy $R_j>1.334$ and $D_{\rm plateau}<1.358$, already giving a span below $.024$. The companion solver also compares the original two rational values with $141/2000$ directly. The phase-zero shell contains two fixed points separated by $47/20$, so $.03D_{\rm shell}\geq141/2000$. The displayed span is smaller. This excludes the narrow normal-meridian candidate at full amplitude. The two hard caps may together form the grip. The argument places no such restriction on an arbitrary spatial realization of the same fixed metric.
