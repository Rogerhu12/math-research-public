# R426. Two-sided normal balls on the entire exact polar disk

**Proved, intermediate.** On the entire embedded polar disk of [the regular-pole continuation](../notes/2026-12-06-e68bc6c3-amplitude-regular-pole.md), including its outer boundary, all ordered pairs satisfy
$$
 |Q-P|^2\ \ge\ .32\,|\langle N(P),Q-P\rangle|.
$$
In particular both open ambient balls of radius $.16$ tangent in the surface-normal directions at $P$ miss the whole disk. The quarter-turn family inherits the same bound. At a completion of diameter below $4.7$, these disk-to-disk pairs already pay the required $.03D$. Pairs involving a point on a complementary cap require separate control. The conclusion concerns the two surface normals at boundary points.

## Reduction to vertical plane sections

The entire polar disk is a graph over the closed strictly convex domain bounded by its projected parallel at $r=.80$. This follows from the positive Jacobian, strict nesting, and regular pole proved for the [annulus](../notes/2026-12-06-e68bc6c3-amplitude-exact-annulus.md) and disk. Write $N_z>0$ for its upward normal component and $k_*=\max(|k_1|,|k_2|)$. We will prove $k_*/N_z<6.25$ everywhere.

Take distinct $P,Q$ on the disk. Their projections determine a horizontal straight segment inside the domain. Its lift is a curve in a vertical plane and, in horizontal coordinate $u$, is the graph of a $C^2$ function $g$. If $\beta=\arctan g'$ is the inclination of its tangent, its upward planar normal $n$ has vertical component $\cos\beta$. The projection of $N$ onto this vertical plane equals $\xi n$ where $\xi=N_z/\cos\beta$ lies in $(0,1]$. For the unit tangent $T$ of the plane curve and its signed planar curvature $\kappa$,
$$
 \mathrm{II}(T,T)=\xi\kappa,\qquad
 |\kappa|\le k_*\cos\beta/N_z\le 6.25.
$$

Here is the global tangent-circle argument. Translate the point of tangency to $(0,0)$, and set $u_0=\sin\beta(0)$, $w_0=\cos\beta(0)$. The circle of radius $b=.16$ tangent from above has center $(-b u_0,b w_0)$. Its lower graph over the horizontal diameter interval is $G(u)=bw_0-\sqrt{b^2-(u+b u_0)^2}$. On its interior,
$$
 \frac{G'}{\sqrt{1+(G')^2}}=u_0+u/b,\qquad
 \left(\frac{g'}{\sqrt{1+(g')^2}}\right)'=\kappa .
$$
Integration first bounds the normalized slopes, then the ordinary slopes by monotonicity, and then $g\le G$ on either side of zero. More explicitly $g'\le G'$ for $u>0$ and $g'\ge G'$ for $u<0$. Points outside the horizontal diameter interval already miss the open ball. Applying the same argument to $-g$ gives the lower tangent circle. Thus $|Q-P|^2\ge2b|\langle n(P),Q-P\rangle|$. Multiplication of the right side by $\xi(P)\le1$ gives the claimed spatial inequality. The proof applies to endpoints by continuity.

## Simultaneous numerator and denominator

On $.01\le r\le .80$ the [224-bit outward-rounded program](../notes/2026-12-06-e68bc6c3-amplitude-disk-normal-balls.mjs) verifies $k_*/N_z<5.516$ across each entire radius and angle cell. The program reuses the certified period-root bracket, radial Taylor steps, Picard tests and metric of the annulus. On every cell it computes the orthonormal normal matrix entries $L,M,T$ and $N_z$ and uses the smaller of the absolute row-sum bound and
$$
 k_*=\frac{|L+T|+\sqrt{(L-T)^2+4M^2}}2 .
$$
It divides that bound by the positive lower endpoint of $N_z$ on the same cell. The following upper endpoints have been rounded further upwards.

|Radial interval|Upper bound for $k_*/N_z$|
|---|---:|
|$.70$ to $.80$|2.619|
|$.45$ to $.70$|3.515|
|$.30$ to $.45$|4.316|
|$.20$ to $.30$|4.605|
|$.10$ to $.20$|5.147|
|$.05$ to $.10$|5.445|
|$.03$ to $.05$|5.432|
|$.02$ to $.03$|5.516|
|$.01$ to $.02$|5.054|

On $0\le r\le .01$ the polar-tail proof gives $k_*<6$ and $N_z>.998$ throughout, hence $k_*/N_z<6.013<6.25$. This includes the removable pole by continuity.

## Source identity and execution

The small supplementary program is committed above with Git blob `4bbfafdec7fcfb638794d338532038c228ea7ce5`; it imports the exact-annulus kernel with Git blob `632ac4030ed6600fdee62ded283645cfce44d82d`. Run it with `node` from the topic's `notes/` directory. The successful native run used the displayed exact decimal initial bracket, all specified closed radial cells and the 224-bit outward arithmetic of R424. Printed decimal values are rounded presentation only; each asserted geometric inequality is tested against exact integer endpoints. Reproducible arrays are not retained. This result is an intermediate theorem and is not a closed-surface completion.
