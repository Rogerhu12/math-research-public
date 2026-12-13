# Transverse pole collisions have zero spatial periods

**Proved.** Under the [labeled rational frame hypotheses](./R940-collisions-and-cancellations-of-labeled-poles-on-closed-material-surfaces.md), assume the reference immersion, the numerator coefficients and the pole labels on the cover are real analytic in the material coordinates. **The motion is rigid in every genus.** There is no exceptional case for an exposed overlap on a torus. The argument works with arbitrary orders, even if several poles coalesce or cancel at the same material point. In particular products of arbitrarily many spatially real analytic affine quaternion factors with strictly nonreal norm root pairs cannot produce a nonrigid exact closed motion.

The spatial one-form of moving positions is meromorphic on a local complexification of the material surface. At a transverse crossing we show that each of its local integrals once around a single pole divisor vanishes. This allows continuation of the closed-leaf argument even through a collision that might pinch the original integration path. A time-independent spatial contour detour is used only near the end. The positions themselves are not assumed meromorphic.

## Choice of leaf and behavior of the connection

Use (1) and the notation of the linked result, combining identical labels and removing all global cancellations. Suppose a pole moves. Choose a projected height, exposed value $z$, label $i$ and closed unit-speed regular geodesic $\gamma$ exactly as in its last section. All projected labels taking that height are regular on their levels, constant labels have been avoided, and every regular component at the chosen height consists of good points up to arclength measure zero. The pole $\lambda_i$ equals $z$ along $\gamma$. The open ray from $z$ in the exposing direction avoids **all** pole values. For each other label $j$, the points of $\gamma$ where $\lambda_j=z$ are isolated, hence finite by analyticity and compactness, since no pair coincides along a whole component.

At such a point $p$ consider all labels taking the value $z$. Their differentials are pairwise independent over $\mathbb C$. In fact each is a nonzero complex multiple of a real covector by the rank-one result. If two had the same kernel, their projected regular level geodesics through $p$ would agree by uniqueness and completeness. The two labels would coincide on the entire component as both are constant there. This contradicts the good-point property, also for pairs not involving $i$.

Work in complex coordinates obtained by complexifying two real analytic coordinates at $p$, and with a local analytic orthonormal frame for the reference metric. Denote the moving three-column orthonormal frame by $P_t$, and the closed spatial differential of the positions by $\omega_t=R(t)\,dX$. All frame, closedness and Gauss equations are meromorphic identities, first by rationality in time and then analyticity in the two space variables. The second form $B(t)$ near $(z,p)$ has the representation
$$
 B(t)=B_0(t)+\sum_a\frac{-i m_a\,d\lambda_a\otimes\xi_a}{t-\lambda_a},
 \qquad \xi_a\cdot\xi_a=1,\qquad d\lambda_a=\rho_a\xi_a,\quad \rho_a\ne0,               \tag{1}
$$
where here and below $i$ as a scalar denotes the imaginary unit. The sum is over the cluster and $B_0$ is holomorphic in time and space. Indeed each differential has nonzero complex square norm at $p$. Near $p$ choose one of the two analytic normalizations of that differential. At good real points the [arbitrary-order residue formula](./R940-rational-material-frame-rigidity-for-arbitrary-pole-orders-without-collisions.md#reduction-of-the-connection-near-a-moving-pole) holds up to this sign, and there are no poles of higher order in $B$. Choose the signs on one good open ball. The identity extends across the cluster by the identity theorem. For example define $B_0$ first by the Cauchy integral of $B(\zeta)/(\zeta-t)$ with factor $1/(2\pi i)$ over a fixed small circle surrounding this cluster alone, then clear denominators in (1). This avoids division by differences of colliding labels. All independence and non-null conditions persist in a small complex neighborhood.

## Radial cancellation at a transverse meeting

Fix any complex $t$ close to $z$ and a nearby point $q$ where two or more of these labels equal $t$. In this paragraph sum only over those meeting there. Choose local coordinates based at $q$ orthonormal at that point and take $x$ outside the lines $\xi_a(q)\cdot x=0$. Formula (1) gives
$$
 B(t,q+r x)=\frac{i}{r}L(x)+O(1),\qquad
 L(x)=\sum_a m_a\frac{\xi_a(q)\otimes\xi_a(q)}{\xi_a(q)\cdot x}.
$$
The Gauss equation has nonsingular right side, hence $\det L(x)=0$. But
$$
                 L(x)x=b,\qquad b=\sum_a m_a\xi_a(q).
$$
If $b\ne0$, the image of $L(x)$ lies in the same line $\mathbb C b$ for every such $x$. Taking the limit after multiplication by $\xi_a(q)\cdot x$ at a generic point of its zero line shows that each $\xi_a(q)$ lies in this line. The distinct lines contradict this. Therefore $b=0$. In particular
$$
                        B(t,q+r x)(x,\cdot)=O(1).                     \tag{2}
$$
The material differentiation here keeps $t$ fixed. By the spatial frame equation $\partial_x P_t=P_t(\Omega_x+\mathcal B_x(B(t)))$, whose extrinsic coefficient uses only $B(t)(x,\cdot)$, the frame stays bounded as real $r\downarrow0$ on this complex ray. For instance integrate the linear equation back from a small positive $r_0$. The bound and (2) are uniform for $x$ in any fixed compact subset of the complement of the finitely many lines, by decreasing $r_0$ as needed. Consequently $\omega_t$ is bounded there as well.

## The spatial periods are zero

At the same fixed $t,q$, choose a nonzero point on one of the complex lines $\xi_a(q)\cdot x=0$ and a small circle in a transverse complex disk centered there. The disk misses the other lines. Under $x\mapsto q+r x$ the circle bounds a disk meeting just the divisor $\lambda_a=t$, transversely and once, for small $r>0$. This follows by the simple zero of the limiting linear equation after division by $r$. Its $\omega_t$ integral is $O(r)$ by the uniform bound. These circles for small positive $r$ are homotopic in the complement of the divisors. Since $\omega_t$ is closed, the integral is constant, hence zero.

At a smooth point of $\lambda_a=t$ off other divisors call this integral around a small transverse circle its meridian period. It is independent of the circle and locally constant along this part of the divisor by local product coordinates, orientation fixed. Thus it is zero on the punctured sheet connected to such a transverse meeting.

Apply this fact near each original collision $p$ on $\gamma$. For **every** $t$ sufficiently close to $z$ and each $a\ne i$ in this cluster, the equations
$$
                         \lambda_a=\lambda_i=t
$$
have a unique nearby simultaneous solution $q_{ai}(t)$ by independence and the complex inverse function theorem. Additional labels may meet there too. For each label in the cluster the local sheet $\lambda_a=t$ is a smooth graph over a disk in a complementary coordinate, and removing its intersections with the other sheets only punctures that disk at finitely many points. More explicitly one can use $(\lambda_a,w_a)$ coordinates, take a small product neighborhood, then restrict all points under consideration to a smaller common neighborhood. All pair intersections near $p$ are unique by the same inverse function theorem. The graph disks contain those intersection points for $t$ sufficiently close to $z$. Thus every individual meridian period that occurs close to $p$ vanishes. This is a statement at nearby times, including nonreal times, not just at the time of the initial collision.

## Deforming the geodesic integral

Take the base point $s=0$ good and away from collisions. Extend $\gamma(s)$ analytically to a thin complex strip around its real arclength circle. This is possible by the analytic geodesic equation and compactness. Along the extension $\lambda_i$ is identically $z$. Use the reference frame with first vector the tangent to $\gamma$ and second vector its oriented perpendicular. Define
$$
              Y(t,s)=P_t(0)^T P_t(s)e_1,
              \qquad Y(t,s)\,ds=P_t(0)^T\gamma^*\omega_t .
$$
On the original real contour the integral of $Y$ is zero on the real time interval by closure. It is holomorphic in time off all the pole values along the contour. In particular it is zero on the open exposing ray, by the identity theorem using a path outside a large disk to the real axis.

Replace small subarcs at each collision by fixed semicircular detours in the complex $s$ plane. Use disjoint disks small enough that the only zeros of any other $\lambda_a(\gamma(s))-z$ there are the central ones. They are simple by independence. For $t\ne z$ sufficiently near $z$ on the exposing ray, both paths avoid the poles. Their integrals agree: the intervening region has at most finitely many isolated poles from the other sheets, each surrounded by a loop with zero $\omega_t$ integral. For a multiple intersection, one can perturb a small transverse disk spanning such a loop to separate its intersections with the sheets. In detail the curve is transverse to each of these sheets by the nonzero derivative at the central zero and continuity. Translate its local complex coordinate parametrization by a small generic constant in the two-dimensional complex chart, keeping the boundary homotopic off the sheets. Each sheet still cuts the disk once by the simple-zero property, and the disk misses the finitely many pair intersections, since the forbidden translations lie in finitely many complex curves. Excision and closedness reduce its boundary integral to the individual meridian periods just proved zero. Multiplication by the single matrix $P_t(0)^T$ does not change the conclusion.

Finally the deformed path is compact and free of any other pole at $z$. Along it $B(t)(T,\cdot)$ is regular at $z$ and $B(z)(T,T)=0$, where $T$ is the analytic tangent. Indeed these Laurent identities hold on a good real subarc by the [closed-leaf calculation](./R940-rational-material-frame-rigidity-for-arbitrary-pole-orders-without-collisions.md#removing-the-whole-pole-from-the-leaf) and continue along the detours by analyticity. By the frame ODE on this fixed path, $P_t(0)^TP_t(s)$ extends holomorphically through $z$ with initial matrix $I$, and its first column there is $e_1$. Thus the integral on the deformed path tends to
$$
                     e_1\int ds=e_1\,\operatorname{length}(\gamma),
$$
contradicting its vanishing on the ray. This rules out every moving label. The fixed-pole finite-dimensional argument finishes the proof.

The local period argument only needs transverse, non-null sheets and the simple-pole representation of the **connection**. The orders of the poles of the actual material rotations have not been restricted. The global reduction to this setting used analytic pole labels on an unbranched finite cover. It does not address arbitrary algebraic branching of the moving singularities.
