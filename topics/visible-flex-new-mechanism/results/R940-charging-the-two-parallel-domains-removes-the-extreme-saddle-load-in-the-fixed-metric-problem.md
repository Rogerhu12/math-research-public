# Charging the two parallel domains removes the extreme saddle load in the fixed-metric problem

**Proved.** Consider the [enlarged polynomial middle, fixed metric, observation times and observations](./R940-excluding-antipodal-normal-contacts-at-every-radius-in-the-price-problem.md), with $R_0=.298772$, the exchange symmetry and no required mirrors. Denote the original polynomial error infimum at $R_0$ by $e_*$. We introduce an auxiliary optimization in which the **shape carrying the tube and the map carrying the metric cost are allowed to differ**. The penalty compares actual domains by translations and the two offsets at the *current* tube radius. This radius dependence has a favorable sign. It gives the following condition for a positive floor.

Suppose $e_*>0$. Either a sequence of the optimizations below with prices tending to zero gives the collapse described below (which implies case 1), or for all sufficiently small fixed prices the following holds. Take **any** minimizing sequence and any subsequence on which the tube parameters converge to $r$. On a further subsequence some single-pose images carrying the tube converge to a closed $C^{1,1}$ surface $S$ with reach at least $r>0$ and one of the following properties.

1. A supporting radius-$r$ ball has distinct feet.
2. The [rolling-center pressure identity](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) holds on $S$ with nonzero positive pressure, **no tangent stress**, and a normal value density $h$ satisfying
$$
              |h(x)|\le C(1+r^2K(x)),\qquad
                   \int_S|h|\,dA>0.                                 \tag{1}
$$
In case 2 there is positive surface area where $1+r^2K>0$ **outside** the relatively open patches on which the two pressures dominate fixed positive fractions of their sum. In particular both local [fourth-order separation bounds](./R940-the-two-rolling-centers-and-a-fourth-order-comparison-of-opposite-pressures.md) cannot hold off a null set in $\{1+r^2K>0\}$ in the sense of such open patches. There is no assumption about the surface area of the extreme saddle set $\{1+r^2K=0\}$.

The proof does not show that the two alternatives are impossible. In particular the comparison films in this optimization have no a priori lower bound on every matched chord besides what follows from the geometry and closeness.

## Two domains and a test of equality

For an embedded sphere write $U^+$ for its closed bounded domain and $U^-$ for the closed complementary domain. Write $U^\pm_s=U^\pm+\overline B_s$ for their closed offsets. Use $A$ for a reference sphere and $S$ for a comparison sphere. In a fixed large ball containing the images with room to spare take continuous weights $0\le w^\pm_A\le1$ positive in the interior of each reference domain and zero outside, with a common compact cutoff. For example use the minimum of one and distance to the other domain, times the cutoff. Choose a countable dense list $v_i$ in the unit ball and set
$$
 \Phi_s(A,S)=\sum_{i=1}^\infty2^{-i}\sum_{\pm}
        \int_{\mathbb R^3} w^\pm_A(z)
                  {\bf1}_{z+s v_i\notin U^\pm_s(S)}\,dz .             \tag{2}
$$
Use indices starting at one. This nonnegative penalty vanishes for $A=S$.

If $\operatorname{reach}(S)\ge s>0$ and $\Phi_s=0$, then the spheres coincide **unless** a center at distance exactly $s$ from one comparison domain lies in the interior of its offset. Indeed for every interior reference point $z$ near the spheres all $z+s v_i$ belong to the corresponding closed offset by positivity and openness of the failure. Thus the whole closed ball about $z$ of radius $s$ is in it. Except in the stated collapse, this forces $z$ into that comparison domain. To see it, a point outside at distance exceeding $s$ is already excluded. At distance $0<d\le s$ follow a nearest outward normal: the center at distance $s$ along the normal has domain distance $s$ and is within $s-d$ of $z$. If the offset had an open neighborhood of this center, multiple nearest feet could obstruct extension past radius $s$.
 
In the exceptional case the directions from nearest sites to this center cannot be in any open hemisphere. Otherwise a short displacement in a common increasing direction increases all the distances, by compactness and a uniform derivative bound near the nearest sites. In particular there must be distinct feet. In the absence of this exception the two inclusions just proved force equality of domains by taking closures on both sides and using the common bounding ball. This qualification is essential for an offset at the exact reach.

The penalty is continuous for uniform signed distance convergence of both spheres and convergence of the positive radius in the indicated reach range. The only level sets at issue have distance precisely $s$, and are null since they are covered by the Lipschitz normal offset of the comparison surface. Use dominated convergence for the integral and the summable weights.

## Auxiliary films

Take $R_0<R_1<\operatorname{reach}(H)$ where $H$ denotes the fixed middle. Use the [arbitrarily accurate short-seed construction](./R940-exact-C1-motions-with-arbitrarily-little-chord-contraction-on-all-scales.md) and its polynomial approximations. Fix $\gamma>0$ small and $0<a<R_0$ small enough for at least one reference movie $A$ with the same middle and exchange to have all the following properties:
* its error is at most $e_*/4$ and its all-time reach is at least $a$,
* its diameter and both observed displacements meet the original requirements with additive slack at least $\gamma$ in each,
* it is polynomial and lies in a fixed large ball.

Allow all such references, using no dependence of $a,\gamma$ or the ball on the prices to come. Couple one to a comparison movie of smooth spheres $S_t$, continuous in the smooth topology with the same middle and exchange, and require
$$
       a\le s\le R_1,\qquad \operatorname{reach}(S_t)\ge s,\qquad
                  \sup_t d_H(A_t,S_t)\le\delta.                      \tag{3}
$$
Here $A_t$ denotes also the image. Choose $\delta$ small, and use a still larger ball for (2). There is **no feasible pair** with $s\ge(R_0+R_1)/2$. Indeed the [nearest projection estimates](./R940-a-positive-floor-requires-double-feet-or-colliding-opposite-balls-in-the-limit-images.md) for surfaces with a common positive tube $a$ give smooth markings on $S_t$ with position changes $\le\delta$ and squared derivative changes $O_a(\delta)$ relative to the old ones. These are continuous in spatial $C^2$, preserve the middle and exchange, and have error below $e_*/2$ with strict observations for sufficiently small fixed $\delta$. Polynomial approximation with that middle and exchange retains the spare tube and gives error below $e_*$ in the original problem, impossible.

For $\lambda>0$ minimize
$$
              \sup_t\Phi_s(A_t,S_t)-\lambda s .                     \tag{4}
$$
Choosing $S=A,s=a$ gives cost $-\lambda a$. There is a dichotomy. If there are prices decreasing to zero and feasible pairs of cost within $o(\lambda)$ of their infima with some distance in (3) at least $\delta/2$, take those poses, and a subsequence with radii tending to $r$. The two limits exist in signed distance after extraction by [positive reach compactness](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md). They are separated, yet $\Phi_r=0$ there. This gives the exceptional collapse of (2) in a comparison limit with reach at least $r$, as stated. Otherwise for all sufficiently small fixed $\lambda$, every minimizing sequence is eventually at distances below $3\delta/4$. This follows by diagonal selection if it were false. We now work in this second case.

## The first-order cost sees both Jacobians

For a fixed smooth comparison sphere of reach at least $s$ consider an ambient variation $x\mapsto x+hV(x)$, accompanied by $s\mapsto s+h$. Suppose the image has reach strictly above $s+h$ for all sufficiently small $h>0$. Denote either outer normal of the two domains by $n$. On the moving offset the normal speed is $1+V\cdot n$ at zero, because the variation of the unit normal is perpendicular to it. For a single term with $v=v_i$ in (2), change variables to the offset translated back by $(s+h)v$. Its outward speed is now $1-v\cdot n+V\cdot n$. Thus the right derivative of the missed weighted volume at zero is
$$
     -\int_S w^\pm_A(x+s n-sv)(1-v\cdot n+V\cdot n)
                               \det(I+s D_S n)\,dA .
$$
This follows at positive $h$ from the ordinary volume variation, by integrating over the swept normal layer, first with smooth and then continuous densities. Its limit at zero is the displayed formula by smooth dependence of the parametrized surfaces, including when a terminal offset sheet degenerates at zero. Continuity of the integral at zero then gives the right derivative. For each fixed smooth compact movie the same upper estimates hold uniformly in time by compactness, with continuous reference weights. All terms are bounded independently of $v$.

Both determinants are nonnegative and their sum equals $2(1+s^2K)$. Discard the favorable $1-v\cdot n\ge0$ term. Thus the upper cost derivative, even after taking the sum in (2), is at most
$$
                       2\int_S |V\cdot N|(1+s^2K)\,dA.                \tag{5}
$$
No derivative of $V$ enters this bound.

For fixed smooth $V$, the integral in (5) is continuous under convergence of the radii and of oriented images with the common reach bound. In local graphs the heights converge in $C^1$ with bounded Hessians. The determinant of the Hessian converges weakly against continuous compactly supported functions by
$$
       \det D^2u=\partial_1(u_1 u_{22})-\partial_2(u_1 u_{12}),
$$
first for smooth graphs and then for $C^{1,1}$ graphs by local smoothing. The weak second derivatives of the heights converge weak-star by boundedness and distributional convergence. Multiplication by the continuous graph factors of $K\,dA$ and the remaining factors preserves the convergence, and a finite partition gives the assertion.

## Forced pressure

Fix any minimizing subsequence with $s_j\to r$. Use the compact family of all limits of comparison images at arbitrary single times in the first half. Assume none has distinct feet. On any such limit consider the simultaneous strict requirements
$$
           L_V>8/r\ \text{on both signs and all directions},\qquad
                    2\int_S |V\cdot N|(1+r^2K)\,dA<\lambda/4.         \tag{6}
$$
If they fail, separate the image of the linear map $(L_V,V\cdot N)$ in the product of continuous functions on the signed direction bundle and $L^1((1+r^2K)dA)$ from the open convex test region. As in the [cheap tube argument](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md) the pressure is nonnegative and nonzero, since the second open ball is centered at zero. Its companion measure has form $hN\,dA$ with $|h|\le C(1+r^2K)$ by $L^1$ duality. Testing a dilation, cut off away from the surface, gives $\int L_x\,dF=F(1)>0$, so $h$ is not zero almost everywhere. By [load localization](./R940-a-bounded-normal-load-can-only-act-at-maximal-negative-Gauss-curvature.md) the load vanishes on every open patch of two-sided pressure comparability, because there it can only act at $1+r^2K=0$ where its weight already vanishes. A countable subcover and the rolling-center comparison give exactly case 2.

If instead (6) holds on every limit, choose finitely many ambient fields and open sets of images covering the compact limit family. On the corresponding late images each chosen field and the convex mixtures at any overlap increase the tube from $s_j$ to at least $s_j+2h$ for all sufficiently small $h>0$ **uniformly in $j$**. To recall the reason, any sequence of signed chord prices tending to one has chord lengths tending to zero by absence of double feet. Its negative variation tends to $L_V$ along convergent directions and normals, with uniform quadratic remainder by subtracting the ambient affine term. Shrink the neighborhoods to keep the strict derivative margin as in the cheap tube proof. By (5) and continuity also keep the cost bound below $\lambda/2$ on them. Take continuous partitions in image space, so on the first half the chosen mixtures are continuous in time. In a neighborhood of the exact middle one may instead use the zero field: the middle has reach strictly above $R_1$, so no near-tight chords of *separated* endpoints occur there, but Hausdorff closeness alone does not control short chords of approximants. To handle this, for each fixed $j$ use a continuous time cutoff to zero supported where the actual smooth film is close to the middle in $C^2$, with a fixed tube surplus above $R_1$. Such a time neighborhood exists by continuity and the chord test. The family there retains a uniform surplus for all small ambient variations from the finite list or its convex hull. Reflect the first half by exchange.

For uniform control of the cost over a positive step, integrate from zero to $h$ at the intermediate radii $s_j+u$ along the path $\operatorname{id}+uV$, $0<u<h$. The ambient velocity there is $V\circ(\operatorname{id}+uV)^{-1}$. The right side of (5) stays below $3\lambda/4$ uniformly for all small $h$ and late $j$: otherwise take a convergent subsequence of the original images, mixture coefficients and $u\to0$, and use the continuity proved above at their common limiting radius. The velocity fields converge uniformly there. Thus comparing the supremum of costs requires no uniform bounds on derivatives of the small-scale curvature of the smooth films. The reference stays fixed.

Choose $h_j\downarrow0$ slowly so the objective gaps are $o(h_j)$. There is room in the radius interval by the separation from $R_1$, and the positions change by $O(h_j)$ within the fixed distance slack in (3). Increasing the radius by $h_j$ now decreases the objective by at least $\lambda h_j/4$, impossible. This proves the alternatives for the same fixed material metric and observation times throughout.
