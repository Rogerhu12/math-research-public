# R1721. A proportional tube test for the three arms with the full lower disk

[R1713](R1713-an-upper-shoulder-forced-by-the-three-moving-arms.md) tests the joint bounds $D_0\le2.85$ and reach at least $.285$. Here the radius is allowed to fall to $.1D_0$ and the initial diameter is unknown.

**Proved with finite upper sums.** No closed embedded continuation of the original [R1709](R1709-three-moving-arms-of-a-polar-disk-with-a-common-metric-and-a-full-signed-tube.md) motion meets the proportional reach requirement and the two-time length comparison of R1713, for any initial diameter or genus and all sufficiently close true members. We only use the reach at the two endpoint placements.

Use the assumptions on the clock, length comparison, regularity and proximity to the limiting member of R1713. Denote the actual initial diameter by $D_0$. In the opposite unbent directions $\pi/6,7\pi/6$ the initial lower disk extends to radius $1.10$ in the limit. The two inner ball centres there separate by $2.20+o(1)$. Thus $.8D_0\ge2.20+o(1)$. Conversely the curvature $3.45$ on each cylinder forces $.1D_0\le1/3.45$. It is enough to test
$$
 2.7499\le D_0\le 2.89856 .
$$

### A common horizontal section for a whole interval

For each closed interval $[10R,D]$ below use inner and exterior balls with radius $R$, so the upper bound on inner centre separation is $D-2R$. The interior side of the disk still faces upwards by the same vertical tangent test. Keep the R1713 notation $Z=.50$, $d=Z-R$ and the same angular functions $a,b$. The lower bound at height $Z$ becomes
$$
 r\ge a+\sqrt{R^2-d^2}-.00003.
$$
All ball tests (1) and (2) still apply. For the larger diameters (1) alone might no longer make $x$ positive. But $x\le0$ would give simultaneously
$$
 r-a\le D-2R-2.09997,\qquad
 (r-a)^2\ge4R^2-Z^2-.00002 .
$$
The second inequality uses the second line of (2) with $z\le1$. These bounds are incompatible in each interval of the table. This proves the unique exit along every ray and the same regular level graph.

### Tighter control of adjacent turns

Keep both normal components $t=x_i$ and $v=x_{i+1}$ as variables on an edge of the recurrence in R1713. If $U_1,U_2$ are the true horizontal parts of the two unit normals, then for each $\sigma>0$,
$$
 |n_1-n_2|^2
 \ge 2-\sigma-\sigma^{-1}
        +\left|\sqrt\sigma U_1-U_2/\sqrt\sigma\right|^2 .
$$
This follows by applying the weighted arithmetic-geometric mean inequality to the two vertical components squared, allowing either sign. In the square on the right substitute the vectors from the bin centres $tH_1,vH_2$. The norm error is at most $\sqrt\sigma g_1+g_2/\sqrt\sigma$. Use
$$
 |w+e|^2\ge.88|w|^2-(1/.12-1)|e|^2 .
$$
Insert this bound into (3) of R1713 with the same three choices of the linear terms as before, for each $\sigma=1,.5,2,.21,4.76$.

On the rectangle $[m,M]\times[l,L]$ of possible $t,v$, subtract the permitted value from each convex quadratic. A tangent affine lower bound with derivatives $\alpha,\beta$ takes its minimum $e$ at the corner selected by the signs of those derivatives. If $e>0$, discard the edge. Otherwise each variable may move from that corner by at most $-e/|\alpha|$ or $-e/|\beta|$ respectively, ignoring zero derivatives. Intersect those bounds with the previous rectangle. Any trial point gives a valid tangent. The code takes each of the four endpoints of one variable together with the constrained minimum in the other variable at that endpoint. The weighted width uses the new upper bound for $t$. Store the enclosing interval of all the surviving $v$ intervals at each destination bin, together with the largest cost reaching it. This union bound is valid regardless of which edge gave the largest cost.

### Six supports instead of a uniform average

A second upper sum uses a single additional number for each half of an arm gap. Take $n=24$ and index each half from the nearer arm towards the gap midpoint. The six directions centred in the six halves are the angles $\pi/6+j\pi/3$ for $j=0,\ldots,5$. Write $W_j$ for the support of **all** initial inner ball centres in the corresponding horizontal direction. The unbent material gives $W_j\ge1.09998$. The diameter gives
$$
 W_j+W_{j+3}\le D-2R .
$$
Hence every support lies in $[1.09,1.25]$. For a sample of index $i$ with $\alpha=(i-6)h$ we have
$$
 W_j\ge r_i\cos\alpha-Rx_i(\cos\alpha-q_i\sin\alpha)
$$
where $q_i$ is the true normal ratio in the orientation from the nearer arm. The expression in parentheses is bounded above by $\cos\alpha-q\sin\alpha+g|\sin\alpha|$ on the ratio bin. Use both endpoints of the tightened $x_i$ interval for the lower bound and take $r_i\ge l_i$. 

Store a separate cost for each possible support rounded **down** to the grid $1.09+.0025k$, $0\le k\le64$. Thus the preceding lower bound also rounds down, and the transition updates the costs for that bin and every larger one. The normal intervals may still use the union across all these cases. At the midpoint combine a state from either side only with a state of the same radius bin and opposite ratio bin. Indeed a true midpoint can use the same radius bin twice, and the reflected ratio has the opposite sign. The pertinent bins can be taken with exactly opposite centres even for points on bin boundaries.

For a fixed nonnegative $\lambda$, subtract $\lambda(\widehat W_j-D/2+R)$ on each half, where $\widehat W_j$ is its rounded support. The sum of the subtractions is nonpositive over all six halves. Therefore the maximum combined modified cost on a gap is an upper bound on the original average cost per gap. Maximizing over both support bins and compatible states and then minimizing over the finite list of multipliers preserves the bound.

### A shorter list of allowed chord lengths

The recorded bounds on the longest **link length** below apply to every transition that survives the forward tests. In particular when the upper bound is $.196$ the height along any geodesic link is at least
$$
 .50-(.196)^2/(8R)>.4824
$$
by the normal acceleration bound. As in R1713 each point of the chain has initial intrinsic distance at least $.4823+R(\pi/2-1)$ from the unbent material marks used below. Its final distance to these marks is at least
$$
 c=2R\sin\left(\frac{.4823+R(\pi/2-1)}{2R\cdot1.0000011}\right).
$$
This lower bound increases over the intervals here, by differentiating or by the strict decrease of $\sin t/t$ for $0<t<\pi/2$.

Use R1713's bisector coordinates and the two core-extension marks with unbent terminal coordinates $(x_*,\pm.435,0)$. Their radii are below $1.099$. They are unbent initially. At the final time the negative mark is unbent in the limit, and the positive mark has $w<.050$ as before. In the plane $Y=\pm.435$ centre a sphere at the $X,Z'$ coordinates of the corresponding terminal path endpoint. The distances to the corresponding core-extension marks are below $.0001$ and $.044$ respectively, by the same endpoint estimates as in R1713. Thus the entire transported path must avoid the open spheres of radii $a=c-.0001$ and $b=c-.044$. Both endpoints are at axial distance above $1.002$ from their respective sphere centres.

For a path from an axial point at distance $l$ to the centre plane perpendicular to the axis, staying outside an open sphere of radius $a<l$, the length is at least
$$
 f(l,a)=\sqrt{l^2-a^2}+a\arcsin(a/l).
$$
Indeed project to axial coordinate and nonnegative distance to the axis, a length nonincreasing map. In polar coordinates $(r,\phi)$ about the sphere centre let $s\ge a$ be the minimum radius along the projected path up to the first crossing of the plane. Before a point attaining that minimum use the differential $-\sqrt{1-s^2/r^2}\,dr+s\,d\phi$, and afterwards switch the radial term to positive. Both have unit norm and $\phi$ increases by $\pi/2$ in total, measured from the initial ray. This gives at least
$$
 s\pi/2+\int_s^l\sqrt{1-s^2/r^2}\,dr=f(l,s)\ge f(l,a).
$$
Here the final radial integral after the minimum is nonnegative. The formula increases with both arguments. The middle portion of the transported path between the two planes has length at least $.870$. Consequently the augmented initial length exceeds
$$
 .308+\frac{f(1.002,a)+.870+f(1.002,b)}{1.0000011}.
$$
Lower evaluations may use $f(l,a)\ge l+a^2/(2l)+a^4/(24l^3)$, by integrating the first two positive terms of $\partial_a f=\arcsin(a/l)$.

### The finite upper sums

The first [source](../scripts/r1721-proportional-reach.cpp) uses the full gap procedure of R1713 with the improved interval propagation. It tests all seven rows with radial step at most $.0015$ before padding, ratio step $.03$ and $\lambda$ in $\{0,.2,.4,.65,.9\}$. For the last four rows the first upper bounds still exceed $3.43$, so we use the [six-support source](../scripts/r1721-six-supports.cpp) there, with radial step at most $.00135$ before padding, ratio step $.026$ and $\lambda=.05k,\ 0\le k\le40$.

| Ball radius $R$ | Upper $D$ | Method | Multiplier | Average upper | Longest link upper |
|---:|---:|:---|---:|---:|---:|
| .27499 | 2.796 | full gap | 0 | 3.227 | .170 |
| .2796 | 2.830 | full gap | 0 | 3.326 | .178 |
| .2830 | 2.856 | full gap | 0 | 3.402 | .186 |
| .2856 | 2.870 | six supports | 1.20 | 3.348 | .186 |
| .2870 | 2.883 | six supports | 1.20 | 3.379 | .191 |
| .2883 | 2.893 | six supports | 1.25 | 3.398 | .194 |
| .2893 | 2.89856 | six supports | 1.25 | 3.406 | .195 |

The smallest radius already gives $c>.500$ by the alternating sine series through degree seven. Using just $a=.4999,b=.456$ in the lower estimate gives more than $3.414$. This contradicts the table in every interval.

The binary64 precautions in R1713 apply with the following details.

* The preliminary normal lower bounds always exceed $.075$ on entry to the ratio mesh, as checked by the code. Thus $|q|<14$. In the shifted support tests use $A<200,\ |K|<90,\ |H|<23$. For the discriminant with the relaxed coefficients fixed, $20$ unit roundoffs on the sum of absolute terms cost less than $3\cdot10^{-10}$, and an error below $10^{-12}$ in $A$ changes it by less than $6\cdot10^{-10}$. The $10^{-8}$ guard remains sufficient. The original $10^{-10}$ guard on the preliminary unshifted discriminant uses $A=1,\ |K|<14$. All radial endpoints include the same padding.
* The affine lower test now retains **both** derivative terms. It is valid at every pair of trial values, regardless of rounding in choosing them. With $|t|,|v|\le1.001$, the individual quadratic terms and derivatives have magnitude below $250$. Direct summation of $100$ unit roundoffs on $20$ terms of that size gives error below $10^{-10}$, and the trigonometric absolute errors below $10^{-14}$ enter only multiplied by quantities below $500$ in these expressions. The $10^{-8}$ guard on the right side and $10^{-9}$ guard at the minimum cover these errors. When a coordinate update tightens the interval the quotient has magnitude at most the interval width, so $10^{-8}$ outward endpoint padding suffices. If the quotient is larger in magnitude the interval is retained.
* Chord estimates before rejection may reach $.46$ at radius $.27499$, giving a series ratio below $.71$. The geometric tail bound and the $10^{-9}$ length guard still apply. For the additional projection calculation the error is below $10^{-11}$ from the retained interval and bin inputs. The $10^{-8}$ downward guard before integer truncation covers the arithmetic including bin indexing. For actual supports one may take exact downward rounding on the rational grid. The protected transition threshold never demands a larger index. The cost totals and multiplier corrections take fewer than $200$ operations on terms of magnitude below $5$ along any surviving history, with the remaining error below $10^{-9}$. In particular the largest raw upper sum $3.405904274914$ rounds outward as displayed.

Both native runs used the Ubuntu runner and the same compilation and output commands as R1713. The full inputs and all parameter sweeps are in the two sources. The raw output fingerprints are below.

| Source | Run and job | SHA-256 of four.txt |
|---|---|---|
| Proportional reach | [48693752526 / 149675506863](https://github.com/Rogerhu12/math-research-public/actions/runs/48693752526/job/149675506863) | `3bb1db58ec1dc3f121cefba2ff3bfd2cfea790ad12a5f509224aabad0739151a` |
| Six supports | [48694403818 / 149677740162](https://github.com/Rogerhu12/math-research-public/actions/runs/48694403818/job/149677740162) | `701b06c73062ab616b500336ac1a93a762d66b50ec2a8832c5224bbebd448086` |

This closes the diameter and reach question for the specific original arms. The proof uses the full lower disk at the two core-extension marks and at all support angles. The smaller domain of [R1717](R1717-three-full-transverse-cuts-on-the-moving-polar-disk-with-room-between-the-arms.md) does not contain those data.
