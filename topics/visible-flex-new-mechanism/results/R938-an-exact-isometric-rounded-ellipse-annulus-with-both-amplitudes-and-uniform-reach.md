# R938. A compact exact isometric annulus with both amplitude inequalities and a uniform normal tube

**Proved.** A smooth annulus with boundary admits a fixed-metric motion with both requested amplitude inequalities and a uniform normal tube at the requested fraction of its initial diameter. Its physical time dependence includes material arclength inversion. Let $E$ be the centered filled ellipse of semiaxes $1$ and $1/20$, with perimeter $L$, let $B$ be the closed unit disk, and write $r=1/4$, $c=2\pi(1-r)/L$. For $0\le s\le1$ take the planar convex bodies
$$
 K_s=(1-s+sr)B+scE.
$$
The sum denotes Minkowski addition. In normal angle $\phi$ their support functions are
$$
 H_s=1-s+sr+sc\sqrt{\cos^2\phi+\tfrac1{400}\sin^2\phi}.
$$
The support parametrization $\gamma=H_sn+H_s'n'$ has positive arclength density $\rho_s=H_s+H_s''\ge1-s+sr\ge r$ (for ellipse semiaxes $a,b$, the density is $a^2b^2/H^3$). Integrating over a full turn gives perimeter $2\pi$ for every $s$. Define the material parameter $u\in\mathbb R/2\pi\mathbb Z$ as this arclength measured from the positive horizontal normal, and use the smooth inverse of $u=\int_0^\phi\rho_s(\psi)d\psi$ to define $\gamma_s(u)$. The compact annulus
$$
 F_s(u,y)=(\gamma_s(u),y),\qquad -1/4\le y\le1/4
$$
is a smooth family of embeddings with exact fixed metric $du^2+dy^2$.

Every planar boundary has reach at least $r$. At each boundary point with outward normal $n$, the inward tangent disk of radius $r$ is contained in $K_s$ because $K_s=rB+[(1-s)(1-r)B+scE]$. The outward tangent open disk misses $K_s$ by convexity. If a point at distance $d<r$ had two different nearest boundary points, it would lie at signed distance $d$ on a normal at the first one. For $0<d<r$, its closed radius-$d$ disk, except for the point of tangency, lies in the open radius-$r$ tangent disk on that side. That contradicts the second contact. Distance zero already has a unique nearest point. Nearest-point minimization for a Cartesian product separates in its factors and projection to a closed interval is unique. Thus the finite annulus, including its boundary, has reach at least $1/4$ throughout.

Its true initial diameter is $D=\sqrt{4+1/4}=\sqrt{17}/2$. The ellipse perimeter satisfies $4\le L\le4(1+1/20)=21/5$ by projecting onto the first axis and bounding speed by the sum of the two component speeds. Hence $5\pi/14\le c\le3\pi/8$. Reflection across the two coordinate axes splits the perimeter into four equal arcs and gives the vertical opposite labels $u=\pi/2,3\pi/2$ at both ends. At $y=0$ their chord drops from $2$ to $2(r+c/20)$. For every rigid alignment, the largest error at those two material points is at least half the chord decrement. Independently the terminal diameter is at least $2(r+c)$ by the horizontal end-to-end chord, and Hausdorff error controls half the diameter discrepancy under any rigid alignment. Thus
$$
 \frac{\delta_{\rm mat}}{D}\ \ge\ \frac{1-r-c/20}{D}>0.3,\qquad
 \delta_{\rm E}\ \ge\ r+c-D/2>0,\qquad
 \frac{\inf_s\operatorname{reach}F_s}{D}\ \ge\ \frac1{2\sqrt{17}}>0.1 .
$$
For the first strict comparison one may use $\pi<22/7$ and $\sqrt{17}<25/6$. For the second use $\pi>3$ and the same radical bound. All estimates refer to the diameter of this entire annulus.

A closed extension has two moving boundary circles to fill, with vertical material conormal and the prescribed first and second jets. In particular at a seam its fixed intrinsic completion must allow the two horizontal opposite material labels to be at least $2(r+c)$ apart in intrinsic distance, since this is their terminal Euclidean separation. The diameter, reach, and both amplitude ratios must then be measured on the completed surface. No caps or whole closed solution are asserted here.
