# A thick doubled disk with two positive moving belts and one complete flat equator

A single planar reflection suffices to double the construction of the [moving flat cylinder](R940-a-second-complete-moving-flat-cylinder-on-the-same-thick-sphere-as-the-positive-macroscopic-belt.md). The resulting true closed sphere has an equatorial flat cylinder of height $.054$, circumference $2\pi R+.023$, and two identical disks on opposite sides of the fixed mirror. Each disk contains an original positive-width [positive angular belt](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) with its exact material metric and a fixed flat polar disk. Throughout the movie the complete sphere has reach $>.303$, with $D_0<3.023$. Near the endpoint each positive belt gives marked displacement $>.325D_0$, the flat cylindrical equator by itself gives $>.314D_0$, and the unmarked displacement of the complete sphere can be positive at the same time.

This gives a concrete one-disk version of the remaining isometric filling problem. The required reflection test uses only a single-foot height inequality on that disk and its ordinary within-disk rolling balls. The common metric through the material of the whole disk remains to be found.

## The lower equatorial height

Retain $Y=P-rN$, $C=\operatorname{conv}Y_h$, $c=p/Q$, $w=\sqrt{1-c^2}$ and $.303<r<.3031$ from the previous construction. Its elementary length estimate sharpens to
$$
 \ell(C)-2\pi(R-r)\le\int_0^{2\pi}\left\{
      \frac{r p^2}{Q(1+w)}+\frac{r^2(w')^2}{2(R-rwQ)}
                                           \right\}\,d\theta <.02280.        \tag{1}
$$
For the matching lower bound use the actual center support at the point with normal azimuth $\psi$, namely $h_C(\psi)\ge h_P(\psi)-rw(\psi)$. Integrating the support and using $d\psi=Qd\theta$ yields
$$
 \ell(C)-2\pi(R-r)\ \ge\ r\int(1-w)Q\,d\theta
             \ge \tfrac12r p^2\int Q^{-1}\,d\theta
             \ge r\pi p^2>.0041729.
$$
Here the last step uses the mean-one angular speed. Put
$$
             \ell_* = 2\pi(R-r)+.023,\qquad a=(\ell_*-\ell(C))/(2\pi).
$$
Thus $.000031<a<.002997$. The section $D=C+a\overline B_{\mathbb R^2}$ has constant perimeter $\ell_*$.

For (1), the [angular and time calculation](../scripts/r940_price_the_circumference_of_an_equatorial_cylinder_between_two_reflected_positive_belts.js) uses 4096 closed angle intervals on each symmetric quarter and 512 closed $\tau$-intervals. On each box take the two bounds for $W=1/Q_*$ and its slope from the previously certified piecewise profile. With $D_W=\tau+(1-\tau)W$ one has $|c'|=p\tau |W'|/D_W^2$ and $|w'|=c|c'|/w$. The code upper-bounds each integrand using $R-rwQ\ge1.05894-.3031\,Q$, then sums its upper Riemann values. Over all boxes it gives $0.022788997122$ as an upper bound. The denominator bounds are checked in the code. Each integrand has an additive allowance $10^{-10}$ and the full positive sum has $10^{-8}$, covering the binary64 elementary operations and fewer than 4097 summands. Under the original analytic smoothing and two harmonic axis corrections, the angular derivatives converge almost everywhere off the finitely many breaks, and stay uniformly bounded. For each $\theta$ off those breaks the convergence is uniform in $\tau$, since the radial time interpolation is affine in the base speed and all denominators are uniformly positive. Dominated convergence applied to the supremum in $\tau$ gives (1) for a single fine analytic choice. The earlier foot and mark inequalities are strict for all sufficiently fine choices as well.

Use the horizontal mirror $z=h=.315$. Take the convex hull of the following sets and their reflections: the true inward centers of a sufficiently thin positive-width original belt, the lower disk of radius $.06$ at $z=-.01$, and the prism
$$
                            D\times[.285,.345].
$$
The prism is its own reflection. Each original inward center lies strictly below the mirror. Reflecting other original centers or the lower disk raises them, and every old exterior normal has strictly negative vertical component. Their reflections therefore preserve the original strict supporting inequalities. To support the new prism, start from each projected old center separately and raise it to $z\ge.285$. The support gain at every original normal is at least
$$
                 (.06621/3.26)(.285-.3031\cdot .06627/.149)>.00305,
$$
which pays $a<.002997$ and leaves strict slack. The prism's vertical supporting planes contain all old projections strictly inside. The original and the reflected positive belts are exposed on their true curved open patches. These facts persist on a small fixed positive width.

Smooth and restore the belts by the previous gauge construction, with gauge origin on the mirror axis in the plane $z=h$. In these centered coordinates the kernel averaging $F(U_\alpha x,z+v\cdot x)$ commutes with the mirror because $v$ and $-v$ have the same law. Do the planar perimeter correction before taking the hull and make the restoring cutoffs symmetric. The correction can be arbitrarily smaller than the positive lower bound for $a$. Keep the full cylinder $z\in[.288,.342]$ and a polar disk of radius $.05$ at each end. Offset by $r$. Both inner belts remain the literal physical source and its reflected copy, and the cylinder has exact product metric in the arclength-height chart. The common material registration on one half and its reflected counterpart agree across a true open product neighborhood of the mirror. The reflecting polar disks are horizontal at $z=-.01-r,\ 2h+.01+r$.

The earlier certified initial horizontal radius of the true centers was $<1.1602$. Together with the upper bound for $a$, this leaves an initial core of horizontal radius $<1.16335$ and vertical span $<.651$, including the small width and smoothing. Hence
$$
             D_0<\sqrt{(2\cdot1.16335)^2+.651^2}+.6062<3.023 .
$$
The sphere has reach at least $r$ as the exterior parallel of the smooth convex core. The two positive-belt marks still change their half-chord by more than $.983$, and the cylinder marks change theirs by more than $.95$, with the ordered parameterization and axial support comparisons in the previous proof. A local volume-separating perturbation of the smooth convex core can be made on two reflected spare patches, so it preserves the exact mirror and gives the simultaneous positive unmarked separation. An arbitrarily small saddle perturbation around each lower and upper polar face can also preserve the tube, fixed polar subdisks, mirror and all three exact annuli.

## A criterion on just one disk

Let a $C^2$ embedded disk lie in $z\le h$, with only its boundary in the plane. Suppose a collar of its boundary is a full vertical product $\Gamma\times[h-\eta,h]$, where $\Gamma$ is a smooth simple plane curve. Give it either continuous unit normal $N$. At a proposed tube radius $r_0$, it suffices that all its own ordered pairs satisfy
$$
         |q-(p\pm r_0 N_p)|\ge r_0,\qquad
                    p_z+r_0|N_{p,z}|\le h.
$$
Indeed, both ball centers are in the lower half-space. Reflecting any lower foot $q$ in the plane only increases its distance to each lower center. Reflexion deals with the upper centers as well. The doubled surface is consistently oriented and $C^2$ across its genuine cylinder. It is an embedded sphere. The ordered-pair inequalities imply reach at least $r_0$: if a point at distance $d<r_0$ had two distinct nearest feet, subtract its squared distances and use the appropriate signed ball inequality to obtain $1\le d/r_0$. Each exact or relatively accurate disk metric doubles to the same accuracy in its product collar.

The actual convex half-spheres above meet the one-foot height condition for $r_0=r$. In centered coordinates a mirror-symmetric convex boundary has exterior normal $N_z\le0$ on its lower half, by testing its support against the reflected point. A point of the outer parallel has inward center on the core at its nearest point; projection to the convex core takes the lower half-space into itself by reflection and uniqueness. Its other center goes farther down or stays level. A small saddle modification strictly below $h-r_0$ also preserves this height condition. Thus the reflected opposite half contributes no independently priced foot pairs once the disk itself has the required rolling balls. In addition to its single-disk metric, a replacement disk must keep the marked equator, the initial diameter and a witness to positive unmarked displacement of the doubled sphere.
