# Directed full-domain diameter and auxiliary contact caps for a closed ribbon

Let $\gamma$ be the unit-speed solution of the validated quarter-frame problem with signed curvature $\kappa$, unit torsion and period $4h$. Use the entire compact material domain $(s,u)\in\mathbb R/(4h\mathbb Z)\times[-w,w]$, $w=3/200$. The same root enclosure is used for every label. Write $d=\sqrt{1+u^2}$,
$$
 P=\gamma+uB,\qquad n=(N+uT)/d,\qquad c=P-rn .
$$
Add finitely many fixed centers $z_j$ of squared physical radius $q_j^2\le r^2$. Every input binary64 coordinate and squared radius of an auxiliary site is interpreted as its exact dyadic value.

## Uniform interpolation bounds

On each polynomial Hermite piece, bound $|\kappa|\le K$ and $|\kappa'|\le K'$ using the Bernstein coefficients of the cubic and its derivative over the full certified parameter box. Reflections at the quarter and half periods preserve these absolute bounds. Set
$$
 N_s=\sqrt{1+K^2},\quad N_{ss}=K'+K^2+1+wK,\quad N_{uu}=1+3w+2w^2 .
$$
These numbers bound the indicated derivatives of the unit normal. Indeed,
$n_s=(-\kappa T+B+u\kappa N)/d$, and differentiating once gives
$$
 n_{ss}=\kappa'(-T+uN)/d-\kappa^2n+(-N+u\kappa B)/d.
$$
Also $n_u=(T-uN)/d^3$ and $n_{uu}=((2u^2-1)N-3uT)/d^5$, hence $|n_u|\le1$.
Define
$$
 C_s=\sqrt{1+w^2}+rN_s,\quad C_u=1+r,\quad
 C_{ss}=K\sqrt{1+w^2}+w+rN_{ss},\quad C_{uu}=rN_{uu}.
$$
Since $P_{ss}=\kappa(N+uT)-uB$, these bound the center's corresponding derivatives. With mesh spacing $\Delta s=4h/m,\Delta u=2w/(l-1)$, tensor linear interpolation on each panel has Euclidean error at most
$$
 E_c=(C_{ss}\Delta s^2+C_{uu}\Delta u^2)/8 .
$$
This follows from the one-dimensional error bound via its Green kernel of total absolute mass at most step squared divided by eight, applied successively. Linear interpolation is a contraction for the supremum norm. No mixed derivative is required. The same argument applies to scalar caps below.

## Diameter

Enclose the true values $c,n$ at every material node by the validated Frenet propagation. Round their coordinates to integers with scale $S=2^b$ and certify Euclidean errors $e_c,e_n$ by taking the largest directed axis discrepancy times $\sqrt3$. Round each auxiliary $z_j$ independently with Euclidean error at most $e_z$. Let $d_0^2$ be the exact largest squared distance in this joint integer point cloud divided by $S^2$. A pair of integer boxes is discarded only if the sum of the three largest possible squared coordinate differences cannot exceed the current realized maximum. Every other leaf pair is enumerated. The guard $3\max_i(\operatorname{range}x_i)^2<2^{63}-1$ bounds all squared sums. Any convex combination of panel corners has distance at most $d_0$ from any other such convex combination or rounded auxiliary, by convexity of the norm in both arguments. Therefore
$$
 \operatorname{diam}\{c(s,u),z_j\}\le d_*:= d_0+2(\max(e_c,e_z)+E_c).
$$
Every point of the half-shrink solid lies within distance $r$ of the convex hull of its generating centers. This follows directly from the representation by convex means of balls. Their squared physical radii after mixing are the weighted mean of $q_i^2$ minus half the variance of the centers, at most $r^2$. This is valid also for a compact continuum of generators, by compactness of its finite-dimensional lifted convex hull. Consequently $D\le d_*+2r$. If the maximizing integer pair consists of two original centers, the full solid contains the original radius-$r$ balls, giving $D\ge d_0-2e_c+2r$. A certified labelled-band witness $m$ therefore suffices for the closed-carrier material diameter threshold whenever $m>3(d_*+2r)/10$ and the carrier realizes those labels and motion.

## All auxiliary jets

For a specified auxiliary center the largest admissible squared radius at a mark is
$$
 G_z(s,u)=r^2+\tfrac12|z-c|^2-2r\,n\cdot(z-c).
$$
The first directional derivative of the last term has no $n\cdot c_i$ contribution because $c_i=P_i-rn_i$ is perpendicular to $n$. With $|z-c|\le d_*$, the absolute pure second derivatives are bounded by
$$
 H_{ss}=C_s^2+d_*C_{ss}+2r(d_*N_{ss}+N_s C_s),\qquad
 H_{uu}=C_u^2+d_*C_{uu}+2r(d_*N_{uu}+C_u).
$$
Write $G_0$ for the smallest integer-node evaluation, retaining the exact dyadic $r$ in the inner product and quadratic. For $\epsilon=e_c+e_z$, absolute evaluation error at any node is bounded by
$$
 e_0=(2d_*\epsilon+\epsilon^2)/2+
    2r(e_n d_*+(1+e_n)\epsilon).
$$
The interval
$$
 [G_0-e_0-(H_{ss}\Delta s^2+H_{uu}\Delta u^2)/8,\ G_0+e_0]
$$
contains $\min_{s,u}G_z$. The upper endpoint uses an actual node. A lower endpoint at least $q_j^2$ establishes its contact constraint at every label. An upper endpoint below $q_j^2$ rules out this fixed weight, independently of all other sites. Every proposed reduced weight defines a new skin and needs its own complete geometry and topology validation.

The implementation optionally saves all addressed integer nodes and dyadic upward bounds for $e_c,e_n,E_c,C_{ss},C_{uu}$, the exact auxiliary binary64 data, scale, shape and input hashes. This cloud also encloses every continuous generator by the convex hull of the four rounded corner positions plus a Euclidean ball of radius $e_c+E_c$. The full material domain and its cyclic seam are included. The independent original-to-original jet calculation addresses two moving labels. Neither contact test supplies a closed intrinsic motion or a reach bound for the continuous completed skin.


## Actual continuous bounds and corrected weights

The certified-root run [46921962104/job143605769090](https://github.com/Rogerhu12/math-research-public/actions/runs/46921962104/job/143605769090) gives $D\le2413285256921/1099511627776$ on $4096$ by $11$ true nodes with their full-domain remainder. Two true original radius-$r$ balls give the independent lower bound $D>2.1948558264800012$. Thus the finite point-cloud diameter is insufficient for this continuous completion.

The former first auxiliary orbit is incompatible, the second orbit is inconclusive at its unchanged weights, and the final orbit is compatible everywhere. In the three four-site orbits, respectively, the exact common squared weights
$$
 q_1^2=331303815295/4398046511104,\qquad
 q_2^2=205487401947/4398046511104,\qquad
 q_3^2=\text{the received exact binary64 value }0.060416556453568915
$$
do not exceed the original weights or any of the four corresponding directed lower caps. Hence these revised auxiliary sites satisfy every continuous contact condition. Combining this fact with the [actual all-original-pair certificate](whole-continuous-ribbon-rolling-jets-by-a-local-normal-extension.md) establishes the full contact hypotheses for this new compact continuous generating family. Its reach, topology and closed metric motion do not follow from contact alone.

The former material lower witness falls short of three tenths of this directed upper diameter by about $7.5994\cdot10^{-5}$. This is a failure of the particular sufficient witness, not an upper bound on the true best material displacement. The necessary exact Hermite source is preserved without recomputation in [the addressed original NPZ bytes](../computations/exact-true-hermite-source-20261202.json), and the directed caps and cloud identity are in [the actual compact state](../computations/continuous-all-label-and-fifth-returns-20261202.json).
