# Real U roof distances for the full caps and middle ring

**Proved.** The [positive-width near-plane test](R940-all-two-time-chord-tests-pass-on-an-open-annulus-around-the-entire-tall-U-profile-including-both-poles.md) cannot be extended to the entire original hard region with its original initial metric. Two specific paths through the upper disk disprove that extension and one proposed repair. In contrast the [moving U with a stationary middle ring](R940-a-rigid-transverse-annulus-and-a-plane-of-independent-end-translations-on-the-tall-U.md) admits a change of physical dimensions giving
$$
 D_0<5.46,\quad\operatorname{reach}>.547,\quad
 \delta_{\rm mat}\ge1.64,\quad \delta_{\rm E}>.01 .
$$
On this actual closed body take the **initial** first form for testing distances. For every time, all chords between any points of the two complete caps and the entire middle transverse ring are at most their intrinsic distance on that initial body. One may include whole sufficiently short end collars and a positive-width annulus around the middle ring in this conclusion. The comparisons between different components are strict. This test leaves open the chords involving the interiors of the two longitudinal passages in these dimensions, and the common metric inside the four remaining disks.

## Geometry and two short paths

Use the notation of the linked constructions. In the ideal limit $B=1.10$, $b=.55$, $h=Ft$ and the leg length is $A+(F-h)/2$. Set $c=\pi b$ and $W=2H+c$. In the left half use transverse arclength $w\in[0,W]$ from the plane on the outer face, over the upper half and back to the plane on the inside. Put
$$
 \theta(w)=\max(0,\min(\pi,(w-H)/b)),\quad
 R(w)=B+b\cos\theta(w),\quad
 Y(w)=\min(w,H,W-w)+b\sin\theta(w).
$$
The left end rim has coordinates $(-h/2-R(u),Y(u),B+A+(F-h)/2)$ and the middle ring has $(0,Y(v),B-R(v))$. Either can be reflected in $y=0$. In the initial geometry write $\ell=A+F/2$. Its left quarter from end rim to middle ring is the straight product of length $\ell$ followed by
$$
              dw^2+R(w)^2d\alpha^2,\qquad 0\le\alpha\le\pi/2,
$$
where $\alpha$ is the axis turning angle. These formulas also describe the vertical flat stretches of the transverse section.

1. In the original dimensions $A=.045,H=1.34,F=3.225$, use the end rim at $u=H$ and the middle at $v=H+2.7b$. Move linearly in transverse arclength over the whole straight leg from $u$ to $v$ and keep $v$ through the bend. The length $\sqrt{\ell^2+(2.7b)^2}+\pi R(v)/2$ is below $3.173$. The final chord exceeds $3.33$. Reflecting the path into the right half gives a total length below $6.346$ between two full-cap labels whose final separation is $6.525$. The latter obstruction already applies without prescribing the middle.
2. Increase $A$ to $.62$ and use $H=.96$, $F=3.225$. Take a label on the plane outer passage at initial long arclength $s=1.556$ measured from the left rim, and the middle ring point $v=2.215$. From the first mark go linearly through the remainder of the straight leg to $w_0$, then interpolate $w$ linearly at the nine equally spaced angular stations of the bend with values
$$
 (1.292,1.725,1.955,2.086,2.165,2.212,2.234,2.235,2.215).
$$
The total length is below $3.279$. To bound the bend, divide each segment in 16 and take the larger endpoint $R$ on each subinterval. The terminal outer foot has turn $(s-A)/(B+b)$ and the chord to the middle exceeds $3.307$.

Both strict failures persist for sufficiently close smooth constructions. The test points use their actual arclength labels on the rigid pieces and the physical outer passage. The joined paths can be approximated in the local graph charts of the smooth bodies, with convergent lengths. Indeed the rounded axes converge in position and tangent, the profile stretches converge in $C^1$ as graphs to the rounded vertical extrusion, and the later hard-strip splices and integral corrections may be arbitrarily small in $C^1$. The constant-radius normal planes at the piecewise smooth turns have the same limiting normals on each side. Equivalently one may transport any fixed path by the normal graph correspondence of the limiting $C^{1,1}$ boundary, whose differential converges to the identity almost everywhere with uniform error. Small endpoint errors can be joined over lengths tending to zero. A common relative squared-metric tolerance $10^{-6}$ could increase this initial path cost only by the factor $\sqrt{(1+10^{-6})/(1-10^{-6})}$. These exclusions use the actual initial interior, while the prescribed outer data alone could still have a different completion.

## New dimensions and a lower bound for every crossing

Use now
$$
                 A=.62,\qquad H=1.21,\qquad F=3.28 .
$$
The change gives more straight length before entering the elbow. It also changes the cost of going up the outer face. The limiting diameter upper bound
$$
 \sqrt{\left(B+\sqrt{B^2+(A+F/2)^2}\right)^2+4H^2}+2b
$$
is below $5.450$. In the linked middle-ring construction take the extra common bar length, smoothing and optional translation adjustments sufficiently small. The axis turn rate can be kept below $.910$, since the limiting bound is $1/B$. The round-tube reach proof works through $.548$ by $b_*+.548<1/.910$, using $b_*$ sufficiently close to $b$, and the endpoint separation condition. All limiting absolute curvature bounds are at most $1/.55$. The stretching and splice errors can be made arbitrarily small after fixing these margins. Thus the same construction gives reach $>.547$ throughout and $D_0<5.46$. The exact nominal translations give pole separation increase $3.28$ and terminal pole separation greater than $5.48$ with the small common bar. These give the claimed two displacements.

We prove the strict comparison in the ideal initial geometry first for the left rim versus the middle ring. For endpoints on the same side it suffices to work on the upper quarter by folding the path. For opposite sides use the separate estimate below since folding changes the target chord. For now take the two upper endpoints $u,v$. A path from one rim to the other in this quarter, folded if needed, last leaves the straight leg at $z$. Its remaining part travels through the bend. Let $q$ be the **maximum transverse arclength on that bend portion**, so $q\ge z,v$. Define, for any $0\le\lambda\le R(q)$,
$$
 G_{q,\lambda}(x)=\int_x^q\sqrt{1-(\lambda/R(r))^2}\,dr,\qquad 0\le x\le q .
$$
Then its length is bounded below by
$$
 \min_{0\le z\le q}\left(\sqrt{\ell^2+(z-u)^2}+G_{q,\lambda}(z)\right)
       + G_{q,\lambda}(v)+\pi\lambda/2 .                         \tag{1}
$$

Indeed the part through the last visit to the junction projects to the straight product by clamping its longitudinal coordinate there. This is length nonincreasing even if it entered the bend earlier. In the bend apply the unit dual covector bound
$$
 ds_{\rm length}\ \ge\ \lambda\,d\alpha+
                  \sqrt{1-(\lambda/R(w))^2}\,|dw| .
$$
Integrate on both sides of a maximum of $w$. This also allows reversals of the longitudinal motion. A simpler bound by integration in the two coordinates is
$$
 \sqrt{(\ell+\pi R(q)/2)^2+
         \max(0,2q-u-v,u-v)^2}.                                  \tag{2}
$$
Here $u$ may exceed the maximum on the bend. For the terminal chord use
$$
 D(u,v)=\sqrt{(F/2+R(u))^2+(A+R(v))^2+(Y(u)-Y(v))^2}.
$$

## Continuum check for (1) and (2)

The [verification program](../scripts/r940_check_the_short_route_failures_and_the_new_all_cap_to_middle_distances_on_the_U.js) uses $n=1024$, $e=W/n$. In this paragraph lower-case indices $i,j,l,d$ describe boxes, with $u/e,v/e,q/e$ respectively in $[i,i+d],[j,j+d],[l,l+d]$. Start with the entire cube and bisect each dimension when needed. Omit boxes with $j>l+d$. Bound $D$ above by its center value plus $de$, since the two marked curves are unit speed. In (2) take the larger upper limit for $q$ inside $R$ and the smaller lower limit for $q$ inside the maximum, with the adverse ends of the $u,v$ intervals.

For (1) put $m=l+d$. Try $\lambda$ equal to $R(me)$ times one of $1,.92,.70,.50$. All are valid throughout this box. Put $P_m=0$ and take the right Riemann sums
$$
 P_i-P_{i+1}=e\sqrt{1-(\lambda/R((i+1)e))^2},\qquad i<m .
$$
The integrand is nonincreasing. Thus $P_k-P_l$ is a lower bound on $G_{q,\lambda}(ke)$ whenever $ke\le q$. If $ke>le$ the difference is nonpositive, which also works when the argument has been clipped down to $q$. Use $k=\min(j+d,m)$ for the terminal term because its argument is bounded from above by $ke$.

For the leg term minimize instead
$$
 \min_{0\le k\le m}\left[
 \sqrt{\ell^2+e^2\operatorname{dist}(k,[i,i+d])^2}+P_k-P_l\right]-e .
$$
In fact round the actual $z/e$ to its nearest $k$. The distance and the integral each cost at most $e/2$ by unit Lipschitz bounds, using zero for the integral beyond the actual maximum. In particular the formula works also for $u>q$.

For opposite sides write the unsigned arclengths again as $u,v$. A path must visit transverse level $0$ or $W$. If it visits $W$, its length is at least
$$
       \sqrt{(\ell+\pi b/2)^2+(2W-u-v)^2}.
$$
If it visits zero let $Q$ be the maximum **on the whole path** of the unsigned transverse arclength. Then the lower bound is
$$
       \sqrt{(\ell+\pi R(Q)/2)^2+(2Q-|u-v|)^2}.
$$
Indeed to visit both extremes $0,Q$ the transverse variation is at least $2Q-|u-v|$. In these estimates use $Y(u)+Y(v)$ in the target formula. Rounding all three variables to the nearest multiple of $W/128$ preserves $Q\ge\max(u,v)$. The bound minus the chord changes by at most $(\pi/2+6)W/256<.123$ by unit speed and the respective entry bounds.

The default V8 run (or execute with Node without arguments) visits $32817$ nonempty test boxes, accepting $27992$ leaves with lower gap above $.0205$ before arithmetic loss. The opposite-side grid gives above $.2640$. We reserve $.0005$ for arithmetic. As in the [plane loop calculation](R940-all-two-time-chord-tests-pass-on-an-open-annulus-around-the-entire-tall-U-profile-including-both-poles.md), on $[0,\pi]$ the Taylor evaluation through degrees 24 and 25 has truncation and rounding below $10^{-11}$ including the input angles here. This follows from the next Taylor term, the sum of absolute terms below 24 and fewer than 100 rounded operations per term and sum. All input angle errors are below $10^{-12}$ by the bounded coordinates and divisors at least $.55$ in the physical formulas. For the sums the radicand error after clipping is below $3\cdot10^{-10}$ since $R\ge.55$ and $\lambda/R\le1$. Root error is then below $1.8\cdot10^{-5}$ even at zero, including bisection on $[0,64]$ for 34 steps with rounded square comparisons. The four appearances of the sums cost less than $4W(1.8\cdot10^{-5})+10^{-9}$, the latter covering at most 1024 additions per sum. Other norms use the same bisection and have positive lower bounds in the final comparisons or are added over at most 128 pieces in the old short path, each of length above $.006$. The remaining allowance suffices by the same elementary error bounds. Thus the terminal crossing excess is strictly greater than $.020$ throughout. The single output line including LF has SHA-256
`d5e930e5978bdbccf85ed9f9cc0c1ada0b667103d026bcde9bcb30a8d7029c15`.

## Independent path choices and the smooth completion

The initial target at these two rims has a strict gap too. Equality would require an actual straight segment on the initial quarter surface connecting the two rim sections. Such a segment must change station in the bend. In the round upper or lower part of the bend this would contain a segment on a torus of revolution, impossible by the leading quartic term of its polynomial equation along any line. On the extruded parts a line must be vertical because its projection lies on a circle. These finitely many closed pieces cover the bend, including their joins. Equivalently the only possible nontrivial linear subinterval in its interior lies at a single station, and a vertical segment cannot join the two rims. Compactness gives strictly positive uniform slack. At fixed labels the intermediate chord is the norm of an affine vector in $h$, bounded by its larger endpoint norm. This proves the comparison uniformly for the closed ideal quarter with both sides included.

These strict comparisons persist for all sufficiently close smooth constructions including sufficiently small perturbations of the relative translations. Otherwise choose violating arcs of bounded lengths, parametrized with bounded speed, with subsequential limits of their phases and endpoints. Their uniform limits would be arcs on the limiting initial quarter of no greater length, by lower semicontinuity. The limiting end labels are the ones used above because the end and middle cross-sections are rigid with the stated translations. This contradicts the strict bound. The same compactness argument permits enlarging the compared components into sufficiently short common end collars and a narrow stationary middle annulus. The ideal station limits remain the two rim stations.

Finally consider any path on the **closed** source sphere from an end component to the middle. The portion from its last exit of that end before its first entrance to the middle is a crossing just estimated. The two remaining portions cost at least the chords of their endpoints in the target, because each such pair lies on a single rigid component. A path between the two ends has two such crossings, one reflected into the other quarter, and its part between middle contacts also pays the required chord by rigidity of the middle. Apply the triangle inequality. Points on one component use rigidity directly. This proves the full assertion, without replacing the closed intrinsic distance by any chosen set of sample paths.
