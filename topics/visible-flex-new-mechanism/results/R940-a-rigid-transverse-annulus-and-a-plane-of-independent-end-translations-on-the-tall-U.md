# A rigid transverse annulus and a two-dimensional set of cap translations on the tall U

**Proved.** Modify the [two-corridor U](./R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md). On a smooth closed sphere with
$$
       D_0<5.20,\qquad\inf_t{\rm reach}>.53,\qquad
       \delta_{\rm mat}\ge1.6125,\qquad\delta_{\rm E}>.11
$$
the exactly isometric region now includes the two full caps, both longitudinal corridors and a **fixed complete transverse annulus** connecting those corridors all the way around the middle. The two caps retain their orientations. With the annulus stationary the right cap undergoes precisely the translation
$$
                      (1.6125t,0,-1.6125t)
$$
and the left its mirror. The complement consists of four disks exchanged by two fixed perpendicular plane reflections. Thus there is only one quarter disk to fill, with one end fixed and the other moving by a prescribed translation. There is no relative rotation of these ends.

More generally the vector on the right can be changed by $(r,0,w)$ in a fixed sufficiently small open ball, reflected on the left. The same intrinsic metric on the prescribed part works over the entire family $(t,r,w)$, and the family is smooth. The area form on all labels, total signed mean curvature, volume and distance between the two poles are constant. The displayed displacement bounds concern the original straight translation path, retained in the family. The existing interiors of the four disks still incur metric error. No fixed-metric extension over them is inferred.

## A joint whose position is fixed for all the motions

Use the notation $B=1.10,\ b=.55,\ H=1.34,\ A=.045,\ F=3.225$ of the preceding construction. Take one extra fixed length $0<d<.002$, a horizontal portion of length $d+Ft$, legs of length $A+F(1-t)/2$, and quarter turns of radius $B$. Thus the axis length is $2A+F+\pi B+d$. Place the middle axis point at the origin and take the right half with arclength $u$ from this point, tangent $(\cos\theta,0,\sin\theta)$. Set
$$
    a=(d+Ft)/2,\qquad M=A+(F+d)/2+\pi B/2.
$$
The limiting turn rate is $B^{-1}$ on $(a,a+\pi B/2)$, zero elsewhere. The terminal axis point at $u=M$ is
$$
                 (a+B,0,B+A+F(1-t)/2).                               \tag{1}
$$
In particular the movement required of the cap is exactly linear.

Convolve the rate with a fixed smooth even nonnegative mollifier of radius less than $\min(d/16,.001)$. Add a small positive background by convex combination with a fixed smooth density of integral $\pi/2$, even near zero, positive through $M-.005$ and vanishing near $M$. Take the background constant positive near the origin. The smoothed rate still has integral $\pi/2$. Its germ in $0\le u\le d/4$ and its last $.04$ of length are now independent of $t$. This independence holds for the angle too, integrating from the nearer end, with the fixed total turn. In particular the short central curve is exactly stationary.

To prescribe the positions in (1) even after smoothing, add to the angle two terms $c_i\chi_i(u-a)$ with smooth bumps supported inside the circular part. Use nonnegative bumps of integral one near $B\pi/6$ and $B\pi/3$ respectively with disjoint supports. The differential of the two planar terminal coordinates at zero coefficients has columns
$$
           \int_0^M \chi_i(u-a)(-\sin\theta(u),\cos\theta(u))\,du.
$$
At the limiting shape this matrix has determinant as close to $1/2$ as desired by choosing the supports sufficiently small, uniformly in $t$. It remains uniformly invertible. The second differential with respect to the two coefficients is bounded by the integrals of products of the fixed bumps, independently of smoothing. Thus a uniform ball of small position changes is attainable, for instance by contraction after applying the inverse differential at zero. First choose the admissible coefficient bound small enough that the rate on the bump supports stays positive and below $.911$, using $1/B<.911$. Then make the errors of smoothing much smaller than the attained position radius. This realizes (1) plus $(r,0,w)$ for every sufficiently small such pair, by one smooth branch. All choices can be made arbitrarily close to the limiting family in position and tangent. Neither common end germ nor the total turn is changed. Reflect the axis in $x=0$. The rate is smooth across zero because the common central germ is even.

The result has nonnegative curvature, total turn $\pi$, a strictly positive common portion at the middle, two rigid terminal germs, and the same uniform convex offset bound as in the preceding U construction. In particular the axis endpoints are more than $2/.911$ apart after reducing the perturbation radius. The tiny new bar does not use up the initial diameter margin. In the limit the old axis is split at zero, the halves translated by $\pm d/2$, with a segment joining them. For diameter the segment can be replaced by its endpoints by convexity. Thus the previous bound on the initial diameter after transverse stretching becomes at most
$$
        \sqrt{(B+\sqrt{B^2+(A+F/2)^2}+d)^2+4H^2}+2b<5.193.
$$
All smoothing and splicing can be kept inside $5.20$. At the two material poles, which have equal height and which retain their relative coordinates in their own caps, the separation increases by exactly $F$ between $0$ and $1$ on the unperturbed translation path. This gives the marked bound after any rigid alignment. The last diameter is at least $2B+d+F$, so half the diameter difference exceeds $.11$ even without labels.

## Keeping the complete transverse annulus

Take the same smoothly capped circular section and transverse stretch $P$ as in the two-corridor proof. On this compact family the curvature bound $.911$, the end clearance and the two common terminal germs give its round tube and stretched reach estimates uniformly. The middle portion $|u|<d/4$ now carries the entire unmodified section, stationary in space. We explain why this remains true on a smaller interval after making the corridors exactly isometric.

Use $s$ from the left end and let $\alpha$ be the accumulated turn. On the middle portion $s,\alpha$ are the same in every pose, since the turn up to the middle is $\pi/2$. Thus both longitudinal coordinates $x=s-b_*\alpha$ and $z=s+b_*\alpha$ on the two corridors are also common there. The inner curvature $k=\kappa/(1-b_*\kappa)$ in the $x$ coordinate is a common positive function there. On the compact inner line from $.01$ to within $.01$ of the other end, use a smooth symmetric $j(x)>0$ no larger than all the $k$ in the family, **equal to them on the middle interval as well as near both ends**. This can be done on slightly shorter intervals with cutoffs into a common positive lower bound. Compactness here includes the closure of a smaller parameter ball. The longitudinal coordinates are diffeomorphic since $b_*\kappa<1$.

Prescribe the inner metric $dv^2+(1+(b_*-a(v))j(x))^2 dx^2$ and the same extrinsic Cauchy data as in the earlier proof. Here $a(v)$ denotes the transverse profile coordinate, not the turn station above. The hyperbolic flows exist on one uniform width by the strict inequalities and compact parameter set. On the central subinterval they agree exactly with the stationary original surface on a smaller two-sided neighborhood. Indeed the original surface there has the prescribed metric and data, so bounded propagation and uniqueness apply. Choose the entire inner cutoff support narrow enough that the interpolation with the old surface is stationary through an open central station interval. On the outside, the replacement by a plane-profile cylinder with $z$ as the longitudinal label is identical over all parameters near the middle. Its transverse cutoff changes the common shape there by the same amount in every pose. Thus this corridor too leaves the full middle section rigid. The labels from
$$
             s_{\rm new}-\widehat a(v)\alpha_{\rm new}(s_{\rm new})
                  =s_{\rm ref}-\widehat a(v)\alpha_{\rm ref}(s_{\rm ref})
$$
are unchanged in the central station interval and within the end collars. Here ref means $(0,0,0)$. They commute with the two reflections by total turn and the even choice across the horizontal profile. The Cauchy construction is likewise equivariant by uniqueness, using symmetric choices for the cutoffs and $j$.

## Closing the quantities on the four disks

The two splices just described are precisely of the order-two type estimated for the tall U. They have $O(v^2)$ position difference and $O(|v|)$ differential difference, use logarithmic cutoffs, keep the absolute curvature strictly below $1.85$ and retain the calibration $|d x|\le1$ used there. These conclusions apply on a uniform width because all the data are smooth on compact parameter sets, with $k$ bounded below on the inner working interval. The old local graph and separated-pair estimates give reach $>.53$. The length between the poles is the same at every parameter, now $2v_c+2M-\pi b_*$, by the calibration and its attaining inner arc.

Before the splices the integral formulas for area, volume and total mean curvature still use only the common length and total turn. Make the preliminary perturbation and the three correcting bumps of the tall U in the common near-terminal region $.03<s<.038$, copying each into all four reflected disks. In particular the prepared geometry is common up to rigid motion in each of their supports. The Jacobian in the three coefficients is four times the one-disk Jacobian, which is invertible by the noncollinearity of the three $(1,2\mathcal H,K)$ rows. The calibration slack there and the independence from the central interval are unchanged. The implicit function theorem restores the three integrals at the reference values after sufficiently narrow splices. The resulting embedded closed carriers vary smoothly and their changes near each support can be taken arbitrarily small. These interior corrections do not alter either cap collar, either corridor or the central band.

Trim the two longitudinal passages and the central transverse band slightly inside their fixed-metric regions. In each quarter the two passages are the opposite longitudinal sides of a rectangle in the material coordinates and the end collar and central band bound its two short sides. Hence there are four complementary disks, one in each reflected quadrant. Their area densities differ from the reference by compactly supported functions of integral zero on each disk by the total area and the two reflections. Apply the interior divergence construction of the two-corridor proof to just one rectangle, copying by both reflections. The resulting smooth area adjustment is the identity near the prescribed pieces. It gives the common area form globally. All uses of smallness concern fixed widths and fixed choices of the parameters of this construction, not a limit of collapsing corridors.

In particular any solution of the remaining positive-projection disk equation of the two-corridor proof in **one** of these rectangles, with the prescribed collar, can be copied into the three others with no new frame matching problem. The combined embedding and rolling bounds would still need to be checked. The translated end and stationary end make an additional necessary test possible, since paths to the central section now have fixed labels even at the top of the U.
