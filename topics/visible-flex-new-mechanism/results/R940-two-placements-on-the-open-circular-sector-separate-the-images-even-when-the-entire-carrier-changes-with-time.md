# Two possible placements on the circular sector suffice even for a moving carrier

Take the [true circular sector](./R940-a-literal-positive-width-surface-of-revolution-on-the-new-signed-ring-has-its-full-swept-metric-and-an-image-witness.md) with the two vertical mirrors at the endpoints of a motion. In contrast to a reparametrization of one static carrier, the two unmarked regions need not agree, and their volume centroids may be at different heights. In particular one can use the [moving two-lid construction](./R940-moving-the-two-complete-lids-in-a-rotating-chart-forces-a-finite-nonradial-material-spectrum-and-a-time-enclosure.md). Suppose we have a continuous family of closed $C^2$ embeddings with a continuous spatial $C^2$ dependence, one relative Gram bound $\epsilon$ for the entire material domain and time interval, and strict reach and initial diameter margins
$$
 \inf_t\operatorname{reach}(F_t)>.1D(F_0),\qquad D(F_0)<.8845/.3 .
$$
Assume the material translation $\theta\mapsto\theta+t\pi/2$ on the waist, the four waist marks, and the actual open circular sector with its fixed metric through the whole sweep, as in that construction. Both endpoint images have the two mirrors, with vertical intersection the $z$ axis. Assume the outward orientations of the sector agree with its given frame.

A fixed sufficiently small positive bump height and just **two** candidate angular placements suffice to guarantee noncongruence at time one without losing the other listed conditions. This decision does not require knowing which Euclidean rigid motions preserve a lid, nor even whether the endpoints were already congruent.

## Construction and central moments

Use two alternative material centers of signed waist arclength $-P/2+d$ and $-P/2-d$ from the short axis $Q$, with $d=.004$. Choose exactly the same localized outward normal displacement in the two local charts. Use support half-width below $.001$ in arclength and meridian half-depth below $.0003$, even in angular displacement from its center, nonnegative and not identically zero. Both placements sweep inside the protected arc from the preceding result, under rigid rotations about the vertical through $O=(0,b-\rho_*,0)$ in space. The added volumes have one common mass $m>0$ at unit density, one common internal central moment and a centroid of common height. The horizontal projection of that centroid is at distance $\lambda>0$ from $O$ on the angular center ray by symmetry and narrowness. All of this is true for either endpoint and either placement, by the literal open patch and uniform smallness.

Write $V_i$ for the original volume at $i=0,1$. If $V_0\ne V_1$ either placement suffices by volume. Otherwise put $V_0=V_1=V$. For a choice of offset $e=\pm d$, let $L(e)$ be the final minus initial central second moment of the two modified bodies. The original centroids are on the $z$ axis. Put $c=b-\rho_*\ne0$. By decomposing the central second moment of the union about the two individual centroids,
$$
 L(e)=L_*+\frac{2Vm}{V+m}c\lambda
 \left(\cos((P/2+e)/\rho_*)-\cos((-P/2+e)/\rho_*)\right).
$$
Here $L_*$ includes the original difference of central moments and the possibly different squared vertical offsets. It is independent of the placement. Thus
$$
 L(d)-L(-d)=-\frac{8Vm}{V+m}c\lambda\sin(P/(2\rho_*))\sin(d/\rho_*)\ne0 .
$$
At least one absolute difference is at least half the absolute right side. This also handles accidental cancellation of the offset term by real changes in the rest of the moving sphere. No congruence of the boundaries is possible for the selected placement because it would carry the bounded regions onto each other.

## Effect on the other conditions

Both choices leave all four material labels untouched and therefore preserve the long-to-short lower bound $.8845$. Replace the target by the true displaced metric on the chosen patch, with no other alteration. It agrees on an open collar of the support with the original metric. Time translates this material patch by a rigid motion, so the same relative bound holds. Uniform smallness in $C^2$ and the strict margins preserve embeddedness, the tube and the diameter bound, by the two-point argument in the cited sector proof applied over the compact time interval. If used in a refinement, the chosen patch, its amplitude, the modified metric and the time range must all be held fixed. This argument gives no convergence of the remaining chart equations.
