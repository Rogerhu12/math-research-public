# R935. Co-designing the rotational metric of an annulus with a finite tilted disk

The new input assigns a spatial position to one static annulus before it freezes the three components of its rotational metric. The inner region is a planar disk in a free rigid pose. The exterior is a thick cap with four stationary marks. The motion of a material label and the motion of the image have different scales in this construction. A closed embedded family with nonzero disk inclination has positive image discrepancy, while the fixed relief bounds that discrepancy from above by 0.00135 in the units below. The material discrepancy is measured independently.

## The closed spatial field

Write $a=1.02$, $b=1.78$, $u=(r-a)/(b-a)$ and $p\in\mathbb R/2\pi\mathbb Z$. Put $P=(r\cos p,r\sin p,0)$ and let $R$ be a rotation about the horizontal $y$ axis. With a free translation $c$, the inner plane is $RP+c$. On $u\le .06$ this plane continues over the entire disk. On $u\ge .94$ the annulus equals $P$, with its complete open planar continuation into the exterior. With $t=(u-.06)/.88$, the interior field is
$$
Y=P+(1-S_5(t))[(R-I)P+c]+\sum_i W_i(t)\sum_{j=-m}^m A_{ij} e^{ijp}.
$$
Here $S_5=10t^3-15t^4+6t^5$ is clipped at its two end values. The vectors have conjugate symmetry. The real implementation uses independent cosine and sine columns in each Cartesian coordinate, including a mean. The first windows are $64t^3(1-t)^3P_l(2t-1)$ with Legendre polynomials $P_l$. Two more windows on $(0,1)$ are the imaginary parts of $\exp[(-.1+i\omega)/(t(1-t))]$ with $\omega=.48,1.13$. Extend every window by zero. The latter two are smooth and flat at both ends, and their derivatives contain genuine oscillation arbitrarily near those ends. The former are $C^{2,1}$. All positions and derivatives through order two come from this one physical field. The windows offer shape freedom and imply no solvability result for any finite inclination.

The stationary exterior starts at $r=b$ and ends with a disk below the annulus. Its meridian has speed $L=2.32$ in $0\le v\le1$, planar tangent $(\cos\gamma,-\sin\gamma)$ in $(r,z)$ and angular rate
$$
\gamma'(v)=\frac{\pi}{1-d}\min(1,v/d,(1-v)/d),\qquad d=.14,\qquad \gamma(0)=0 .
$$
The angle increases to $\pi$. Its symmetry gives the same radius $b$ at both ends, and its zero end rates give zero meridian curvature there. A Fresnel primitive on the two end intervals and the circular primitive in between give the position of the actual meridian. Its derivative through order two agrees with each adjoining plane in a physical radial chart. The meridian is smooth near the centres of both disks because each centre is covered by a Cartesian plane or its rigid image.

On four disjoint patches of the lower disk, let $s$ be squared planar distance from the marked centre divided by the square of its support radius. Add the height $h(1-s)^5(1+s^{1+\alpha/2})$ for $s<1$ and zero outside. The real exponents are $.25,.375,.5,.675$. The first three centres form a noncollinear triangle and have the same height $h=.0007$. The fourth has height $.00135$. Therefore the four centres are affinely independent. Each has its own exact $C^{2,\alpha}$ exponent as a surface. All other points are at least $C^{2,1}$ locally. These facts distinguish the four points under the full Euclidean group. The chosen spatial chart and the placement and sizes of all four patches are part of the fixed input.

## One fixed metric and its residual throughout the motion

For a regular selected field let $B_q=(Y_u,Y_p)$ denote its two tangent vectors as the rows of a matrix, and set
$$
M_q(u)=\frac1{2\pi}\int_0^{2\pi}B_q(u,p)B_q(u,p)^T\,dp.
$$
An immersion makes this matrix positive definite. It meets the actual flat metric on each open collar. Attach the disk metric and the true stationary exterior metric. The resulting complete material metric may have a mixed term on the active annulus. In particular no radial arclength and no angular clock from the 800b input enters this definition. The degree in angle of all three integrands is at most $2m$ for $m\ge1$. Thus the uniform $2m+3$-point rule is the exact angular integral in real arithmetic. Floating evaluation and radial coverage are separate numerical questions.

For any static field $\widehat Y$ with these same hard interfaces, form
$$
F_\beta(u,p)=Q_\beta\widehat Y(u,p-\beta)
$$
where $Q_\beta$ is vertical rotation. On its inner disk apply $Q_\beta[R Q_{-\beta}x+c]$, and on the exterior keep every material point fixed. Both overlaps agree on open sets, including the mixed and two pure second derivative traces. On the annulus the Gram at every time is the Gram of $\widehat Y$ at $(u,p-\beta)$. Consequently the supremum of relative Gram error over all labels and all phases equals the circular supremum at phase zero against the *same* fixed $M$. This equality does not demand pointwise isotropy and does not turn equality to the angular mean into an isometry. The executable reports finite checks at several offsets, radii and phases.

During co-design the mean varies with the static shape. Its directional derivative is the angular average of $\dot B B^T+B\dot B^T$. At a generalized unit eigenvector $w$, the corresponding eigenvalue variation is $w^T(\dot G-\lambda\dot M)w$. At a multiple eigenvalue the individual Rayleigh rows are directional models. After the selected co-design iterate, the program records its actual coefficients, spatial definition and SHA-256 as the material descriptor. Every subsequent spatial trial uses this one $M$ and sets $\dot M=0$. The final independent grid evaluates that same descriptor at its own radii. Truncating after any grid leaves the continuous tolerance, all radii and convergence to solver precision open.

## Image change, labelled displacement and the all-phase ball searches

If the full family consists of embeddings and $0<|\sin(\mathrm{tilt})|$, the images are not all congruent. Indeed any congruence would fix the four distinguishable stationary centres and hence be the identity. A single common surface for all phases would contain, as relatively open planar subsets, copies of the inner disk with uncountably many different unoriented normals. Planar patches of different normals have disjoint interiors in a $C^1$ embedded surface. A second countable surface has at most countably many such disjoint open subsets. Thus some two images differ. If all images were congruent to the initial one this would be impossible. Compactness then gives positive congruence-quotient distance for at least one phase. Conversely, register a phase by $Q_{-\beta}$. The whole active image agrees with its initial image, and the unmarked exterior is rotational. Only the bottom relief differs. At the same planar coordinates either registered height lies between zero and $.00135$ above the common plane, giving $\delta_E\le .00135$. An actual material displacement of order $D$ would principally be sliding relative to this nearly equivariant image.

The numerical material observer compares the initial and current positions of every tested identical label. It fits the two orthogonal determinant components independently, saves a lower and an attained upper estimate, and uses the stronger measured phase. With fixed weights, variation of the minimum weighted squared discrepancy at a regular optimal pose uses both endpoint increments $\delta F_\beta-Q\delta F_0$. Repeated singular values and switching extreme labels are resolved by replaying both components on the trial. Finite-cloud estimates and the sampled initial diameter are kept as such.

For a signed ball at $X$ set $Z=X\pm\tau n_X$, with $\tau=.1D_0$. Consider the stored points of the active and stationary bodies in their separate natural frames. Points of the same body keep their relative placement at every time. For points of different bodies, every relative vertical rotation is attained. A fixed label representative on the moving image denotes the corresponding material label shifted by phase. The exact minimum over this continuous angle of the squared distance from $Z$ to the other point $V$ is
$$
(|Z_{xy}|-|V_{xy}|)^2+(Z_z-V_z)^2.
$$
Searching the other cloud in these two coordinates therefore covers every relative phase for each of its sampled positions. Both source orders and both signs are tested. The same-body search omits the source label itself and retains the nearest other point. The spatial model differentiates the actual winning pair and angle, including the derivative of the phase-zero diameter pair and the source normal. Trial shapes then obtain new winners. The test still samples the body coordinates, and the finite initial diameter needs a separate continuous upper bound to certify reach on the whole surface.

The run first compares six finite tilted-disk placements, then changes the disk pose and independent Cartesian annulus coefficients with the metric, ball, curvature and registration rows. After freezing it continues on that one common material, with a separate independent grid, radius field, all measured errors, and three welded closed meshes. Neither the local existence claimed in R1025 for a different small mixed-mode donor nor the original rotating-disk construction supplies the finite-amplitude solution of this new input. [Original rotating-disk construction, §§1–2](https://hexagonmath.org/pdf/2611.00534v1)


## A finite tilted placement with a rigorous material amplitude

For an explicit comparison take the pose $\theta=1.29$, $c=(1.4,0,.45)$ with the two radial shoulder amplitudes $.012,-.006$, all other shape amplitudes zero. Let $O=(0,0,-.55)$, $k=\pi/(1-d)$ and $A=kd/2=7\pi/86$. On the upper half of the stationary side the first ramp has length $d$ in the $v$ coordinate and ends at angle $A$. Direct integration of the subsequent constant angular rate gives
$$
r_{\max}-b\le L[d+(1-\sin A)/k]
 \le L[d/2+1/k+d A^2/12]<.81 .
$$
Here $A<.26$, $.27<1/k<.274$, and $\sin A\ge A-A^3/6$. Writing $z_b$ for the base height, the two equal descents give $2L\cos A/k\le -z_b\le2L[dA+1/k]$. In particular $1<-z_b<1.45$. The static exterior has radius below $2.60$ and $|z+.55|<.90$ including the marked disk, so all its points lie within distance $2.8$ of $O$.

The sine and cosine Taylor bounds through degrees seven to nine give $.27<\cos\theta<.29$ and $.95<\sin\theta<.97$. Over a circle of radius $r$, the maximum squared distance of its tilted planar extension $RP+c$ to $O$ is
$$
2.96+r^2+2r|1.4\cos\theta-\sin\theta|\le 2.96+r^2+1.20r .
$$
On $r\le1.4$ this bounds the norm by $2.60$; the unrotated point $P$ satisfies the same bound. On the outer half the corresponding bounds are $2.89$ and $1.87$. There the plane $P$ has at least half the weight in the convex combination, bounding the resulting norm by $2.39$. The two oscillating modes add at most $.018$ in norm. This encloses the entire initial image in the open ball $B(O,2.8)$ and proves $D_0<5.6$.

Take the inner-disk label $(r,p)=(a,0)$. Its initial position $(1.4+a\cos\theta,0,.45-a\sin\theta)$ lies in the closed cylinder with radius $b$ and heights $[z_b,0]$. This cylinder is the convex hull of two complete pointwise stationary material circles at those two heights. If a rigid registration of the half-turn has maximum material error $e$, its displacement on each stationary circle is at most $e$. Convexity of the norm of an affine function gives this bound at the initial disk point as well. Its actual displacement from time zero to the half-turn is $2\sqrt{1.4^2+(a\sin\theta)^2}$. The triangle inequality thus gives, for both components of $O(3)$,
$$
\delta_{\rm mat}\ge\sqrt{1.4^2+(1.02\sin1.29)^2}>1.68>.3D_0.
$$
The strict inequalities have margins that also contain the displayed decimal inputs rounded to binary64. This statement concerns these explicitly parametrized maps. Immersion, injectivity, reach and the full fixed metric remain separate tests. A perturbed family within uniform position error $d_*$ at both relevant times has diameter at most $D_0+2d_*$ and material discrepancy at least the displayed lower bound minus $2d_*$. Larger changes require updated bounds or new observations.


The placement just proved to have sufficient material displacement fails the reach condition. The stationary meridian contains a whole circle of radius at least
$$
b+L[d\cos A+(1-\sin A)/k]>2.55.
$$
Thus the required radius exceeds $.51$. The lowest tilted disk point is vertically above the unmarked part of the flat bottom disk. The total drop is less than $2L[d A/3+1/k]<1.33$ because $\sin(kv^2/(2d))\le kv^2/(2d)$ on the ramp. Its clearance from that bottom is less than $.82$, so it enters the interior of a required upward normal ball based directly below it.

Raising the inner centre to height $.85$ increases the bottom clearance. On the ramp $\sin u\ge .98u$ for $0\le u\le A$, so the total drop exceeds $2L[.98d A/3+.966/k]>1.27$. Every inner-disk point then has more than $1.12$ of vertical clearance from even the highest marked bottom point. The upper stationary circle gives another ordered test. With $S=(b,0,0)$ and $X=(1.4+a\cos\theta,0,.85-a\sin\theta)$ one has $|X_x-b|<.105$ and $.119<|X_z|<.14$. Hence $|X-S|^2<.105^2+.14^2<2(.51)(.119)$, and the downward normal ball at $S$ contains $X$. This second height also retains $D_0<5.6$ and $\delta_{\rm mat}>1.68$: replace $O_z$ by $-.35$, use the upper drop $1.33$ for the static side, and use $3.40+r^2+1.58r$ as the squared norm bound for the rigid extension. The disk witness still lies in the stationary convex cylinder. These two particular placements are excluded from the numerical seed list. Their obstructions do not eliminate the static annulus with other placements.
