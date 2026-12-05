# The width of a height-monotone mirror bounds its length and excludes two registered spindle endpoints at their actual reach scale

Consider a closed embedded $C^2$ sphere invariant under the two vertical reflections $x\mapsto-x$ and $y\mapsto-y$. In the plane $x=0$ take a regular meridional arc $(0,y,z)$ with $0<y\le W$ and nondecreasing height from its lower to its upper end. The sphere is transverse to the mirror plane along this arc, with normal in that plane. Its reach is at least $r$, and both endpoint values of $y$ are at least $r$. Write $c=dz/ds$ in unit arclength. Suppose the two endpoint values of $c$ are at least $a,b$, respectively, where $0<a\le b\le1$ (the order of the two bounds can be interchanged). Set $w=W-r$ and
$$
c_0=(a+b-w/r)/2.
$$
For $0<c_0\le a<b\le1$ the arc length satisfies
$$
L\le k(z_{\rm upper}-z_{\rm lower}),\qquad
k=\frac{2\arccos c_0-\arccos a-\arccos b}
{2\sqrt{1-c_0^2}-\sqrt{1-a^2}-\sqrt{1-b^2}}. \tag{1}
$$
The same conclusion holds with any larger $w$ satisfying the hypotheses. Curvature and the diameter cost here concern the actual initial sphere.

**Proof.** A minimum of $y$ below $r$ would occur in the interior with vertical unit tangent. The surface normal there is horizontal, in the mirror plane. Its signed normal fiber and that of its $y$-reflected point meet on the axis at distance $y<r$. Positive reach precludes this. Thus $y\ge r$ everywhere. The fixed mirror curve is a geodesic: its unit acceleration belongs to the mirror plane and is orthogonal to its tangent, so is normal to the surface. Consequently its curvature has magnitude at most $1/r$.

On each connected component of $\{dy/ds\ne0\}$ let $x$ be horizontal distance along the component and $w'\le w$ its total horizontal extent. With tangent $(\sin\theta,\cos\theta)$, differentiation in $x$ gives $|dc/dx|\le1/r$. An interior component endpoint has $c=1$. After possibly reversing $x$, every component therefore has lower endpoint bounds $a,b$, including a component touching both original endpoints. In the normalized variable $v=x/w'$ one has
$$
c\ge\max\{a-w'v/r,\ b-w'(1-v)/r\}\ge
m(v):=\max\{a-wv/r,\ b-w(1-v)/r\}.
$$
For $k>1$, the function $f_k(c)=(1-kc)/\sqrt{1-c^2}$ has derivative $(c-k)/(1-c^2)^{3/2}<0$. The number in (1) exceeds one and makes $\int_0^1 f_k(m(v))\,dv=0$, by direct integration on the two branches meeting at height $c_0$. Hence $\int(ds-k\,dz)=w'\int_0^1 f_k(c)\,dv\le0$ on each component. For endpoints where $c=1$ this change of variables is an improper integral, valid by ordinary exhaustion of the component. On the entire complementary closed set, $dy/ds=0$ implies $dz/ds=1$, including intervals of constant $y$. The component integrals can be summed since $\int|1-kc|\,ds$ is finite. This proves (1) for arbitrarily many reversals.

## A registered pair of hard points

Use the analytic waist with $R=1.17,d=.37$, highest turning frequency $128$, and the genuine negative shoulder from $s=0$ through $s=.4$. Its initial long half-axis $A>1.614$ gives $D_0>3.228$, so any completion satisfying the requested ten-percent reach has reach greater than $.3228$. Use the weaker $r=.32$. The initial short-axis shoulder point at $s=.4$ has $y>.457$, $z>.4(.950)=.380$, and $c>.950$. These follow from the increasing horizontal supports of the real shoulder and its true radial tangent bound. [Analytic waist and shoulder](R939-a-finite-trigonometric-waist-widens-through-a-complete-negative-shoulder-and-bending-polar-disks-with-a-strict-space-and-material-displacement.md) · [Analytic tangent and support estimates](R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md)

Take $S=1.0726640446073425/.7896890059432246$, $\alpha=.7896890059432246(.5147716563010207)$, fixed at both ends. On the initial spindle $h=.445$ and $H=1.50$. The short-axis material rim point has
$$
y=Sh\sin(\alpha/h)>.478,\quad z=H-Sh(1-\cos(\alpha/h))<1.265,\quad c=\sin(\alpha/h)>.79.
$$
These are the position and inward tangent of the actual complete cap. They imply $\Delta z<.885$. Apply (1) with $a=.79,b=.95$. At $W=.56,.675,.72$ one obtains $k<1.390,1.566,1.647$, respectively. The bounds can be verified using monotonicity of cosine on $[0,\pi/2]$, rational bisection there with its alternating degree-20 series and remainder bounded by $(\pi/2)^{22}/22!$, and rational squaring for the roots. [Registered shoulder and spindle section definitions](../scripts/r939_recover_native_negative_shoulders_and_complete_spherical_spindles_on_true_horizontal_normal_angle_sections.py) · [Original material boundary at $s=.4$](../scripts/r939_construct_two_real_inner_parallel_donor_sections_and_restore_the_outer_surface_and_its_original_material_collar.py)

At the final time the two identical material labels have both advanced by $\pi/2$. Their physical points lie on the long mirror at that time. The shoulder has horizontal support exceeding $.37+(1.614-.37)\cos(.33)>1.546$ and $z\le.4$. The spindle with $h=.97,H=1.65$ has horizontal displacement at most $S\alpha<.553$ and $z=H-Sh(1-\cos\alpha)>1.542$. Thus the terminal distance of the two corresponding hard points exceeds $\sqrt{(1.546-.553)^2+(1.542-.4)^2}>1.51$.

If both induced metrics lie between $(1-\epsilon)G$ and $(1+\epsilon)G$ for one positive metric $G$ on the same material sphere, the length of the image of the initial physical meridian at the final time is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}L$. Its endpoints are the two specified final hard points for every interior material registration. Combining with the chord gives $\epsilon>.20$ for $W\le.56$, $\epsilon>.085$ for $W\le.675$, and $\epsilon>.035$ for $W\le.72$. Each conclusion holds for every initial completion satisfying the stated mirror, width, height and reach hypotheses, regardless of its number of meridional reversals and the shape of its free annulus. The comparison uses only the terminal hard points, and applies to a single finite metric tolerance. The diameters, widths, heights, two spatial reflections, and material registration are conditions on this family. Other cap heights, other hard correspondences and other spatial bridge classes remain available.

### Independent angular registration of the receiving hard circle

The terminal lower marked point also stays more than $1.508$ from the **entire** terminal upper rim. In the intrinsic sphere coordinates of that rim write $\cos\eta\cos\psi=\cos\alpha$, with $|\psi|\le\alpha$. Its world height is
$$
H-Sh+Sh\cos\alpha\ \frac{\cos(\psi/h)}{\cos\psi}.
$$
For $0\le\psi\le\alpha$ the positive ratio decreases, since its logarithmic derivative is $\tan\psi-\tan(\psi/h)/h\le0$. Thus $z\ge H-Sh(1-\cos(\alpha/h))>1.535$ everywhere on this terminal rim. Every rim point lies within horizontal distance $S\alpha<.553$ of the axis since a cap radius has that intrinsic length from the pole. Applying the same lower shoulder coordinates yields the asserted distance by $\sqrt{.993^2+1.135^2}>1.508$. This bound is unchanged by a rigid rotation around the vertical axis of the terminal cap. The corresponding two-sided metric error remains greater than $.20,.084,.034$ at the three listed initial widths even if the fixed initial cap point is sent to *any* endpoint of the terminal receiving circle. The initial weak shoulder label must still be sent to the specified terminal long-axis shoulder label.

### Convex horizontal sections without vertical reflection planes

Let each regular initial horizontal section between the heights of the two initial endpoints bound a convex body that contains the disk of radius $A_*$ centered on the vertical axis. Assume its positive $y$ support does not exceed $W$. The two original endpoints lie on the positive $y$ branch of the section by $x=0$ and have the same hard tangent bounds as above. No vertical reflection of the free bridge is required. At $(0,y,z)$ on that plane branch let $\nu$ be the horizontal unit support normal. Then $y\nu_y\ge A_*$ and $y\le W$, so $\nu_y\ge A_*/W$. The spatial unit normal $N$ has $|\operatorname{proj}_{yz}N|\ge A_*/W$, including its vertical component. This both gives a regular positive branch over height and bounds its planar curvature by $W/(rA_*)$: its curvature vector lies in the slicing plane, perpendicular to the tangent, and its component along $N$ is the normal curvature, of magnitude at most $1/r$.

Apply the proof of (1) with effective radius $rA_*/W$ and horizontal range $W-A_*$. Only the dimensionless quotient changes, from $(W-r)/r$ to $W(W-A_*)/(rA_*)$. For $r=.32$, $A_*=.32$, $W=.56$ it gives $k<1.686$, hence $\epsilon>.010$ even for arbitrary terminal receiving-circle registration. With $A_*=.36$, $W=.60$ one obtains $k<1.647$ and $\epsilon>.034$. The derivative bounds at the two ends use their registered hard neighborhoods. They are independent of how the interior plane crossing is registered.

For sections centrally symmetric about the same vertical axis, a useful way to obtain $A_*=r$ is to know their two bounding **constant-height sections** both contain the centered $r$-disk. If the horizontal support function had an interior minimum $h<r$ over all heights and normal angles, the minimizing point would be $hn$ with spatial normal $n$ because $h_\phi=h_z=0$. The opposite point at the same height would have horizontal position $-hn$ and normal $-n$. The two inward normal fibers at distance $h$ would meet, contrary to reach at least $r$. Positive support, regular convex sections and differentiability of the support in the height and angle are sufficient for this argument. A lower bound at just the two originally marked material points does not by itself give the required endpoint-circle inradius.
