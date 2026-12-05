# Two rigid elbows preserve the local intrinsic geometry of a thick sphere during a large motion

**Proved for the physical family.** A continuous family of closed $C^2$ embedded material spheres has reach at least $1$, initial diameter below $9.92$, material displacement above $3.00$ and unmarked Hausdorff displacement above $.45$ at the same final time. Between any two times all points have locally isometric neighborhoods. The material area form and Gaussian curvature field are individually constant in time. Two complete caps and elbows retain their full registered first fundamental forms. The resulting metrics on the *whole* sphere already fail to be isometric at the endpoints. With the material elbow rims retained, the sharp distortion lower bound on the connecting annulus exceeds $.86$ for the common relative metric error.

## Geometry

Use cylindrical coordinates about the vertical axis. A central straight spine has length $d$, centered at the origin. From its upper end a planar bend turns the upward tangent outward by $\theta=2.14$ before traveling a further $e=.30$ in its last tangent direction. The lower piece is its reflection across the horizontal plane followed by a rotation about the vertical axis through $\delta=\pi(1-t)$. Give the straight and curved spines circular tube radius $a=1.005$. Put $R=2.04$, $\eta=.0002$, $L=R\theta/(1-\eta)$. Over normalized arclength $x\in[0,1]$ the turn is $\beta=\theta H(x)$, with
$$
H(0)=0,\qquad H'(x)=p(x/\eta)p((1-x)/\eta)/(1-\eta),\qquad
p(x)=10x^3-15x^4+6x^5
$$
where $p$ is extended by the constant values $0,1$ at its ends. Then $H(1)=1$, the curvature is nonnegative and at most $1/R$, and the end jets match a straight tube through second order. In the upper plane the unit tangent at angle $\beta$ has horizontal and vertical components $(\sin\beta,\cos\beta)$. Write
$$
h=R(1-\cos\theta)+e\sin\theta,\quad z=a+1+.012,\qquad
d=2(z-R\sin\theta-e\cos\theta).
$$
At any partial turn, arclength is the measure $R\,d\beta+d\mu$ with $\mu\ge0$ and total excess $\mu([0,\theta])=L\eta<.00088$. Thus every spine point on the bend or its outgoing straight extension is within $.00088$ of the corresponding radius-$R$ arc and extension. In particular its end differs from $(h,z)$ by at most this amount.

Use the smooth cap from the [fixed-pole construction](R938-a-closed-bent-sphere-preserves-two-polar-metrics-area-and-the-complete-minimizing-pole-distance-through-a-thick-large-motion.md), at unit profile parameter and then scaled to equatorial radius $a$. More explicitly let $e_0=.001$, $Q=\pi/2+e_0/2$, $\alpha(q)=q^2/(2e_0)$ on $[0,e_0]$ and $\alpha=q-e_0/2$ thereafter. Before rescaling,
$$
R_c(q)=\int_q^Q\sin\alpha(\xi)\,d\xi,\qquad Z_c(q)=\int_0^q\cos\alpha(\xi)\,d\xi .
$$
Write $a_0=R_c(0)$, $d_c=aZ_c(Q)/a_0$. Append these profiles in the terminal tangent direction. The two seam principal curvatures match those of the adjoining cylinder. At each pole a neighborhood is exactly spherical. For $q\ge e_0$, $R_c=\cos\alpha$ and $|Z_c-\sin\alpha|<.00051$. For $q\le e_0$, $|1-R_c|<.000001$ and $0\le Z_c\le .001$. Hence $|a_0-1|<.000001$, $1.00548<d_c<1.00553$, every cap point is within $a(1+.0006)$ of its end center, and the magnitudes of both rescaled principal curvatures are below $1.00001/a$.

## The entire signed normal tube

On either arm continue the straight central segment as far back as necessary. Any two positions on this planar spine between the starting straight leg and the terminal cap have angle difference $\omega<\pi$. Project their chord onto the unit direction midway between the two tangents. The radius-$R$ circular contribution is $2R\sin(\omega/2)$ and every excess tangent has nonnegative projection. The two normal disks of radius $a+1<R$ project with combined half-width $2(a+1)\sin(\omega/2)$. They are disjoint when $\omega>0$. For zero turn their distinct axial coordinates separate the disks. An outward terminal cap at signed offset $v\in[-1,1]$ lies beyond its end plane and inside the end ball of radius $a(1+.0006)+1<R$. In the same middle-direction comparison, its additional forward tangent coordinate has nonnegative projection, and its transverse coordinate has absolute value at most this ball radius. Thus the cap cannot meet a signed-offset fiber on the earlier same-side tube. The centerline's end extension, where the turn difference is zero, is covered by its terminal plane.

Within each cap write $y$ for scaled meridian arclength and $\gamma=\alpha$. Its offsets have coordinates $(Z+v\sin\gamma,R_c^{\rm scaled}+v\cos\gamma)$. Their axial derivative in $y$ is $\cos\gamma(1+v\gamma')>0$ away from the regular pole. At fixed axial height their transverse radius has derivative $1/\cos\gamma>0$ in $v$. At the pole the axial values increase with $v$ and the signed surface remains regular. Before the cap its equator and the straight tube have the same jets. These comparisons give injectivity for all the signed fibers on one arm, including its half of the central tube.

It remains to separate the two arms for every relative azimuth. Upper curved-tube fibers have vertical coordinates at least $Z-(a+1)\sin\beta$. For $0<\beta\le\pi/2$, $Z\ge d/2+R\sin\beta$ by the nonnegative excess tangents up to that angle. After $\pi/2$ and on the outgoing straight leg the height decreases, so $Z\ge z-.00088>a+1$. The cap fiber can lose at most $a(1+.0006)+1$ below its end center of height at least $z-.00088$. Thus every upper noncentral fiber has positive height. The lower fibers have negative height for all $t$. The central tube can be compared with each arm by the preceding one-arm argument. The signed normal bundle is injective over $|v|<1$ and each offset is immersed, by the curvature and regular-pole estimates. Compactness and the nearest-point condition on a closed embedded surface now give reach at least $1$.

## Diameters and displacement at one time

For the ideal upper spine arc the derivative of half its squared distance from the origin, with respect to arclength, is $R\sin\beta+(d/2)\cos\beta>0$. Positivity on the full interval follows from positivity at both endpoints and its length $\theta<\pi$. On the outgoing straight segment squared distance is convex. Consequently
$$
D_0\le 2\left[\max\left(\sqrt{h^2+z^2},
\sqrt{[R(1-\cos\theta)]^2+[d/2+R\sin\theta]^2},d/2\right)+.00088+a(1+.0006)\right]<9.92 .
$$
For $t=1$ both elbows face the same horizontal direction. Their whole centerline is in one planar rectangle of horizontal width at most $h+.00088$ and vertical height at most $2(d/2+R+.00088)$. Adding $2a(1+.0006)$ to its diagonal gives $D_1<8.06$. The two true poles have initial distance at least
$$2\sqrt{(h+d_c\sin\theta)^2+(z+d_c\cos\theta)^2}-.00176>8.974,$$
and final distance at most $2|z+d_c\cos\theta|+.00176<2.953$. All scalar inequalities here also follow from the alternating Taylor sums for sine and cosine at $2.14$ through degree 21, with the next-term remainder. The change of these two registered points gives material displacement greater than $3.00$ after every orthogonal registration and translation. The change of whole diameter gives Hausdorff displacement greater than $.45$ at that same time.

## Intrinsic local equality and global twist

Parametrize each arm by its original material points and carry it rigidly. On the middle cylinder let $s\in[-d/2,d/2]$ and set the world azimuth to $u-\pi t(1-p((s+d/2)/d))$. The endpoint jets match the registered elbows. The cylinder area density is the unchanged $a$, its curvature is zero, and outside it both shape and metric are carried rigidly. Each point therefore has a neighborhood isometric to a neighborhood of its corresponding point at any other time, including at the circular joins. The curvature function and area density correspond pointwise under this single material registration. Integrals of all locally defined scalar intrinsic invariants agree to every order for which they are defined.

The central annulus is the unique component of the interior of the flat set having two boundary circles and cylinder width $d$. The two other such components have width $e=.30$. A curved elbow has both Gaussian signs on every intermediate circle; its zero set has empty interior. The meridian cap has positive Gaussian curvature off its equator. Thus an endpoint isometry of the complete spheres must preserve the central component, allowing an exchange of its boundary circles. On each of those circles the oncoming negative-curvature half of the adjacent elbow singles out its arc midpoint. Indeed $K=-\kappa\cos v/[a(1-a\kappa\cos v)]$ on the open elbow, with $v$ measured toward the center of curvature. Intrinsically the two selected midpoints on the middle cylinder are antipodal in azimuth at $t=0$ and aligned at $t=1$. Their distances within its closure are $\sqrt{d^2+\pi^2a^2}$ and $d$. Hence the complete metrics are not isometric under any registration.

For the stronger quantitative conclusion, require a single marked middle annulus and its registered circular boundary traces at the two compared times. Any degree-one map respecting these traces, when lifted to the material rectangle in $(s,y=a u)$, has average derivative
$$
\begin{pmatrix}1&0\\ a(\delta+2\pi k)/d&1\end{pmatrix}
$$
for some $k\in\mathbb Z$. This follows by integration of each derivative across the opposite edges. The Lipschitz constant is at least the operator norm of this mean by convexity. The affine shear achieves that norm; its inverse has the same norm. If each endpoint metric is within relative spectral error $\varepsilon$ of a common metric under such registrations, the comparison is $\sqrt{(1+\varepsilon)/(1-\varepsilon)}$-bilipschitz. Consequently
$$
\varepsilon\ge\frac{\xi}{\sqrt{4+\xi^2}},\qquad
\xi=\frac{a\,\operatorname{dist}(\delta,2\pi\mathbb Z)}{d}.
$$
For $\delta=\pi$ this exceeds $.86$. The unrestricted nonisometry uses the curved patches to identify the circles and their midpoints intrinsically; the stated $.86$ bound uses the actual registered boundaries. Achieving the target on a related sphere requires genuine changes to its spatial connecting region or a change in the hard registration.

## A quantitative gate when only the two material poles are held

Keep the two physical poles and release the registration of every other point. There is still a global distance obstruction on this specific unchanged family. Let $c=aQ/a_0$ be the true meridian length of one polar cap, and put
$$
l_0=2(L+e-a\theta)+d.
$$
At $t=1$ the intrinsic pole-to-pole distance is exactly $2c+l_0$. A curve on the inward-facing side of both bends and along the straight middle realizes this value. For the lower bound the speed throughout each elbow is at least $(1-a\kappa)|ds|$, in the middle and end extensions at least $|ds|$, and on the caps at least change of meridian arclength.

At $t=0$ take any rectifiable pole-to-pole path. Between its last exit from the first cap before its first encounter with the second cap, it traverses each bend and the central annulus. The two remaining cap contributions together cost at least $2c$. Use the angular coordinate $\phi$ given by parallel circular frames continued from the middle cylinder. It is globally defined modulo $2\pi$ on the portion outside both caps; let $V=\int|d\phi|$. The two respective inward offsets are opposite angles. In the full bend the speed is
$$
\sqrt{[1-a\kappa\cos(\phi-\gamma_i)]^2\dot s^2+a^2\dot\phi^2},
$$
where $\gamma_i$ is its preferred inward angle. Thus Minkowski's integral inequality gives a chain length of at least
$$
\sqrt{\left[l_0+2a\theta\left(1-\sin\tfrac12\min(V,\pi)\right)\right]^2+(aV)^2}.
$$
To see the angular term, every point of one traversed bend has circular angle distance at most $V$ to every point of the other traversed bend. For $V\le\pi$ the sum of the two cosines with opposite preferred directions is at most $2\sin(V/2)$. The measure $\kappa |ds|$ on each traversal has mass at least $\theta$ even for a backtracking path. Select a submeasure of mass $\theta$ on each and integrate the pairwise cosine bound against their normalized product. The discarded integrands $1-\cos(\phi-\gamma_i)$ are nonnegative. When $V\ge\pi$ only their nonnegativity is needed. A finite absolutely continuous lift on the compact cylinder portion suffices, and the inequality extends to all rectifiable paths by arclength parametrization.

For $V\le 2.23$ the extra radial term exceeds $.43$. For $V\ge 2.23$ use $l_0<5.97$ and $a=1.005$ to get $\sqrt{l_0^2+(2.23a)^2}-l_0>.40$. Therefore the initial pole distance exceeds the terminal one by $.40$, and $2c+l_0<9.14$. If two marked-pole endpoint metrics are each within relative spectral error $\varepsilon$ of any common metric, their distance ratio is at most $\sqrt{(1+\varepsilon)/(1-\varepsilon)}$. This forces
$$
\varepsilon\ge\frac{(1+.40/9.14)^2-1}{(1+.40/9.14)^2+1}>.042 .
$$
This bound allows arbitrary angular and longitudinal material changes away from the poles. It quantifies the pole-distance change that a new spatial deformation must provide before other global metric conditions can be tested.
