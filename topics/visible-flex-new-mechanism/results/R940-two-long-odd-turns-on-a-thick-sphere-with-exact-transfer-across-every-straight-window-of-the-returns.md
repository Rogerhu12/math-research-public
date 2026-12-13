# Two long odd turns on a thick sphere, with exact transfer across every straight window of the returns

**Proved.** Two [reciprocal rectangles](R940-two-opposite-pairs-of-translated-plane-geodesics-on-a-common-curved-rectangle.md) of length $10.10$ and width $.40$ occur together on a single closed motion with
$$
 D_0<9.91,\qquad\inf_t\operatorname{reach}\ge .995,\qquad
       \delta_{\rm mat}>3.00>.30D_0,\qquad \delta_{\rm E}>1.08 .
$$
The surfaces are $C^2$ embedded spheres continuous in $C^2$, and both displacement bounds hold at the last pose. Each rectangle uses the same motion of its four edges as in the reciprocal formulas, and carries open regions of both signs of Gaussian curvature, with time-dependent second form. The two long edges lie on complete flat annuli with true closed plane periods.

Between the rectangles two short returns carry arbitrary finite numbers $M\ge1$ of additional complete transverse strips. The shifts and frame transfers work on all of them together. On each return the remaining $M+1$ open rectangles have material widths $3.184/(M+1)$. The error of their explicit geometric fillings relative to one fixed tensor is quadratic in the transverse input amplitude for fixed $M$. This last estimate is only a bound, with no assertion of a convergent approximation at fixed nonzero amplitude. The two large end disks outside the annuli also need a common metric. At zero transverse input the complete belt is exact and only these disks remain.

## A large planar period

Use the [turn profile and rim construction](R940-a-closed-sphere-with-a-true-conjugate-period-four-paired-turns-and-two-open-metric-disks.md) with the following changes. Write
$$
 A=10.10,\quad T=1.593,\quad \beta_0=1.569,\quad
       \lambda=1-.95t,\quad\beta=\lambda\beta_0,\qquad 0\le t\le1 .
$$
On the first half $0\le s\le A/2$ of the long side use angle $\theta(s)$ rising from zero to $\beta$ over $T$, staying constant, then returning to zero by reflection in $A/4$. Each turn uses gaps and ramp lengths $\eta=.001$ as in the paired-turn construction. Extend by $\theta(A-s)=-\theta(s)$. This is $\lambda$ times the initial angle, whose derivative has magnitude at most $\beta_0/(T-3\eta)<.987$. Put
$$
                X=\int_0^A\cos\theta,\qquad Y=\int_0^{A/2}\sin\theta .
$$

Start the upper long side at $(-X/2,b)$ with tangent $(\cos\theta,\sin\theta)$. The height at its middle is $b+Y$ and it ends at $(X/2,b)$ with the same horizontal tangent. Its lower copy is the rotation by $\pi$ about the origin. At the right end insert a clockwise return turning through $\pi$. Use $M+1$ equal turns, each of length $3.184/(M+1)$ with angle magnitude $\pi/(M+1)$. Use $\eta/(M+1)$ for the two gaps and both ramps, so the turn rate is bounded by $\pi/3.181<.989$. Insert $M$ straight windows of length $.01/M$ between consecutive turns. The total length of one return is $3.194$.

Define $2b$ as the vertical drop in this return. Symmetry makes its horizontal displacement zero. For its running turn magnitude $\alpha$ the drop is the integral of $\sin\alpha$, so
$$
                    1/.989\le b\le1+(3.194-\pi)/2<1.027 .
$$
For the estimates insert $\alpha'/.989\le1$ for the lower bound and use $1-\alpha'\ge0$ for the upper bound. Thus the return reaches the lower copy exactly, and the second return is obtained by the same rotation. Denote the full plane curve by $\gamma(s)$ with outward normal $\nu$.

Every offset $\gamma+\xi\nu$, $|\xi|\le1.005$, is an embedded curve. The positive speed factor follows from the turn rate. On the upper long side $x$ increases strictly from $-X/2$ to $X/2$, and $y$ first increases weakly and then decreases weakly, with equal endpoint values $b+\xi>0$. The lower side is below the axis. The right return stays in $x\ge X/2$, reaching equality only on its initial and final horizontal intervals. Its $y$ decreases strictly between the end intervals. In fact all its intermediate straight windows have positive $\sin\alpha$. These facts and the rotated description separate all the pieces. The offsets are strictly nested. For example a sufficiently small increase of $\xi$ on any one offset moves it outwards in its ordinary normal collar. Compact subintervals of the allowed offsets can be covered by these local collars, and inclusion is transitive. This proof does not require a radial graph of the enclosed region.

## A closed zero-input family

Use the vertical cylinder $(\gamma(s),z)$, $|z|\le H=.30$, and the two quarter rims of length $U=1.575$ exactly as in the paired-turn construction. In the upper rim the curve moves inward by $r(v)$ and upward by $j(v)$, with $r'=\sin\psi$, $j'=\cos\psi$ and $0\le\psi'<1$. At its end $r(U)=j(U)=a<1.005$. The upper and lower faces are the entire plane disks bounded by the terminal curves.

The signed tube argument there uses just the nested horizontal layers. At signed offset $|\xi|<1$ the horizontal shift $-r+\xi\cos\psi$ belongs to $[-a,1]$. The height increases to the terminal plane, and at each fixed intermediate height the horizontal shift has derivative $1/\cos\psi$ with respect to $\xi$. The planes are the innermost disks at their respective heights. This proves reach at least one here as well. The same rim chart, with the plane material extended by a velocity field through the moving planar collar, gives a family of $C^2$ embeddings on one fixed sphere. The cylinder metric is exactly the fixed product $ds^2+dz^2$.

## Size at the strongly folded end

For the initial long side put $R=(T-3\eta)/\beta_0$. The horizontal extent and rise satisfy
$$
 \begin{split}
 X_0&\le 4R\sin\beta_0+(A-4T)\cos\beta_0+12\eta<4.073,\\
 Y_0&\le 2R(1-\cos\beta_0)+(A/2-2T)\sin\beta_0+6\eta<3.894 .
 \end{split}                                                            \tag{1}
$$
On each turn integrate against $R|\theta'|$, bounding the residual by $3\eta$; both components have the indicated weak signs on the first half. The numerical bounds follow, for instance, from the alternating series through degree thirteen with the next term bounding the remainder.

For every $0\le r\le a$ at this pose,
$$
                         |\gamma-r\nu|\le4.94-r .                        \tag{2}
$$
We detail the upper half and the right return. On the first turn $|x|\le X_0/2$, and the height is between zero and $b+R(1-\cos\beta_0)+3\eta<2.05$. On the approach to the middle maximum from the left, over the last turn of that half, compare to a circle of radius $R$ with upper point $(0,b+Y_0)$. At the same tangent angle the position differs by at most $3\eta$, by backward integration with the same residual. The inward offsets have identical differences at the matched angle. The circle center is $(0,b+Y_0-R)$ and $R>1.005$, so the resulting norm is at most $b+Y_0-r+3\eta<4.94-r$. Here $b+Y_0>R$ also follows by integrating against $R|\theta'|$ on the two turns. The intermediate straight obeys the same estimate by convexity of the norm. Reflection accounts for the other half. On the right return the largest horizontal coordinate is at most $X_0/2+1+(3.194-\pi)/2$, by integrating $\cos\alpha$ through the first half with the angular-rate estimate. The inward offset decreases that coordinate and $|y|\le b$ throughout the return. This proves (2).

At every upper rim point $r\ge1-\cos\psi$ and $j\le\sin\psi+.005$. Thus
$$
             D_0\le2\left(1+\sqrt{3.94^2+.305^2}\right)<9.904 .
$$
The same estimate applies to the planes by taking the maximum norm on their boundaries.

## Two displacements

At the last pose the elementary cosine bound and the estimate $\theta_0(s)\le \beta_0 s/(T-3\eta)$ on the first turn give
$$
        X_1\ge A-\frac{.05^2\beta_0^2}2
           \left(A-4T+\frac{4T^3}{3(T-3\eta)^2}\right)>10.081 .
$$
Thus the two endpoints of the upper long side increase in distance by more than $6.008$. This holds for any prescribed fixed height on the straight cylinder. The two return midpoints add at least $2$ to the final horizontal extent by the preceding angular integration, using the lower bound instead. Therefore the marked displacement exceeds $3.004$ and the minimum Hausdorff discrepancy under rigid alignments exceeds $1.08$ by the diameter difference.

## Replacing two entire long rectangles by reciprocal bends

Keep $M$ fixed. Write $h=.20$ and take a nonzero smooth odd function $l$ supported in $(-.14,.14)$. One example uses $l(v)=v\exp(-1/(.14^2-v^2))$ inside this interval, zero outside, then divides by its maximum absolute value. Put $L(v)=\delta l(v)$ with $\delta>0$ sufficiently small. Define
$$
     Z(v)=\int_0^v\cos(L/\lambda),\qquad
     J(v)=\int_{-h}^v\sin(L/\lambda),\qquad -H\le v\le H .
$$
The oddness makes $J=0$ near both ends and $Z$ odd, increasing, with derivative one there. Replace the spatial height of the cylindrical part by the interval $[-Z(H),Z(H)]$. Translate the two rims and their disks vertically to the corresponding heights. Their existing material coordinates are retained.

Over the upper long side in $|v|\le h$ use the exact rectangle of the preceding result with $K(s)=-\theta_0(s)$ and second angle $L(v)$ in the coordinate shifted to $[0,2h]$. The contraction and regularity bounds there hold for all sufficiently small $\delta$, uniformly for $.05\le\lambda\le1$. Use initial orthonormal frame $e_x,e_z,-e_y$, with origin shifted to $(-X/2,b,-Z(h))$. The two horizontal edges of this rectangle are precisely the upper long side at heights $\pm Z(h)$, with straight extrusion in neighborhoods of those edges. Near each vertical edge the map is
$$
                  (\gamma(s)-J(v)\nu(s),\ Z(v)).                          \tag{3}
$$
Indeed $K=0$ in short initial and terminal straight intervals. The first edge has transverse derivative $\cos(L/\lambda)e_z-\sin(L/\lambda)e_y$ and the other one is its translate by $X e_x$ with the same full frame. Reflect by the half-turn around the vertical axis for the second rectangle. Extend along $h\le |v|\le H$ by $(\gamma(s),Z(v))$.

At each of the two complete returns choose a fixed smooth function $\chi(s)$ equal to one near the two ends and throughout every straight window, zero on the supports of all the return turn rates. Make the transitions entirely within the straight gaps of the individual turn profiles. On the returns use
$$
                  (\gamma(s)-\chi(s)J(v)\nu(s),\ Z(v)).                   \tag{4}
$$
All the joins agree on collars by (3) and the vanishing transverse input. Near the vertical material levels $v=\pm H$ the map is the old cylinder with only a constant vertical translation. Thus the new family remains continuous in $C^2$ on the very same material sphere. The two rectangles and every window agree in their exact vertical displacement $2Z(h)$ between the two chosen levels, with the corresponding exact derivative transfer. All four edges of each long rectangle are geodesics.

By the continuous dependence in the rectangle equations, the modified family converges to the zero-input one in spatial $C^2$, uniformly over time, as $\delta\to0$. In particular it retains embedding and reach at least $.995$ for sufficiently small fixed positive $\delta$. For detail, the compact initial family has a uniform graph scale and bounded second derivatives. For sufficiently short chords, Taylor expansion in finitely many charts gives the two normal-chord inequalities at radius $.995$, by the upper bound one on the initial shape norms and uniform continuity of the second derivatives. For pairs of material points separated by a fixed positive amount the initial spatial separations have a positive minimum by compactness and embedding. Their radius-one inequalities have uniform strict slack at $.995$, so they persist, as does separation. The inequalities exclude two closest feet at distance below $.995$. Diameter and both displacement margins persist as stated, or for the marks one can use the unchanged horizontal distances on the two transferred levels.

The metric on the rectangles is independent of time, and $K_g=K'L'/(pq)$ there assumes both signs on open sets. On the straight windows (4) has exactly the product metric. That metric also holds throughout the two complete annuli $.14\le|v|\le H$ away from the part of the rectangles occupied by the transverse pulse, with the following clarification. Within a long rectangle the cumulative angle $L$ and its derivative vanish on the lower and upper exterior intervals. Integrating (2) of the rectangle proof from the nearer edge gives $p=q=1$ there, so these are true product annuli on the whole circumference.

On the remaining return rectangles, wherever $\chi$ or its derivative is nonzero the planar normal is constant. Elsewhere the displacement term in (4) vanishes to first order. The difference of the three induced entries from $1,0,1$ is therefore exactly
$$
       (\chi' J)^2,\qquad
       \chi'\chi J\sin(L/\lambda),\qquad
       -(1-\chi^2)\sin^2(L/\lambda).
$$
This proves the stated uniform quadratic bound relative to the product metric for fixed $M$. The fixed comparison tensor agrees on collars with that of each reciprocal rectangle and straight window. For a prescribed number of returns or a prescribed upper width of an individual missing rectangle one may take the corresponding finite $M$ before choosing $\delta$. No limit in $M$ is required to get the exact patches.

A nonzero metric error remains in this auxiliary return motion: where $\chi=0$ the third entry changes with $\lambda$ at each nonzero value of $L$. The terminal disks including portions of the turning rims are a separate larger gap. Shrinking $\delta$ does not solve the metric problem on them.

## Meshes and what they represent

The [generator](../scripts/r940_mesh_the_two_long_odd_turns_and_subdivided_returns_on_the_closed_sphere.js) produces the entire zero-input family, so the whole cylinder already has a common metric. The nonzero two-family modification is given by (3)–(4) and the integral and frame equations of the rectangle result. The mesh script does not approximate that modification.

```sh
node scripts/r940_mesh_the_two_long_odd_turns_and_subdivided_returns_on_the_closed_sphere.js 0.5 12 1 > double-odd-middle.obj
```

Use the arguments time, subdivision count and number $M$ of windows per return. Use equal subdivision and window counts when sampling multiple times of a single family. Each plane disk uses the region between the two height graphs on $[-X/2,X/2]$ and a half disk at each end. The latter is triangulated from the midpoint of its straight diameter since its turning profile is convex there. These are physical disk samples. The smooth correspondence through the disks is specified separately by the velocity field. The $16$-panel Simpson rule is used on each short profile ramp and exact straight and circular integrals on the rest. The script checks paired edges, consistent orientations and Euler characteristic.

For $M=1$ and subdivision $12$ there are $13\,920$ vertices and $27\,836$ faces. The following values are **numerical mesh diagnostics**.

| Time | $X$ | $Y$ | Area | Volume |
|---|---:|---:|---:|---:|
| $0$ | $4.06624$ | $3.89012$ | $100.0949$ | $60.2750$ |
| $1/4$ | $6.31948$ | $3.42353$ | $120.9073$ | $87.3752$ |
| $1/2$ | $8.20800$ | $2.60711$ | $128.1288$ | $96.7749$ |
| $3/4$ | $9.51300$ | $1.51906$ | $119.5480$ | $85.5940$ |
| $1$ | $10.08199$ | $.27099$ | $98.4284$ | $58.0832$ |

In particular the two long-side displacements coexist on a thick sphere with marked transfer in both directions. A new metric construction is still required on the remaining regions.
