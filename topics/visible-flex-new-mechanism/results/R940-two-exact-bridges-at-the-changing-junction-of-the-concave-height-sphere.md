# Two exact bridges at the changing junction of the concave-height sphere

**Proved.** Use the moving two-turn wall and its pair of junction labels from the [concave-height sphere](./R940-a-concave-height-profile-gives-a-thick-two-turn-sphere-and-removes-the-shortcut-at-the-changing-junction.md), allowing arbitrarily small changes in the plane positions and directions to give straight seats. At both heights $Z=\pm.05$ we can now attach **complete positive-width bridges** joining those labels. The length of each middle is
$$
                 L=\pi+7.36=10.50159265\ldots
$$
and the end separation changes from arbitrarily close to $2$ to above $4.4$. Each bridge and the complete waist annulus together have one exact metric at all poses. On their union, for every distinct pair in either order,
$$
             |X(p)+\lambda N(p)-X(q)+\lambda N(q)|>2\lambda ,
                         \qquad \lambda=.995 .                            \tag{1}
$$
The inward unit normals are used here. The two bridges divide the upper and lower free disks into four. There is a continuous family of closed $C^2$ embedded spheres containing these exact pieces with
$$
       D_0<9.786,\qquad \delta_{\rm mat}>3.2117>.328 D_0,\qquad
                        \delta_{\rm E}>1.50 .
$$
The closed realizations have reach above $.99$ on an initial interval of positive length. The entire time interval has (1) on the prescribed pieces. A full-time thick filling of these four disks, with a common metric there too, remains open.

## A moving frame between the true labels

Write $A,C$ for the horizontal coordinates of the neutral and opposite marks at $s=2.1281,\ell=5.7581$, respectively, before any seat changes. Write $n_A$ and $n_C$ for the left normals of the underlying neutral path at their two generating stations. The inward normals on the walls are $n_A,-n_C$. As in the finite computation of the concave-height proof, put
$$
 h=(\pi-1.45)t,\qquad R=3.025\pi/(\pi-h),\qquad
       r=R-2,\qquad w=2h/r .
$$
Here $r\ge1.025$, $0\le w\le1$, and in the tangent and left normal frame at $A$,
$$
              C-A=(r\sin w,R-r\cos w)=d e,\qquad 2\le d<4.449
$$
with $e$ the unit chord direction. In particular $d>4.4$ at $t=1$, by inserting $h=\pi-1.45$. The angles from $e$ to $n_A,n_C$ in order are
$$
             0\le\alpha\le\beta=\alpha+w<1.52 ,
$$
since $\alpha\le\pi/2$ and $\cos\beta=(R\cos w-r)/d>.051$ by the same computation. These angles are for the left normals, before reversing the second one to obtain the actual inward normal.

Use the upper crossing first. From height $.05$ at both feet rise vertically a distance
$$
                      v=3.68-(d-2)/2>2.4555 .
$$
Connect the upper ends with two radius-one quarter circles in the vertical plane of $e$, concave toward the inside, and a horizontal segment of length $d-2$ between them. This has the required length even in the first pose with zero horizontal segment. Give each quarter its inward normal and the top segment the downward normal. On the vertical leads turn the normals from $n_A,-n_C$ to $e,-e$, respectively, by a uniform horizontal rotation between heights $.83$ and $v-.01$ above the feet. The angular speed is bounded by
$$
                     1.52/(2.4555-.84)<.942=\Omega .
$$
Along the whole curve going from $A$ to $C$ let $E$ be the oriented tangent and $T=E\times N$. In particular $T$ points along the decreasing clock of each wall at its seat. With differentiation in curve arclength the frame satisfies
$$
       E'=aN,\qquad T'=mN,\qquad N'=-aE-mT,\qquad a\ge0,\quad
                            a^2+m^2\le1.
$$
Twist and positive curvature have disjoint supports at a fixed distance.

## Both signed balls

The single-bridge calculations in Section 2 of the [two-crossing construction](./R940-two-complete-isometric-transverse-crossings-of-the-moving-U-with-both-rolling-ball-signs.md) apply after scaling by $1/\lambda$. In detail the dimensionless quarter radius and inner radius are $1/\lambda>1$, $r/\lambda>1$, and the angular speed obeys $\lambda\Omega<1$, $\lambda\Omega^2<1$. Thus the comparison on one lead uses squared distance $4\lambda^2+(\Delta z)^2-\lambda^2|\Delta N|^2$, and the ordinary planar offset suffices on the two turns and their common horizontal segment. From a lead to its own quarter the squared distance increases from its value at the start of that quarter. To the horizontal segment the less immediate order has squared distance at least
$$
                 (1+\lambda)^2+(1-\lambda\Omega^2)(v-u)^2
$$
where $u$ is the height above the foot on the lead. For comparisons to the other quarter and between the two leads, letting $e_\theta$ make angle $\theta$ with $e$, the required inequality is
$$
 \begin{aligned}
     |d e+\lambda e_\theta|^2
       &\ge d^2+\lambda^2+2\lambda(R\cos w-r)\\
       &=(2+\lambda)^2+(1-\lambda/r)(d^2-4)\qquad (|\theta|\le\beta).
 \end{aligned}
$$
Here one can subtract $\lambda$ for the two-lead comparison, still giving $2>2\lambda$. For a lead exterior center against the other quarter's inward center one subtracts at most one for the translation to the circle center. The displacement on the remaining quarter of radius $1-\lambda$ has nonnegative contributions in both the separating horizontal and vertical directions. For the other order the quarter radius is $1+\lambda$, and the horizontal gap before its contribution is at least $d-1-\lambda>0$. This verifies (1) on the piecewise middle path.

The entire old vertical annulus has (1) by reduction from radius one on the unit outline of the spine. Equality after radius reduction would force collinearity with both displacements and a coincident surface point. For the comparison of the crossing with this annulus, the first $.83$ on either lead adds vertical separation to the original horizontal center test. For $.83\le u\le2\lambda$ the horizontal center can have moved by at most $\lambda\Omega(u-.83)$ from this comparison. The resulting distance is at least
$$
        \sqrt{(2\lambda-\lambda\Omega(u-.83))^2+u^2}
                \ge\frac{2\lambda+.83\lambda\Omega}
                          {\sqrt{1+\lambda^2\Omega^2}}>2.019 .
$$
Above $2\lambda$ on a lead use the height. On the entire central curved and horizontal part the minimum center height above the feet is at least $v$, which also suffices. Reflect the upper path in $z=0$ to obtain the lower one. All signed centers of the upper path have positive height. Reflection of one member of any pair therefore strictly increases their distance, including at coincident stations.

## Exact positive widths and matching

We detail the application of Sections 3 and 4 of the two-crossing construction. First smooth the curvature boxes symmetrically, changing their common radius near one while keeping the horizontal straight length between them equal to $d-2$ before convolution. Keep total length $L$ by equal changes of the vertical lengths. The unsmoothed horizontal displacement has radius derivative two, and the derivatives after convolution converge to it uniformly, including at $d=2$, by the ramp derivative estimate there. Symmetry gives equal end heights. Thus a continuous small radius change restores the exact displacement, with curvature strictly below $1/\lambda$. Use smoothing small enough also for the twist rates to keep their integrals and remain separated from the turns by at least $.004$, keeping the first $.75$ entirely straight and untwisted. Compactness gives the strict comparisons on separated stations, and on intervals shorter than $.003$ the single-lead estimate or planar monotone turn test of that proof applies.

Detach the first $.70$ of each lead for vertical extensions of the wall. Apply the [geodesic strip construction with opposite signs](./R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md) to the remaining length $L-1.40$ with bound $1/\lambda$. It gives positive width, a single metric and flat end seats. The longitudinal geodesic and its entire frame can approximate the given ones uniformly. The endpoint map there permits small changes of both end poses after the choices of the strict control bounds. Its six variations supported on open curved portions span all six directions at each pose, with a continuous uniformly bounded right inverse over this compact parameter interval.

Use the original planar outline in its own arclength, of constant total length. Smooth its periodic signed curvature by convolution and cut it to zero on small fixed intervals around the two labels. These changes are uniformly small in $L^1$, since the starting functions have uniformly bounded variation. There is room to restore both position and turning at exact total length, keeping absolute curvature strictly below $1/\lambda$. For example start the arclength clock at a fixed terminal and vary the curvature by three small bumps on an unchanged open terminal arc, away from the seats. For the first variation the three entries of a change concentrated at a station $p$ are unit angle and the two components of the vector from $p$ to the final position rotated by $\pi/2$. Three noncollinear stations give an invertible matrix, still invertible with slightly spread bumps. The terminal arc turns with unit absolute rate, below $1/\lambda$. The implicit correction is continuous and uniformly small, giving a smooth closed plane family with arbitrarily close positions and tangents at the same labels. Its product with $|z|\le .05$ has exactly the fixed arclength product metric. The planar reach is strictly above $\lambda$ by the strict curvature bound for short chords and uniform comparison with the old outline away from the diagonal.

Choose these seat changes within the allowed endpoint tolerance. Give their vertical extensions the new end positions and frames, and solve the endpoint equations for those data. The strip width can be reduced to lie inside the two flat seats. The ends then agree on actual open flat collars. The vertical extensions satisfy (1) with the annulus by the planar product test. The controlled part above them has a uniform margin from the annulus. Near an extension join both signed centers in the strip increase strictly in height going away from the seat, since the longitudinal tangent is arbitrarily near vertical there and the normal speed is bounded by some fixed constant below $1/\lambda$. This comparison holds first on the middle, then on a sufficiently small positive width. Moving any comparison center on the seat down the flat extension therefore only increases distances to that neighborhood. For comparisons with the rest of the crossing use compact separation. Reflection still gives strict comparisons across the two crossings.

These steps give (1) on slightly enlarged working pieces, with rounded corners inside the available flat collars. They are embedded, since at a double point two unit normals could give distance at most $2\lambda$. They vary continuously in $C^2$. Each band attaches orientably to two disjoint intervals of the same boundary component of the annulus, splitting that component into two. Thus the prescribed surface has genus zero and four boundary components.

## Closed carriers and the extent of the reach estimate

Use the **initial** distance-one level of the concave-height proof as reference, before smoothing. It is a $C^{1,1}$ sphere with reach at least one. At $t=0$ the old path on each face is exactly a vertical section capped by a unit semicircle. This follows from $d=2$, $\alpha=\beta=0$ and the plateau of the height profile at $\sigma=3.9431$. The normal along it is exactly the reference inward normal. In particular every signed center at distance $\lambda$ of the entire prescribed surface can be taken arbitrarily close to the corresponding signed offset of the reference. This uses uniform position and frame approximation on the middle, followed by a width reduction, and the $C^1$ approximation of the whole planar outline. The statement includes the extra donor collars, chosen sufficiently small.

Take tolerance $\eta=10^{-6}$ in the [two-offset extension](./R940-preserving-exact-surface-patches-in-a-closed-tube-by-adding-two-reference-offsets.md), first working at error below $\eta/2$. By continuity the tolerance holds on some closed time interval $[0,\tau]$ with $\tau>0$, relative to the same initial sphere. The resulting graph has reach at least
$$
              \lambda+\eta-\sqrt{4\lambda\eta+2\eta^2}>.993 .
$$
Relative smoothing and registration as in that proof give closed $C^2$ spheres through the prescribed pieces of reach above $.99$ on this interval, with initial Hausdorff distance below $2\eta$ from the reference. The initial diameter bound follows from the core estimate $D_0^{\rm ref}<7.785+2$.

Continue through the remaining time by the ambient displacement extension in Section 5 of the two-crossing construction. Namely on short intervals extend the displacement of the enlarged prescribed pieces by smooth cutoffs in transverse charts of the starting pieces, obtaining a $C^2$ displacement small in $C^1$. Adding it to identity transports the spheres by diffeomorphisms. Use finitely many such intervals, keeping the material maps on the prescribed pieces. The four complementary components are disks. The neutral point $s=1$ and the right cap mark from the height proof at $z=0$ remain in the prescribed annulus, with initial chord arbitrarily near $6.36763\ldots$ and final chord arbitrarily near $12.79115\ldots$. The change in chord and the diameter comparison give the two claimed lower bounds. This last transport carries no quantitative reach assertion for the free disks beyond the initial interval.
