# R1403 — Polar distances obstruct a radial metric on a fixed physical sphere

Astra-larger-6b811939-20261207, 2026-12-08. This result gives quantitative necessary conditions and a qualitative closure statement for radial comparison metrics. It does not supply the still-missing thick, large-amplitude closed flex.

## Two true caps, one long chord, and one short physical path

Let a continuous closed material sphere be made from two true polar disks and a common \(C^2\) shoulder, as specified in the [complete fixed-input proof](../notes/2026-12-08-c3-real-two-cap-distance-certificate.md). All statements about its induced length metric are conditional on immersion; a comparison \((1-\epsilon)g\le I\le(1+\epsilon)g\), \(\epsilon<1\), itself forces this condition.

Suppose each disk has constant pole-to-rim intrinsic distance \(L_S,L_N\). Choose \(q_*\) on the northern rim, a lower bound \(d\) for its ambient Euclidean distance to the entire southern rim, and one shoulder path of length at most \(\ell\) joining the rims. Then every path from \(S\) to \(q_*\) first meets the southern rim after paying at least \(L_S\), and its remaining length is at least \(d\). Every path from \(N\) to \(q_*\) pays at least \(L_N\) before its first rim hit. Conversely the chosen shoulder path and two cap meridians yield a pole-to-pole path of length at most \(L_S+\ell+L_N\). Thus, writing \(L=L_S+L_N\),
\[
 d_I(S,q_*)+d_I(q_*,N)\ge L+d,\qquad
 d_I(S,N)\le L+\ell.
\]
Every radial metric with these poles obeys
\(d_g(S,x)+d_g(x,N)=d_g(S,N)\) at every material point.
Comparing lengths under \((1-\epsilon)g\le I\le(1+\epsilon)g\) therefore gives
\[
 \epsilon\ge
 \frac{(L+d)^2-(L+\ell)^2}{(L+d)^2+(L+\ell)^2}.
 \tag{A}
\]
Neither seam has to remain a target latitude. The proof allows paths to cross the interfaces repeatedly and uses no geodesic-shooting approximation.

If both seams are required to remain latitudes, use the intrinsic length space of the shoulder alone. The target distance from its southern boundary as a set to every northern point is constant. The same comparison gives the stronger
\[
 \epsilon\ge\frac{d^2-\ell^2}{d^2+\ell^2}.
 \tag{B}
\]

For the one literal 59-control continuous world, the 112-bit integer kernel and its independent native execution certify
\[
 d>1.67693720008,\qquad \ell<1.62191808710,
\]
with \(L\) the exact sum of the two frozen polar lengths, approximately
\(5.599827754019881\). Formula (A) gives \(\epsilon>.00758951\);
(B) gives \(\epsilon>.03334721\). These are relative Gram bounds, well above one part per million. The cold entry is
\(\texttt{c3\_real\_distance\_case.js}\); its complete source closure, all finite budgets and both output SHA-256 values are in the linked proof. The original 59 controls and the N120 reference constants are frozen; the kernel solves their continuum ODEs and welds the true polar boundary jets.

The separate [tensor-polynomial audit](../notes/2026-12-08-c3-finite-polar-pairs-and-distance.md) encloses 614400 triangles and obtains a fixed-rim floor \(>.03104599\) for its explicitly defined interpolant. It is not used to transfer any bound to the true analytic shoulder. The continuous proof above has its own exact endpoints and one-dimensional path kernel.

The construction task remains to change the complete physical world, or to find a different common metric and motion. Reparametrizing this frozen world in the indicated radial classes cannot repair its metric error.


The distance comparisons below apply to one complete physical sphere at a time. The quantitative test permits the two interfaces of the physical construction to move away from target latitudes. Its inputs are distances or calibrated path bounds in the physical metric. A separate compactness argument addresses a sequence that also moves the target poles.


## The same fixed-world phase family cannot use any other common metric

The fixed physical world is threefold symmetric. The short shoulder path ends at
\(3\pi/16\); rotating it by \(2\pi/3\) gives another path of the same length ending at
\(41\pi/48\). The long point is at \(\pi\), only \(7\pi/48\) farther in material phase.

Let \(A\) be the entire southern boundary as a fixed material set, and let \(p\) be
the fixed northern material point \(q=41\pi/48\). For
\(F_h(s,q)=F_0(s,q+h)\), the restricted shoulder distances satisfy
\[
 d_{I_0|U}(A,p)\le\ell,\qquad
 d_{I_{7\pi/48}|U}(A,p)\ge d.
\]
An arbitrary fixed metric \(g\) assigns one distance \(d_{g|U}(A,p)\) to this same
material set and point. If both physical metrics are within relative error
\(\epsilon<1\) of \(g\), comparing all restricted path lengths gives (B).
Consequently **no common metric, radial or otherwise, can achieve error
\(\epsilon\le .03334721\) for this particular phase family through the two stated
phases**. A sweep through \([0,\pi/3]\) includes them. An ambient rigid motion
does not change the comparison. Separate material diffeomorphisms in the
shoulder interior are allowed if their boundary registration still gives these
same physical endpoint and boundary set. Modifications supported outside the
shoulder do not change the test.

This is a fixed-world, fixed-boundary-registration statement. A family whose
physical shoulder itself changes with time is a different unknown. It is not
excluded by this argument.

## A closed-surface comparison through two real caps

Write $h$ for the induced metric and $X$ for the physical position. Suppose the sphere is the union of a south disk with pole $S$, an annulus $U$, and a north disk with pole $N$. Their interfaces are embedded circles $\Gamma_S,\Gamma_N$. In each cap every path from its pole to the cap boundary has length at least $L_i^-$, and every boundary point can be reached inside the cap by a path of length at most $L_i^+$, for $i=S,N$. A true radial cap of proper meridian length $L_i$ has $L_i^-=L_i^+=L_i$. For a cap with $(1-\eta)g_i\le h\le(1+\eta)g_i$ relative to that true radial target, use $\sqrt{1-\eta}L_i$ and $\sqrt{1+\eta}L_i$ respectively.

Choose a continuous function $\phi$ on $U$ which vanishes on $\Gamma_S$ and whose physical differential has norm at most one. A Lipschitz function with the same path-length bound also suffices. Write $t(y)=\phi(y)$ on $\Gamma_N$. Choose $q\in\Gamma_N$ and define
$$
 b(q)=\min_{y\in\Gamma_N}\{t(y)+|X(y)-X(q)|\}.
$$
Let $\ell_-$ be the length of any one physical path across $U$ from $\Gamma_S$ to $\Gamma_N$. Its endpoints do not have to lie on a specified target meridian. Put
$$
 A=L_S^-+b(q)+L_N^-,\qquad B=L_S^++\ell_-+L_N^+.
$$
If $A>B$, every radial sphere metric $g$ with poles $S,N$ and
$(1-\epsilon)g\le h\le(1+\epsilon)g$, $0\le\epsilon<1$, satisfies
$$
 \epsilon\ \ge\ \frac{A^2-B^2}{A^2+B^2}.
 \tag{1}
$$

Indeed, on the south cap take its own pole distance clipped above at $L_S^-$. It equals $L_S^-$ on the rim. Extend it over the shoulder as $L_S^-+\phi$. The two functions agree along $\Gamma_S$ and are one-Lipschitz in their respective length metrics, hence in the glued length metric. For a path from $S$ to $q$, its first hit on $\Gamma_N$ is some $y$. The initial segment costs at least $L_S^-+t(y)$ by this calibration. The entire remaining path costs at least the ambient chord $|X(y)-X(q)|$, regardless of subsequent interface crossings. Thus $d_h(S,q)\ge L_S^-+b(q)$. A path from $N$ to $q$ costs at least $L_N^-$ before its first hit on that interface. Concatenating the chosen path of length $\ell_-$ with two cap paths gives $d_h(S,N)\le B$. Consequently
$$
 d_h(S,q)+d_h(q,N)\ge A,\qquad d_h(S,N)\le B.
$$
Every point of a radial sphere lies on a minimizing polar meridian, so $d_g(S,q)+d_g(q,N)=d_g(S,N)$. The two metric inequalities compare every path length and therefore every distance with factors $\sqrt{1\pm\epsilon}$. They give $A/B\le\sqrt{(1+\epsilon)/(1-\epsilon)}$, proving (1).

For a selected $q$, $b(q)=t(q)$ follows from $t(q)-t(y)\le|X(y)-X(q)|$ for all $y$. There is also a full-circle sufficient test. Suppose projection perpendicular to a fixed axis gives radius $\rho\ge\rho_*>0$ and azimuth $\alpha$ which parametrizes the rim once. If $\sup|dt/d\alpha|\le 2\rho_*/\pi$, the shorter azimuth separation $\delta\le\pi$ gives
$$
 |t(y)-t(q)|\le2\rho_*\delta/\pi
 \le2\rho_*\sin(\delta/2)\le|X(y)-X(q)|.
$$
The last inequality uses the exact planar distance between points of possibly different radii. Directly bounding the one-dimensional minimum defining $b(q)$ needs no common azimuth chart. If $t(q)>\min t$, compactness and injectivity of the rim give $b(q)>\min t$. Equality would force $y=q$ and $t(y)=\min t$ simultaneously.

A smooth unit-speed geodesic fan supplies such a potential when its material distance coordinate is single-valued on the whole relevant domain, extends continuously to the source, has differential of norm at most one there, and each claimed extremizing point has a radial path realizing the stated length. An independently calibrated subsolution $\Phi/B_\Phi$ only requires $\sup|d\Phi|_h\le B_\Phi$. This is the same global path comparison used for the earlier [entire induced-surface calibration](../../visible-flex-new-mechanism/results/R938-the-original-registered-spindle-diagonal-excludes-ten-percent-reach-at-one-part-per-million-metric-error.md). The earlier [belt with distance-preserving cap fillings](../../visible-flex-new-mechanism/results/R938-a-periodic-shared-metric-hairpin-belt-and-two-closed-polar-receivers-preserve-all-intrinsic-distances-of-the-belt.md) constructs a different pair of caps.

## Why a material threefold symmetry fixes the poles needed in (1)

Suppose $c$ is a nonidentity material isometry of order three with precisely two fixed points $S,N$, and $g$ is a radial $C^2$ sphere metric preserved by $c$. The poles of a nonround $g$ are $S,N$. This statement does not require marking target latitudes or finding a derivative of Gaussian curvature.

In meridian distance coordinates the intrinsic curvature of $g$ is a continuous function of the latitude parameter $s$. If this function is nonconstant, choose an intermediate value which occurs at neither pole and is not the value of any positive-width constant interval. There are at most countably many such exceptional interval values. The preimage in the open meridian interval has no nontrivial connected components. Each connected component of the corresponding curvature level on the sphere is therefore one latitude circle. The isometry $c$ permutes these circles. The orbit of any one circle consists of one or three latitudes. The adjacency graph of the components obtained by deleting these finitely many latitudes is a finite path. Its automorphisms have order at most two. Thus $c$ preserves each of the circles in the orbit and both of its sides. In either closed polar disk the unique point farthest from the separating latitude is its pole, because the distance to that circle equals $|s-s_{\rm circle}|$. Both poles are fixed by $c$ and exhaust its fixed points. If the curvature is constant, the radial identity $r''+Kr=0$ with the regular polar data gives a round sphere. The order-three isometry of the round sphere is a rotation and its two fixed points are antipodal. The polar distance identity used in (1) holds for them as well.

## Even the polar registration may vary in a limiting argument

Let $M$ be a fixed topological sphere with compact Riemannian length metric $d_h$. Suppose radial metrics $g_j$ on the same material points, with entirely arbitrary changes of chart, satisfy $(1-\epsilon_j)g_j\le h\le(1+\epsilon_j)g_j$ with $\epsilon_j\to0$. The full rotation circles $\mathcal A_j$ of $g_j$ act by $d_h$-bilipschitz homeomorphisms with constants $\lambda_j=\sqrt{(1+\epsilon_j)/(1-\epsilon_j)}\to1$. In the uniform metric on continuous maps, their union is equicontinuous with compact closure by Arzelà–Ascoli. Pass to a subsequence for which the compact subsets $\mathcal A_j$ converge in Hausdorff distance to $H$ inside this closure. The limit is connected since every $\mathcal A_j$ is connected. Every limit element preserves $d_h$ and is onto: choose preimages for a fixed point under the approximating bijections and pass to a convergent subsequence. Products and inverses belong to $H$ by taking approximating elements from the same index, using uniform continuity and the common bilipschitz bound. The same observation shows that all elements of $H$ commute.

The action cannot collapse to the identity even if all choices of pole and angular chart vary. Fix any material homeomorphism to the unit sphere and let $\iota$ be the corresponding fixed-point-free antipodal involution. Then $d_*=\min_x d_h(x,\iota x)>0$. The signed difference $s_j(x)-s_j(\iota x)$ of latitude values is continuous and changes sign under $\iota$. It vanishes somewhere. That point and its antipode are distinct points on a common nonpolar rotation orbit. Some member of $\mathcal A_j$ moves it by at least $d_*$. Compactness gives an element of $H$ with at least this uniform displacement. In particular a fixed sphere with finite intrinsic isometry group has a strictly positive bilipschitz gap to all radial metrics, including metrics with relabelled poles and latitudes. This qualitative statement provides no one-ppm constant by itself.

There is a more explicit relation to the two physical poles when $h$ itself has the material symmetry $c$. Write $a_j,b_j$ for the north and south poles of $g_j$, pass to limits $a,b$, and write $d=d_h$. The intrinsic diameter of each $g_j$ equals its pole-to-pole meridian length: from any pair one may go via either pole and the two resulting lengths sum to twice that length. Passing to the limit in the polar identities gives
$$
 d(a,b)=\operatorname{diam}_d M,\qquad
 d(a,x)+d(x,b)=d(a,b)\quad\hbox{for every }x.
 \tag{2}
$$
The group $H$ fixes $a,b$ and is transitive on each level of $d(a,\cdot)$. For if $d(a,x)=d(a,y)$ is an interior value, follow the $g_j$-meridian of $y$ to a point $y_j$ at $g_j$-latitude $d_{g_j}(a_j,x)$. Its distance to $y$ tends to zero. A rotation of $g_j$ sends $x$ to $y_j$, hence a subsequential member of $H$ sends $x$ to $y$.

For a $C^2$ metric $h$, equation (2) also gives ordinary polar circles around $a$. Each point distinct from $a,b$ lies on a minimizing $a$-to-$b$ geodesic. Any two minimizing segments from $a$ to that point must have the same terminal tangent, since appending the same continuation to $b$ leaves a minimizing curve and a corner is not minimizing. Geodesic uniqueness makes the segments identical. Every initial direction at $a$ reaches $b$ on such a minimizing geodesic, by applying (2) at a small positive distance in a normal neighborhood and continuing the unique geodesic. At each intermediate distance the exponential polar circle is consequently a continuous bijective image of $\mathbb S^1$, with inverse continuous by compactness. Transitivity of $H$ shows that the intrinsic curvature of $h$ is constant along each such circle. If it is nonconstant as a function of distance, the path-graph argument of the preceding section applies to the actual order-three isometry $c$ of $h$, even though none of the approximants $g_j$ was required to preserve $c$. It fixes $a,b$, which must equal $S,N$ in some order. For constant curvature the complete simply connected sphere is round and $S,N$ are antipodal. Thus on such a fixed physical metric any verified strict detour $d(S,x)+d(x,N)>d(S,N)$ rules out convergence through arbitrary radial charts. Only the registered or $c$-invariant target class obtains the explicit value (1) from this argument. The compact-group and antipodal statements above require no differentiability of $h$. Passing from a bare $C^2$ immersion to the final curvature argument requires the stated intrinsic regularity or a separate verification of polar geodesic uniqueness and invariance of continuous intrinsic curvature.

