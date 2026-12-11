# R1709. Three moving arms of a polar disk with a common metric and a full signed tube

**Proved on a disk.** One fixed member of [R1707](R1707-a-nonrotational-polar-disk-entering-a-full-cone-with-independently-bendable-windows.md) has a motion of an entire regular polar disk, including three complete cylindrical returns to the slanting boundary pieces below. Its initial diameter is below $2.75$, its full Euclidean material displacement exceeds $.645$ and its final diameter exceeds $3.07$. At every time the signed normal map is injective and regular through $.285$. In particular the image change exceeds $.16$ in Hausdorff distance after any rigid registration. The disk has boundary. The signed tube is a statement about the surface normals, with no claim about nearest points past a free edge.

If this same movie has a closed embedded continuation with initial whole diameter at most $2.85$ and all-time reach at least $.285$, then the full material and image requirements follow immediately. This places the next task at the actual boundary. The initial positions of three of its portions are specified below together with their entire time-dependent frames.

## Exact material data

Take $m=3$ in R1707 and rescale once for developed inner radius $R=1$. Write $p$ for the final radial slope of the polar disk. Use the members with $p$ sufficiently close to one from below, so the cone width $.79$ is strictly allowed. All subsequent statements hold for each sufficiently close choice. We use the limit to prove inequalities on these actual members. Their metric is exactly preserved before taking any limit.

Rotate the angular origin so the contacts with the three tangent lines in R1707 are at $u_j=2\pi j/3$, $j=0,1,2$. The position and frame at each successive contact are obtained by a physical rotation of $2\pi/3$ around the vertical through the pole, by the initial frame and the angular period of the second form. At all three windows use (8) of R1707 with the following common choice. Put $\kappa=3.45$, $\varepsilon=.001$ and let $k_0$ denote the initial normal curvature there **in the rescaled units**. Take
$$
 \beta'(w)= k_0+(\kappa-k_0)\chi(w/\varepsilon),\qquad \beta(0)=0,
$$
where $\chi$ is smooth nondecreasing, zero on $(-\infty,0]$ and one on $[1,\infty)$. One explicit choice is $\chi(s)=f(s)/(f(s)+f(1-s))$ with $f(s)=\exp(-1/s)$ for $s>0$ and zero otherwise.

On the cone the metric is $dv^2+p^2(1+v)^2du^2$. Keep the full pole and a fixed material domain extending on the cone to a smooth graph $v=V(u)$. Write $q=u-u_j$ near the $j$th arm and put
$$
 d(q)=1.78\cos(.5)/\cos(pq-.5).
$$
Set $1+V=d(q)$ for $|q|\le.004$, interpolate to $1.78$ over $.004<|q|<.008$, retain $1.78$ through $|q|\le.08$, interpolate to $1.10$ over $.08<|q|<.16$ and keep $1.10$ everywhere else. Each interpolation uses the convex combination with the second weight $\chi$ of the normalized interval coordinate in $|q|$. In particular $0<V<.79$.

Let $F$ be the fixed spatial development on the whole disk including the complete cone through $.79$. The material immersion at time $t$ is
$$
 F_t(s,u)=F(s,u+t),\qquad 0\le t\le .94 ,
$$
with the same formula using $v$ on the cone. One can counterrotate the entire scene if desired. The full domain is independent of $t$. The metric is exactly common since the angular shift preserves the metric on the larger disk. At the pole this shift is a planar rotation of the smooth coordinates. The family is strongly continuous in spatial $C^2$ by compactness and $C^2$ regularity on the larger disk.

## Normal control over the entire sweep

First work on the larger disk in the limit $p\to1$. By R1707 the limiting surface is the horizontal disk of radius $1.79$ with three windows bent by the formula above with $k_0=0$. For each window use the local horizontal unit axes $e_j,t_j$ at its contact with the unit circle and the upward unit vector $h$. With $w$ the outward horizontal material distance from its tangent line and $y$ the coordinate along that line, the position is
$$
 X(w)e_j+y t_j+Z(w)h,\qquad
 X=1+\int_0^w\cos\beta,\qquad Z=\int_0^w\sin\beta .
$$
Here $w\ge0$, $(1+w)^2+y^2\le1.79^2$. Its upward-oriented continuous normal is $-\sin\beta\,e_j+\cos\beta\,h$, including past the vertical tangent. The angle stays in $[0,\kappa\cdot .79]$ with upper endpoint below $\pi$.

Every offset $|\sigma|\le.285$ of a point at $w>0$ projects to $X_\sigma=X-\sigma\sin\beta>1$. To prove this, integrate
$$
 X_\sigma-1=\int_0^w (1-\sigma\beta'(a))\cos\beta(a)\,da .
$$
Before the angle reaches $\pi/2$ the result is immediate. Afterwards compare the integrand with $(1/\kappa-\sigma)\beta'\cos\beta$. Their difference is nonnegative before $\pi/2$ and zero afterwards, since the angle increase has reached its full rate before that turn. The comparison integrates to $(1/\kappa-\sigma)\sin\beta(w)>0$.

Within one window, two coinciding offsets must have the same $y$. For $w_1<w_2$, project the unoffset displacement onto the tangent of angle $(\beta(w_1)+\beta(w_2))/2$. Its component is at least
$$
 \frac{2}{\kappa}\sin\big((\beta(w_2)-\beta(w_1))/2\big)
$$
by the bound on the turning rate and the positivity of the cosine throughout this interval of directions. The two offsets could remove at most $2(.285)$ times that sine, which is strictly less if the angle changes. At equal angles the full intervening length survives instead. This proves injectivity in one window.

For any other window direction the horizontal component of an offset in the first window is at most
$$
 -X_\sigma/2+(\sqrt3/2)|y|
 \le -1/2+(\sqrt3/2)\sqrt{1.79^2-1}<1.
$$
There are no cross-window coincidences. On the plane outside the windows all horizontal components along their three radial directions are at most one. This leaves only the shared joining lines, where the data agree. The limiting normal map is injective. Its differential is invertible since $.285\kappa<1$. The $C^2$ convergence on the complete larger disk implies $C^1$ convergence of the normal maps, with fixed coordinates obtained by smoothly adjusting the meridian parameter inside the polar disk and using $v,u$ on the cone. The adjustment can equal a constant translation of the meridian parameter near the seam and a linear scaling at the pole. Injectivity and regularity persist by compactness and uniform local invertibility, also at the edges by considering a slightly wider domain. Restricting the larger disk then proves the same normal bound simultaneously for all times.

## Size and marks in the same units

We give the bounds first on the limit configuration. On every window
$$
 \left|X-1-\frac{\sin(\kappa w)}{\kappa}\right|\le\kappa\varepsilon w,\qquad
 \left|Z-\frac{1-\cos(\kappa w)}{\kappa}\right|\le\kappa\varepsilon w .
$$
The initial portions at developed radius at most $1.10$ have horizontal radius at most $1.10$, since $1\le X\le1+w$. Every other point belongs to one of the three arms, with $|y|\le1.79\sin(.16)<.287$. Here $X<1.294$ and the horizontal radius is below $1.326$. The height of the whole disk is in $[0,.583]$. Thus its initial diameter is at most $\sqrt{4(1.326)^2+.583^2}<2.73$.

Use the three marks $q=0$, $1+v=1.78$. Initially their horizontal radius is $X(.78)<1.130$. At $t=.94$ they have
$$
 w=1.78\cos(.94)-1\in(.049,.051),\qquad y=1.78\sin(.94) .
$$
The horizontal radius exceeds $1.778$. Indeed $1+w-X\le\kappa^2 w^3/6$ by integrating $1-\cos\beta$ and using $0\le\beta(a)\le\kappa a$. At each endpoint the marks form an equilateral triangle at a single height. Their centroid-subtracted root mean square radius therefore changes by more than $.648$. The reverse triangle inequality bounds the maximum displacement after every ambient Euclidean registration below by this change, including improper orthogonal maps. Also the final diameter is at least $\sqrt3$ times the final radius.

All the required inequalities are strict and persist for the true disks, giving the stated $.645$ displacement and $3.07$ final diameter. Hausdorff distance bounds half the absolute diameter change from below, so the disk images change. Any completion with the indicated whole initial diameter retains the marked lower bound and has image change greater than $.11$, using only those marks in its final image.

## Actual straight cuts in the material

On $|q|\le.004$ the outside boundary is a straight segment of the plane development, namely
$$
 (1+v)\cos(pq-.5)=1.78\cos(.5).
$$
At time $t$ the window coordinates on this segment are
$$
 w=(1+v)\cos(p(q+t))-1,\qquad y=(1+v)\sin(p(q+t)).
$$
They have $w>.037$ uniformly and hence lie in the region of constant cylindrical curvature. Along increasing arclength on the cut the derivatives are
$$
 (w',y')=(-\sin(.5+pt),\cos(.5+pt)).
$$
In particular the segment stays transverse to the ruling direction, with the absolute first component exceeding $.47$. The physical derivatives in the two flat coordinates are
$E_0\cos\beta+N_0\sin\beta$ and $T_0$ in the notation of R1707. The second form is $\kappa\,dw^2$ there. This specifies the full data for an attachment without prescribing a curvature jump.

## Why the larger material disk was cut back

One might also keep the three intervening points at developed radius $1.79$ and material angles halfway between contacts in the initial position. They are on the unbent part of the limiting disk with parallel normals. In a closed extension of reach at least $D_0/10$, where $D_0$ is its initial diameter, any two balls of radius $D_0/10$ tangent on the interior side fit in the enclosed body. The distance between their centres is at most $.8D_0$. In the limit those three centres are at pairwise distance $\sqrt3\cdot1.79$. This would require $D_0\ge\sqrt3\cdot1.79/.8>3.87$, whereas curvature $\kappa$ imposes $D_0\le10/\kappa<2.90$. The estimates persist on sufficiently close actual members, since the normals converge and the diameter upper bound is uniform. The moving arms instead start in the bent sectors and reach out later. This removes that particular initial obstruction. It does not establish the existence of the rest of the surface.
