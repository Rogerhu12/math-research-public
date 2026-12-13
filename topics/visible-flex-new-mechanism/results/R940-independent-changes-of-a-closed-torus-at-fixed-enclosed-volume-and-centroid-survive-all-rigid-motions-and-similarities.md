# Independent changes of a closed torus at fixed enclosed volume and centroid

## Two explicit whole movies on the eighth physical torus

Take the integer world selected at index 8 in [the eighth half-density family](R940-critical-chords-and-time-dependent-physical-scales-of-two-genuinely-rolling-quintic-tori.md). Its 435 physical time intervals have a complete two-sided tube of radius $r=D_{\rm cap}/10$. Against one fixed material metric $g$ its complete relative squared-length error is at most $337/1024$. The two marked endpoint bounds exceed $0.30881183D_0$ and $0.57679650D_0$. The initial and terminal *material embeddings* in the construction below are the original embeddings, so the original positive unmarked endpoint displacement is also retained. The deformation concerns every material point. It uses no re-registration.

Let $c_t$ be the centroid of the bounded Euclidean domain enclosed by $X_t$. Let $\chi$ interpolate the four values $0,1,1,0$ at the physical knots $8,9,10,11$ and vanish elsewhere. Choose two distinct coordinate axes $i,j$. For a constant $u>0$ and a continuous scalar function $0\le z(t)\le u\chi(t)$ put
\[
 Y^z_t=c_t+(1+u\chi(t))^3 D_z(X_t-c_t),\qquad
 D_z=\operatorname{diag}(1+z,(1+z)^{-1},1)
\]
in axes $i,j,k$. At each fixed time **all choices of $z$** have the same physical centroid $c_t$ and the same enclosed volume $(1+u\chi)^9|\Omega_t|$. The volume curve may vary with time. The affine singular-value bound for reach gives
\[
 \operatorname{reach}(Y^z_t)\ \ge\
 (1+u\chi)^3(1+z)^{-3}r\ \ge r .
\]
The smallest differential stretch is at least one and the largest is at most $(1+u)^4$. Consequently the single original material tensor works throughout with error
\[
 E(Y^z,g)\le (1+337/1024)(1+u)^8-1.
\]
For $u=2^{-26}$ this is below $0.329102$, and for $u=2^{-14}$ it is below $0.33$. Both bounds include the full spatial and time continua. The first and last embeddings coincide with their corresponding old embeddings. These error bounds are above one ppm.

## Which shapes can a fitted similarity identify?

For the actual enclosed domain take the signed moments $V=\int 1$, $M_i=\int x_i$, $I_i=\int x_i^2$ and $W_i=VI_i-M_i^2$. Reversing orientation changes none of the positive $W_i$. At knot 9 choose an axis with largest $W_i$ and another with smallest $W_j$, with distinct indices even when the moments coincide. The centered trace of inertia divided by volume to power $5/3$ is invariant under every translation, positive scale and orthogonal map. For the new shapes its value is
\[
 Z(z)=\frac{(1+z)^2W_i+(1+z)^{-2}W_j+W_k}{|V|^{8/3}} .
\]
Thus $Z$ strictly increases on $u/2\le z\le u$ at knot 9. The strict inequality persists for a positive interval of the physical time edge following knot 9.

Here are direct rational bounds for that interval. Use the normalized coordinate $\tau\in[0,1]$ on edge $9\to10$. Let $b$ bound the absolute values of all three coordinates on that edge, $B$ be the volume of an enclosing rectangular box and $L$ the product of upper bounds for $|X_\tau|,|X_1|,|X_2|$ in the unit-period material coordinates. The transport formulas give $|V'|\le L$, $|M_i'|\le bL$, $|I_i'|\le b^2L$, hence $|W_i'|\le4b^2BL$. These estimates use the original cardinal arrays and their first differences and include both endpoint arrays. Put $a=(1+u/2)^4$, $m=aW_i(0)-W_j(0)>0$. For
\[
 0\le\tau\le w=\min\{1,m/[8(a+1)b^2BL]\},
\]
with $w=1$ for a zero derivative bound, one has $aW_i(\tau)-W_j(\tau)\ge m/2$. If $d$ is the sum of the three lengths of the control bounding box, then $|V|^{8/3}\le d^8$, and
\[
 Z'(z)\ge m/[(1+u)^3d^8]
\]
on the whole specified time and parameter rectangle. In particular, within this interval any two continuous choices in $[u/2,u]$ with distinct values at a time give distinct simultaneous physical shapes even after independent similarities. For a literal pair take the baseline $u\chi/2$ and add $32u\,x^3(1-x)^3$, $x=\tau/w$, only on that subinterval. At its midpoint the parameters differ by $u/2$.

The result also gives a positive **Hausdorff** price. Take $D=(1+u)^4d$, $h_0=r^2/(4D)$ and $A_*=(D+2r)^3/(2r)$. The radius-$r$ tube volume of a torus is $2rA$ by Gauss–Bonnet and is bounded by the box volume $(D+2r)^3$. The physical domain contains an interior radius-$r$ ball (or all radii approaching $r$). If the distance between two images after fitting a similarity of scale $s$ to the second is $h\le h_0$, then $s\ge(2r-2h)/D\ge r/D$, and $h<\min(r,sr)$. The smaller enclosed volume has cube root at least $r^2/D$. The bounded sides differ on volume at most $2hA_*$ by the [two-sided tube comparison](R940-a-continuum-of-distinct-rolling-torus-movies-in-one-certified-material-metric-window.md). The uniform centered variance on two domains differs by at most $(D+2h)^2$ times their total variation, using on each side the other's minimizing centroid. Allowing also for the normalizing volume gives
\[
 |Z_1-Z_2|\le (5/3)(D+2h_0)^2\,2A_*(D/r^2)^5 h.
\]
The minimum of the resulting slope ratio and $h_0/u$ gives $c>0$ for which every fitted similarity costs at least $c|z_1-z_2|$, including the case $h>h_0$.

The [computation](../scripts/r940_change_the_full_physical_eighth_torus_at_fixed_centroid_and_volume_and_measure_the_actual_solid_harmonic_rank.py) binds the old complete geometry, the 37-box completion of the global metric certificate, the integer world array, clock and fixed metric. It reconstructs all seven signed moments at knot 9 by rational polynomial integration, geometric bounds, multiple primes and an additional independent prime. Its source also selects a square determinant of 17 solid harmonic evaluations at true material feet over a prime field.

## Arbitrarily many independent time functions on the same physical input

Fix a finite $N$ and any positive allowance above the old metric error. In the middle of the movie insert an arbitrarily small smooth positive isotropic dilation, equal to one outside a chosen time interval and strictly larger than one on a smaller interval. The closed middle images then have a uniform reach margin above $r$. A sufficiently small ambient perturbation in spatial $C^2$ preserves that margin, by the two-point reach inequality for ambient maps. Its metric change can be kept below the given allowance. The endpoints keep the exact original marked embeddings and physical diameter.

For each time in a compact interior interval choose a compactly supported vector field $V_t$ smooth in space, continuous in time, with $V_t\cdot N_t>0$ on the middle images. Such fields are made by approximating the continuous unit normal in local space-time neighborhoods and combining by a partition of unity. Given any finite list of linearly independent harmonic polynomials $H_1,\ldots,H_d$, use the simultaneous ambient maps
\[
 x\longmapsto x+\sum_j b_j H_j(x)V_t(x).
\]
At $b=0$ the derivative of the shape moments $\int_{\Omega_b}H_i$ is
\[
 \left[\int_{\partial\Omega} H_i H_j (V_t\cdot N)\,dA\right]_{ij}.
\]
This matrix is positive definite. A real harmonic polynomial vanishing on the entire closed boundary vanishes in the connected bounded component by the maximum principle, and hence everywhere. Compactness gives a uniform inverse and a uniform small target ball on each chosen closed time interval. A parameter version of the finite-dimensional inverse function theorem only requires continuity in time. Zero changes on an end collar give the unchanged physical input there. All time functions can in particular have support strictly inside the chosen interval.

Use first the constant, the three linear harmonics, and five trace-free quadratic harmonics. Their finite moments fix enclosed volume, centroid, and the trace-free part of the centered second moment, respectively. If its spectrum needs separating at the chosen time, prescribe an arbitrarily close common trace-free matrix with simple spectrum and realize it by the same first nine loads. Simplicity persists on a smaller interval. On this interval select a continuous unit eigenvector $e_t$ of one ordered eigenvalue of that common matrix. For each even degree $d=4,6,\ldots,2N+2$ append the harmonic polynomial
\[
 |x-c_t|^d P_d\!\left(e_t\cdot(x-c_t)/|x-c_t|\right)
\]
with its polynomial value at the origin. Distinct degrees keep the full list independent. Prescribe the first nine moment functions identically for all choices. Prescribe the remaining $N$ moments with arbitrary sufficiently small continuous increments of compact time support. A similarity between two resulting shapes at a given time must have scale one by the common positive volume. Their centroids determine its translation. Its orthogonal part preserves the common trace-free centered second moment with simple spectrum, and so carries $e_t$ to $\pm e_t$. Each selected even zonal harmonic is invariant under this action. Different moment vectors therefore give different unmarked shapes under all similarities at every time at which they differ.

This construction works on the eighth torus with its original fixed $g$, initial diameter, complete rolling radius and signed and unmarked endpoint bounds. For each fixed $N$ its allowed size is positive and can depend on $N$. The explicit one-coordinate bound above has a rational implementation. The general finite-coordinate result does not give a single amplitude independent of $N$ or bring the reported global metric error down to one ppm.
