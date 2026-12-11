# R1749. A common upper disk on three full returns through the moving arms

**Proved on a surface with three boundary circles.** Add a common rigid upper disk and three full smooth turns to the exact motion of [R1745](R1745-an-earlier-closest-phase-and-shorter-approach-to-each-upper-disk.md). These returns give two independent material circuits. The surface is embedded at every time, with a regular injective signed normal map through $.285$, initial diameter below $2.85$, material discrepancy above $.70$ and terminal diameter above $2.99$. The assembly has one fixed metric. We then show that the remaining boundaries of this particular assembly cannot be filled in a closed solution at the required reach. Already one lateral point of a return would force inconsistent intrinsic distances.

## Adding three cylindrical returns and a common back

Use the fixed $p=1$ version of R1745. Rotate the whole scene back through $t$, so the lower central part is stationary. The old windows still use the orientations before this last rotation when evaluating their formulas. The new parts will be stationary in this frame.

For $j=0,1,2$ put
$$
 q_j=.80+2\pi j/3,\quad
 e_j=(\cos q_j,\sin q_j,0),\quad
 t_j=(-\sin q_j,\cos q_j,0).
$$
Use coordinates $(X,Y,Z)$ along $e_j,t_j,h$, with $h$ the vertical unit vector. Each new piece is a product with $|Y|\le.10$. The initial part runs horizontally from $X=.56$ through $b=.95$ in the lower plane $Z=0$. Then use the unit-speed tangent $(\cos\beta,\sin\beta)$ in the $X,Z$ plane, starting at $\beta=0$. Put $\epsilon=.001,\kappa=3.45$ and
$$
 L=\pi/(2\kappa)+\epsilon.
$$
Over a first interval of length $L$ use the rate $\kappa\chi(w/\epsilon)\chi((L-w)/\epsilon)$ with the R1709 cutoff. It integrates to $\pi/2$. The horizontal and vertical displacements are equal by reflection of the rate. Denoting either by $c$, we have
$$
 1/\kappa\le c\le 1/\kappa+\epsilon
$$
by replacing $dw$ by $\beta'\,dw/\kappa$ and bounding the surplus. Next keep $\beta=\pi/2$ for length $1.18-2c$, then use the same rate over another interval of length $L$ to reach $\pi$. This gives $X=b$ again at height $1.18$. Continue horizontally to $X=.35$. The initial and terminal parts lie in planes, and the whole product is smooth.

Take a common upper disk of radius $.40$ centred on the axis at height $1.18$. Identify the overlaps in that plane, and identify the lower overlaps with the retained core disk of radius $.60$. These are open planar gluings, with no duplicate layers. In the lower plane the additions are in the arm gaps since their angular width to either side is at most $\arctan(.10/.56)<.18$. All material on these new pieces is stationary, so the metric and both derivatives agree on the overlaps. Three bands connect two disks in the same cyclic order seen from above. Following the boundary gives one component for each gap between consecutive bands. Equivalently the connected surface has Euler characteristic $2-3=-1$ and three boundary components. Its two independent cycles use actual separated turns at the top and the bottom. Piecewise smooth free edges suffice here. Tiny outward smoothings at their corners are possible in the planar overlaps.

## Checking the signed normals

In one new turn the angle is nondecreasing through $\pi$ and $\beta'\le3.45$. The projection proof in R1709 applies, including both horizontal sections. In the curved or vertical part $X_\sigma\ge b$ throughout the signed tube. Indeed horizontal displacement is the integral of $(1-\sigma\beta')\cos\beta$ from the start up to the vertical part, or its negative integral back from the end. Equality occurs only at the planar ends. Thus those offsets have angles within $.106$ of $q_j$. The distinct new turns are separated from one another. The overlapping planar pieces give just the common vertical segments from the two planes, separated in height. The new top plane cannot conflict with any old material since $1.18-.285>.581+.285$.

For the old material in a moving window, write the offset angle relative to that arm's initial axis as
$$
 \phi=\arctan(Y/X_\sigma)-t .
$$
Here $Y$ uses the old window coordinates. We claim
$$
 -1.14<\phi<.68 .
$$
For the original R1717 portion use $X_\sigma>1$, $Y\ge-.305$ and $Y\le1.79\sin(t+.171)$. The upper bound follows on the three intervals with endpoints $0,.2,.4,.78$ by bounding the sine at the right end and subtracting the left end. For the additions in R1745 use $X_\sigma>.680$ throughout. Indeed before the reflected plane $X_\sigma>.998$ and on it $X_\sigma\ge A-2.231$. Upper bounds on $Y$ on those same intervals are respectively $.35,.69,1.24$ by the endpoint formulas and the strip widths. Thus even on the last interval $\phi<\arctan(1.24/.680)-.4<.68$. Lower bounds are $Y>-.72$ until $t=.315$ and $Y>-.032$ afterwards. These give the claimed lower angle.

Since $.68<.80-.106$ and $2\pi/3-1.14>.80+.106$, the old window offsets miss every new turn. Among the planar portions at the bottom, the only overlaps are the identified ones. In particular an old bent patch before reaching the reflected plane has $X_\sigma>.998$ and cannot meet the lower new strip of radius at most $\sqrt{.95^2+.10^2}$. The old reflected plane lies at height at least $2/3.45>2(.285)$. The small optional graph on the lower core can be included by compactness, since the tube inequalities are strict and regularity holds throughout the required closed offset interval. This proves the stated signed tube bound and embedding, with strong spatial $C^2$ continuity in time.

Initially all new points have horizontal radius below $1.246$ and heights in $[0,1.18]$. The old initial radius is below $1.330$ and, with the centre flat, its height lies in $[0,.581]$. Thus the largest distance involving a new point is bounded by
$$
 \sqrt{(1.246+1.330)^2+1.18^2}<2.85 .
$$
The old initial diameter was already smaller. The old material witness of R1745 and the terminal triple survive on the enlarged domain. In particular the image discrepancy exceeds $.07$. These inequalities persist with the optional small central graph.

## Why this particular common back cannot be completed

Use the upper platform of the arm at angle $2\pi/3$, and mark its centre $P$. Put a second mark $Q$ in the new turn at angle $.80$ on its vertical part, at
$$
 X=b+c,\qquad Y=.095,\qquad Z=Z_* ,
$$
where $Z_*$ is the common platform height in R1745. In the present frame $Q$ is fixed. The horizontal position of $P$ is
$$
 e^{i(2\pi/3-t)}(A-2.20e^{i(.315-t)}) .
$$
At time zero the coordinates of $P$ lie in $[.179,.184]\times[1.048,1.055]$, and those of $Q$ lie in $[.794,.799]\times[.953,.959]$. The initial chord therefore has length less than $.64$ and is tangent at $P$. At $t=.78$ the first coordinate of $P$ is below $-.69$, so the final chord exceeds $1.48$.

In any closed solution the lower bound from the lower arms in R1729 permits using $R=.25$ as a reach radius. Measured in units of $R$ the two initial distances from $Q$ to the tangent centres at $P$ are both below $\sqrt{1+(.64/.25)^2}<2.76$. By (1) of [R1741](R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md) the intrinsic distance is below $R G(2.76)<.90$. This is incompatible with the terminal chord even with the allowed length comparison.

The contradiction uses only one marked point on the new turn. A [separate search](../notes/2026-12-11-r1749-static-passage.md) examines other locations. It is necessary to test where a moving arm comes close to an otherwise rigid return, even when their complete signed normal tubes on the open assembly are disjoint.
