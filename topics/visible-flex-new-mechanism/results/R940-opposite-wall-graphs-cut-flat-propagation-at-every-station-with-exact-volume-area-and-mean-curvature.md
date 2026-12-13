# Two moving pairs of graph walls break the vertical propagation at every station of the terminal interval

**Proved.** There are $C^2$ closed sphere motions in the geometry of the [inward arm](./R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md), with the original straight terminal leg and the original shoulder radius, but a different intrinsic input on both side faces. The initial diameter is below $9.97$, the reach is above one throughout, and the simultaneous marked and unmarked displacements exceed $3.014$ and $1.75$. The material area form, enclosed volume and integrated mean curvature are constant. A common metric holds on both walls through $|y|\le.10$, the two terminal caps with thin collars, the middle annulus, and the crossing saddle at initial angles $[1.84,1.90]$ through $|v|\le1.326$. In this statement "walls through $|y|\le.10$" only specifies their central parts. The heights above and below carry the new nonflat graphs.

On this common region every later chord is paid by the true initial closed distance up to an arbitrarily small uniform relative loss. In the initial terminal straight, **each** face and **each** station $1.24<u<3.44$ from the terminal section has flat continuation from the center only up to height $.12$. Along this line there is nonzero Gaussian curvature arbitrarily close above $.12$. This cuts the two ruling hypotheses of the [flat-face obstruction](./R940-flat-face-propagation-and-the-cost-of-cutting-both-rulings-on-a-variable-height-inward-arm.md) across the full interval, including at the longitudinal maxima of the graphs. The replacement has fixed nonvanishing size, independent of the other smoothings.

There is still a free disk on each half of each arm. No isometry of its graph portions is claimed. In particular the result changes the input to the ruling and shoulder argument. It does not show that all shortest paths, their endpoint frames, or the entire new metric can be transported.

## Geometry before the two graph pairs

Use $B=2.24$, $\beta=1.95$, $P=1.29$, $L=2.20$, $E=1.24$, $b=1.01$ and $H=1.30$. In either arm the straight lengths at its clock $q\in[0,1]$ are $P+Lq,E+L(1-q)$ and the turn length is $B\beta$. Start from the constant-radius circular turn. Smooth its curvature **inside that same turn interval**, using a nonnegative symmetric cutoff equal to one outside small endpoint layers within the interval, then normalizing to integral $\beta$. Use a translate of this one shape. Its central curvature tends to $1/B$, and the maximum stays below $.45$. The two straight intervals remain genuinely straight. The terminal position varies affinely with $q$ since the turn translates.

Use the ordinary $b$-level of the sheet $C(s)+yW$, $|y|\le H$, with $s$ longitudinal arclength along the axis, $W$ the vertical unit vector and $N_\theta$ the inward planar unit normal to the axis. Here are details of smoothing that keep the integrals. Smooth the straight semi-infinite terminal model near distance $b$ by radial convolution of distance with a nonnegative mollifier supported in a very small ball, taking level $b$. At stations farther than this support inside the straight leg the smoothed shape is the product with a single smooth rounded stadium profile. Use that profile on the full sweep up to the middle, transported by $C(s)+a N_\theta+yW$ for profile coordinates $(a,y)$. Use the common smoothed end only on a terminal neighborhood shorter than $.01$. These choices glue identically on a straight overlap. The profile agrees with $a=\pm b$ at least through $|y|\le1.29$ since the distance is affine there in a neighborhood. The same applies to the straight product in the middle.

The curvature bounds are uniform. On the straight model the supporting distance balls give the Hessian margin as in the [sheet smoothing](./R940-a-longitudinal-valley-on-the-core-of-four-equal-sleeves-and-a-two-sided-rolling-rule-for-its-thickening.md), here with a convex model and outer normal radius unlimited. Thus the rounded profile and the terminal pieces have absolute curvatures below $.995$ for small enough convolution. On the sweep the additional principal curvature has magnitude at most $.45/(1-.45\max |a|)<.84$. The unreplaced area on an arm depends only on length and total turn: the swept area factor in profile arclength is $1-a\kappa$. The volume factor over the profile interior is the same. The swept curvature integral also depends only on length and total turn, since one principal curvature is the profile curvature, and the other is $\kappa$ times a signed profile normal component divided by $1-a\kappa$. Identical ends contribute constants. For these statements on a half arm use the fixed central cut, with no curvature contribution assigned to its artificial closing disk.

## Profile and amplitude of the new walls

Put $p(z)=64z^3(1-z)^3$ for $0<z<1$, zero otherwise. This is $C^2$. In each straight use a longitudinal interval of length
$$
 l_1=1.27+2.20q,\qquad l_2=3.42-2.20q
$$
respectively, reaching the turn at one end and leaving $.02$ free at the middle or the terminal section. Let $x$ run from zero to $l$ across this interval. In place of both vertical faces use
$$
      C(s)+(\pm b+f)N_\theta+yW,\qquad
      f=A(q)p(x/l)\,p((|y|-.12)/d),\qquad d=1.15.                 \tag{1}
$$
The same Cartesian shift of both sheets is essential. It preserves the volume in each slice, and their integrated mean curvature changes cancel since the two graphs are translates with opposite exterior normals. The cutoff has zero two-jet on all four edges. These graphs are placed on exact flat faces. One still has room to height $1.29$.

For the area, one copy of one graph adds
$$
           J_l(A)=\int_0^l\int_{.12}^{1.27}(\sqrt{1+|\nabla f|^2}-1)\,dy\,dx.
$$
Take $A(0)=.0395$ and keep $J_{l_1}(A)+J_{l_2}(A)$ constant. The positive solution is unique and continuous, and
$$
                          .0382<A(q)<.041 .                        \tag{2}
$$
Indeed $\max |p'|=192/(25\sqrt5)<3.436$. The Euclidean norm of the gradient of $p(z)p(t)$ on the unit square satisfies the **same** bound. Put $a=1-(2z-1)^2$, $c=1-(2t-1)^2$. Its squared norm is
$$
  144 a^4 c^4 ((1-a)c^2+(1-c)a^2)\le144(ac)^4(1-ac).
$$
The maximum on the right is at $ac=4/5$. Thus for $A\le.041$, $|\nabla f|<.123$. The sum of the two squared-gradient integrals equals
$$
  A^2\left(\int_0^1 p^2\right)\left(\int_0^1 p'^2\right)
       \left(d/l_1+d/l_2+(l_1+l_2)/d\right).
$$
The last parenthesis lies between $5.058$ and $5.354$ by the fixed sum and endpoint values. The added area is between this product divided by $2\sqrt{1+.123^2}$ and by $2$. Since
$$
 \sqrt{(5.354/5.058)\sqrt{1+.123^2}}<1.033 ,
$$
comparison at $.0382$ and $.041$ with strict monotonicity proves (2).

The Hessian of either graph has operator norm below $.962$. For the unit product use the maximum absolute row sum. Writing $t=2z-1$, $p''(z)=-24(1-t^2)(1-5t^2)$. For $t^2\ge1/5$ the second derivative magnitude is at most $19.2$, giving row sum at most $19.2+3.436^2<31.01$. For $t^2<1/5$ use $24(1-5t^2)+12|t|\,3.436<28$. The other row has identical bounds. Multiplication by $.041/d^2$ gives the claim.

## Two-sided normal radius

First check the unsmoothed axis and stadium with the graphs (1). Use normal lengths at most $1.001$. The unchanged portion has injective offsets by the normal check of the inward-arm proof, and projects in the axis plane into the corresponding planar normal strips of width $2.015$ or the terminal end cone, allowing either sign. At a graph on a straight leg the normal displacement in the longitudinal and vertical coordinates has norm at most $1.001|\nabla f|$. Since the gradient vanishes on each edge, each of these coordinate displacements is strictly less than the distance to either corresponding edge at an interior point, by the Hessian estimate. Thus these offsets stay **inside the same longitudinal interval and height range**. Their planar normal coordinate has magnitude at most
$$
                      b+.041+1.001=2.052 .
$$
The original planar strip and terminal cone check is valid at radius $2.053$: the turn radius is $2.24$, the limiting terminal first coordinate is above $2.097$, and $x(s)-2.053\sin\theta(s)$ is positive except at the central joint by the same monotonicity on either side of the vertical tangent. In particular different planar stations in these enlarged strips are disjoint, and the two arms stay separated. The terminal outward sector cannot overlap earlier stations by the open-end normal inequality in the same proof.

At an interior graph offset any ordinary offset with the same planar coordinates must therefore come from the same straight station as the offset itself. On the unchanged upper or lower semicircle ordinary offsets have height magnitude at least $H$ since their signed remaining radius is positive. At the wall heights only the graph faces are present there. For a single graph, Taylor's inequality gives a normal chord component at most $.962$ times the squared chord length divided by two. Hence two offsets from different points of the same graph, of lengths at most $1.001$, cannot coincide: take the scalar product of the coincidence equation with the chord. The two opposite graphs on this same interval have mutual distance at least $2b/\sqrt{1+.123^2}>2.004$. Indeed for a separation $z$ in the longitudinal and height plane the normal coordinate difference has magnitude at least $(2b-.123z)_+$, and one minimizes the sum of squares. All the zero-jet joins agree with the original normal data. These observations prove injectivity of both sides of the normal collar of the limiting embedded sphere.

They also give reach greater than one after the indicated smoothings. More explicitly, the unchanged part converges in position and tangent plane to the unsmoothed one; the graph pieces converge with their derivatives in the same charts. At all joins the surfaces have uniform local $C^1$ graph control including as clocks converge. This follows from the axis tangent bound, the $C^1$ convergence of the straight distance convolution and the graph formulas with vanishing first derivatives at joins. Nonlocal collisions of normals of length at most one would limit to a collision just excluded. For coalescing points the shortest local geodesic has length $l$ with chord length $(1-o(1))l$, by the local graphs. The absolute normal component of the chord at either end is at most $.995 l^2/2$ by the curvature bounds. This excludes the coincidence by the scalar product argument. The same graphs exclude local self-overlap, and separated coincidences are already excluded at zero normal length. Every nearest point of the closed surfaces gives a normal, proving the bound.

For diameter, the [planar hull bound](./R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md) gives an initial axis diameter below $7.501$ in the limit. The old estimate handles pairs of unchanged points. If at least one point is on a graph, the two bounds according to the number of graph points are
$$
       \sqrt{(7.501+b+.041)^2+4H^2}+b,\qquad
       \sqrt{(7.501+2b+.082)^2+4H^2}.
$$
Both are below $9.96$. This uses the actual height range of a graph, adding a full spherical offset only for the other point if unchanged. The initial diameter bound $9.97$ survives. The terminal marks on the caps give the same increase of half-separation $L(1-\cos\beta)>3.014$, and the last pair of outer equators has separation tending to $13.48$. The diameter comparison gives the simultaneous unmarked bound at the all-one clock.

## Registration, distance tests and the cut

On the equatorial parts of the walls use the ordinary labels $s-b\theta,s+b\theta$ in longitudinal order. These give exact common metrics there. On the saddle keep the inner label all the way through the specified width. The turn angle is affine in station with slope tending to $1/B$ throughout the swept saddle interval, and its angular change at fixed inner label tends to $-Lq/(B-b)$. The smallest angle stays positive with room, and all these stations stay away from the graphs. This gives rigid motion of the saddle exactly as in the inward-arm proof. Use that proof's interpolation of the two wall labels across the remaining profile, evaluating the displaced face at the resulting physical station. The caps and the middle have common germs up to their prescribed rigid motions. A slightly larger open region of the same kind is exact, since the graphs only start at $.12$.

By (1) and (2) the area of each arm is constant, as are its volume and total mean curvature. Upper and lower copies contribute equally. Each complementary upper region after reserving the exact collar, walls and saddle is a disk as before. Correct its area form by the same compactly supported divergence construction and reflect below. This gives labels continuous in spatial $C^2$ and one can take the identity initially. For regularity note that in the original graph chart the new area density is $\sqrt{1+f_x^2+f_y^2}$, which is $C^3$ across the edges since the squared derivatives vanish to at least fourth order there. Thus the divergence step has ample regularity even with the stated $C^2$ cutoffs.

In the initial surface orthogonal projection of each graph to its old face and identity elsewhere is length-nonincreasing. It fixes all prescribed labels including the saddle and all collars. The prescribed positions subsequently agree with those for the unchanged profile. The [hard-label proof including the saddle](./R940-the-whole-inward-arm-boundary-distance-test-extends-to-the-moving-saddle-on-both-roofs.md) therefore transfers in the limit. For separated pairs on the smooth surfaces take bounded-length paths to the limit. For coalescing pairs use the extended exact charts around the marks as in the [raised input](./R940-a-raised-input-preserving-all-hard-chords-with-a-strict-intrinsic-gain-on-the-diagnosed-diagonal.md); all tested widths have room inside them. This proves the simultaneous chord assertion.

Finally at a fixed initial terminal station in the claimed open interval put $z=x/l$, $t=(y-.12)/d$. For $0<t<1$ the numerator of the Gaussian curvature in graph coordinates is the positive constant $A^2/(ld)^2$ times
$$
               p(z)p''(z)p(t)p''(t)-p'(z)^2 p'(t)^2 .
$$
This polynomial in $t$ cannot vanish identically: evaluation at $1/2$ would give $p''(z)=0$ and then $p'(z)=0$, impossible for $0<z<1$. Thus there is no open vertical interval of flatness above the first cut within the graph. At the cut heights $v_i=v_o=.12$ the lower estimate (4) of the flat-face proof, if imposed on a transverse geodesic with the stated tangencies, would ask for at most $\pi\cdot.995+2.922-1.99<4.06$ at the terminal stations. Here (1) of that proof gives $2b\le d_{\rm final}<2.922$, using angular difference at most $2.2(1/1.23-1/3.25)$. Even the projected constant-station development across the two faces and the shoulder has length $2(H-.12)+\pi b>5.53$. The vertical cut curves of the new surface themselves need not be geodesics. The calculation locates the change to the earlier two tests, and does not certify a shortest-path extension. The unpaid parts now require genuine modifications of the physical graph fields or their continuation.
