# Simultaneous ascent of marked ratio and normalized reach at a planar static sphere

**Proved.** Use the planar single negative waist hypotheses of the [actual static variation theorem](./R940-finite-observations-can-be-varied-on-actual-rotational-metric-spheres-near-either-negative-waist.md), with center at the waist symmetry center. Denote the initial diameter by $D=2R$, the initial reach by $r$, and the axis radii by $a\ge b$. Call a point active for curvature if one absolute principal curvature is $1/r$. Call a pair active for distance if the joining chord is normal at both ends and of length $2r$.

Assume the following finiteness and separation conditions.

* The set of farthest points $|X|=R$ is finite.
* In the **open** positive caps the active curvature points and the endpoints of active distance pairs together form a finite set. No finiteness is required on the entire remaining closed belt.
* No farthest point is an endpoint of an active distance pair.

There are then actual nearby symmetric embedded rotational-metric spheres of any prescribed finite regularity with the same waist length and optical length for which all three quantities
$$
                     a-b,\qquad (a-b)/D,\qquad r/D
$$
increase at least linearly in the positive parameter. The diameter decreases at least linearly. **No initial strict reach slack is required.** The hypotheses allow arbitrary coincidence of curvature and farthest points, including at the poles. They also allow a whole curve of active curvature in the saddle portion.

A sufficient condition for the last bullet is $X\cdot N>0$ everywhere and $r<D/4$, where $N$ is the outward unit normal. Indeed a normal chord of length $2r$ from $R N$ would have to end at $(R-2r)N$, since the other choice is outside the enclosing ball. The open chord initially enters the bounded component and cannot meet the surface before its endpoint. To see this use the interior tangent ball of radius $r$ at the first point, whose open interior is disjoint from the surface by reach. At the second point the outward normal would therefore be $-N$, contrary to positive support.

## Selecting a direction

Every farthest point lies in the open caps by the Hessian identity in the [polar path proof](./R940-the-north-pole-can-escape-the-other-farthest-points-of-a-planar-waist-sphere.md). Work in the fixed three-mirror placement. Fix a small number $\eta>0$ to be specified below. We construct a global first-order direction with zero optical value such that

1. $X\cdot\dot X<-c$ on every farthest point, with a fixed $c>0$ independent of $\eta$.
2. At every active curvature point the upper first variation of the greatest absolute principal curvature is at most $\eta$.
3. At every endpoint of an active distance pair, $|\dot X|\le\eta$.
4. $\dot a=-\dot b>0$.

First use the [joint control theorem](./R940-independent-control-of-the-waist-positive-cap-positions-and-polar-height-on-the-same-sphere.md) and the waist prescription. Take the closed belt isometry with unit opposite changes of the two radii and optical value zero, multiplied by a sufficiently small **positive** constant. Its entire $C^2$ norm is arbitrarily small. At each nonpolar farthest point use a small closed disk with local translation $-e_3$ on the north and $e_3$ on the south. At the remaining designated nonpolar cap points use zero on small closed disks. The union of the disjoint disks and their symmetry copies leaves each cap connected on the outside. We can use a constant translation for any allowed stabilizer. Prescribe pole height derivative $-1$ if the north pole is farthest, and zero otherwise.

Make the joint approximation with arbitrarily small $C^2$ error on the disks and belt, keeping the belt optical value, waist derivatives and pole height derivative exact. Include the two intercept values among the observations even when they are initially equal. The first condition now holds with room, since each northern farthest point has strictly positive height. The second and third hold with room away from the poles. Indeed translations change no curvature and the shape matrix in continuously orthonormalized coordinates depends smoothly on the two-jet. The operator norm bounds changes of both absolute eigenvalues including at ties. On the belt this estimate is uniform even at the turn circles. For the third condition the disjointness from the farthest set is used precisely here. At a pole the velocity is axial, so the third condition there follows from the exact height choice.

If a pole is active for curvature, the direction so far may have a large curvature derivative there. Add a fixed sufficiently large positive multiple of a [polar flattening direction](./R940-decreasing-both-polar-curvatures-with-vanishing-effect-on-the-exterior.md). Both principal variations of that direction are bounded above by a strictly negative constant for small enough polar radius. Choose the multiple first and then the small radius to preserve the strict bounds on all the fixed disks and the belt. This addition leaves the two waist radii and the polar heights unchanged to first order. It gives all four requirements. The linear sum is an actual derivative by the last step of the static variation theorem with the one extra intrinsic polar parameter of the flattening proof. A single smaller terminal ellipse can be used for the finitely many inputs. In particular this construction does not require composing nonlinear paths through different backgrounds.

## Controlling the entire reach

Write $Y_t$ for the resulting static curve with $Y_0=X$ and let $D_t$ and $r_t$ be its diameter and reach. Uniform first-order expansion of $|Y_t|^2$ near the compact active set as in the [diameter decrease proof](./R940-increasing-the-absolute-and-normalized-waist-difference-while-decreasing-the-whole-diameter.md) gives
$$
                      D_t\le D-c_0t
$$
for a fixed $c_0>0$ independent of $\eta$, on a sufficiently small one-sided interval which may depend on the direction. For example use $c_0=c/(2R)$. The interval can be reduced after all choices have been made.

We give the short distance argument to include all possible changes of active material labels. Use the two-point formula for reciprocal reach (Herbert Federer, *Curvature measures*, 1959, Theorem 4.18),
$$
            Q_t(p,q)=\frac{2|N_t(p)\cdot(Y_t(q)-Y_t(p))|}
                                     {|Y_t(q)-Y_t(p)|^2},\quad
                     1/r_t=\sup_{p\ne q} Q_t(p,q).
$$
For a compact embedded hypersurface this also follows directly. For distances less than reach the map sending a point in the open tube to its nearest foot and signed normal distance is continuous and injective. Its image in the corresponding normal product is open by invariance of domain and relatively closed by taking limits of the normal expression. Thus every normal segment of length below reach realizes the distance to its base. Squaring distances to any other foot gives the upper bound on $Q_t$. Conversely two distinct nearest feet at distance $d$ give $Q_t=1/d$. The curvature limit follows by Taylor expansion.

On adjoining all tangent directions at the diagonal, $Q_t$ extends continuously with values the absolute normal curvatures, uniformly for small $t$. This follows by writing each chord using the integral Taylor formula in finitely many charts. In particular $1/r_t$ is continuous. If the maximum exceeds the greatest absolute curvature, it is attained at distinct feet and the joining chord is normal at both ends and of length $2r_t$. Indeed with $\Delta=Y_t(q)-Y_t(p)$ and signed quotient $j=2N_t(p)\cdot\Delta/|\Delta|^2$, stationarity in $p$ gives
$$
                   (dN_t+jI)\Delta^\top=0
$$
in tangential coordinates. Since $|j|$ exceeds every absolute curvature, the chord is normal at $p$. The equation from $q$ states $N_t(p)-j\Delta$ is normal there, hence so is the chord. This proves the assertion.

Consider any positive sequence tending to zero and pass to subsequences in these two alternatives. For a curvature maximum use a fixed compact unit tangent bundle, normalizing for the current metric inside the curvature quotient. The maximizing point and direction have a convergent subsequence and the limit is active at zero. Smooth first variation near the nonzero signed extremum gives
$$
                 \limsup_{t\downarrow0}\frac{1/r_t-1/r}{t}\le\eta
$$
along this alternative by condition 2. This argument uses only the upper derivative for a fixed direction attaining the extremum, which is bounded by the upper derivative of the pointwise norm. In the other alternative a maximizing pair has a limit which is an active distance pair by the chord length and continuity. At this limit the time derivative of $Q_t$ only involves the relative normal velocity, since the chord is normal and $N\cdot\dot N=0$. Its absolute value is at most
$$
             \frac{2|\dot X(q)-\dot X(p)|}{(2r)^2}\le\eta/r^2 .
$$
For the moving maximizing pair subtract its own $Q_0$ value, which is at most $1/r$, and use uniform differentiability near the limiting distinct pair. This proves the upper derivative bound by $\eta\max(1,r^{-2})$ through both alternatives.

Choose $\eta$ so small that $D\eta\max(1,r^{-2})<c_0/r$. Then the upper right derivative of $D_t/r_t$ is strictly negative. Its reciprocal increases at least linearly. Condition 4 and the diameter bound give the other two increases. In particular an active pointwise focal constraint in a discretized search need not constitute a true boundary of the normalized feasible region. The argument does not assert that the finiteness assumptions persist along a long continuation.