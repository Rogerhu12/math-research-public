# R1204. A thick eccentric half-turn with two open grips, finite sub-ppm whole metric, and an unavoidable fixed-image twist

We give an explicit fixed input and continuous family of closed embedded surfaces on it. With $D$ the diameter of the initial *whole* surface, the all-phase signed reach is at least $1>.1D$, the two open gripping disks together have diameter greater than $3.40>.2D$, and the displacement of the entire image in the held frame is at least $3.20>.2D$. The initial and final surfaces are noncongruent, including reflections. All three material metric components taken together have uniform relative operator error below $6\cdot10^{-8}$. Both the total area and the entire distribution of the local principal curvatures, as well as enclosed volume, are the same at every phase. Each radially marked connection crosses a real nonflat annulus. All chords between its marked inner and outer rims at every phase are shorter than the original intrinsic distances. These conclusions are on one closed body.

This finite accuracy is **not** an approximation theorem for an exact flex on this input. An extreme but fixed geometric ratio is used. We prove an explicit lower bound of order $10^{-8}$ even for fully two-dimensional re-markings of the prescribed ring images with the prescribed two rim maps. The lower bound also applies if the incoming choice of angular lift changes by a whole turn. Exact repair at the required reach will have to change the outer material trace or the actual initial radial reserve; changing just the spatial interior with both traces held fixed is impossible, as shown in Section 5. In particular the construction is an intermediate result under the fifth completion criterion. The material reference is exactly the first form of the initial embedding, including both radial profiles and the non-axisymmetric marker; it does not change when measuring the error.

## 1. A rounded body, two marked rings and an independently rotating graph

Let $a=3.20$, $R=1.10$, $e=.003$, and let the vertical side of a body of revolution be the cylinder of radius $a$, $|z|\le .60$. Connect each end to a plane perpendicular to the axis by the same outwardly convex round, and fill the two end disks. In upward direction at the top, the true meridian velocity is $(-\sin\psi,\cos\psi)$ and
$$
 \psi(0)=0,\qquad \psi'(s)=Q(s/e)Q((d-s)/e)/R,\qquad
 d=\pi R/2+e,\qquad
 Q(v)=10v^3-15v^4+6v^5
$$
on $0\le v\le1$ with $Q=0,1$ on the exterior half lines. At the bottom reflect the construction in $z=0$. Since the integrated easing loss in true arclength is exactly $e$, $\psi(d)=\pi/2$. Both joins have genuine matching material two-jets in regular coordinates. The measure $dE=ds-R\,d\psi$ has mass $e$ and is nonnegative. The disk radii $b$ and positive face height $Z$ therefore satisfy
$$
 2.097\le b\le 2.10,\qquad 1.70\le Z\le1.703.
$$
The formulas are $b=a-R-\int\sin\psi\,dE$ and $Z=.60+R+\int\cos\psi\,dE$. Thus both planar circles of radius $.30$ about the eccentric line with horizontal coordinate $A=(1.60,0)$ fit strictly inside the corresponding end faces.

Write $w=.30$, $L=10^8$ and $h=w\exp(-L)>0$. The closed two-component grip consists of $|u-A|\le h$ on both faces, where $u=(x,y)$ is horizontal material position. Both components have nonempty two-dimensional interior. The distance between their two centers is exactly $2Z\ge3.40$. In particular the diameter condition is an actual size of the union, and says nothing about a single component having large area. Physical exponents at the inner edge are beyond the range of binary64. The expressions below and the reconstruction use logarithmic coordinates there; rounding $h$ to zero would destroy the stipulated grip.

On *both* inner-to-outer connection annuli $h\le r=|u-A|\le w$, put an outward radial graph of height
$$
 g(r)=10^{-6}\bigl(1-[(r-.15)/.05]^2\bigr)_+^4,
 \qquad E(r)=1+g'(r)^2 .
$$
This formula is zero for $r\le .10$ or $r\ge .20$. The bottom face uses the negative of the height. Each ring has true original metric $E(r)dr^2+r^2d\theta^2$. The derivatives satisfy $|g'|\le.00016$, $\max(|g''|,|g'|/r)<.023$ (differentiate the polynomial; its unscaled second derivative has absolute value at most $56$). There are positive and negative values of $g'g''$ as one goes from an endpoint of its support to the peak, so this annulus contains both signs of Gaussian curvature. The radial material surplus between the two rims is more than $1.9\cdot10^{-11}$: on $[.10,.20]$ its length is at least $2\sqrt{.05^2+10^{-12}}$, by the actual middle point. In particular this surplus exceeds $2h$. Any path in the whole original sphere joining the inside rim to the outside rim must first cross every radius in this embedded ring. The length before its first crossing of the outer circle is at least $\int_h^w\sqrt{E(r)}dr$, by radial projection of the subpath after its last visit to the inner circle before crossing. At any phase the two boundary circles are coplanar, concentric of radii $h,w$, so every one of the corresponding Euclidean chords has length at most $h+w$. This proves the stated necessary inequalities for *all* their marked pairs at once, with genuine strict margin. It does not assert equality of the interior marked metrics.

There is a second graph patch on the top alone. In the coordinates of the body before its global rotation its fixed center is $C=(-.90,0)$ and its disk radius is $d_m=.40$. It is disjoint from the two log-ring patches. For $v=(u-C)/d_m$ define
$$
 B(v)=5\cdot10^{-6}(1-|v|^2)_+^4(1+v_1/2).
$$
Its current height is $B(U_{-\alpha}v)$ with $\alpha=\pi t^2/2$ and $U_\sigma$ the planar rotation of angle $\sigma$. The physical image of this patch is a rotated copy of the initial graph, exactly equal to the background plane on its boundary to order two. Its image, not its material labels, undergoes that copy. For $|v|\le1$, elementary differentiation gives $|\nabla_u B|\le(5\cdot10^{-6}/.40)(8\cdot1.5+.5)<.000157$. The planar Hessian has operator norm at most $(5\cdot10^{-6}/.40^2)[1.5(8+48)+8]<.003$. Extend by zero outside its disk. All patches are $C^3$ in Cartesian coordinates; only $C^2$ is needed here.

## 2. The complete material map and its three metric rows

Let $\tau=\pi t^2$. Rotate the entire rounded side, its own cap rims, both flat faces and all their graph patches, as a body, about the actual vertical line over $A$ by $\tau$. On the high and low eccentric connection circles use the following material rule in world coordinates (there is no second rotation to apply):
$$
 \begin{split}
 x(r)&=\log(r/h)+\int_h^r\frac{\sqrt{E(v)}-1}{v}\,dv,\qquad X=x(w),\\
 \phi_t(r)&=\tau Q(x(r)/X),\\
 F_t(r,\theta)&=(A+r\,U_{\theta+\phi_t(r)}(1,0),\ \pm[Z+g(r)]) .
 \end{split}                                                        \tag{1}
$$
For $r\le h$ use the original point without rotating it. At $r=w$ (1) has precisely the value, first and second derivatives of the rotated plane on an open extension: $Q$ equals one with two vanishing derivatives at one. The inner seam has the corresponding two derivatives of the identity. In fact both caps consist of increasing-radius concentric circles at their prescribed heights on the relevant material disk. The overlay leaves their graph images unchanged as sets under these re-markings. Every map is one-to-one and the family is continuous in the *strong* material $C^2$ topology through $t=0$: $h$ is a strictly positive fixed constant, so even a large $1/h$ coefficient is finite and independent of phase. All untwisted outer cap points, including the second marker patch, get the body rotation just once. The material graph patch at $C$ uses its original horizontal $u$ before this rotation, with its stated current height.

In the original orthonormal radial/angular coordinates $(\sqrt E\,dr,r\,d\theta)$ the relative metric on (1) is exactly
$$
 \begin{pmatrix}1+k^2&k\\ k&1\end{pmatrix},
 \qquad k=\tau Q'(x/X)/X,\qquad X\ge L .
$$
In particular the area form is exactly original on each entire such ring. The operator norm of its difference from the identity is at most $|k|+k^2$. Since $\sup Q'=15/8$, the true all-phase error is below $5.90\cdot10^{-8}$. On the second graph the two Cartesian forms before and after are $I+\nabla B_0\otimes\nabla B_0$ and $I+\nabla B_t\otimes\nabla B_t$. Because the forms added to $I$ are positive semidefinite with norm at most $.000157^2$, their difference in absolute quadratic form norm is at most $.000157^2<2.47\cdot10^{-8}$, also relatively to the original form. Every other point is congruent to its original two-jet. This proves the claimed whole two-dimensional uniform estimate, in both rings, both disks, the marker, both rounds, all axes and material joints.

Although the marker has a small local metric error in this marking, the maps of its *image* through all phases are actual rotations on a compact disk adjoining the unmodified plane. Thus its total graph area and signed volume contribution are unchanged exactly. The two eccentric rings likewise have the same graph image in coordinates undoing the global rotation. All other pieces are rigid. This proves equality of full area, volume and the area distributions of local principal curvatures (ordered or symmetric, with consistent outward normal) for every phase. No catalogue of sampled invariants is used.

## 3. The all-phase normal tube belongs to these physical surfaces

First undo the global rigid rotation. On each rounded side use its true meridian arclength $s$, and write $(r',z')=(\sin\beta,\cos\beta)$ in the upward direction. On the vertical cylinder $\beta=0$ and on the open rounds $|\beta'|\le1/R$, $\cos\beta>0$. Offset radius and height are
$$
                 r_\ell=r+\ell\cos\beta,\qquad z_\ell=z-\ell\sin\beta.
$$
At every $|\ell|\le1$, $z_\ell'=(1-\ell\beta')\cos\beta>0$ in the open side; distinct parallels at a common interior height are ordered by $\partial_\ell r_\ell|_{z_\ell}=1/\cos\beta$. The admissible height intervals expand by inclusion as $\ell$ increases. Moreover every signed-offset side point is outside the common vertical cylinder of radius $b$, except its actual cap seam. Indeed on either round $r-b=\int_s^d\sin\psi\,du\ge R\cos\psi$ in the unsigned outward-to-plane turn coordinate, since $du\ge R\,d\psi$. Therefore $r_\ell\ge b+(R-1)\cos\psi>b$ in its interior. On the straight side $r_\ell\ge a-1=2.20>b$. The signed offset remains regular at the seam (there one uses material radius).

Every marked top or bottom image is a graph over the entire disk of radius $b$ of a function $z=\pm Z+f(u)$ supported away from its rim. The gradients and Hessians of the two disjoint additions give $\|\nabla f\|<.001$, $\|\nabla^2 f\|<.023$. At every fixed signed offset $|\ell|\le1$ the planar projection of its graph is
$$
    u\longmapsto u\mp\ell\,\frac{\nabla f(u)}{\sqrt{1+|\nabla f(u)|^2}} .
$$
The perturbation of the identity has Lipschitz constant below $.023$. Extending the height perturbations by zero outside the disk gives a global bi-Lipschitz diffeomorphism, since the inverse is the unique solution of a contraction equation for each prescribed projected point. The projection consequently maps the disk onto that same disk, fixing its outer collar. At a fixed projected point the upper height is strictly increasing as a function of $\ell$ and the lower height strictly decreasing. In fact its signed derivative is $\pm\sqrt{1+|\nabla f|^2}$, obtained by dotting the derivative along the fixed-projection normal flow with the unit normal. Each such derivative is evaluated at its own graph preimage. The two full cap tubes are disjoint in their interiors even at opposite choices of offsets, since $2Z-2-2\sup|f|>1.39$. The entire signed side stays strictly outside both graph footprints except at the common genuine seams. Thus the signed normal parametrization on the full shell, including mixed material directions at every seam, is embedded and regular for $|\ell|<1$. A nearest point within that distance has a normal segment, whose foot is unique. The stated reach follows for the whole time interval, independently of the material polar-coordinate conditioning in (1).

Every initial point has horizontal radius at most $a=3.20$ and height in $[-1.703-.000008,1.703+.000008]$. Hence $D<\sqrt{6.40^2+3.407^2}<7.26$. At $\tau=\pi$ the axisymmetric base body has translated in $x$ by $2A_x=3.20$. The two graphs remain strictly within their cap footprints. Since the straight side has radius $a$ on a nonempty open height interval, the extreme $x$ support of the actual images changes by exactly $3.20$. The difference of directional supports is a lower bound on the true Hausdorff distance of the compact images. It gives $\delta_{\rm hold}/D>3.20/7.26>.44$.

To check the rigid-motion quotient, undo the terminal body rotation and compare both images in the coordinates of the original base. Their only planes containing an open patch are the two horizontal cap planes. A nonhorizontal plane cannot contain an open rotational side (its intersection with a horizontal plane is a line, whereas the horizontal section is circular), and a nonconstant graph polynomial on an open part of either bump is not affine on any open set. For the radial bump this last assertion also follows from its concentric nonstraight level arcs, together with its nonconstant radial derivative. The outermost planar components in these two planes have complement holes with distinguishable geometry. The upper has the concentric radial bump about $A$ and the full marker bump footprint of radius $.40$ about $C$; the lower has only the radial bump. Thus a congruence would preserve the two planes individually, their maximal exterior boundary circles and their centers, as well as $C$ and $A$ on the top. The induced map in that plane can only be the identity or reflection across the $x$ axis, since $A$ and $C$ are distinct on that axis. Initially $B$ is asymmetric between $v_1>0$ and $v_1<0$, whereas the final marker after undoing the body rotation is symmetric between those two half disks (its linear factor is now $1+v_2/2$). Neither candidate planar isometry can match the two heights. Since a sequence of rigid congruences approaching zero Hausdorff distance has bounded translations and a convergent orthogonal-part subsequence, the quotient distance is strictly positive. This proof concerns actual shape, independently of the grip marking. No large lower estimate for the quotient distance is claimed.

## 4. The finite floor for arbitrary two-coordinate re-markings of these ring images

Each physical eccentric ring is intrinsically rotational about $A$. The coordinate $y=x(r)$ of (1) puts its metric in the form $r(y)^2(dy^2+d\theta^2)$, with $0\le y\le X$. This is the *same* conformal cylinder at both endpoints, since the actual image of this ring agrees as a set and in metric. Suppose any diffeomorphism of this material ring into its prescribed terminal image, or any full-shell diffeomorphism onto the prescribed terminal image, respects the specified inner and outer rim maps. In the latter case the unique component bounded by those two rims is precisely the marked annulus. Allow the entire interior to move in both coordinates. Lift the annulus map to $P=(Y,V)$ on $[0,X]\times\mathbb R$; $Y$ is periodic and $V-\theta$ is periodic. Its boundary traces, after one common integral lift, are
$$
 (Y,V)(0,\theta)=(0,\theta),\qquad
 (Y,V)(X,\theta)=(X,\theta+\pi+2\pi n)
$$
for some integer $n$. The degree is positive because each boundary circle is oriented and marked pointwise as specified. Integrated over a flat fundamental rectangle of area $2\pi X$, its average derivative matrix is
$$
     \overline{DP}=\begin{pmatrix}1&0\\ k_*&1\end{pmatrix},
     \qquad k_*=(\pi+2\pi n)/X .
$$
This follows by integration first in the direction differentiated. The integral of $\det DP$ is exactly $2\pi X$ by change of variables on the flat cylinder; it is not a weighted area assertion for the material metric. At a point with ratio of singular values bounded by $K\ge1$, the planar Frobenius norm obeys $|DP|_F^2\le(K+K^{-1})\det DP$. The ratio of singular values is unchanged by the two positive conformal factors, so the same $K$ is the dilatation of the physical map in its specified metrics. Convexity of the squared Frobenius norm gives
$$
 K+K^{-1}\ \ge\ |\overline{DP}|_F^2=2+k_*^2 .
$$
A uniform relative metric error $\epsilon<1$ implies $K\le\sqrt{(1+\epsilon)/(1-\epsilon)}$. Therefore, with $v=\pi/X$,
$$
 \epsilon\ \ge\ \frac{v\sqrt{1+v^2/4}}{1+v^2/2}\ >\ 3.0\cdot10^{-8}.    \tag{2}
$$
For the numerical inequality, $L\le X<L+1$ follows directly from $|g'|\le.00016$ and the support $.10\le r\le.20$ of the extra integrand. The formula is increasing in $|k_*|$, and $|k_*|\ge v$ for every $n$. Thus (2) is independent of any shear-only ansatz and of the angular winding lift. The linear shear of the conformal cylinder attains the extremal dilatation for fixed boundary values; smooth tapering to the two complete open collars as in (1) pays the indicated finite factor. An accurate Cartesian chart or a denser angular mesh cannot remove this fixed geometric cost on the prescribed image and marking.

The lower bound (2) is compatible with the strict all-pair rim chord inequalities. They describe different properties: the intrinsic area-and-dilatation calculation uses the full two-dimensional marked annulus, not just endpoint distances. The same lower bound need not hold if the actual ring moves out of this prescribed image while preserving the marked traces, or if its outer trace is free. A global optimizer permitting those changes could change the conformal modulus of the image or its boundary correspondence; no exact deformation achieving that change is established here.

## 5. A short marked geodesic constrains even a different spatial filling

There is a second constraint independent of conformal re-marking. Fix a material azimuth $\theta$ in either eccentric ring and start the outward radial geodesic at its inner rim. In the original metric $E(r)dr^2+r^2d\theta^2$ the curves of constant $\theta$, parametrized by $d\lambda=\sqrt{E(r)}dr$, are unit-speed geodesics. This follows either directly from the cyclic coordinate and zero angular momentum or from the standard coordinate geodesic equations. Their true length to the outer circle is $\ell_0=\int_h^w\sqrt{E(r)}dr<.301$. The original embedding is exactly planar near the inner rim, and fixing the full tiny disk pointwise in a $C^2$ realization fixes the starting spatial point and its two tangent derivatives, including the outgoing unit radial tangent $e_\theta=(\cos\theta,\sin\theta,0)$.

For an exact spatial realization of this same material metric, let $\gamma(\lambda)$ be one such spatial unit-speed geodesic. It requires only $C^2$ immersion regularity: the tangential component of its second derivative vanishes by the intrinsic geodesic equation, so its spatial curvature is the absolute normal curvature in its actual tangent direction. If the full surface has reach at least $.1D$, this curvature is bounded by $1/(.1D)\le1/.64$, since two opposite initial middle-cylinder points already have distance $6.4$. The usual curvature bound from reach follows by expanding the squared distance from a normal center to a neighboring point along a unit tangent and using both signed normals. Thus, along the *entire* marked radial line,
$$
 \angle(\gamma'(\lambda),e_\theta)\le\lambda/.64<.471,\qquad
 |\gamma(\lambda)-\gamma(0)-\lambda e_\theta|
 \le\int_0^\lambda v/.64\,dv=\lambda^2/1.28 .
$$
The position error relative to the continued original tangent is below $.071$ at the outer circle. Its displacement component along $e_\theta$ is strictly positive; this holds at every angle, independently of all other meridians or of where the new surface leaves the original graph.

At the prescribed terminal phase the marked outside point is directly opposite the original ray, at horizontal position $A-w e_\theta$. Its starting point was $A+h e_\theta$. Their difference projected on $e_\theta$ is $-(w+h)<0$. This excludes **every spatial exact continuation with the prescribed marks and required reach**, including three-dimensional changes of the whole ring interior. In particular the complete two-rim chord slack proved in Section 1 did not buy the needed starting tangent, turn and space position on this short geodesic. If the outer marks are released, the full set of allowed outer traces must still obey the pointwise position and outgoing-tangent inequalities just derived. The argument makes no claim that an $\epsilon$-near-isometric labelled radial curve is a geodesic for the realised metric, and indeed the explicit positive-tolerance family passes all the stated finite-error estimates.

The construction distinguishes two forms of smallness. Distinct fixed $h>0$ can give different problems with arbitrarily small finite error, and the present one already has a whole-field error below $10^{-6}$. For the one displayed $h$ a positive error persists at every refinement with these images and traces. It is therefore important to report the sub-ppm estimate and the failure of the fixed-input exact-refinement condition together. Reducing the grip radius yet again would not resolve that condition. For near-exact continuation on the same material, the true exterior trace must move into the all-azimuth position-and-tangent bounds of Section 5. Prescribing the rigid exterior half-turn and only adjusting the annular interior would keep an exact obstruction.

The companion script defines an arbitrary-exponent polar world map as well as its spatial two-jet in material coordinates and planar-patch graph jets. It exposes the original choice $L=10^8$ rather than replacing the microscopic open disks by points. No public science run or mesh result is part of this analytic statement.
