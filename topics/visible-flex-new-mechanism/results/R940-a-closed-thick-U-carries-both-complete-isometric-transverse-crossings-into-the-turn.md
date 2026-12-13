# A closed thick U carries both complete isometric transverse crossings into the turn

**Proved.** There is a continuous $C^2$ family of closed embedded spheres with
$$
  D_0<8.398,\qquad {\rm reach}>.850,\qquad
          \delta_{\rm mat}>2.571,\qquad \delta_{\rm E}>1.402 .
$$
Both displacements hold at the last pose. The entire central annulus and two complete positive-width crossings from the outside to the inside wall have a common metric. These are the [upper and lower crossings](R940-two-complete-isometric-transverse-crossings-of-the-moving-U-with-both-rolling-ball-signs.md) with new dimensions and a smaller angle. In this version the rolling radius is paid on the **entire** sphere, including all four complementary disks. The relative end rotation of each crossing changes by more than $.024$ radians. Both crossings actually enter the turn from a straight leg. They include negative curvature strips, and the annulus has both curvature signs.

A second version, with a sufficiently small but strictly positive end rotation change, additionally preserves a single area form, solid volume and total mean curvature. In both cases the four remaining disks still need one common metric. The argument gives exact partial isometries at fixed choices of all dimensions.

## 1. Parameters and the new crossing

Use the notation of the crossing construction. Take
$$
   a=2.23,\quad b=1.005,\quad H=3.25,\quad e=.04,\quad
   W=.80,\quad Z=.05,\qquad R=a+b,\quad r=a-b .
$$
The reference level is the distance-$b$ boundary about the product of the planar U spine and $[-W,W]$, with $h$ decreasing from $H$ to $e$ and other leg length $2H-h$. Its reach is at least $b$. We use signed center radius
$$
                             \lambda=.99 .
$$
In the first version use terminal angle difference $w_*=.025$. Attach both crossings at arclengths measured from the two left terminal junctions using the initial common left height
$$
              y_*=H-e-t_*,\qquad t_*=\frac{rR}{2b}w_*=.04928949\ldots .
$$
Use the planar outline times $[-Z,Z]$ with its arclength registration. The middle curves of the crossings have length
$$
                 S=2(W-Z)+\pi b=4.6573006\ldots .
$$
Before entry they translate on the leg. During entry write $t=H-h-y_*\in[0,t_*]$,
$$
 \alpha=t/R,\quad\beta=t/r,\quad w=\beta-\alpha,\qquad
 A=-R e_\alpha,\quad C=-r e_\beta,\quad
 C-A=\ell e_\phi ,
$$
where $e_\theta=(\cos\theta,\sin\theta)$. The continuous choice has $0\le\phi\le\alpha$. Indeed $R\sin\alpha\ge r\sin\beta$ by decreasing sinc, and the component of $C-A$ perpendicular to $e_\alpha$ in its positive orientation is nonpositive. The bounds
$$
    \alpha<.01524,\qquad \beta<.04024,\qquad
        0\le\ell-2b=\sqrt{4b^2+2Rr(1-\cos w)}-2b<.000617
$$
hold, with $\ell-2b>.000615$ at the last pose. Here and below the numerical trigonometric bounds follow, for example, by Taylor polynomials through degree 16 on arguments of absolute value at most one with the next-term error.

Above $z=Z$ take the two vertical lengths $v=W-Z-(\ell-2b)/2$, the two radius-$b$ quarter turns and the intervening horizontal length $\ell-2b$ as in Section 1 of the crossing proof. Use constant angular rates on the vertical leads over heights $.25$ through $v-.03$ above $Z$, zero elsewhere. These carry the normals from $e_\alpha,-e_\beta$ at the seats to $e_\phi,-e_\phi$ at the bends. Each rate is below $\Omega=.09$. Reflect in $z=0$ for the lower crossing.

## 2. A quadratic center error

Every signed center of these ideal crossings at radius $\lambda$ is within $.005$ of a same-sign center on the reference surface. The choice of reference station is important here. On the straight leg the ideal curves are the original section and no estimate is needed. For stations in the turn use the exact parallel on the reference at the **polar angle of the new center**.

For a vertical lead its center has the original height and planar coordinate of the form
$$
                 -R e_\alpha+j e_\theta,\qquad
            \text{or}\qquad -r e_\beta-j e_\theta ,
$$
with $j=\pm\lambda$ and $\phi\le\theta\le\alpha$ or $\phi\le\theta\le\beta$, respectively. For the two quarter turns the same forms hold with
$$
          j=b-(b-\epsilon\lambda)\cos u,\qquad \theta=\phi ,
$$
where $\epsilon=1$ for an inward center, $-1$ for an outward center, and $0\le u\le\pi/2$. Their heights are $Z+v+(b-\epsilon\lambda)\sin u$. The corresponding reference centers have radii $R-j$ and $r+j$, respectively, and the heights on the quarters use $W$ instead of $Z+v$. The formulas follow from the two circle centers $A+b e_\phi$ and $C-b e_\phi$ in the horizontal projection. All the new center directions are on the lower semicircle since $-\lambda\le j\le b$, $r>\lambda$ and the angular ranges above hold.

Subtracting squared radii in the two cases gives absolute differences bounded by $R b\alpha^2$ and $r b\beta^2$. The sums of the two compared radii are at least $2a$ and $2(r-\lambda)$ respectively. Indeed on the outside use the triangle inequality with $|j|\le b$. On the inside use it for $j<0$, and the positive dot product of $e_\beta$ with $e_\theta$ for $j\ge0$. Hence the radial errors are bounded by
$$
             \frac{Rb\alpha^2}{2a}<.000170,\qquad
                   \frac{rb\beta^2}{2(r-\lambda)}<.00425 .                 \tag{1}
$$
The height change is below $.000309$. A point on the intervening horizontal segment adds at most $.000617$ to the **outside** quarter endpoint estimate. These estimates prove the assertion for both signs. All the bounds tend to zero with $w_*$.

## 3. Signed-center compatibility before closing

For the crossing compared to itself use Section 2 of the crossing proof rescaled by $1/\lambda$. Its elementary tests on one lead, on the two planar quarter turns and straight segment, and between these parts require
$$
            b/\lambda>1,\quad r/\lambda>1,\quad
            \lambda\Omega<1,\quad b\lambda\Omega^2<1,\quad
            \beta-\phi<\pi/2 ,
$$
all of which hold. For example the bound for different leads uses
$$
      |\ell e_0+\lambda e_\theta|^2
        \ge \lambda^2+\lambda(R^2-r^2)/r+(1-\lambda/r)\ell^2
        \ge (2b+\lambda)^2
$$
for $|\theta|\le\beta-\phi$. Thus every opposite pair on the upper curve with distinct stations has separation strictly above $2\lambda$.

Compare with the central annulus. The initial vertical parts up to height $.25$ above $Z$ have the same normals as their feet and the extra vertical separation. Above $.25$ on a lead, adding the cost of twisting as in the crossing proof gives the bound
$$
              \frac{2\lambda+.25\lambda\Omega}
                   {\sqrt{1+\lambda^2\Omega^2}}>1.994>2\lambda .
$$
The shorter leads require a new estimate for the quarters. Use the comparison centers of Section 2. Planar distance to the spine is 1-Lipschitz. For the old central annulus, the planar distances of inward and outward centers to the spine are $b-\lambda$ and $b+\lambda$. For a comparison center of sign $\epsilon$ on a quarter the planar distance to the spine is $(b-\epsilon\lambda)\cos u$ and its height above the annulus is at least $.75+(b-\epsilon\lambda)\sin u$. An inward quarter center therefore has distance at least $\sqrt{4\lambda^2+.75^2}$ to every outward annular center. For an outward quarter center the distance to an inward annular one is at least
$$
           \sqrt{(b+\lambda)^2+.75^2}-(b-\lambda),
$$
by subtracting $b-\lambda$ from the planar distance coordinate. Both bounds exceed $2\lambda+.005$. The errors of Section 2 fit inside that margin, including on the horizontal segment. Reflection again increases distances across the two crossings since all upper signed centers are strictly above the mirror. The annulus itself has the required strict comparisons by the planar tube estimate.

Smooth and convert the paths and annulus to exact common-metric pieces as in Sections 3 and 4 of the crossing proof, using $B=1/\lambda$ in the [geodesic strip theorem with opposite centers](R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md). Here detach $.15$ from each lead for the flat extension before using that theorem. The gap between each active twist interval and the adjacent turn is $.03$, more than sufficient for the smoothing there. The comparison with the central annulus after the $.15$ detachments has a uniform strict margin. The small endpoint correction, common positive width, flat joins and preservation of both signs of separation then follow by the same proof. In the annulus construction $1/b<.996<1/\lambda$, and the inside turn radius $r>b$. The planar closure argument still uses a fixed curved subarc of the first terminal. The attachment stations are always at arclength $e+t_*>.04$ from the left terminal, so they miss the two fixed sign changes at $.01$. These choices also work for arbitrarily small $w_*>0$.

Use the construction on slightly enlarged pieces. After the approximations the relative end-frame rotation changes by more than $.024$ in the first version, by taking the station tangent errors arbitrarily small. The horizontal distance at the last pose differs genuinely from the initial one by the bound for $\ell$ above. Both upper and lower bridges enter the turn. Indeed in the last pose their middle paths cross planar radius $a$ inside the lower half-plane and their absolute heights are at most
$$
                 W+b-(\ell-2b)/2+o(1)
$$
where the approximation error can be arbitrarily small at fixed $w_*$. Thus they also dip inside the old reference level there. In verifying this strict assertion one can use the compact reference segment from $A$ to $C$, which is strictly in the lower half-plane at that pose.

## 4. The whole closed tube

The new center sets obey the [two-offset extension theorem](R940-preserving-exact-surface-patches-in-a-closed-tube-by-adding-two-reference-offsets.md) with center radius $\lambda=.99$ and tolerance $\eta=.0052$. Indeed the approximate annulus and its signed centers are uniformly close to the old vertical product, the added leads and bridges satisfy Section 2 up to arbitrarily small perturbations, and Section 3 gives all mixed, self and cross comparisons between the prescribed patches. The reference satisfies $b>\lambda+\eta$. Thus the initial regular closed graph has reach at least
$$
                 \lambda+\eta-\sqrt{4\lambda\eta+2\eta^2}>.8515 .
$$
Use the relative smoothing there to retain the prescribed pieces and reach greater than $.850$. Work symmetrically in the two faces by using reflection-invariant data and cutoffs. The closed surfaces are spheres by the graph construction, admit continuous material identifications agreeing with the prescribed ones and can be made within $.00525$ of the respective reference surfaces in Hausdorff distance. There is no change to the fixed strip metrics. Their complement consists of four disks, since each of the two crossings bridges two intervals of the same boundary of the annulus.

The reference initial and last diameters are
$$
               2b+\sqrt{(a+\sqrt{a^2+h_*^2})^2+4W^2},
                         \qquad h_*=H,\ 2H-e ,
$$
respectively below $8.38554$ and above $11.21420$. With the Hausdorff errors this gives the asserted diameter and unmarked estimate. For material motion use the initial left inside point at height $H-e-.76$ and the point on the right terminal at
$$
                   (a-b\cos(.62),\,2H-h+b\sin(.62))
$$
as in the wide U proof, both at $z=0$. The first point moves to $(-r\cos(.76/r),-r\sin(.76/r))$ in the reference. Their reference distances are below $2.97815$ and above $8.12154$, respectively. The actual marked positions are arbitrarily close to these reference positions, independently of the coarser bound for the free surface. Half the distance change proves the material estimate. In particular $.850>.1D_0$ and $2.571>.3D_0$.

## 5. Four area constraints and the other parallel volumes

We prove the additional assertions for some sufficiently small positive $w_*$. Take $w_*\downarrow0$ in the constructions above, choosing the donor approximation errors tending to zero sufficiently fast to keep the end rotation changes positive, and both crossing widths tending to zero. The terminal angle at the outside and inside stations is still positive at the last pose. At $w_*=0$ the limiting upper bridge is the ordinary top transverse section of the left leg at $y=h-e$ and likewise on the lower face. This includes the limiting end pose with $y=0$. The reference portion cut off toward the left terminal on either face has constant area, since it is a rigid terminal with fixed straight length $e$. The other face portion has constant area too, by the leg-length sum. The reference solid volume and the volumes of fixed small parallel enlargements are independent of pose for the same reason. For an enlargement by $s\ge0$ the reference is simply the parallel of the original core at $b+s$, and we may use any $0\le s\le .4$.

Reserve four pairs of additional open **reference** patches, each pair related by the mirror. On the right take a flat wall patch at $y=2H-h-.02,\ z=.40$, a patch centered on the top of the transverse rounding at that same $y$, and a patch on the terminal sphere with outward normal having strictly positive $y$ and $z$ components. The wall patch can use the outer side. On the left take the analogous terminal sphere patch. All can have small fixed margins in the appropriate translating frames and are separated from the limiting prescribed annulus and crossings. Thus for small $w_*$ they may be added to the donor data with both signs still separated at $\lambda$. This follows by compactness from the strict reference comparisons for distinct points and the uniform convergence of the original donors in position and normal. For the latter convergence on the shrinking crossings use their arclength parameter and the uniform middle frame approximation. The estimates of Section 2 and the approximation choices now allow $\eta\downarrow0$ in the two-offset theorem. Its reach lower bound tends to $\lambda$, and smoothing may retain reach greater than $.90$. Use the same fixed reference patches with a smaller working collar at every stage.

The new surfaces converge to the respective references in $C^1$ graph charts, uniformly in pose. Indeed the normal graphs have height tending to zero, and the transverse gradient lower bound in the two-offset theorem tends to one. Together with the unit global gradient bound of its defining function this gives convergence of the normals. The unit bound follows by the descent and ascent estimates for an $1/\lambda$-Lipschitz gradient of a function with range $[-\lambda/2,\lambda/2]$. Explicitly at a zero take both increments $\pm\lambda\nabla F$ in Taylor's inequalities to obtain $|\nabla F|\le1$. The same bound elsewhere follows by using the nearer extreme value. Smoothing can be taken arbitrarily close in $C^1$.

The two small complementary disks on the terminal side have combined area approaching the constant limiting value uniformly. To check this, project to the reference in its normal tube. The projection from the unsmoothed graph is a homeomorphism with area distortion $1+o(1)$ by the height, normal and uniform curvature bounds. The smoothed graphs have the same property, by transverse uniqueness of the nearby level on the original reference fibers. The two boundary curves project uniformly close to the limiting terminal cuts. In the reference charts these are piecewise smooth simple loops given by the terminal-side outline arcs at $z=\pm Z$ and the appropriate transverse route. The widths of the attachments and any corner rounding tend to zero. Outside a small collar of each limiting loop the two sides are connected and can be distinguished by fixed terminal and opposite interior points. Thus any discrepancy of regions lies in the collar, of uniformly vanishing area. One may equally use compactness over poses and the fixed description in the translating terminal frame. Reflection gives equality within each pair of disks.

The volume, total area and integral of the sum of the two outward principal curvatures also approach three pose-independent constants. For detail use the ordinary normal change of variables on the smooth surfaces. At offset $s\in[0,.4]$ the enclosed volume is a polynomial in $s$ of degree at most three with first three coefficients $V,A,M/2$, where $M$ is this curvature integral. The enclosed solids converge uniformly in Hausdorff distance by the small normal graphs. Their nonnegative offsets therefore converge in volume at four fixed offsets in this interval, including zero. Indeed the corresponding reference boundaries have uniform thin-tube volume bounds, and the solids before offset are squeezed between the reference solid with an arbitrarily small erosion and its arbitrarily small enlargement. At positive fixed offsets one may also use the Hausdorff inclusions directly between offsets with radii differing by that small error. The four limiting volumes are pose independent, which proves the coefficient claim by interpolation.

On each pair of reserved patches use a reflection-symmetric smooth compactly supported normal displacement with integral of the speed one. The differential of the first three quantities $(V,A,M)$ has columns
$$
             (1,0,0),\quad (1,1/b,0),\quad (1,2/b,2/b^2),
                         \quad (1,2/b,2/b^2)
$$
as in the [parallel-volume correction](R940-an-axial-strip-and-two-rigid-caps-on-one-C2-travelling-twist-with-fixed-volume-area-form-and-total-mean-curvature.md). The derivative of the sum of the two terminal-side disk areas has entries $(0,0,0,2/b)$. These are the two sphere patches on the left in the last column. The increment maps depend only on the fixed local neighborhoods. The derivative is invertible, so small continuous normal corrections set all four quantities exactly equal to their limiting constants at every pose. The amplitudes tend uniformly to zero. The strict reach lower bound $.850$ persists by the local curvature and separated-pair comparisons from the original $.90$ margin. Specifically the bound on principal rates after correction is at most $1/.90+o(1)$, and small-chord tangent graph estimates can use uniformly small slopes on fixed small neighborhoods by the old reach margin and the small $C^2$ corrections. For chords bounded below use the old strict margin and the uniform position and normal errors. The area of each complementary disk is now constant by reflection, the fixed total area and the common metric on the prescribed pieces.

Finally apply relative area registration independently on the four disks, keeping the common-metric portion and a slightly smaller open buffer fixed. The $C^3$ regularity needed for $C^2$ area forms is available here. The relative smoothing proof works in $C^3$ for $C^3$ enlarged donors, by differentiating the projected unit normal through order two on the donor neighborhoods, and the cutoff is supported within them. The normal corrections are smooth on their fixed patches. One uses the [compact primitive and area flow](R940-a-single-material-area-form-and-total-curvature-through-a-twisting-sphere-with-a-whole-exact-strip.md) for forms of equal mass which already coincide near the boundary. This leaves all the image and tube properties unchanged. Taking one sufficiently small fixed positive angle completes the second version. No convergence of the metric error on the free disks is claimed.
