# An exact translation between two plates joined to an embedded sphere with one free disk

**Proved.** The [plane-to-helicoid strip](R940-a-sliding-straight-line-drives-a-rigid-helicoid-from-a-fixed-flat-plate-through-an-exact-saddle-strip.md) gives a pure translation when used twice in opposite orders with the same output screw. The stroke stays bounded away from zero on a bounded piece of material as the parameter $\epsilon$ of that strip tends to zero. The two helicoidal receivers need not overlap. A positive-width rigid bridge can connect them with no contact between the two transitions.

We use three such pairs and three single strips to give the following stronger result. There is a fixed sphere of material labels, a fixed open disk $U$ in it and a fixed six-dimensional neighborhood $\mathcal V$ of the identity in $\mathrm{SE}(3)$, with these properties for every sufficiently small $\epsilon>0$:

* Each pose in $\mathcal V$ gives a $C^2$ embedded sphere in $\mathbb R^3$ depending continuously in two derivatives on the pose. There is a fixed outside region of the sphere, an interior circular plate of radius $.20$ undergoing precisely the prescribed pose, and a connected positive-width material strip between them. A single exact metric holds for all the poses on a neighborhood of the complement of $U$, including the entire connection, the plate and the stationary outside.
* The initial diameter is less than $7.71$ and the reach is greater than one at **every** pose. The closed spheres can have the same area form, volume and integrated mean curvature. The construction uses a bounded spatial region and fixed positive widths independent of $\epsilon$. The common metric on the assigned region may depend on $\epsilon$.
* One may choose a fixed $v_*>0$ independent of $\epsilon$ and move the plate vertically through any $0\le v\le v_*$. At pose $v$ the marked and unmarked discrepancies from the initial sphere are both at least $v/2$, also after arbitrary rigid motions and reflections.

This is a local range of poses. We have no lower bound of three tenths of the diameter for the marked displacement. On $U$ we obtain the geometric closing and the integral constraints, with a common metric still required there. In particular changing $\epsilon$ is not an accuracy refinement of a fixed closed metric.

## 1. Two connectors giving one exact translation

Use the cited strip with $\ell=4$. Write $G_\alpha$ for the output pose when the initial plate is fixed. In the original coordinates the formula of Section 4 there is
$$
 G_\alpha=T_{\alpha e_2}H_{-\alpha},\qquad
 \frac{d}{dz}H_z(y)=\Omega\times H_z(y)+V .
$$
Here $T_w$ denotes translation by $w$. Write $\omega=|\Omega|$, $n=\Omega/\omega$, and let $c e_1$ be the point of the screw axis on the first axis. The estimates there give
$$
 \omega\asymp\epsilon,\qquad
 n=\cos\theta\,e_2-\sin\theta\,e_3,\qquad
 \theta\asymp\epsilon,\qquad 0<c<1
 \tag{1}
$$
with uniform strict first-coordinate margins. In particular the angle estimate involves the difference of two terms of order $\epsilon$. Its strict lower bound follows from the Jensen argument in that proof. The terminal station is $s_1=1+O(\epsilon^2)$.

Let $Q$ be the linear rotation by $\pi$ about $n$ and use the initial placement
$$
                   B(y)=c e_1+Q(y-c e_1)+n
$$
for a second copy. This is a rotation about the actual screw axis followed by a translation along it. It commutes with $H_z$ for every $z$. With the second copy's own initial plate fixed, its output pose in the first coordinates is
$$
                 \widetilde G_\alpha=B G_\alpha B^{-1}
                                =T_{\alpha Qe_2}H_{-\alpha}.
$$
Traverse the second copy backwards, using the **same** $\alpha$. Specifically move its whole deformed map by $G_\alpha\widetilde G_\alpha^{-1}$ after applying $B$. The helicoidal end then moves by $G_\alpha$, exactly as for the first strip. Its other end moves by
$$
       G_\alpha\widetilde G_\alpha^{-1}
          =T_{\alpha(e_2-Qe_2)},\qquad |e_2-Qe_2|=2\sin\theta .
 \tag{2}
$$
Thus any fixed rigid connection between the two initial helicoidal ends can be moved by $G_\alpha$. In this argument the two screw fields must have the same world axis and pitch. Equal rotation angles alone would not give (2).

Use the bounded material windows $|x|\le .20$ and extend the $s$ interval a small fixed distance beyond $[0,s_1]$ in both directions. Put $\alpha=\tau/\epsilon$, with $|\tau|\le d$ for a sufficiently small fixed $d$. The length of the translation per unit $\tau$ lies in a compact subinterval of $(0,\infty)$ by (1).

All rigid poses here have uniformly bounded first and second derivatives in $\tau$. In fact
$$
         H_z(y)=c e_1+\operatorname{Rot}_{n,\omega z}(y-c e_1)
                          +z\,(\Omega\cdot V/\omega)n .
$$
The apparently large translations in $G_\alpha$ cancel up to a bounded coefficient because $\Omega\cdot V/\omega=b_1/\omega=1+O(\epsilon^2)$ in the notation of the cited strip and $n=e_2+O(\epsilon)$. In particular all displacements and rotations on bounded sets are $O(d)$, and the strip maps at these labels are $O(d+\epsilon)$ from the flat reference in two derivatives by Section 5 there and the fixed data at $s=0$. On the bounded windows at $\tau=0$ the error is $O(\epsilon)$.

## 2. A place for the common rigid bridge

We give coordinates before an overall fixed scale change. Use a center $S$ on a long horizontal coordinate $z_1$, and a second horizontal coordinate $z_2$. For the pair, translate the coordinates by $S e_1-c e_1-.5 e_2$. Use the following planar template expressed in the material parameter $l=s/s_1$:
$$
   (S-c+l,-.5+x),\qquad (S+c-l,.5+x),\qquad
                   0\le l\le1,\quad |x|\le .10 .                     \tag{3}
$$
For the second strip one traverses $l$ in decreasing order. The placements just given differ from (3) as initial spatial maps by $O(\epsilon)$ in two derivatives, by $Qe_1=-e_1$, $Qe_2=e_2+O(\epsilon)$ and (1). We can also rotate the entire pair through an angle $O(\eta+\epsilon)$ about its center, with $\eta>0$ a small fixed choice. The corresponding initial error is $O(\eta+\epsilon)$. For $|\tau|\le d$ all the errors are $O(\eta+d+\epsilon)$.

In (3) let $a=S+1-c,\ b=S+c-1$. A route from the first terminal collar to the second one goes along the successive points
$$
 (a,-.5),\ (a+.35,-.5),\ (a+.35,0),\
          (b-.35,0),\ (b-.35,.5),\ (b,.5).
$$
The route enters each collar with the correct direction. The two strips and a sufficiently narrow ribbon along this route have disjoint nonadjacent parts with room for open extensions. Indeed the two rows are distance one apart, the return row is at distance $.5$ from both, the vertical sides are separated by at least $.70$, and the overrun past either terminal is $.35$. One may round the four bends of the route within radius $.08$, using a ribbon of half-width $.02$ and widening along the straight collars if desired. All these inequalities persist uniformly in $0<c<1$. The downward or upward choice of a normal on the second chart is immaterial. Its planar coordinate $l$ is reversed in (3), so in the common $(z_1,z_2)$ coordinates both maps are close to the inclusion with the same oriented normal.

Give the bridge its true initial shape by extending the two initial helicoidal maps slightly along their straight terminal collars, multiplying their differences from the planar inclusion by smooth cutoffs returning to zero before the bends. The helicoidal collar formulas are available on open continuations. This gives one initial rigid piece containing both ends, as a map of material coordinates. At every clock apply the first output pose to this piece, in the placements just described. The adjoining maps agree on entire open collars. The bridge is free to have this initial shape since all of it moves by one rigid motion. Its initial deviation in two derivatives from the planar template is $O(\eta+\epsilon)$ by the fixed cutoffs.

## 3. A uniform range of full rigid motions

Put the three pairs at $S=0,5,10$, and put three single strips at $S=15,20,25$. For the singles use $(S-.5+l,-.5+x)$ as horizontal template. Connect successive endpoints by rigid ribbons, in each case using open collars of the preceding and following pieces. For example go horizontally out to the midpoint between adjacent centers, change rows there if necessary, and continue horizontally to the next inlet. All pieces at a center fit within horizontal distance $1.6$ of it before these interconnections. These additional ribbons have the same positive-width and cutoff construction as the rigid bridge of Section 2. When a single or pair follows the previous output, apply the preceding rigid pose to the whole next map, so that on the next incoming plate it agrees with the preceding output. Thus the final pose is the ordered product of the six output poses in the chosen initial placements. We use rotations and translations of each reference placement by conjugation and finally a **fixed** spatial scale $1/12$, with the template point $(12.5,0)$ as horizontal origin.

For the three pairs, direct the vector $(e_2-Qe_2)/|e_2-Qe_2|$ successively to
$$
        e_3,\qquad
        (e_3+\eta e_1)/\sqrt{1+\eta^2},\qquad
        (e_3+\eta e_2)/\sqrt{1+\eta^2}.
$$
It originally lies within $O(\epsilon)$ of $e_3$ by (1). For the three singles direct the screw axis vector $n$ successively to
$$
        e_2,\qquad
        (e_2+\eta e_1)/\sqrt{1+\eta^2},\qquad
        (e_2+\eta e_3)/\sqrt{1+\eta^2}.
$$
These choices require only the allowed $O(\eta+\epsilon)$ rotations. Use six independent parameters $\tau_i$ as above. The derivative of the final pose at zero, in translation and rotation coordinates, is block triangular. The first three columns have zero angular component, and have translation lengths $2\sin\theta/(12\epsilon)$ in the first three displayed directions. The last three angular components have lengths $\omega/\epsilon$ in the second triple of directions, up to a common change of sign. Both diagonal blocks are invertible with uniformly bounded inverses for fixed $\eta>0$. The remaining block has a uniform bound by Section 1 and the bounded placements. A final common change of origin in a bounded set preserves these conclusions.

Use any smooth rigid-motion chart at the identity. The second derivatives of the product on a fixed small parameter ball are uniformly bounded. Thus the inverse function theorem gives a fixed neighborhood $\mathcal V$ and a continuous choice of all parameters there with $|\tau_i|\le d$, independent of sufficiently small $\epsilon$ in the size of $\mathcal V$. For instance, take a small ball in parameter space on which variation of the derivative is less than half the reciprocal inverse bound at zero, and apply contraction with the derivative at zero to solve for each target in the corresponding smaller ball. The parameters vanish at identity. We may decrease $d$ before using this argument. The entire assembled strip is still exactly isometric, since each part moves isometrically and the prescribed joins agree on open sets.

For vertical translation one may instead vary the first pair alone. Its positive output displacement per unit $\tau$ has a fixed lower bound. The range $v_*$ in the statement can be taken inside $\mathcal V$.

## 4. Fixed material regions and the one remaining disk

The positions $c$ in (3) need not converge to a particular value as $\epsilon$ changes. Here is a fixed labeling that also fixes the topology of the free region. Use the template with $c=1/2$ as material reference. Near each of the first three centers make the horizontal coordinate change
$$
         (z_1,z_2)\longmapsto
             (z_1+\zeta(z_1-S)\gamma(z_2),z_2)
$$
where $\gamma=1/2-c$ near the first row, $c-1/2$ near the second row, $|\gamma|\le 1/2$, and $\gamma=0$ for $|z_2|\ge1$. Use a smooth $\zeta$ equal to one for arguments of magnitude at most $1.15$, zero from $2.35$, with $|\zeta'|<1.6$. It can be obtained by smoothing a linear ramp with slightly shorter transition. The changes have disjoint supports and horizontal derivative greater than $.20$. They move the actual strip rectangles and their immediate straight collars to (3), retaining fixed positive footprint and overlap widths. One may take all the rigid routes to be the transported routes of the $c=1/2$ template. They still have uniformly separated nonadjacent parts and bounded cutoff derivatives since these diffeomorphisms and their inverses have uniform smooth bounds. In estimates using planar coordinates we use the transported coordinates. Pulling back by this **pose-independent** identification gives one fixed material domain, including on the free part. The parameter $l$ gives a fixed strip domain as well.

Take the boundary of a solid circular cylinder of radius $2.8$ and height $.5$ enlarged by a ball of radius $1.04$. The solid before rounding is convex, so the distance level has normal radius at least $1.04$. Its diameter is
$$
                    \sqrt{5.6^2+.5^2}+2.08<7.703 .
$$
Smooth the two tangent joins at each side with arbitrarily small first-jet change and a strict normal-radius margin greater than one. For example convolve signed distance on a small tube and take the zero level. The Lipschitz normal gives the curvature margin from the bound $1/(1.04-o(1))$ on the Hessian on the shrinking convolution neighborhoods. Separated pairs retain the strict normal-ball inequalities at any fixed intermediate radius. Close pairs use the resulting small-slope graph charts and the principal curvature margin, as in Section 4 of the [long bend](R940-a-long-bend-with-one-whole-stationary-side-and-only-two-unpaid-disks.md). Preserve the exact top and bottom planes through radius $2.6$. This also follows directly by locality of convolution. The smoothed surface can be kept between those planes: signed distance to the boundary of a convex body, negative inside, is the supremum of its outward unit supporting affine functions and is convex. A centered convolution therefore moves its zero level inward. The distance between the two planes is $T=2.58$.

Use the top plane within radius $2.2$ for the assembly. After the fixed scale change of Section 3 the six stations and their interconnections lie in $|z_1^{\rm phys}|<1.25,\ |z_2^{\rm phys}|<.10$. The entry is connected to the stationary outside by a straight ribbon from the left side of this plane disk. Continue the last exit by a rigid ribbon to a circular plate of radius $.20$ centered at horizontal position $(1.58,0)$. The small change of row into this plate fits easily in the intervening gap, since the last outlet has horizontal coordinate $13/12$. These added connections can be made with end overlaps and with open buffers beyond the final claimed material region. Use the exact top plane for the initial plate. The outlet rigid map then realizes the prescribed pose there.

For later control of the initial width, put the assembly in a shallow planar depression. Lower the strip and all its open buffers by a small fixed $h_0>0$ in the initial top face. Extend this as a smooth nonpositive graph change, constant on a neighborhood of the six stations and connecting ribbons, returning to zero before the outside and the circular plate. This is a common change of origin for the assembled pieces in Section 3. Put the entry and exit changes of level in their respective rigid ribbons. Use a fixed smooth cutoff of the difference of each end collar from the lowered plane to give these ribbons their initial shapes, with these cutoff transitions entirely in the lowered region. This keeps the initial top everywhere at or below its old height if $\eta$ and then $\epsilon$ are sufficiently small compared with $h_0$.

Topologically, adjoining this one ribbon and its terminal plate to the stationary exterior leaves one disk on the sphere. In the original planar disk the plate makes a single hole, and the embedded ribbon is a crosscut of positive width from the hole to the exterior boundary. All turns, attachment corners and changes of width may be rounded inside the open buffers. We use the complement of a slightly narrowed hard assignment so its closure has an open exact neighborhood. One may keep the stated circular plate by taking a slightly larger terminal pad at the outset. This gives the fixed $U$ of the statement. The material change above has support strictly inside the top disk and away from the terminal plate.

## 5. The free extension and regularity at the seams

We specify how to continue the immersion through the free part. Start with the previous smooth sphere with the shallow depression. Extend the exact maps from the ribbon, rigid connectors and pad to slightly wider open sets, as allowed in their construction. On such sets multiply their differences from the background by smooth cutoffs, equal to one through a neighborhood of all the hard labels and zero outside the buffers. On overlaps where the prescribed maps coincide use a common cutoff. This gives a closed embedded sphere provided the changes are sufficiently small in two derivatives. On the fixed windows the bounds are $O(\eta+d+\epsilon)$ in the physical plane coordinates, including cutoffs and all rigid motions. Constants here include the fixed reciprocal scale, the fixed widths of the buffers and the finite number of connectors. The estimates are uniform in the adjustment of $c$.

Here is one refinement of the cutoffs to ensure that the area density is $C^2$ even in the free part. On each of the two end seams of a strip use the smooth continuation $W$ of its rigid side through that seam, in the current pose. In a small seam rectangle first blend the moving strip $F$ into $W$ at the lateral sides by
$$
                          W+\chi(x)(F-W)
$$
with $\chi=1$ on the whole hard width, and zero before the lateral end of that rectangle. Use a wider buffer to cut $W$ itself back to the background, disjoint from the support of $\chi$ near the seam. This preserves the same smallness bounds. Away from the two seams all interpolations are smooth and may be joined by partitions inside the buffers.

To check differentiability, the strip and its rigid side have matching derivatives through order two on the seam. At the planar lip $s=0$ the strip with $\ell=4$ has second form vanishing with its first derivatives. Indeed the bounds (7), (8), (12) of the strip proof, with one further Cauchy estimate on a smaller complex neighborhood in the logarithmic variable, give at most one inverse power of $t$ on taking a $t$ derivative of the bounds (12) there. Here $t$ is that proof's coordinate, $t=0$ at the lip. Thus at the lip the third derivatives match too, using the frame equations. At $s=s_1$ the two sides are smooth up to the seam separately. The metric has matching derivatives through order two since the value and first derivative of $b$ match, in the notation of the strip proof. Any jump of a third derivative of $F$ is normal to the common tangent plane: differentiate the Gauss formula once, using the matching first derivatives of the Christoffel symbols and the matching second forms. Equivalently the only possibly different third derivative is the one purely across the seam, and its inner products with the tangent vectors are fixed by the common metric derivatives. In the blended map the jump is multiplied by $\chi$, with the same tangent plane there. In the second derivatives of the area density, third derivatives of the map occur only through their projections on that plane. This gives the claimed $C^2$ density, with continuity in that norm along each motion at fixed $\epsilon$. No uniform bound on high derivatives as $\epsilon$ tends to zero is needed.

For fixed small $h_0$ and sufficiently small $\eta,d,\epsilon$, the closed maps are arbitrarily small two-derivative perturbations of the rounded carrier, in the transported charts. More precisely one chooses $h_0$ first for the strict geometric margins, then takes $\eta,d,\epsilon$ small. The strict two-sided normal margin and embeddedness persist by the close-pair and separated-pair estimates of Section 4. All these estimates hold simultaneously on the whole small parameter ball and in particular at the poses selected by the local inverse.

## 6. Integral corrections and the two displacements

If fixed area form, volume and integrated mean curvature are desired, put a small fixed nonpositive smooth indentation inside the free disk, for instance in a disk of radius $.20$ about $(0,1.3)$ on the top plane. Keep this disk away from all buffers. It can be given three independent normal-variation columns. Use one flat subdisk, one patch nonzero in just one principal curvature, and one patch with nonzero Gaussian curvature. For instance insert small negative quadratic graphs on two disjoint interior subdisks with one and two nonzero Hessian eigenvalues at their respective centers, using nonpositive cutoffs and a flat region outside. The variation columns for area, volume and integrated mean curvature are localized integrals of $(2H_{\rm mean},1,K)$ with the usual parallel-surface convention. Sufficiently small fixed smooth supports about the three points give independence. Choose this indentation small for the geometric margins and before the final choice of the pose range.

The discrepancies from the initial values tend uniformly to zero as the parameter ball and $\epsilon$ shrink, by the two-derivative estimates. For the initial placements and all motions the chosen correction patches are unchanged before correction. Hence the implicit function theorem restores the three integrals by arbitrarily small normal variations with a common radius of solvability. They vanish initially. The fixed material area form now follows by relative area registration in $U$. In detail, the time-dependent difference of area forms is a $C^2$ density supported in a compact subset of this disk with zero integral. A compactly supported primitive is obtained in a disk chart by rectangular integration, subtracting the product of a fixed unit-integral bump in the first variable and the integral of the density in that variable before integrating the first part. The remaining product integrates compactly in the second variable since its total integral vanishes. One may take a chart onto the plane and a large rectangle there. Contract the negative primitive with the straight interpolation of the two area forms to define the correcting velocity, and integrate from zero to one in that auxiliary parameter. This gives a $C^2$ diffeomorphism fixed near all hard labels, continuous in the pose for fixed $\epsilon$. Registration leaves the images, normal radii and integral corrections unchanged.

Finally take the positive vertical translation by $v$, decreasing its fixed upper bound $v_*$ to at most $.1$ if necessary. The center of the terminal plate and the fixed bottom point directly under it have initial distance $T$ and new distance $T+v$. This gives $\delta_{\rm mat}\ge v/2$. The minimum width of the initial image is exactly $T$: it is inside the two planes, and the two unchanged parallel circles of radius $2.4$ alone give width at least $T\cos\phi+4.8\sin\phi\ge T$ at angle $0\le\phi\le\pi/2$ to the vertical, allowing reversal of the direction. In the new image these same circles give a bound greater than $T+.1$ for $.4\le\phi\le\pi/2$. For smaller angles use the translated plate center and the opposite support point of the bottom circle. They give width at least
$$
                  (T+v)\cos\phi+(2.4-1.58)\sin\phi\ge T+v
$$
since $(T+.1)\tan(.2)<.82$. The minimum width is invariant under all Euclidean motions and changes by at most twice the Hausdorff distance. This proves $\delta_{\rm E}\ge v/2$ and completes the construction.

The positive widths and pose neighborhood are fixed before taking $\epsilon$ small. The quantitative issue of covering a large enough fraction of the diameter and the metric of the single remaining disk are both open here.
