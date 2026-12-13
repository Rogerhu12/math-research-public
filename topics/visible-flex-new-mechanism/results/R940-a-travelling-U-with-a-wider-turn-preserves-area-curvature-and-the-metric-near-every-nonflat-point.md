# A travelling U with a wider turn preserves area, curvature and the metric near every nonflat point

**Proved.** A smooth family of smooth embedded spheres has
$$
  D_0<9.947,\qquad {\rm reach}>1,\qquad
              \delta_{\rm mat}>3.105,\qquad \delta_{\rm E}>2.164 .
$$
The last pose gives both changes. An entire annulus of width one going around both ends is exactly isometric. The full metric is also fixed on neighborhoods of **all** material points with nonzero Gauss curvature. The remaining two regions are intrinsically flat and have one fixed area form. Thus both Gauss curvature and area form are preserved pointwise on the entire material sphere. Volume and integrated mean curvature also stay constant. A straight leg has a full transverse section of perimeter less than $8.48$. The section in the middle of the turn has perimeter greater than $10.60$.

The geometry changes the fixed cross section in the [straight leg to bend test](R940-turning-a-straight-leg-into-a-fixed-section-bend-costs-over-two-thousand-ppm.md). The metric of the flat regions remains crucial. We show that even changing just the registration there, while preserving the exact pieces constructed below, would still force a very large error. This is a geometric test for placing the pieces of a closing problem.

## 1. A variable-width core

Take planar coordinates $(x,y)$ and transverse coordinate $z$. Put
$$
      a=2.25,\qquad b=1.005,\qquad
      W(y)=.54+.105\min(y,0)^2.
$$
The planar arc $C$ consists of the bottom semicircle of radius $a$ about the origin and two vertical legs at $x=\pm a$ reaching upward from $y=0$ to $y=L_\pm$. Change the left and right lengths continuously and linearly from $(4.9,4.9)$ to $(.04,9.76)$. In particular their sum is fixed, and no end reaches the junction. Use the core
$$
              K=\{(p,z):p\in C,\ |z|\le W(y(p))\}.
$$
First take its outer distance level at $b$.

We verify a global exterior ball estimate. For $p,p'\in C$ let $\Delta=p'-p$. At a non-endpoint choose the planar unit normal $n$ toward the center on the semicircle and inward between the legs on the legs. Then
$$
                       0\le n\cdot\Delta\le |\Delta|^2/(2a).                \tag{1}
$$
On the arc this follows by convex support and $|p'|\ge a$. On either leg the same-side assertion is immediate and the opposite side has $|\Delta|\ge 2a$. For $p'$ on the arc use $(y(p')-y(p))^2\ge y(p')^2$ and the circle equation. At a terminal endpoint the upper bound in (1) holds for any unit direction in the outer normal cone of the planar arc. Indeed its axial component toward increasing $y$ is nonnegative, the other leg is at least $2a$ away and all the remaining points have no larger $y$.

At an interior station of $C$ write $T$ for its unit tangent. A unit nearest direction at $(p,z)$ has planar component
$$
                  \lambda n-\beta W_T T
$$
and vertical component $\pm\beta$, where $\beta\ge0$, $\lambda^2+\beta^2\le1$, and $\beta=0$ unless on the corresponding edge $z=\pm W$. These follow by differentiating on the strip and on its edge. In its pairing with a core chord the contribution other than $\lambda n\cdot\Delta$ is at most
$$
 \begin{split}
   \beta\big(W(y(p'))-W(y(p))-W_T T\cdot\Delta\big)
       &\le\beta\big(.21|\Delta|^2/2+
                                  (\nabla W\cdot n)(n\cdot\Delta)\big)\\
       &\le\beta\,.21|\Delta|^2/2 .
 \end{split}
$$
Here $W_T$ is the tangential derivative, $\nabla W$ has Lipschitz constant $.21$ and $\nabla W\cdot n\le0$. At the terminal endpoints $W_T=0$ and the same estimate uses the planar endpoint bound for the planar component, with vertical contribution bounded by $\beta\,.21|\Delta|^2/2$. This proves for every unit nearest direction $N$ at $P$ and every $P'\in K$,
$$
             N\cdot(P'-P)\le\tfrac12\kappa |P'-P|^2,\qquad
               \kappa=\sqrt{a^{-2}+.21^2},\qquad 1/\kappa>2.034 .
$$
The estimates apply to all directions of the stated cones, so each is an actual outward fiber up to that radius. By the [projection and normal argument](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) the level $S$ at $b$ is $C^{1,1}$ and has reach at least $b$.

The level is a sphere. Indeed the parallel body retracts by straight nearest-foot segments to the core, which is a closed disk. It is a compact three-manifold with regular boundary by the distance estimate. For clarity, the homology sequence of the pair and orientable manifold duality give $H_2(\partial)=\mathbb Z$ and $H_1(\partial)=0$, so this orientable boundary is connected of genus zero. The same topology also follows by varying the width coefficient $.105$ to zero in the uniform tube and then using the product strip's two faces, two upper and lower half-roundings and terminal pieces. The levels vary continuously in $C^1$ local graphs since the compact cores vary in Hausdorff distance and their nearest points vary continuously in the common projection range.

## 2. Sizes, two full sections and a smoothing

At the first pose the planar core diameter is $a+\sqrt{a^2+4.9^2}$. For a point on a leg the opposite point of the semicircle attains its distance from the origin plus $a$, and the two legs alone have smaller diameter. The greatest half-width of the core is
$$
                         W_m=.54+.105 a^2=1.0715625 .
$$
Consequently
$$
 \begin{split}
 D_0&\le 2b+\sqrt{(a+\sqrt{a^2+4.9^2})^2+4W_m^2}<9.94672,\\
 D_1&\ge 2b+a+\sqrt{a^2+9.76^2}>14.27599 .
 \end{split}
$$
The second bound uses the longest leg and a bottom point in the plane $z=0$. A parallel body adds $2b$ to the core diameter by extension of a longest chord. Mark the two upper tips $(\pm a,L_\pm+b,0)$. Half their change in distance is
$$
                   \tfrac12\sqrt{4a^2+9.72^2}-a>3.10556 .
$$
This lower bound survives every rigid alignment, and half the diameter change exceeds $2.1646$.

We record the physical decomposition of the level. All points above a foot on the semicircle have $y\le0$. Indeed there the axial component of the outward normal is bounded above by $|y(p)|(1/a+.21)$ by the formula in Section 1 and $b(1/a+.21)<1$. All points with an interior leg foot have its same $y$, and the terminal cones point into $y\ge L_\pm$. Thus every leg portion with $0<y<L_\pm$ is the product of its axial interval with the circular parallel of the segment $|z|\le.54$ in the transverse plane. When distinguishing legs in a slice, the signs of $x$ separate them because $b<a$. On $x=0$ the only possible foot is the bottom of the semicircle. A leg is too far away, and a different semicircular foot would have a distinct reflected foot at the same distance. At the bottom station $W_T=0$, so the whole section is the circular parallel of the longer segment $|z|\le W_m$. The respective perimeters are
$$
                         2\pi b+4(.54),\qquad 2\pi b+4W_m,
$$
in $(8.4745,8.4747)$ and $(10.6008,10.6009)$.

Convolve signed distance to the sphere by a smooth radial kernel of sufficiently small fixed radius and use its zero level. The [signed distance smoothing estimate](R940-one-exact-material-disk-of-arbitrarily-near-full-area-on-a-thick-sphere-moving-over-forty-percent.md) gives reach strictly above one, $C^1$ convergence in physical graphs, and smooth embedded levels. Use the same smoothing scale at all poses. For a leg section take for instance $y=.02$. There and at the bottom the corresponding section lengths converge to the above values. Indeed the section planes are transverse to the surfaces with normals tangent to the section planes on the original section curves. The implicit graph identification in each plane is therefore $C^1$ close to the original one, and no other sheets enter by compactness. We obtain the claimed perimeter inequalities.

The following regions remain locally rigid under this smoothing.

* For $|z|\le.535$ the level is a vertical product of a smooth planar outline $\Gamma$ with that interval. This follows because for $|z|<.54$ distance to the core is planar distance to $C$. Near the level signed distance equals distance to the core minus $b$.
* The entire turn, including both legs up to $y=.01$, stays fixed in space. Each terminal part, including the portion $y\ge L_\pm-.01$ on its leg, stays fixed in the frame translated with the tip.
* Between these parts on each leg there is a straight product with a fixed smoothed transverse outline.

These descriptions include smaller open overlaps, because before smoothing there are straight products on both sides of each cutting section, with a common positive margin at the shortest leg length $.04$. On compact smaller neighborhoods the signed distance is determined by the local description, by normal coordinates. The smoothing is therefore of the same germ on those neighborhoods in the respective frames. In particular the sphere varies smoothly, as can also be seen by using $y$ stretched smoothly between the two leg cuts and using the rigid descriptions elsewhere. Smoothly marked points on the tips may be taken within arbitrarily small errors of the original ones, identically in their end frames. The estimates above have room for these errors. The smoothing commutes with reflection in $z=0$.

## 3. Full metric on an annulus and six more disks

The perimeter of $\Gamma$ is constant. The only variable pieces in its length are two lines of the same length on each leg, and the sum of the leg lengths is constant. Use arclength from the left tip and the same $z$ coordinate on the whole product $|z|\le.50$, with a small open extension. This is an exact metric assignment and carries both tips as marked. Indeed the distance along either side to the right tip contains exactly one straight interval on each leg. The two end arcs in this registration are translated without changing their own arclengths.

On the top disk $z>.50$ reserve the following three disjoint rigid patches within the region $z\ge.525$.

* the turn through $y=.005$ on both legs,
* the left and right terminal parts from $y=L_\pm-.005$ to their ends.

Include small margins, and smooth the patch corners within those margins. Use an identical prescription by reflection on the bottom disk. All patches admit open rigid extensions and are disjoint from the arclength annulus. These are topological disks. One way to check this is to cut the top disk first at $z=.525$ and then along the four straight-product section arcs in its interior from one point of the boundary circle to another. Each such arc has the two straight wall ends and one connected rounded top by the transverse segment description. The arc at each end cuts off a terminal disk. The two arcs at $y=.005$ cut off the remaining straight parts and leave a central disk. Here each full $z$ section in the vertical product is a single simple closed curve separating the sphere into two disks.

All nonzero Gauss curvature lies in the indicated pieces and their neighborhoods. More precisely each point outside them is either in a vertical product or in a straight leg product and has zero Gauss curvature. The same holds in small collars of the artificial cuts. Thus the only two free domains are flat disks with three holes each. They are intrinsically flat even though the physical straight caps of the transverse sections bend in space.

## 4. Pointwise area and curvature

First extend the registrations of the annulus and the rigid disks to arbitrary smooth material identifications, equal to the assigned maps on slightly enlarged retained regions. For existence one can use the product descriptions of Section 2 as initial reference identifications, chosen to commute with reflection. In these charts on any sufficiently short pose interval the required adjustments on the separate compact pieces are smooth maps near the identity. Write their displacements in exponential coordinates for a fixed smooth reference metric and cut them off on disjoint larger neighborhoods. They extend to diffeomorphisms by smallness in $C^1$. This may be done in reflected pairs. Concatenating finitely many intervals gives time continuity in spatial smooth norms. To obtain smooth time dependence as well, use the time derivatives of the prescribed maps composed with their inverses on the moving neighborhoods, cut off and extended by zero, and integrate that time-dependent vector field in the reference charts. The cutoffs may be transported by the given local maps.

The total area of each half $z>0$, $z<0$ is constant. Indeed the varying parts are products with identical fixed cross sections whose interval lengths have constant sum. The same decomposition gives fixed solid volume and fixed integral of mean curvature. For volume use the corresponding filled sections, since each product outline separates its planar interior and exterior. The annulus and the six retained disks keep their area forms separately. Hence on each free domain the registered area form differs from the initial one by a smooth compactly supported two-form of integral zero.

Use the [relative area registration](R940-a-single-material-area-form-and-total-curvature-through-a-twisting-sphere-with-a-whole-exact-strip.md) separately on each connected free domain. The compact primitive construction by coordinate squares and paths between the squares needs only connectedness and the zero integral, so holes cause no difficulty. The area-correcting flow fixes the retained neighborhoods. It follows that area form and Gauss curvature are exactly fixed everywhere, including across the artificial cuts. The full metric is fixed wherever Gauss curvature is nonzero.

## 5. The flat transfer cannot be omitted

For this last assertion keep the specified arclength annulus and the rigid upper turn disk. On the inner wall of the left leg at $y=.003$ take one point at $z=.50$ and one at $z=.53$ initially, retaining the latter inside the upper turn disk. The choices of corner trimming may be made to include it. The initial segment of length $.03$ between them is on a vertical product. The upper point is fixed in space. The lower one is registered from the left tip by inner arclength and in the last pose its station is past the turn, on the **right** leg. Indeed the loss of straight length on the left is $4.86$, whereas the inner turning arc has length tending to $\pi(a-b)<3.912$ as the smoothing tends to zero. The excess is less than the new right leg length and is bounded away from zero. In the two straight products the inner wall coordinates $x$ tend to $\mp(a-b)$, so the final chord exceeds $2.48$ for sufficiently small smoothing.

Thus even a change to all remaining final labels and free surfaces would still require $\sqrt{(1+e)/(1-e)}>2.48/.03$ if it preserved the starting surface and these two final marked positions. The exact local metrics and the pointwise curvature and area assignments leave a substantial distance conflict in flat material. A further construction has to change which parts of the turn move with the walls or change the initial geometry.
