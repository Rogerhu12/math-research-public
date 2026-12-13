# A thick saddle pair of pants with three complete planar mouths

**Proved.** A single embedded $C^2$ pair of pants has three inward planar mouths, $K\le0$, and $\int K=-8\pi$. It has a two-sided normal collar of radius $R=.65$. At that radius all ordinary ordered rolling-ball tests and all opposite-center separations hold on the entire piece. Its diameter is $<5.70115$ and, for the specified choice of interior side, the diameter of the union of **all prescribed interior balls** is $<6.03172<10R$. Therefore the least spherical mouth count allowed by the [planar-mouth parity law](R940-the-parity-of-planar-mouths-rules-out-any-two-rigid-caps-around-an-improperly-moving-exact-neck.md) can be realized on one genuinely thick saddle carrier.

There is a further compatibility requirement in this three-arm example. Since all the mouth planes are vertical, a common horizontal cut shows that no three rigid disks can complete both the original pose and a pose in which this whole carrier moves improperly and each disk properly. This last exclusion holds even for two static embeddings; it does not use an intervening exact motion. The generator is [here](../scripts/r940_generate_the_three_flared_planar_mouths_of_a_thick_saddle_junction.js). The radius and diameter bounds below use elementary inequalities independent of its drawing quadrature.

## The three-way junction

Use three unit rays $e_i$ in the horizontal plane separated by $120^\circ$. In each sector the boundary of the region omitted from the tube consists of two side rays connected by a rounded concave arc. For its unit-size section let $n$ make angle $\phi\in[-\beta,\beta]$ with the sector bisector, $\beta=\pi/6$, and $t=\partial_\phi n$. Put $b=1.6$, $\delta=10^{-4}$,
$$
 q(u)=\frac{\delta}{2\sqrt{\beta}\sqrt{\beta-u}},\quad
 h(\phi)=c\cos\phi-b-\int_0^{|\phi|}\sin(|\phi|-u)q(u)\,du,\quad
 c=\frac{1+b+\int_0^\beta\sin(\beta-u)q(u)\,du}{\cos\beta}.
$$
Use $\gamma=hn+h't$ and extend its ends along the original arm directions. The two end lines are at distance one from their radial arms since $h(\pm\beta)=1$. They have a common tangent and zero curvature at their joins to $\gamma$: $h+h''=-(b+q)$ tends to minus infinity there. In arclength this is a $C^2$ convex-void boundary. Its curvature points away from the tube. Uniformly,
$$
                 1\le h<1.403,\qquad |h'|<1.502 .
$$
Indeed $h$ decreases for $\phi>0$, and $\int q=\delta$. The tangent-line station along the relevant arm is $|h'(\pm\beta)|$.

The cross section of each arm closely follows a unit circle, with short horizontal top and bottom segments. For $0\le\alpha<\pi/2$ use
$$
 p(\alpha)=.004+\int_\alpha^{\pi/2}(1+\sigma)\sin t\,dt,\qquad
 z(\alpha)=\int_0^\alpha(1+\sigma)\cos t\,dt .
$$
Set $\eta=10^{-4}$, take $\sigma=0$ before $\pi/2-\eta$ and $\sigma=\sqrt{\eta/(\pi/2-t)}-1$ afterwards. Its mass is $\eta$, the meridian curvature $k=(1+\sigma)^{-1}\le1$ tends to zero at the end, and the ensuing flat segment has half-width $.004$. Reflect to complete the closed convex cross section in the two coordinates. Every point of this section has Euclidean norm at most $1+.004+2\eta=1.0042$, by comparison with $(\cos\alpha,\sin\alpha)$ in each quadrant. It has a two-sided planar radius of at least one: its radius of curvature is at least one, equivalently its convex domain is a unit disk added to a convex set. This also allows its flat sides.

At height $z=z(\alpha)$, scale each sector arc and its two line extensions by $p=p(\alpha)$ in the horizontal plane. Reflect vertically for negative heights. Fill the closed top and bottom between the three limiting sector curves by horizontal planar sheets. These sheets are the caps of the junction cross section before the three radial arms are truncated; they extend along those arms. Each point of either nonplanar face has normal with horizontal component toward its own omitted sector. The seams at the three top rays are interior planar regions of positive width. For example, the signed gauge $p$ of the nested homothetic sector curves is smooth in the interior of its rounded part, coincides with the true linear distance on the straight sides, and is concave. Its superlevel sets are the translated-out convex complementary regions; concavity follows from their halfplane description $p(x)=\inf_\phi n(\phi)\cdot x/h(\phi)$ inside the sector, including the two end normals. The junction is a top and bottom graph over these sectors except at its equator, which is regular in the $(\alpha,\phi)$ coordinates. At a top/bottom join the graph profile has zero slope and curvature; the base $p=.004$ stays away from the vertex. This and the arclength joins give $C^2$ also at points where the side and top joins meet. There is a genuine planar open neighborhood over the central vertex.

The surface is embedded. Each omitted sector at a fixed interior height is convex and separated from the other sectors by the arms. Where both angular and vertical bending are present the two principal directions have opposite curvature signs: the normal-angle support is $p(z)h(\phi)$, its signed planar radius $p(h+h'')$ and its height Hessian $p''h$ are both negative. Thus the Gauss formula $-p''h/[p(h+h'')(1+p'^2h^2)^2]$ is nonpositive. The infinite three-arm junction is topologically a sphere with three punctures; for instance the horizontal top graph over the finite three-arm star-shaped footprint is a disk, the bottom graph is a second disk, and the three disjoint arcs of contact around the sectors join them. Truncating the three outer cylinders leaves three boundary circles.

## The complete central normal tube

For the upper face write $p'=-\tan\alpha$, $W=\sqrt{1+p'^2h^2}$ and $B=W\cos\alpha$. Under offset $\lambda$ the new height is $s=z-\lambda p'h/W$. Its derivative in the original height is $1+\lambda k h/B^3>0$ for $|\lambda|\le.65$ since $B\ge1$ and $.65\max h<.912$. At a fixed $s$ the signed planar support is $H_\lambda=ph+\lambda/W$. Its derivative with respect to $\lambda$ is $W>0$, and its signed radius is
$$
 p(h+h'')+\lambda\cos\alpha
 \left(\frac1B+\frac{\sin^2\alpha\,(h')^2}{B^3+\lambda k h}\right).       \tag{1}
$$
These identities follow by differentiating the offset at fixed $s$ and normal angle. For negative $\lambda$ both displayed $\lambda$ terms are nonpositive. For $0\le\lambda\le.65$ and $k=1$, use $p\ge\cos\alpha$, $h\ge1$, and
$$
   .65\left(1+\frac{1.502^2}{1+.65}\right)<1.54<b .
$$
The left expression increases with the offset when $.65$ is replaced throughout by that offset. Where $k<1$ one has $\cos\alpha<10^{-4}$; there $b(.004)>.65(10^{-4})(1+1.502^2)$. Thus (1) is strictly negative through the whole arc. The lower half is identical after reflection.

At each common height the ordered normal angles bound a genuine convex omitted region in each sector: the curved arc turns monotonically between its two endpoint normals and joins the two straight boundary rays. Its endpoint side-line distances are $p+\lambda\cos\alpha>0$, so the offset arcs stay in the correct sectors. Increasing $\lambda$ strictly raises all the inward supports, hence shrinks each omitted region and separates the horizontal layer boundaries. Here the expanding side of the physical tube is toward the omitted regions. At the two height endpoints the layer is the flat horizontal three-arm region exterior to the limiting omitted sectors. If another layer meets that height, its offset is larger, so its omitted sectors are strictly smaller. Its boundaries lie inside the first layer's omitted sectors and miss the first planar region. Consequently the entire two-sided normal map on the completed infinite junction is injective. It is proper spatially, separates space as the boundary of the actual thickened three-ray body, and all its nearest feet exist. Thus its normal reach is at least $.65$ and its two open opposite-side rolling balls are disjoint even at different feet.

## Three trumpet flares and all mixed ball pairs

Every level of the completed central offsets in arm $i$ is already cylindrical whenever $u=e_i\cdot x\ge L=1.56$ there. On the two adjacent rounded sector arcs this coordinate is monotone up to the side-ray tangency, whose station is $p\,|h'(\pm\beta)|<1.0042(1.502)<1.509$. This station is unchanged by a normal offset at fixed original height because its offset normal is transverse to the arm. At fixed **offset** height the rounded arc still has the same ordered normal angles, so the monotonicity in $u$ persists to its endpoint. In the opposite sector $u\le0$; straight rays along either of the other arms subsequently decrease $u$. The same support bound applies at the flat top and bottom, where normals are vertical. In particular cutting at $u=L$ has no effect on the central rounding.

On each such cylinder let $\gamma_0$ be its planar cross section and $n_0$ its outward normal in the transverse plane. Replace the continuation beyond $L$ by
$$
 (L+B_0)e_i+\gamma_0+A n_0,\qquad
 A'(\ell)=\sin\theta,\quad B_0'(\ell)=\cos\theta,\quad 0\le\theta\le\pi/2 .
$$
Increase $\theta'$ linearly from zero to $1/.70$ over length $.005$, hold it constant, then lower it to zero over the last $.005$ so that $\theta$ finishes at $\pi/2$. Continue radially on the planar lip for width $.01$. The curvature rate is symmetric in arclength, whence $B_0\ge A$ throughout the bend, and both quantities are at most $.71$. Both joins are $C^2$. The principal curvatures in the circular and meridian directions have opposite signs or one vanishes: they are $\kappa_{\gamma_0}\cos\theta/(1+A\kappa_{\gamma_0})$ and $-\theta'$ for the outward orientation. This includes the flat parts of the cross section.

Under $\lambda$-offset the axial station is $L+B_0-\lambda\sin\theta$; the cross section is the planar parallel at distance $A+\lambda\cos\theta$. Since $B_0\ge .70\sin\theta$ and $\theta'\le1/.70$, the axial station stays in $u\ge L$ and increases strictly through the nonplanar bend. At fixed axial station, increasing $\lambda$ increases the cross-section offset at rate $1/\cos\theta$; all parallels concerned lie past the inward distance $-1$, so are embedded and nested. At the terminal horizontal-tangent station in these coordinates the planar sheet extends outward from the terminal section, while other layers at this station are interior to that section. One can extend **one chosen trumpet** to that entire outward planar sheet, keeping the old infinite cylinders on the other two arms. The halfspace separation at $L$ then gives a complete, properly embedded separating surface with injective signed tube of radius $.65$. This proves both ordered rolling-ball bounds and the opposite-center tests between the central junction and every individual retained trumpet, including its planar lip.

For two distinct trumpets use the projection onto $(e_i-e_j)/\sqrt3$. The axial projection on each arm has magnitude $\sqrt3/2$ and the transverse projection magnitude $1/2$. For raw positions the separation is at least $\sqrt3 L-1.0042-.01$, since $B_0\ge A$; the planar lip introduces at most $.01$ in total. This exceeds $2R$. For opposite centers, the only possible additional loss is $R$ times the difference of two values of
$$
       (\sqrt3/2)\sin\theta+(1/2)\cos\theta\ \in[1/2,1].
$$
This follows by taking the support of each convex cross-section parallel in the actual horizontal transverse direction, at signed distance $A+\lambda\cos\theta$. Thus the two centers are separated by at least
$$
       \sqrt3(1.56)-1.0042-.01-.65/2>1.3627>2R .
$$
All feet and both sign orders have been accounted for. The estimates prove the ordinary normal-ball inequalities on the material surface. Reach of a subset with a free edge also tests its boundary normal cone, which is not part of the closed-completion requirement used here.

## Diameter, curvature, and the three-cap test

All three lips are complete planar rings at axial distance $U=L+B_0(\text{end})\le2.27$ with transverse norm $<1.7242$. Each outward-flaring collar approaches its rim from the bounded side. Gauss–Bonnet on the pair of pants gives total signed curvature $-8\pi$. The convex hull property for $K\le0$ puts the whole piece in the convex hull of its boundary. It applies to its $\lambda$-parallel as well: regular parallels preserve the sign of $K$, and locally the image is $C^2$ by the graph normal formula. Take $N$ directed outward from the initial three-ray thickening. On the lips it points along $-e_i$. Thus the diameter and the convex-hull diameter including the whole prescribed interior balls with centers $X+RN$ are at most
$$
   2\sqrt{2.27^2+1.7242^2}<5.70115,\qquad
   2R+2\sqrt{(2.27-R)^2+1.7242^2}<6.03172 .
$$
Using $+RN$ for the required inner balls chooses the side opposite the interior of the original three-ray thickening. Opposite-center comparisons above test both sign orders, independently of this choice.

Finally suppose a pair of closed embeddings consisted of this carrier and three attached rigid disks, with improper endpoint placement on the carrier and proper placements on the disks. Undo the carrier placement on the second pose. The fixed carrier is now identical in both worlds and each disk reflects about its own vertical mouth plane, preserving horizontal heights. Choose a common regular horizontal cut very close to zero. Each disk has exactly two boundary feet, hence one joining arc and possibly other complete loops. Each of the three sectors of the carrier gives one arc joining distinct mouths. The three disk arcs and three carrier arcs form one common material circle. At zero height the carrier arc travels from a mouth into its radial arm (turn $-\pi/2$), through the central rounded sector (turn $-\pi/3$), and out to the next mouth (turn $-\pi/2$). Orient the three traversals consistently around the central junction. At sufficiently small regular heights these signed tangent-angle changes still total $-4\pi$ on the carrier: the arc families are regular, their two end tangents stay on the same two horizontal lines with the same signs, and the integer winding of the tangent lift cannot change. The reflected cap arcs reverse their signed turns. Hence the average of the two *whole* planar Jordan turning angles equals $-4\pi$, impossible since each total is $+2\pi$ or $-2\pi$. The argument is independent of the other cap loops.

This obstruction uses an invariant horizontal plane for the three disk reflections. It distinguishes this particular coplanar-arm arrangement from the general odd-mouth rule. The calculation locates the remaining geometrical requirement for using a trivalent saddle carrier: passing the curvature, tube and initial diameter tests still leaves the disk placements and their common invariant sections to be checked.
