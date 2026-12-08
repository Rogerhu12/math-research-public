# Unwinding a spherical space curve gives a thick closed torus with large physical and material motion

A smooth embedded torus has a continuous family of smooth embeddings with initial diameter $9.8$, reach $1$ throughout, constant area and constant enclosed volume. At the final time its image displacement modulo rigid motions is at least $1.8$ and its material displacement is at least $3.6$. The target thresholds for this initial shape are $.98$ and $2.94$. The circular fibres give an explicit fixed-metric defect, quantified below.

## A family of closed spines

For $0\le a\le3/10$ take
\[
Z_a(t)=(\cos t+a\cos 3t,\ \sin t-a\sin 3t,\ 2\sqrt a\,\sin2t).
\]
Let $\ell(a)$ be its length and set $S(a)=3\ell(3/10)/\ell(a)$, $\Gamma_a=S(a)Z_a$. Use $a=(3/10)(1-h)^2$ with $0\le h\le1$. Every spine has the same length $L=3\ell(3/10)$. The horizontal projection has strictly increasing argument because $1-3a^2-2a\cos4t>0$. Thus each spine is embedded. Its speed squared before scaling is
\[
I=1+9a^2+8a+2a\cos4t.
\]
In particular $S(a)\ge3$. The curve lies on the sphere of radius $S(a)(1+a)$ and the points with parameters $0,\pi$ realize its diameter.

The squared norm of $Z_a''$ is $J=1+81a^2+32a-14a\cos4t$. The curvature is bounded above by $\sqrt J/(S I)$, with equality at $\cos4t=-1$, where $J$ is largest, $I$ smallest and $Z_a'\cdot Z_a''=0$. The least radius of curvature is therefore
\[
S(a)\frac{(1+3a)^2}{\sqrt{1+46a+81a^2}}\ \ge\ \frac23S(a).
\]
The derivative of the factor has the sign of $486a^2+252a-34$ and vanishes at $a=1/9$.

For a pair of different points write $t=m-\delta,\ t'=m+\delta$ with $0<\delta\le\pi/2$ after selecting the shorter parameter interval. The squared chord divided by $4S^2$ equals
\[
P(y,m)=y[1+9a^2+8a+2a\cos4m-(24a^2+8a)y+16a^2y^2],\qquad y=\sin^2\delta .
\]
The coefficient of $\cos4m$ follows from $\sin^2(2\delta)-\sin\delta\sin(3\delta)=\sin^2\delta$. For fixed $m$, $P$ is concave on $[0,1]$ since $P_{yy}\le16a(3a-1)\le0$. At a doubly perpendicular chord either $\delta=\pi/2$ or $P_y=0$. The latter has value at least $P(1,m)$ by concavity. Hence the least doubly critical half distance is $S(1-a)$, attained at $m$ with $\cos4m=-1$, $\delta=\pi/2$. At $a=0$ this is the diameter chord of a circle.

For a smooth embedded closed curve the reach is the lesser of the focal radius and half the doubly critical self-distance. Before a first focal point the normal disk coordinates are regular local coordinates. A first collision of two distinct normal coordinates must be tangential between the outward tube fronts. Their outer normals are opposite, since equal outward normals of equal radius would give the same foot. Their two feet consequently have a doubly perpendicular chord twice that radius. This gives the lower bound used here. The two preceding estimates give $\operatorname{reach}(\Gamma_a)\ge2$ over the full parameter interval.

## The actual closed surfaces and the two marks

Use the boundary at distance one from $\Gamma_a$. The spine's regular normal disk neighborhood gives a smooth embedded closed torus. At distances less than one from its boundary both the interior and exterior nearest boundary point are obtained along its unique spine-normal ray. Points of the spine have infinitely many nearest boundary points at distance one, so the boundary reach is exactly one. The diameter is $2S(a)(1+a)+2$, by taking the closed distance-one neighborhood. At the initial time this gives $9.8$.

Use true spine arclength $s$ in the common period $L$, fixing $s=0$ at $t=0$. The horizontal part of the tangent has length at least $1-3a>0$ before normalization. Write $T$ for the unit tangent, $U$ for the normalized perpendicular projection of $e_z$, and $V=T\times U$. A complete material embedding is
\[
X_h(s,u)=\Gamma_{a(h)}(s)+U(s)\cos u+V(s)\sin u .
\]
Both frame and parameter inversion are smooth throughout this compact movie. By quarter-period symmetry, $s=L/8,5L/8$ always correspond to $t=\pi/4,5\pi/4$. Their tangents are horizontal and $U=e_z$. At $u=0$ their chord is $2S(a)(1-a)$, increasing from $4.2$ to $2S(0)$. The initial speed is everywhere at least $1+3(3/10)=1.9$, so $S(0)\ge5.7$. Half the material chord increase is at least $3.6$. The increase in diameter is at least $13.4-9.8=3.6$, implying symmetric Hausdorff image displacement modulo any Euclidean isometry at least $1.8$ at this same time. The area of a radius-one round tube is $2\pi L$ and its solid volume is $\pi L$, by integrating its normal-coordinate Jacobian. These are exactly constant over time.

## All phases pass the marked pair's intrinsic-distance condition

On any round tube with arclength spine and radius one, the speed of a surface path is at least $(1-\kappa(s))|\dot s|$. A path between the two marks must cover one of the two longitudinal half periods, even if the path reverses or winds. The two halves have the same integrated curvature by symmetry. Its length is at least $L/2-\int_{\rm half}\kappa\,ds$. Cauchy–Schwarz gives the bound
\[
\int_{\rm half}\kappa\,ds\le\pi\sqrt{\overline{J/I}},
\qquad
\overline{J/I}=-7+
\frac{8(1+2a)}{1+3a}\sqrt{\frac{1+9a}{1+a}},
\]
using the elementary integral of $(c+d\cos4t)^{-1}$. The factor following $-7$ increases with $a$ since its logarithmic derivative has the sign of $3+10a+15a^2$. Thus the half total curvature is below $6.57$. Concavity of the square root gives the secant lower bound $\overline{\sqrt{I(3/10)}}\ge(1.9+\sqrt{4.81})/2>2.046$. Consequently every phase's full intrinsic distance between these marks exceeds even the largest chord over the entire movie by at least $3(\pi-2)\,2.046-6.57>.43$. Other material pairs have separate constraints.

## Common-metric costs

Writing $T_s=k_U U+k_V V$ and $\omega=V\cdot U_s$, the full Gram tensor is
\[
du^2+2\omega\,ds\,du+
\{(1-k_U\cos u-k_V\sin u)^2+\omega^2\}\,ds^2 .
\]
At $t=\pi/4$, $\omega=0$ and $k_U=-8\sqrt a/[S(a)(1+3a)^2]$. At the material point $s=L/8,\ u=\pi$ the initial $|\partial_sX|$ is $1-8\sqrt{.3}/(3\cdot1.9^2)$ and the final value is one. The eigenvalue ratio in this direction already requires more than $.47$ relative error for every choice of a common SPD tensor at the point.

There is also an obstruction to exact isometry with arbitrary registration on this particular round-tube movie. The integrated negative Gaussian curvature of each circular tube equals $2\int\kappa\,ds$, by integrating the curvature times the fibre area Jacobian. In the initial shape the rotation of the tangent per $dt$ has magnitude $\sqrt{J/I-(I'/2I)^2}$, bounded below by $\sqrt{3.7/1.3-(1.2/3.61)^2}>1.65$. The negative-curvature integral exceeds $6.6\pi$ at the start and equals $4\pi$ at the circular end. This last obstruction concerns exact metrics and sufficiently strong refinement. The explicit $.47$ registered discrepancy above directly concerns relative metric error. Both physical surfaces and the starting metric may be changed when constructing a new candidate.


## A choice with more room for shape corrections

The same proof allows $S(3/10)=20/7$. For $a\le1/4$, $\ell(.3)/\ell(a)\ge2.046/\sqrt{3.5625}$; for $a\ge1/4$ the increasing unscaled focal-radius factor exceeds $.73$. Thus throughout the movie the axis focal radius is greater than $.7 S(3/10)=2$ and the doubly critical half distance is at least $2$. The surface reach is $1$. The initial diameter is $66/7$, and the prescribed radius is $33/35$, leaving $2/35$ of strict room. The two-mark lower bound is $24/7$ and the simultaneous image lower bound is $12/7$. The all-phase pair-distance reserve is at least $(20/7)(\pi-2)\,2.046-6.57>.10$. This scaling only changes the spine relative to the fixed unit minor radius.
