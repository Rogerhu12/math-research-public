# R2220. Full-metric refinement on a fixed 98 percent of the thick sphere, with all remaining material still below one ppm

There are $C^2$ embedded movies on the same material sphere, with the same initial map and the same full physical images as R2151, whose three relative Gram entries converge uniformly to the target on one fixed closed set of initial area greater than $0.98 A_0$. The convergence is uniform in the full original time interval. Every member has whole-sphere relative operator error below $0.90$ ppm. Already the first member has true relative operator error below $10^{-13}$ on a fixed set of initial area greater than $0.9818 A_0$. The uncorrected transition regions prevent this construction alone from giving uniform convergence on the whole sphere.

The construction localizes the outstanding equations into the complements of nested finite unions of material disks. It retains R2151's reach above $.3308$ and both original material and image displacement witnesses. The estimates apply to every point of the stated sets.

## A local material correction with a controlled return to the original labels

Let $G_t$ denote the current material metric and $g_*=F_0^*e$. Start with [R2259's actual whole-sphere bound](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md)
$$
 \|g_*^{-1/2}(G_t-g_*)g_*^{-1/2}\|\le d=7.400849\,10^{-9}.
$$
At a material point $p$ choose smooth chart coordinates with $p=0$, $g_*(0)=I$. On a Euclidean chart disk $|z|\le r$ use the positive symmetric matrix $A_t=G_t(0)^{-1/2}$ and the map
$$
 \psi_t(z)=z+\chi(|z|/r)(A_t-I)z .
$$
Here $\chi=1$ up to $1-\alpha$, is zero near $1$, and $|\chi'|\le1.02/\alpha$. Such a smooth return follows by mollifying a linear ramp contained in the available annulus, shortening its length by less than one percent before convolution. Use the identity outside the disk. On the first stage $\alpha=.009$, $\|A_t-I\|<3.701\,10^{-9}$ and
$$
 \|D\psi_t-I\|\le (1+1.02/\alpha)\|A_t-I\|<4.24\,10^{-7}.
$$
The compactly supported map is a diffeomorphism. In chart coordinates its perturbation of the identity has Lipschitz constant below one, and it equals the identity outside the disk. It therefore maps the disk onto itself.

Choose $r$ small enough that on the entire disk $g_*(z)$ and $G_t(z)$ each differ from their respective center matrices by operator norm less than $10^{-15}$, simultaneously in $t$. Arbitrarily small such disks exist at each point by compact time and spatial continuity. In the core $\psi_t(z)=A_tz$, so the constant part of the Gram error cancels exactly, $A_t^TG_t(0)A_t=I$. Perturbing both metric values by $10^{-15}$ gives relative operator error below $10^{-13}$ throughout the core. On the whole disk use the extreme singular bounds $1\pm4.24\,10^{-7}$ and the extreme center metric bounds $1\pm d$. Including the two neighborhood allowances gives relative error below $9\,10^{-7}$ everywhere. At time zero the entire map is the identity.

## One family of disjoint disks for the whole movie

Perform the selection inside one open mirror octant and reflect it into the other seven. Free disks can be chosen with closures in that octant. In each fixed smooth chart the allowed disks, normalized at their centers as above, are Euclidean ellipsoids of bounded eccentricity on compact subcharts. They give a Vitali covering for the smooth positive reference density. Equivalently, apply the usual disjoint-ball differentiation covering on coordinate patches with the uniformly continuous reference metric; the center-normalized ellipsoids form the regular Vitali family. Take finitely many disjoint disks covering more than $.9999$ of the octant's area, then take their reflected copies. Disks touching only at their boundaries cause no overlap of corrections since each map is the identity near its outer boundary. The reference density in each normalized disk differs from its central value by less than $10^{-14}$ in relative units. Consequently its closed core has more than $(1-.009)^2(1-10^{-13})$ times the area of the disk. The first union $K_1$ of closed cores has initial area greater than $.9818A_0$.

The initial scale and time interval are fixed. The strong spatial $C^2$ dependence on $t$ follows from the finite smooth cutoffs and continuous dependence of the positive matrix roots. All six axis marks and the complete mirror curves retain their old material labels because the supports avoid them. The image at each time is the entire original sphere. The geometry and displacement estimates follow from [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) and the marked witnesses used in [R2196](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md).

## Nested refinement without changing the input

Set $d_j=10^{-13}4^{1-j}$ and use $\alpha_j=10^{-4}2^{-j}$ for $j\ge2$. In the interior of $K_{j-1}$ repeat the same construction for the actual metric obtained at step $j-1$. Its error is already below $d_{j-1}$ there. Select a finite disjoint covering of more than $1-\alpha_j$ of this area, choosing chart disks small enough that the variation of both metric matrices is below $d_j/100$ and their density ratios are within $1\pm\alpha_j/100$. Take the smaller cores with fractional radius $1-\alpha_j$. Their union $K_j$ is compact and lies inside $K_{j-1}$. On it the new relative error is below $d_j$. On the whole new support the positive-root deviation is below $.51d_{j-1}$, and the derivative change is bounded by $.51d_{j-1}(1+1.02/\alpha_j)$. This is below $3\,10^{-9}$ from $j=2$ onward and decreases thereafter. Hence all the new supports stay below the whole-sphere allowance, while the previous metric remains unchanged outside those supports.

The area fraction lost at stage $j$ is less than $4\alpha_j$, accounting for the uncovered part, the annuli and the density variation. Since $\sum_{j\ge2}4\alpha_j=.0002$, continuity from above of the finite initial area gives
$$
 K=\bigcap_{j\ge1}K_j,\qquad \operatorname{area}_{g_*}(K)>.98A_0,\qquad
 \sup_{(t,p)\in[0,1]\times K}\|g_*^{-1/2}(G^{(j)}_t-g_*)g_*^{-1/2}\|<d_j .
$$
Each finite movie is an actual spatial $C^2$ registration. No regularity of an infinite composition is needed for these assertions.

For the signed cell problem there is an exact constraint on the work left over. A new registration supported in a chosen disk maps that disk to itself. Its total physical area therefore stays exactly equal to the old area of that disk. In the orthonormal reference frame write $a$ for its relative area density, $h$ for its Dirichlet half-trace and $s$ for the operator norm of its trace-free part. Pointwise $h-a=s^2/(h+a)$. Thus the disk-average half-trace is the unchanged disk-area ratio plus a nonnegative integrated shear cost. The free physical correction or inter-disk transport must also reconcile these area ratios to obtain the requested whole-sphere refinement. No computed limiting maximum on the exceptional material is asserted.
