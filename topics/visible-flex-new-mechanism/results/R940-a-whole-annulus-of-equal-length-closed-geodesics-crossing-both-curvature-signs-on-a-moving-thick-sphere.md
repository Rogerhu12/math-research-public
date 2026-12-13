# A whole annulus of equal-length closed geodesics crossing both curvature signs on a moving thick sphere

**Proved.** There is a $C^2$-continuous motion of closed embedded $C^2$ spheres with
$$
       D_0<9.91,\qquad \inf_t\operatorname{reach}\ge .995,\qquad
       \delta_{\rm mat}>3.00>.30D_0,\qquad \delta_{\rm E}>1.08 .
$$
One fixed annulus of material area greater than $13.4$ has exactly the same metric at every time. Its complementary components are two disks. Inside the annulus a positive-width band is foliated by simple closed geodesics of one common length. On **each** of these geodesics the following hold.

* Its two long arcs each traverse open sets of both signs of Gaussian curvature, with varying normal curvature in the motion.
* Its spatial image is nonplanar at every time. A pair of marks on the geodesic itself gives the stated material displacement at the last pose.
* One can use its arclength and the neighboring geodesic label as orthogonal material coordinates, including through both full turns joining the long arcs.

The change from the [two long odd turns](R940-two-long-odd-turns-on-a-thick-sphere-with-exact-transfer-across-every-straight-window-of-the-returns.md) is to cross the active transverse region obliquely, and to generate each return on an actual orthogonal wavefront of the common metric. This pays for the entire return in the retained annulus. The two omitted disks include the other sides of the returns. Their complete common metric remains open.

## Starting surfaces and notation

Use $M=1$ of the preceding construction, with $A=10.10$ and $\lambda=1-.95t$. Use smooth ramps in every profile, replacing the quintic ramp on $[0,1]$ there by
$$
         h(r)=\frac{g(r)}{g(r)+g(1-r)},\qquad
           g(r)=\begin{cases}\exp(-1/r),&r>0,\\0,&r\le0.\end{cases}
$$
The rate bounds and all the estimates in that construction use only the symmetry, end values, size and integral of this ramp, so they are unchanged. The smoothness through the plane caps follows from the same normal chart.

Recall that $X=X(\lambda)$ denotes horizontal separation of the two ends of the long side, with
$$
             X(1)<4.073,\qquad X(.05)>10.081.
$$
The first of these is at time zero. Throughout this proof the upper long side is the one on the positive $y$ side of the body. Its material coordinates are $s\in[0,A]$ and $v\in[-.30,.30]$. On $|v|\le .20$ it carries the [reciprocal rectangle](R940-two-opposite-pairs-of-translated-plane-geodesics-on-a-common-curved-rectangle.md), and it continues by straight extrusions up to the two rims. Use the reflection in $y=0$ for the lower long side. This gives the same plane boundary positions and vertical profiles as in the preceding proof. In particular the old joins with the returns still work.

For an angle $0<\sigma<10^{-4}$ and a small $\delta>0$ take
$$
          K(s)=-\theta_0(s),\qquad L(v)=\delta l(v/\sigma),
$$
where $\theta_0$ is the initial horizontal angle from the preceding proof. Choose $l$ smooth, odd, supported in $[-.15,.15]$, with $l'(0)>0$. One example is $l(r)=r\exp(-1/(1-(r/.15)^2))$ for $|r|<.15$, extended by zero. Thus $l'$ also has a negative open interval. Fix $\sigma$ first and then take $\delta$ sufficiently small. All the reciprocal rectangle estimates apply. The common metric of this rectangle tends smoothly to $ds^2+dv^2$ as $\delta$ tends to zero for this fixed $\sigma$. The two plane end regions $s<.001$ and $A-s<.001$, each restricted to either $v<-.15\sigma$ or $v>.15\sigma$, really have Euclidean coordinates $(s,v)$. At such an end the map is
$$
     (s-X/2,\ b,\ Z(v))\quad\text{in the left chart},\qquad
     (s-A+X/2,\ b,\ Z(v))\quad\text{in the right chart},
$$
where $b$ is the fixed half-separation of the two sides and $Z(v)=\int_0^v\cos(L/\lambda)$. In particular $Z(v)-v$ is constant on each of the two indicated vertical intervals. We use arbitrarily short flat extensions of these charts to negative $s$ and beyond $A$.

## A common geodesic strip going across the pulse

Write $s_*=A/2-.70$, and set
$$
     v_-=-s_*\tan\sigma,\qquad v_+=(A-s_*)\tan\sigma,\qquad
     T=(\cos\sigma,\sin\sigma),\qquad W=(-\sin\sigma,\cos\sigma).
$$
The last two vectors are in the $(s,v)$ plane. In the left flat chart start geodesics at $(0,v_-)+q W$, with unit velocity $T$ and $|q|\le\sigma/5$. Run them for a common time
$$
                           D=A/\cos\sigma .
$$
At $\delta=0$ their final points are $(A,v_+)+q W$. The straight trajectories meet the level $v=0$ near $s_*$, and for $|q|\le\sigma/100$ the portion where $|v|\le.15\sigma$ is contained in $|s-s_*|<.20$. This interval is strictly inside the decreasing part of the first lobe of $\theta_0$ and away from its flat end ramps.

For fixed $\sigma$ all these properties with strict margins persist for small $\delta$ by smooth dependence of the geodesic equation, with the terminal points now in a small neighborhood of the indicated line. In particular the $s$ and $v$ velocities stay positive. The trajectories form an embedded strip, since the map from elapsed time and $q$ is $C^1$ close on the compact rectangle to an affine isometry. The initial and final wavefronts are in the two plane charts, in the negative and positive vertical intervals, respectively. We may use the flat extensions mentioned above since the endpoint shifts in $s$ from the reference stations are bounded by $\sigma^2/5+o(1)$ as $\delta\to0$.

For $\epsilon=-,+$ put $s_-=0,\ s_+=A$. Denote the two wavefronts in their charts relative to $(s_\epsilon,v_\epsilon)$ by $p_\epsilon(q)$, and the corresponding terminal or initial unit velocities by $T_\epsilon(q)$. Thus $p_-(q)=qW,\ T_-=T$. At the other end $p_+,T_+$ tend smoothly to $qW,T$ as $\delta\to0$. Both pairs satisfy
$$
                       p_\epsilon'\cdot T_\epsilon=0 .                   \tag{1}
$$
Indeed the scalar product of the geodesic velocity and the variation field has zero derivative along the geodesic by unit speed, and vanishes initially. Crucially, these wavefronts and directions **do not depend on $\lambda$**. The metric is common, and both of the flat charts map to the same fixed coordinate directions in space by translations. We now view $p_\epsilon,T_\epsilon$ as vectors in the $xz$ plane in that order of coordinates.

## Returning the entire strip

Write the old right return relative to its station as $(x(a),y(a))$, $0\le a\le d_0=3.194$. It has unit speed, horizontal displacement zero at each endpoint, and $y(0)=b,\ y(d_0)=-b$. Its end tangents are $(1,0),(-1,0)$. The left return going from positive to negative $y$ is $(-x(a),y(a))$. For the two station points in space use
$$
                      P_\epsilon=(\epsilon X/2,\ 0,\ Z(v_\epsilon)).
$$
On the actual wavefront intervals insert
$$
          Y_\epsilon(a,q)=P_\epsilon+p_\epsilon(q)
                       +\epsilon x(a)T_\epsilon(q)+y(a)e_y.              \tag{2}
$$
At each end this is a rigidly translating patch, with a generally curved wavefront at the right end. By (1), its $q$ derivative is perpendicular to both $T_\epsilon(q)$ and $e_y$. It is nonzero since $p_\epsilon'$ is close to $W$ and $T_\epsilon'$ is small. The $a$ derivative has length one, and the $a$ acceleration belongs to the plane spanned by $T_\epsilon(q),e_y$ and is perpendicular to this unit derivative. Thus the curves of fixed $q$ are exact geodesics. Where the return has straight ends their continuations are the corresponding normal lines of the wavefronts in the two plane charts.

Follow the upper long arc, the right return, the reflected lower arc in reverse, then the left return in reverse. Positions and unit velocities match, and the same plane chart supplies the continuation at every join. The length is
$$
                         2D+2d_0
$$
for every $q$ and every $\lambda$. On each piece the $q$ direction is orthogonal to the unit geodesic direction. This also gives the global metric expression $d\tau^2+j(\tau,q)^2dq^2$ with $j>0$, where $\tau$ is periodic geodesic arclength.

## Embedding the joins on a single closed material sphere

Here are details ensuring actual open overlaps and common labels in the joining planes. They also quantify the part of the surface retained.

Extend $p_\epsilon(q)$ to the entire range $q=v-v_\epsilon$ of the belt by taking the deviation from $qW$ to zero with a smooth cutoff, unchanged on $|q|\le\sigma/8$ and zero for $|q|\ge\sigma/6$. Use its perpendicular unit vector near $T$ for $T_\epsilon$. The change relative to the straight tilted data tends to zero in every fixed smooth norm as $\delta\to0$ for fixed $\sigma$. Extend (2) a distance $.0006$ into both adjacent plane leads, using the continuation of the straight end pieces. In an extended lead write $r=\epsilon(s-s_\epsilon)\le0$ for the signed distance from the station. Then $x=r$ and $y=\pm b$. In $v$ use $q=v-v_\epsilon$.

Take the closed auxiliary family of the preceding construction, including its old geometric return interpolation. For each return replace its maps by (2) in the indicated material coordinates. More precisely use a fixed smooth cutoff multiplying the difference between (2) and the old map, equal to one on the full return and through $r=-.0002$ for $|v|\le.06$, and equal to zero by $r=-.0005$ or $|v|\ge.10$. One may use a product of a longitudinal and a vertical cutoff. There is no change to the seams into the rims. For fixed $\sigma$, as $\delta\to0$ the new map on the whole sphere converges in $C^2$ uniformly in time to the corresponding construction with straight tilted data. As $\sigma\to0$ that family converges in the same sense to the zero-input closed family of the preceding result. This order of choices allows the cutoff in the wavefront variable to depend on $\sigma$. All the physical cutoffs just used on the old sphere have fixed support and bounded derivatives independent of both parameters.

In the left return and the part of its leads with $v\le-\sigma$, both maps being blended depend on time only by the common translation $P_-$. Indeed there $J=0$ in the previous formula and $Z(v)-Z(v_-)=v-v_-$. The corresponding statement on the right is for $v\ge\sigma$ with $P_+$. This proves common metric there through the entire blending region. On the other parts of the long sides outside the blending region the original common metric applies without change.

The following direct check identifies the geodesics through the transition on a fixed material set. In either plane lead, for $|q|\le\sigma/8$, the unmodified and modified maps relative to $P_\epsilon$ and $\pm b e_y$ are
$$
       \epsilon r e_x +q e_z,\qquad
                 p_\epsilon(q)+\epsilon r T_\epsilon(q).
$$
In particular the blended chart is a time-independent plane chart relative to that origin. It covers the entire straight joining segment of the proposed rays for $|q|\le\sigma/100$. To see this, allow $-.0006\le r\le.0001$, using the straight initial or terminal part of the return for positive $r$. At $\delta=0$ the second map is a rotation by $\sigma$ of the first. Their difference has norm at most $(.0006+\sigma/8)\sigma$ there, and the blend differs from the first in derivative by $O(\sigma)$ with fixed longitudinal cutoff. For sufficiently small $\sigma$ and then small $\delta$ the chart is injective by $C^1$ closeness to the first map and its positional difference is less than $.002\sigma$. Relative to the first flat coordinates, every point
$$
        p_\epsilon(q)+\epsilon r T_\epsilon(q),
             \qquad |q|\le\sigma/100,\quad -.00055\le r\le0 ,
$$
is more than $.003\sigma$ from the edge of that planar rectangle, using the same estimate. Such points belong to the blended image: for example use the straight homotopy to the first map on the boundary and invariance of winding number. Near $r=-.00055$ the rays lie in the unchanged long-side plane, and near zero the new return map is used in full. This gives a true joining segment in every case, with corresponding material points independent of time. The two disjoint leads and their plane collars retain their original order by these charts and the small perturbation. Consequently the closed geodesics are simple and disjoint, since the long strips and the returns themselves are embedded and their joins are precisely the straight continuations just described.

For the larger annulus keep $-.29\le v\le.29$ on both long sides for $.0008\le s\le A-.0008$. On the left return and both its leads through $r=-.0005$ keep $-.29\le v\le-\sigma$, and at the right keep $\sigma\le v\le.29$. Interpolate the missing edge of the interval smoothly over each intervening $.0003$ within the unmodified long side. This is a single annulus with complementary disks on the sphere. For the chosen small parameters the entire geodesic band above lies strictly inside it. The area tends, in the indicated two-step limit, to at least
$$
            2(A-.0016)(.58)+2d_0(.29)>13.56
$$
by retaining just the constant-width portions. Thus one can ensure area greater than $13.4$.

## Curvature, spatial nonplanarity and size

Each of the two long arcs crosses $v=0$ and the full support of $L$. On that crossing $K'$ is a nonzero constant of positive sign. The reciprocal rectangle formula gives
$$
           K_g=\frac{K'L'}{p_{\rm rec}q_{\rm rec}} .
$$
Here $p_{\rm rec},q_{\rm rec}$ are the positive metric speeds of that rectangle. Both signs occur on open intervals of each arc. The normal curvature along the unit geodesic is, up to the orientation of the normal,
$$
       \sin\theta_{\rm rec}\left(
          \lambda p_{\rm rec}K'\dot s^2+
                 \lambda^{-1}q_{\rm rec}L'\dot v^2\right).
$$
All the coefficients except the indicated factors of $\lambda$ are common, including the arclength velocities. The first coefficient is nonzero, so this expression varies over the motion. Moreover at $v=0$ the coordinate directions are orthogonal and the principal curvatures differ for sufficiently small $\delta$, since $L'(0)$ tends to zero while $K'$ stays positive and $\lambda\ge.05$. Both velocities are nonzero there, so the geodesic is not a principal curve there.

For nonplanarity the left return at each label already spans a plane with unit normal $W$ in the $xz$ coordinates. The vector from its positive-$y$ endpoint to the corresponding endpoint of the right return has scalar product with $W$ tending, as $\delta\to0$ at fixed $\sigma$, to
$$
                   -X(\lambda)\sin\sigma
                   +\cos\sigma(v_+-v_-)
                    =(A-X(\lambda))\sin\sigma .
$$
The limit is uniformly positive since the planar profile has nonzero turn for every $\lambda$ in the compact interval and $X<A$. The equal offsets $qW$ cancel and the convergence is uniform across the specified $q$ interval and time. Thus even one endpoint of the other return is outside that plane.

The diameter and reach estimates hold on the entire closed surface. Choose $\sigma$ sufficiently small, then $\delta$ sufficiently small, in the $C^2$ convergence proved above. The zero-input sphere has $D_0<9.904$ and reach at least one. The short and long normal-chord estimates in the preceding proof give the uniform radius $.995$ and embedding here. The final diameter lower bound above $12.081$ in that model and its initial diameter give strict slack for the Hausdorff discrepancy $1.08$. For each $q$, take the two positive-$y$ endpoints just used. Their distance tends uniformly to $X(\lambda)$ in the two-step limit, by the wavefront estimates and the bound on $|v_+-v_-|$. As $X(.05)-X(1)>6.008$, at sufficiently small fixed parameters every such pair gives a marked lower bound greater than $3.00$.

The family thus pays for a closed geodesic period throughout a true mixed-curvature region, as well as an entire neighborhood of those periods. No common metric is asserted on the two remaining disks.
