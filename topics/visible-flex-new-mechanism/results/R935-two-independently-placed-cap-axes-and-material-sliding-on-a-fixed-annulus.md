# Two independently placed cap axes on one material annulus

Write the common fixed metric on each registered moving wing as $m(y)^2dy^2+D(y)^2dp^2$. At one end the two wings meet the same noncircular waist. At the other end each has a circular open plane collar and a disk carrying its own prescribed material metric. The reference diameter throughout is the diameter of the entire initial embedded shell. The material angle has period $2\pi$.

## The moving family and its three metric entries

Use the common rotating frame in which the active wing in the unmodified construction has positions $X_i(y,p+\beta)$ and the old cap has positions $Q_\beta C_i(c)$. Here $Q_\beta$ is rotation about the vertical axis. The change to this frame is one common rigid motion at each time. It preserves both quantities in the December 1 definition, each of which takes the minimum over all rigid motions.

For each wing $i$ choose a spatial field $V_i(y,p)$ that vanishes on open collars at its two ends. Choose a rotation $U_i(y)$ and a translation $a_i(y)$ that are the identity and zero near the waist, and are independent of $y$ near the opposite hard circle. Set $Z_i=X_i+V_i$ and
$$
Y_i(y,p)=U_i(y)Z_i(y,p)+a_i(y),\qquad
F_\beta(y,p)=Y_i(y,p+\beta),\qquad
F_\beta(c)=U_i(1)Q_\beta C_i(c)+a_i(1).
$$
The old cap yaw and lift are included in $C_i$. On the flat circular collar the old identity $X_i(y,p+\beta)=Q_\beta X_i(y,p)$ holds on an open set. The position, two first derivatives and three second derivatives match the new cap along its rim after the same rigid displacement. The two wings retain their entire original waist neighborhoods. The sphere topology and the $C^2$ matching persist. Each fixed choice varies continuously with $\beta$ in $C^2$. Global injectivity and the lower bound for reach require separate checks.

For $q=p+\beta$, the six vectors come from $Y_i$ at $(y,q)$. In particular
$$
Y_y=U Z_y+U' Z+a',\quad Y_p=U Z_p,\quad
Y_{yy}=UZ_{yy}+2U'Z_y+U''Z+a'',\quad
Y_{yp}=UZ_{yp}+U'Z_p,\quad Y_{pp}=UZ_{pp}.
$$
The fixed metric has the same coefficients at $p$ and $q$. Hence the worst relative Gram discrepancy over the full active angular circle is common to every $\beta$. The three entries are those of $Y$ itself. Rotating a latitude by a $y$-dependent rotation preserves its circumferential Gram entry before changes in $V$. The mixed and radial entries include $U'Z+a'$. The independent transverse fields can also change the circumferential entry. Each cap moves rigidly about its own final line $a_i(1)+\mathbb R U_i(1)e_z$ and preserves its metric.

## Material displacement and actual image change

In this gauge the set traced by the entire active annulus at any fixed time is the same. Its material points slide around the latitudes. A point of either cap follows its own circular orbit about the corresponding final axis. The relative positions of all three sets of labels enter a single alignment with one common $Q\in O(3)$ and one common translation. Separately fitting the two caps would discard part of the displacement. The computation reports the maxima on the three parts for the same exhibited rigid fit, together with the two parity lower bounds and a separate bound for the complete sampled set. These three residuals describe one fit. They do not add to the minimax amplitude. A material-coordinate change can change the matched motion.

Only the relief on the two circular disks changes the unlabelled image in this gauge. Orthogonal projection onto either cap plane takes all of its rotated positions to the same disk. Positions above the same projected point differ by at most the oscillation of its relief. The existing large bump has height $2^{-10}(1+\Delta x/(4R))(1-r^2/R^2)_+^4$ with $|\Delta x|\le R$ on its support. Each cap also has at most three disjoint markers of height $10^{-15}$. Thus the entire family satisfies the rigorous absolute upper bound
$$
\delta_E\le 5/4096+3\,10^{-15}.
$$
It remains possible for the label-matched amplitude to be much larger. The bound describes precisely the limited visible shape change of this particular construction.

For strict noncongruence, use the four marked circular boundaries of distinct Hölder exponents for the second fundamental form, as in §8 of the equatorial Gauss transport result. Require a regular embedded $C^2$ surface whose other pieces have locally Lipschitz second fundamental form up to all their finite joins. The present finite quintic/spline, smooth trigonometric rotations and compact Cartesian perturbations preserve that condition on such an embedding. The original distinct marker singularities occur away from their support. A congruence must match the four identifiable circles in order, hence also their centers. If one squared distance between their centers changes, the two images are incongruent. Compactness of $O(3)$ and a bounded translation subsequence for any sequence approaching zero Hausdorff distance make the distance modulo rigid motions strictly positive. The amount of a marked-distance change gives no asserted Hausdorff lower bound.

For parallel vertical axes with different horizontal offsets $a_+,a_-$, let $v$ be the horizontal difference of an upper and the lower marked center before applying those offsets. The change of their squared distance equals
$$
2(a_+-a_-)\mathbin{\cdot}(Q_\beta-I)v .
$$
Among the three noncollinear upper centers at least one gives $v\ne0$. For this $v$, a nonzero horizontal $a_+-a_-$ gives a nonconstant sinusoid over $[0,\pi]$. Even at $\beta=\pi$ at least one choice has nonzero dot product since the three upper centers span the plane affinely. For tilted axes the calculation applies the two actual spatial rotations to each marked center separately. It encloses the changes of the three cross-cap squared distances by rational Taylor intervals at $0,\pi$, taking the specified binary controls as exact coefficients and including the stored sums of the end controls. This criterion does not require the four centers to span three dimensions.

## Both ordered ball tests through the full phase interval

Let $I_i=X_i+s\tau n_i$ be the center of a normal sphere, with $s=\pm1$ and $\tau=0.1D_0$. The comparison point is $X_j$. A stationary annular source and target retain their spatial sets. Two points from one cap have the same rigid motion. To compare distinct parts, first use positions and normals at phase zero. A cap point or sphere center $P$ on axis $(a,k)$ follows
$$
b+v\cos\beta+w\sin\beta,\qquad b=a+kk^T(P-a),\quad v=P-b,\quad w=k\times v .
$$
A stationary point has $v=w=0$. For a difference of such trajectories write the three difference coefficients as $d,u,v$. Its squared norm minus $\tau^2$ has the exact trigonometric coefficients
$$
c_0=|d|^2+(|u|^2+|v|^2)/2-\tau^2,\quad
c_1=2d\cdot u,\quad s_1=2d\cdot v,\quad
c_2=(|u|^2-|v|^2)/2,\quad s_2=u\cdot v.
$$
On $[0,\pi]$ the minimum of the first harmonic is $-\sqrt{c_1^2+s_1^2}$ if $s_1\le0$, and $-|c_1|$ otherwise. Subtracting $\sqrt{c_2^2+s_2^2}$ gives a uniform lower bound after adding $c_0$. Evaluating both harmonics where the first achieves its minimum gives an actual finite-angle witness. With exactly one stationary part, or parallel cap axes with the same spin, the second harmonic vanishes. For the computed floating coordinates, the source prints both values, their labels and the witness phase in each ordered/sign case. These are full-time formulas for the specified finite spatial points and exclude roundoff certification. Spatial continuum coverage and the true reference diameter are additional requirements. An annular point held spatially fixed in this calculation has material angle $p_0-\beta$ at time $\beta$.

The numerical input starts at the actual 49-step shell of the equatorial Gauss solve. It measures all three Gram entries from the full finite surface, both signs and orders of the sphere tests, both components of material alignment and an independent grid. Its smooth radial rotations and translations and its two independent Cartesian fields share the existing fixed metric. No fitted metric or assumed relative grip position is used.
