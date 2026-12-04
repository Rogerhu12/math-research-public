# The fixed moderate Smyth poles exclude every quarter-swapped two-mirror bridge at one part per million

Use the two entire hard Smyth disks of [the moderate construction](R938-two-moderately-curved-smyth-poles-leave-a-certified-diameter-budget-for-their-entire-inward-ball-centers.md) with the original positions $W=.15$, $h=1.17$, $H=1.06$. Let the two vertical reflections fix the corresponding material meridians. Let $Q(x,y,z)=(y,-x,-z)$ exchange the two caps with the prescribed material quarter offset. These are conditions on the actual position, throughout the bridge. **There is no such closed embedded sphere with reach at least $D/10$ whose induced metric is within relative error $10^{-6}$ of any registered rotational metric.** The radial clock, the two spatial meridians and the sign changes of Gauss curvature are otherwise free. The argument also applies to an exact common rotational metric. Other cap positions and bridges without these spatial symmetries are separate inputs.

## The actual radius required by the hard disks

Write $r=D/10$. The weak meridian at the upper rim has horizontal radius $R_w>.9966$, height $Z_w>.9924$, outward horizontal normal component $0\le N_r<.110$, and vertical normal component at most one. Its lower partner has the horizontal direction rotated through a right angle and the height sign reversed. If $r\le.252$, two interior tangent balls give
$$
 (8r)^2\ \ge\ 2(R_w-rN_r)^2+4(Z_w-rN_z)^2.
$$
Indeed their center distance plus $2r$ cannot exceed the diameter of the bounded solid, equal to its boundary diameter. At reach equality one can first use smaller interior balls and pass to the limit. If the opposite chosen normals point into the solid, the centers with the plus sign give the stronger inequality because $N_z>0$ here. The two orientations agree under the symmetry of the whole body. But already
$$
 2(.9966-.252\mathbin{\cdot}.110)^2+4(.9924-.252)^2>(8\mathbin{\cdot}.252)^2.
$$
Thus $r>.252$. All of the constants below can use the two fixed test radii $.25$ and $.252$.

## The two registered short-chord tests

Continue the upper strong $x$ meridian for actual arclength $s$ from the true positive-disk boundary, writing its world position $(R(s),0,Z(s))$. The component of the fixed set of a vertical reflection is a geodesic for the **actual induced metric**, as follows from reflection invariance of the Levi–Civita connection or uniqueness of the tangent geodesic. Its world turning rate in arclength is at most four. The same holds for the weak meridian. These short continuations exist before the second hard mouth: the end position required on this meridian is more than one unit from its initial point.

Let $L_\epsilon=\sqrt{(1+\epsilon)/(1-\epsilon)}<1.000002$, $\epsilon=10^{-6}$. The material quarter shift is $L_\epsilon$-bi-Lipschitz for the induced metric. Consequently the corresponding point on the weak meridian is at actual arclength at most $L_\epsilon s$. This uses only the pullback comparison of curve lengths, including for the curves themselves. At $0\le s\le .28$ its radius is at least $.9966-.28L_\epsilon$ and its height is at least $.9924-.28L_\epsilon$. The weak opposite-point separation is greater than $1.43$; so is its cross-cap separation from the corresponding weak $Q$ point. A chord shorter than $2a$ on a closed surface of reach at least $a$ has intrinsic distance at most $2a\arcsin(|D_{12}|/(2a))\le\pi a$, by the reach distortion theorem. Its shifted endpoints therefore have Euclidean separation at most $L_\epsilon\pi a$.

Apply this first with $a=.25$ to the two opposite points on the strong upper mirror circle. Their chord has length $2|R(s)|$. Since its weak shifted chord exceeds $1.43$, $|R(s)|\ge .25$. Continuity and the positive initial sign give $R(s)\ge .25$ throughout this short interval. The *second* test pairs the strong point with its lower, quarter-rotated $Q$ counterpart. Its squared chord is $2R(s)^2+4Z(s)^2$; shifting the material angle gives a weak cross-cap chord, of the size bounded above only if the original intrinsic separation allows it. These are different pairs.

## Every possible arclength continuation

For a planar direction $d$, let $\delta$ be the spherical angle between the initial material tangent and $d$. The support at time $s$ of every unit-speed continuation with turning at most $1/a$ is bounded by
$$
 d\cdot X(0)+|d|\int_0^s\cos((\delta-l/a)_+)\,dl .
$$
The integral is $a[\sin\delta-\sin(\delta-s/a)]$ if $s\le a\delta$ and $a\sin\delta+s-a\delta$ afterwards. This follows by comparing the angle pointwise at each arclength. For $a=.25$, $s=.28$, the certificate intersects the resulting rational upper half-planes for all integer directions on the boundary of $[-16,16]^2$ with $R\ge .25$. The initial position and tangent are enclosed for the true disk. The rectangle $[-2,2]^2$ contains the entire short-time reachable set by unit speed. Exact rational clipping produces 39 vertices. Maximizing the convex quadratic over those vertices gives
$$
 2R(.28)^2+4Z(.28)^2 < .253229 < (.504)^2.
$$
Hence the second pair is closer than $2(.252)$. Its intrinsic distance is at most $\pi(.252)$, whereas its shifted Euclidean separation exceeds $1.43>L_\epsilon\pi(.252)$. This contradiction is independent of every unspecified part of the putative bridge. No derivative of an approximate reference metric was compared with a derivative of the actual shape.

To enclose the two initial jets independently, put $p(q)=\int_0^q t\sinh(w(t))dt$ in the radial Smyth equation. On $[a,b]$ use
$$
 w(b)=w(a)-p(a)\log(b/a)-\int_a^b t\sinh(w(t))\log(b/t)dt ,
$$
with the second term zero for $a=0$. The positive kernel has integral $(b^2-a^2)/4-a^2\log(b/a)/2$. The established positivity of $w$ on the required interval gives monotone upper/lower bounds on both $p$ and $w$. Integrating $e^{w/2}/(2h)$ in the same boxes selects $4561/2048\le q(a=1)\le4562/2048$. The two world headings have $q$ derivatives $\cosh(w/2)$ and $\sinh(w/2)$. Integration of the corresponding unit tangents encloses the strong/weak positions, independently of any finite negative Cauchy outlet. The printed endpoint intervals include $R_s\in[.365\pm.000549]$, $Z_s\in[.341\pm.000536]$ and the weak bounds used above. The notation $R_s,Z_s$ in this sentence denotes the strong endpoint coordinates.

[Run 47363576890](https://github.com/Rogerhu12/math-research-public/actions/runs/47363576890), job 145147271940, attempt 1, trigger `91fffa943c8d69411147747ac1ac4d766037c3ca`, entry `e14c6cbb5c92c68eee7254da3e0bf4de95de4067`. The summary has 7852 bytes, SHA256 `2480d836681dd402e00fe4112e81b836c73202e7a06b2637b8b789fa43f8622f`. Artifact 15856481815 has 2168 bytes, SHA256 `5d0e1c2e3141a77a1873c6633f862c5bb2d8bf3fd2f0a69109979a4a0bd4d482`. Enclosed computation took 10.888429292 seconds, or 11.009166919 seconds including imports and wrapper. The same run measured the full spatially separate marking belt using the previously certified integer disk net. Earlier two-dimensional polar, collar and complete annular computations were not repeated.
