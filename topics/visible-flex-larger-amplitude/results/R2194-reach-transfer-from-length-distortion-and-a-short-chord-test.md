# R2194. Transfer the reach using relative length distortion and short chords

**Reach transfer.** Let $P,F$ be two $C^2$ maps of the same compact connected closed material manifold to Euclidean space. Assume that $P$ is an embedding with reach at least $r>0$, that $F$ is an immersion, and that
$$
 \sup |F-P|\le e<r,\qquad F^*g_E\le b^2P^*g_E,\qquad
 \|\mathrm{II}_F(v,v)\|\le K\ \ (|v|_F=1),\qquad b\ge1,\ K>0 .
$$
Put $c=\min(1,1/(brK))$ and $a_0=r\sin(\pi c/2)$. If $e<a_0$ then $F$ is an embedding and
$$
 \operatorname{reach}(F)\ \ge\ \min(a_0-e,1/K).
$$
When $brK\le1$ the only loss from $r$ is at most $e$. Even just above one the loss $r-a_0$ in the chord term is quadratic in $1-c$. Only the length distortion enters the differential comparison. The tangent planes of the two maps need not be compared. This lets a correction turn the tangent plane much more than it changes tangent lengths.

## A short geodesic controls both the chord and its angle

For a unit speed ambient curve of length $s<\pi R$ and curvature bounded by $1/R$, put $d=\gamma(s)-\gamma(0)$ and $T=\dot\gamma$. Since tangent angles increase by at most arclength divided by $R$, integrating $T(u)\cdot T(v)\ge\cos((u-v)/R)$ on the square gives
$$
 |d|\ge2R\sin(s/(2R)).
$$
This inequality also holds at $s=\pi R$. For each unit $n$ perpendicular to $T(0)$ let $\theta=s/(2R)$ and $w=n\cos\theta-T(0)\sin\theta$. The angle from $w$ to $T(v)$ is at least $\pi/2+\theta-v/R\ge0$. Thus
$$
 w\cdot d\le\int_0^s\sin((v-s/2)/R)\,dv=0.
$$
Maximize over $n$. The angle from $T(0)$ to $d$ is at most $\theta$, so the component of $d$ orthogonal to $T(0)$ is at most $|d|\sin\theta\le |d|^2/(2R)$. In particular this bounds the normal component at the initial point of a minimizing geodesic on the immersed manifold.

## Transfer proof

Write $r'=\min(a_0-e,1/K)$. If a chord of $F$ between distinct labels has length at least $2r'$, its normal component is trivially at most its squared length divided by $2r'$. Otherwise the corresponding $P$ chord has length $a<2a_0\le2r$. Project its straight segment by nearest point onto $P$ to join the two labels. This projection is continuous since each point has distance at most $a/2<r$ from $P$. Every projected point is within $a$ of the starting point since the point at fraction $u$ has projection error at most $a\min(u,1-u)$.

The intrinsic distance on $P$ from the starting label varies continuously along that path. It cannot attain $c\pi r$, since a minimizing geodesic of that length has ambient curvature at most $1/r$ by reach and therefore chord at least $2a_0$ by the first inequality. The intrinsic distance in $F^*g_E$ is consequently below $bc\pi r\le\pi/K$. Take a minimizing geodesic in this metric. The two estimates with $R=1/K$ show that its chord is nonzero and has normal component at most $K|d|^2/2$. Hence $F$ is injective, and compactness gives embedding. The squared-chord inequality now proves the asserted reach. Indeed if a point at distance $\rho<r'$ had two distinct nearest points, the vector to it from the first would be normal and would pair with the chord to give half its squared length, impossible by the bound.

## Numerical constants for the current sphere

Use $P=P_t$ from [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md), with its actual fixed metric $g_*$ at zero. By R2150 and R2245, $r=.3308$ and $P_t^*g_E\ge (1-.38\cdot10^{-6})g_*$. Require of $F_t$ only
$$
 \sup|F_t-P_t|\le4\cdot10^{-6},\qquad
 (1-10^{-6})g_*\le F_t^*g_E\le(1+10^{-6})g_*,\qquad
 |\kappa_i(F_t)|\le3.0229 .
$$
Then $b=1.000001$ suffices and $brK<1$. Hence every such correction has reach at least $.330796>.1D'_0$ when it vanishes at zero. At the original two witness comparisons the material and image distances lose at most $4\cdot10^{-6}$ each. This leaves both strict thresholds intact. The test applies to asymmetric corrections as well.

## A continuous correction with an unconditional tube

Take any $V_t$ continuous in spatial $C^2$ with $V_0=0$. The following operation retains even large derivatives when the physical tests themselves pass along the segment. For $A=P_t+hV_t$ compute three scores on the compact material domain.

* The first is $\sup |hV_t|/(4\cdot10^{-6})$.
* The second is $10^6\sup_{|v|_{g_*}=1}\big||dA(v)|^2-1\big|$.
* On the two-dimensional material sphere use an oriented $g_*$-orthonormal frame to form $N=dA(e_1)\times dA(e_2)$ and take the third score to be
$$
 \sup_{|v|_{g_*}=1}\frac{|N\cdot(\nabla^2 A)(v,v)|}
 {3.0229\max(1/2,|N|)\max(1/2,|dA(v)|^2)} .
$$
The derivative uses the fixed reference connection. Its tangential Christoffel term vanishes in the pairing with $N$. The two floors make this continuous on all trial maps and both are inactive when the second score is at most one.

Write $B(t,a)$ for the largest of the scores over $0\le h\le a$, plus $10^{-7}a$. This function is continuous by substituting $h=au$ with $u$ in a fixed compact interval. It increases strictly in $a$, with $B(t,0)<1$ by the strict base bounds. Use $\alpha(t)=1$ when $B(t,1)\le1$, otherwise the unique root of $B(t,a)=1$. The resulting $\alpha$ is continuous by strict increase and compactness, including at transitions to one. Consequently $P_t+\alpha(t)V_t$ is an actual strong $C^2$ movie on the fixed reference that passes all the preceding geometric tests. The same selector works for a finite time interpolant and for a continuously parameterized spatial solve. To attribute the raw high accuracy of an update to this safeguarded movie requires checking the scores or the resulting multiplier. Sparse samples of the unsafeguarded update alone do not establish that step.

## Allowing the initial shape to move once

The same short-chord test is useful **before** freezing a new input. A sharper diameter estimate can be read off without changing the positions. The initial radius of R2118 is below $1.6527$ since $1.6527^2>2.73130$ (R2118, tube and initial diameter). By the initial position estimate of R2151, all of $P_0$ stays within $.000575$ of that surface. Thus $\operatorname{diam}P_0<3.30655$.

Consider any other continuous family $Y_t$ satisfying, on the same material labels,
$$
 \sup_{p,t}|Y_t-P_t|\le .00008,\qquad
 Y_t^*g_E\le (1.006)^2 P_t^*g_E,\qquad
 |\kappa_i(Y_t)|\le 3.0234 .
$$
Assume regularity and immersion as above. Then $\operatorname{diam}Y_0<3.30671$ and $brK<1.0062$. Since $c>1-.0062$, the elementary bound $\cos z\ge1-z^2/2$ gives $a_0>.330784$. Also $1/K>.3307$. It follows that the reach exceeds $.3307>.1\operatorname{diam}Y_0$. In the displacement comparisons both maps now vary, so both costs can drop by at most $.00016$. Even with that loss, $.6636545-.00016>.2(3.30671)$ and $.0653545-.00016>0$. To apply this to a new reference one must check its one-ppm estimate against its own common metric. If that metric is induced at zero and $Y_0^*g_E\le(1.005)^2g_*$, the one-ppm estimate already gives the required one-sided length comparison by R2150. This design window is independent of a later refinement sequence on the chosen fixed input.
