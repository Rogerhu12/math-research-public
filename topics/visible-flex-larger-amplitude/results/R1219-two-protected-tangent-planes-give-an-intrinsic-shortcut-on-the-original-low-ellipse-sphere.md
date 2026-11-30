# R1219. Two protected tangent planes give an intrinsic shortcut on the original low ellipse sphere

The low geometry in R1216 has a quantitative obstruction before any choice of the three target-metric functions. Two fixed material labels have intrinsic distance greater than $4.456$ at phase zero and less than $3.124$ at phase one on every admissibly thick surface with the prescribed protected charts. Even completely free spatial shoulders cannot realize a common metric with relative error at most $0.34$. This removes the original $H=0.20$ geometry from the proposed Run154 input. It was prepared but never launched. The analytic comparison surface, initial mesh-independent tube and marked displacement in R1216 retain their stated scope.

## The physical data and the two times

Use the $C^2$ closed ellipse sphere of R1216 and its protected charts, given in `scripts/resume_20261130/r1216_ellipse_static_seed.py`, 8717 UTF-8 bytes, Git `a2d9fd14c214f06c2617239ba650ed54840f8641`. The ellipse has semiaxes $2,1$. Its label $q$ is proportional to arclength, measured from $(2,0)$ and increasing toward $(0,1)$. The physical height of the protected vertical cylinder runs from $-.05$ to $+.05$. The circular lower planar region has radius $.45$. It includes both the intrinsic Cartesian cap chart and the exactly round annular part of the shoulder. Its height is $-Z$, where

$$
 .680\le Z=H+Z_{\rm arc}\le .682,\qquad H=.20 .
$$

The upper Hölder markers have no role in the argument. For the original source, the two curved easing intervals have width $.002$, the meridional turn has radius $.48$, and the exact integrals give $.48\le Z_{\rm arc}\le .482$ as in R1216. An implementation with $Z$ anywhere in the displayed interval has the same obstruction. The only angular evaluations of the ellipse below are its four symmetry axes.

Let $p_+,p_-$ be the two material points on the lower boundary of the protected cylinder of labels $0,\pi$. The prescribed material shift is $q\mapsto q+\pi t/2$. At $t=0$ their positions are $(\pm2,0,-.05)$. Both tangent planes are perpendicular to the $x$ axis. At $t=1$ their positions are
$$
 A_\pm=(0,\pm1,-.05).
$$
At each $A_\pm$ the unit vector $-e_z$ is tangent. Put $B_\pm=(0,\pm.45,-Z)$. The unit vector $\pm e_y$ is tangent at $B_\pm$ and the straight interval from $B_-$ to $B_+$ belongs to the protected lower planar disk. At a chart boundary the tangency assertion follows from the actual common first jet. We can start surface geodesics into the free shoulder at these boundary points. The physical surface has no boundary there.

Assume the initial diameter is $D_0$ and that the two endpoint surfaces have reach at least $.1D_0$. The initial marked chord forces $D_0\ge4$. Thus we can use $r=.4$ on both complete physical surfaces. Intermediate phases, symmetry of the free shoulder and equality of its two caps play no part. The argument allows a freely chosen common metric, independently changing unprotected pieces at the two times, and an arbitrary piecewise or smooth material clock between these two endpoint configurations.

## Two geometric estimates used on the actual surfaces

For a closed embedded $C^2$ surface of reach at least $r>0$, both tangent open balls of every radius less than $r$ miss the surface. Expansion of their two squared-distance inequalities along any tangent unit direction gives the pointwise shape bound $|\mathrm{II}(v,v)|\le1/r$. Intrinsic unit-speed geodesics therefore have ambient acceleration at most $1/r$. A closed compact surface has minimizing geodesics between every pair. For precision at $C^2$ physical regularity, local metric coefficients are $C^1$ and Christoffel symbols are continuous. A unit-speed length minimizer satisfies the Euler–Lagrange equation for the quadratic energy in the weak sense. Its conjugate momentum has a continuous derivative after first obtaining Lipschitz regularity from the bounded right hand side, so it is a classical $C^2$ geodesic. A geodesic with a separately prescribed tangent exists by the continuous-ODE existence theorem. Conservation of speed and compactness of the unit tangent bundle extend at least one solution over each desired finite interval. No uniqueness at this regularity is being used.

For a closed subset $S$ of Euclidean space having reach at least $r$, any $a,b\in S$ with $d=|a-b|<2r$ satisfy
$$
 d_S(a,b)\le 2r\arcsin(d/(2r)). \tag{1}
$$
Here $d_S$ is the intrinsic shortest path distance of the whole subset. This is the positive-reach direction of Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology **3** (2019), 29–58, §2, Theorem 1 and Lemma 3, fourth page of the article (journal p. 32). Lemma 3 uses the actual reach; for any smaller $r$ the right-hand side increases at fixed $d$. The published primary full text is at https://doi.org/10.1007/s41468-019-00029-8 and the authors' institutional PDF is at https://research-explorer.ista.ac.at/download/6671/6741/2019_JournAppliedComputTopol_Boissonnat.pdf#page=4 . We apply the result to the entire closed surface. All short chords below have a strictly positive margin to $2r$. A short connection from (1) is free to leave any chart.

## A lower bound from the two initial tangent planes

On the initial surface take any minimizing unit-speed geodesic between the two labels, with length $L$ and orientation in the positive $x$ direction. Its first and last tangents have zero $x$ projection. Since $L\ge4>\pi r$ for $r=.4$, the initial and final subintervals of length $\pi r/2$ are disjoint. At arclength $s$ from the initial point the tangent has moved on the unit sphere by at most $s/r$. Its projection on the chord axis is therefore at most $\sin(s/r)$ up to $s=\pi r/2$. The same estimate holds running in from the other end; in the middle the projection is at most one. Integrating the projection gives
$$
 4\le 2r+(L-\pi r),\qquad
 d_0(p_-,p_+)\ge4+r(\pi-2)>4.456. \tag{2}
$$
This uses solely the actual second fundamental form along a true minimizing geodesic. A fixed material latitude or meridian need not be geodesic.

## A shorter path through the whole final surface

For each sign launch a unit-speed geodesic at $A_\pm$ along $-e_z$, and one at $B_\pm$ along $\pm e_y$. Follow each for $\ell=.10$. If $C$ is its new endpoint, its displacement from the Euclidean tangent extrapolation is bounded by the integrated acceleration,
$$
 |C-(C(0)+\ell C'(0))|\le\ell^2/(2r).
$$
The extrapolated horizontal gap is $.55-\ell$ on either side. The extrapolated vertical gap is $Z-.05-\ell$. Hence the two new points on each side have actual Euclidean separation
$$
 d\le\sqrt{(.55-.10)^2+(.682-.05-.10)^2}+
          .10^2/.4 < .723 < .8. \tag{3}
$$
Inequality (1) joins these two points by a path of length less than $.8(1.14)$. The elementary bound $\sin(1.14)>.723/.8$ follows, for example, from the sine Taylor lower polynomial through degree seven. Returning on the prescribed geodesics produces a path of length less than $2(.10)+.8(1.14)=1.112$ from $A_\pm$ to $B_\pm$. The two paths and the protected disk diameter give the whole-surface bound
$$
 d_1(p_-,p_+)< 2(1.112)+.90=3.124. \tag{4}
$$
The two short geodesics launched on one side need not meet each other. Formula (1) is what closes the gap between their true endpoints. Even if the resulting paths touch or retrace themselves, their total length provides (4).

## Uniform positive tolerance, including joint metric design

For a common positive target $g$ suppose both actual metrics $I_0,I_1$ obey $(1-\varepsilon)g\le I_i\le(1+\varepsilon)g$, with $\varepsilon<1$. Length distortion and minimization over all material paths give
$$
 \frac{d_0(p_-,p_+)}{d_1(p_-,p_+)}
 \le\sqrt{\frac{1+\varepsilon}{1-\varepsilon}} .
$$
Consequently
$$
 \varepsilon>
 \frac{4.456^2-3.124^2}{4.456^2+3.124^2}>.34. \tag{5}
$$
The inequality applies to each candidate separately. It costs no differentiability of the metric error, time differentiability or compactness in a refinement limit. It uses the same two material labels at the two times, as is necessary even if the target can initially be co-designed. Applying independent global Euclidean motions at the two times leaves the proof unchanged. The obstruction concerns the joint demand for a common relative metric and the required whole-surface reach with these specific protected patches.

## Dependence on the height and reach

For protected lower radius $c$, vertical gap $v=Z-.05$, actual lower reach bound $r$, and possibly different launch lengths $a,b\ge0$, the same construction gives the explicit upper bound
$$
 D_{\rm bridge}=\sqrt{(1-c-b)^2+(v-a)^2}
                  +(a^2+b^2)/(2r),\quad
 d_1\le 2c+2\{a+b+2r\arcsin(D_{\rm bridge}/(2r))\} \tag{6}
$$
whenever $D_{\rm bridge}<2r$. Only the first geodesic uses $a$, only the second uses $b$. For example, for the original interval in (3), $\ell=.18$ also works. To separate the upper and lower caps, observing only the lower cap already suffices. Moving or freeing only the marked upper cap while leaving the two waist phases and low lower cap as above preserves (5).

Raising $H$ to $.46$ would give $v\le .892$. If a candidate also has actual reach at least $.44$ at both times, take $a=b=.20$ and $r=.44$. Then $D_{\rm bridge}<.868<.88$ and $\arcsin(.868/.88)<1.41$. Thus $d_1<.90+.8+1.76(1.41)<4.182$, whereas $d_0\ge4+.44(\pi-2)>4.502$. This excludes even $\varepsilon=.07$. In particular that backup is obstructed for reach $.46$, or whenever the required $.1D_0$ is at least $.44$. The minimal radius forced solely by the waist remains $.4$. The same $\ell=.20$ estimate does not give the short chord required by (1) for $.4$ at height $.46$. This last observation is a limitation of this quantitative bound and supplies no existence conclusion for that intermediate parameter. A taller, separately fixed profile can change the intrinsic geometry of the shoulder and separate the protected pieces. It requires its own diameter, signed normal tube, label distances, and fixed-metric compensation analysis.
