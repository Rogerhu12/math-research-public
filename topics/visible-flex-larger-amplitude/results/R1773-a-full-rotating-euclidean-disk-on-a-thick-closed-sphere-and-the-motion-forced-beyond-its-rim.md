# R1773. A full rotating Euclidean disk on a thick closed sphere and the motion forced beyond its rim

**Proved geometric family with one remaining metric annulus.** For any fixed $0<w\le.005$ the same material sphere admits a smooth motion with
$$
 D_0<2.92,\qquad \inf_t\operatorname{reach}(F_t)>.298,\qquad
 \delta_{\rm mat}>.699,\qquad\delta_{\rm E}>0 .
$$
It has one exact first form on the complete unit disk and outside the radius-$(1+w)$ disk. The Gaussian curvature is fixed pointwise on the entire material sphere. The intervening annulus stays intrinsically flat, but its first form in material coordinates changes substantially. In any completion with a common metric, even approximate, an entire initial neighborhood of this rim has to move. The thin transition cannot solve that problem by changing only the material interpolation.

The earlier one-sided disk of [R740](R740-finite-bent-disk-rolled-and-elliptic-closed-shoulders.md) has a quarter turn and a planar tongue. Here a half turn crosses the centre of a complete developed disk. This places opposite labels very close at the initial time and far apart at the final time. We use just one such passage, without the two moving full circles of [R1769](R1769-two-rigid-annuli-force-incompatible-lengths-through-any-exterior-passage.md).

## A single chart across both planes and the intervening turn

Let $a=.558,\ b=1.012$. Smooth the vertices of the planar rectangle $[-a,a]\times[-b,b]$ inwards to obtain a smooth convex disk $C$. Leave the original boundary and interior unchanged outside the $.003$-neighborhoods of the vertices. Use the local smoothing of an absolute value in R1765.

In the profile construction of [R1765](R1765-three-rolling-passages-between-two-rotating-annuli-on-one-smooth-closed-torus.md) use
$$
 r=.30,\qquad\epsilon=.0002,\qquad L=\pi r/2+\epsilon
$$
and **omit the vertical interval**. Thus the two turns of length $L$ go directly from angle zero to $\pi/2$ and then to $\pi$. On each turn in its own parameter $s'$ the angle derivative is
$$
 r^{-1}\chi(s'/\epsilon)\chi((L-s')/\epsilon)
$$
for the R1709 cutoff. Write $(d(s),z(s))$, $0\le s\le 2L$ for the integral of the unit tangent $(\cos\beta,\sin\beta)$ starting at $(0,0)$. Then $d(L)=z(L)=c$ with $.30\le c\le.3002$ and the terminal coordinates are $(0,2c)$. Keep both copies of $C$ at heights $0,2c$. Along each point $p\in\partial C$ with outward planar normal $\nu(p)$ join them by
$$
 (p+d(s)\nu(p),z(s)).
$$
The resulting unmarked image $S$ is a smooth embedded sphere. The joins have planar traces to all orders.

The entire disk $\xi^2+\eta^2\le1.005^2$ is covered by the chart
$$
 D(\xi,\eta)=
 \begin{cases}
 (a+L+\xi,\eta,0),&\xi\le-L,\\
 (a+d(L+\xi),\eta,z(L+\xi)),&-L\le\xi\le L,\\
 (a+L-\xi,\eta,2c),&\xi\ge L .
 \end{cases}
 \tag{1}
$$
Indeed $|\eta|< b-.003$ and $a+L-1.005>.024$. The first form throughout is exactly $d\xi^2+d\eta^2$. The chart extends to a neighborhood of this compact disk.

For completeness all signed offsets on $S$ through $.299$ are regular and injective. The offset profiles at signed distance $\sigma$ have coordinates $(d+\sigma\sin\beta,z-\sigma\cos\beta)$. Their tangent factor $1+\sigma\beta'$ is strictly positive. Integrating from either end gives $d+\sigma\sin\beta>0$ on the open profile. The projection of each such offset to the horizontal plane determines a unique foot on $C$ by convexity. The tangent factor in the direction of $\partial C$ is at least one. For a fixed foot, compare two parameters by projection on the tangent at their mean angle as in R1765. This separates offsets even at different signed distances because the sum of the end normals is perpendicular to that tangent. The planar pieces have disjoint vertical offsets over $C$ since $2c>.598$.

The sphere about $(0,0,c)$ of radius
$$
 \sqrt{a^2+b^2}+.3004<1.46
$$
contains the surface strictly. On the first turn the ideal displacement $(r\sin\beta,r(1-\cos\beta))$ has error at most $\epsilon$ from the surplus weight $ds-r\,d\beta$. The difference of the two centres in the vertical coordinate is at most $\epsilon$ as well. Reflect for the other turn. This proves the bound, including the planar parts.

## Material flow and image change

Use $S$ as the material domain. In the chart put $u+iv=\lambda e^{i\varphi}$ at the central phase $t=0$. Consider the motion $-.25\pi\le t\le.25\pi$, rescaled affinely to the time interval of the question. In (1) take
$$
 \xi+i\eta=(u+iv)\exp(it f(\lambda)),
$$
where the smooth cutoff $f$ equals one through $\lambda=1$ and zero from $1+w$ on. Elsewhere keep the identity. This is a global smooth family of diffeomorphisms of $S$.

Move one small bump on the upper planar wing, at material centre $(u,v)=(.86,0)$. Its material support radius is $.003$ and its whole motion is in $\xi>L$, since $.86/\sqrt2-.003>.60$. At those labels add a fixed small height in the vertical direction. Add another such bump **downwards**, stationary at the lower planar centre $(x,y)=(-.40,.63)$ outside (1). Both bumps can be a positive constant times $\exp(-1/(1-|q|^2))$ for $|q|<1$ and zero otherwise, in centred and rescaled planar material coordinates. Use one small enough positive constant for all times. By compactness and openness of regular embedded normal maps on the compact offset domain the reach exceeds $.298$. The diameter bound stays strict. This uses one fixed motion for the chosen $w$, without a smoothness estimate uniform as $w$ tends to zero.

The only planes containing open patches of the image are the two original horizontal planes. The profile has no straight open part and the bumps have no planar open part in their supports. The two unique most outward points beyond the respective planes are the bump maxima. Their horizontal first-coordinate difference and vertical difference are the same at both endpoint times, while the moving centre's second coordinate changes from $-.86/\sqrt2$ to $.86/\sqrt2$, with the other one fixed at $.63$. Their distance changes. Even exchanging the two planes cannot yield congruence. The image distance modulo all Euclidean motions is positive by compactness after bounding translations.

Use the material points $u+iv=\pm\exp(i\pi/4)$. At the first placement they give $(\xi,\eta)=(\pm1,0)$ and a chord of length $2c$. At the last they give $(0,\pm1)$ and length two. Thus after any rigid registration at least one displacement is at least $1-c>.699$. The same terminal time gives both discrepancies.

## The exact metric regions and their obstruction to localization

On the whole active unit disk the metric is $du^2+dv^2$ plus the square of the fixed height differential at the moving bump. On the stationary exterior it is exactly fixed, including the second bump. In the intervening annulus the actual metric is
$$
 d\lambda^2+\lambda^2(d\varphi+t f'(\lambda)d\lambda)^2 .
$$
Its Gaussian curvature remains zero, as it is the pullback of the Euclidean chart. All other labels have fixed metric. At some radius $|f'|\ge1/w$, so even the squared length of the radial direction compared with $t=0$ increases by a factor at least $1+(\pi/(4w))^2$. Decreasing $w$ cannot meet the requested tolerance.

There is a quantitative obstruction independent of this interpolation. Keep just the motions of the material unit rim in (1), including their prescribed relative positions in the two spatial frames. For **every** label on the rim its change of position has norm at least $.60$. To check this, write the initial coordinates as $(\xi,\eta)=(x,y)$ with $x^2+y^2=1$. The final coordinates are $(-y,x)$. The transverse component changes by $x-y$, already enough if $xy\le0$. If $xy>0$ and both magnitudes are at least $L$, the labels pass from one plane to the other, a vertical difference $2c$. Otherwise put $p=\min(|x|,|y|)<L<.472$. If $p\le.20$ then $|x-y|\ge\sqrt{1-.20^2}-.20>.77$. If $.20\le p<L$, the transverse difference exceeds $.409$. The larger magnitude is on a planar wing and the smaller is on the other side of the middle vertical tangent. Its height differs from $c$ by at least $r\sin(.20/r)>.185$ since the turning rate is at most $1/r$ and the tangent is vertical at the middle. Thus the vertical difference exceeds $.485$, giving the claim.

In any closed extension of these rim data meeting the diameter-normalized reach and material comparison, the initial reach is at least $.20$ by the known chord of length two at the initial time. Any further label initially within $.28$ of any rim point has initial intrinsic distance at most $.40\arcsin(.70)$ to that point by the short-chord bound. Hence its change of position in these same frames must exceed
$$
 .60-.28-1.0000011(.40)\arcsin(.70)>.009 .
$$
In particular the stationary exterior of the displayed construction cannot be retained by an arbitrary repair of only the small annulus. To pursue one metric with these rim data one must allow a substantially larger region of the surface to move.
