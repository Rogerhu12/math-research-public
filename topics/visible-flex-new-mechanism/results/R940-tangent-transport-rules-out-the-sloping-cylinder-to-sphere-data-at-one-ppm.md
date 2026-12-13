# Transport of two tangent directions rules out the sloping cylinder-to-sphere data at one ppm

**Proved.** For the [inclined terminal cut](R940-an-inclined-cut-through-the-migrating-cap-with-64-79-units-of-tested-negative-metric.md), keep the initial metric and the terminal data on its inclined region. Even allowing **free placement of the entire hemisphere** and of the intervening collar, no completion at one ppm is possible. Only one of the four corners is needed. The proof applies on all sufficiently close smoothings. The two-end and midpoint tests in that result still hold. They do not measure transport of tangent directions around rectangles.

Here is a quantitative version explaining which data must change. Take the initial intrinsic metric of the ideal closed body. Use $x$ measured from the inner edge of the initial cap toward the outer edge and let $v$ denote signed meridian arclength from the upper spherical join. Positive $v$ is on the sphere. The metric and constants used below are
$$
 g_0=dv^2+\rho(v)^2dx^2,\qquad
 \rho(v)=\cos(v_+/b),\qquad b=1.002,
 \qquad r=.9989,\qquad k=1/r .
$$
Consider a map $X$ onto a smooth closed embedded target of reach at least $r$. Require the intrinsic lengths, in both directions, to change by factors at most
$$
                           \Lambda=1.00000102 .
$$
On the material chart we take $X$ continuously differentiable. Fix an ambient unit vector $e$ and put $J=.012$. For $.02\le x\le .75$ and
$$
                       -J-x-.004\le v\le -J-x
$$
suppose that the horizontal unit tangent $X_x/|X_x|$ is within $10^{-5}$ of $e$. **These conditions are incompatible.** The same contradiction applies to smooth approximants satisfying these bounds.

In the inclined construction the indicated short intervals are inside the hard region, since their upper ends have $v=-.012-x<-.0117-x$. At the terminal angle $G$ their horizontal tangents in the ideal data are all the same, on a straight vertical product. A common metric at relative squared error $10^{-6}$ would give length distortion at most $\sqrt{(1+10^{-6})/(1-10^{-6})}<1.00000101$ between the initial and terminal surfaces. This leaves room to pass from the ideal initial lengths to the actual sufficiently close ones, by convergence in first jets, in the charts before relative area registration. The registration is fixed on the hard region. The ideal initial support diameter exceeds $9.9899$ as in the [terminal geodesic calculation](R940-a-terminal-geodesic-excludes-the-joint-central-comparison-at-160-ppm-using-four-marks.md), leaving strict room above $r$ at the required tenth. A $C^2$ target suffices for the application by smooth approximation in two derivatives, using the strict margins. In detail one may use the normal graph charts of the $C^2$ surface, or smooth its embedding on the compact material surface. The two-sided normal-chord bound persists at the smaller radius by separating pairs in a fixed small neighborhood of the diagonal, using the curvature bound there and compactness elsewhere.

## 1. Reason for the estimate

Let $N$ be the target normal, $S$ the shape operator, and $K$ the target Gaussian curvature. A nonnegative scalar bounds the mixed second form in **every** orthonormal frame $T,U$,
$$
       \beta=\frac{k^2-K}{2k},\qquad |\langle ST,U\rangle|\le\beta .
                                                                    \tag{1}
$$
Indeed the principal curvatures $\lambda_1,\lambda_2$ have absolute values at most $k$ by reach. Use the principal-curvature difference bound $2|\langle ST,U\rangle|\le |\lambda_1-\lambda_2|$ and the identity
$$
       (k^2-K)^2-k^2(\lambda_1-\lambda_2)^2=(k^2-\lambda_1^2)(k^2-\lambda_2^2)\ge0.
$$

In the isometric case $T,U$ are the unit tangents in $x,v$. Up each meridian $T$ drifts from $e$ by at most the integral of $\beta$. Hence the normal component $|N\cdot e|$ is small. On a parallel, however,
$$
    U_x=\rho' T+\rho\langle ST,U\rangle N,\qquad
    U_v=\langle SU,U\rangle N.
$$
Thus $U\cdot e$ must vary substantially along an upper parallel while its vertical change is limited by $k|N\cdot e|$. The proof compares these changes around rectangles. To allow length error we use short geodesic comparisons for the frames and for the integral of (1). In particular no differentiation of a metric error is used.

Take the following fixed intervals,
$$
 \begin{gathered}
 A=.02,\quad B=.75,\quad C=.02,\quad D=.64,\\
 a\in[A,A+.04],\quad z\in[B-.14,B],\qquad
 c\in[C,C+.08],\quad d\in[D-.16,D].
 \end{gathered}                                                       \tag{2}
$$
The four endpoints are independent uniform variables. The rectangles will be $[a,z]\times[c,d]$. The estimates at the sides will be averaged over (2).

## 2. Short geometric comparisons with explicit errors

We give details to control the small margin at the prescribed tolerance. All target curvature and area integrals below use the actual target, pulled back by $X$. In particular $dA$ in those integrals can differ from $dA_0$.

### Local comparisons

All short triangles used for angles have sides less than $.05$. We recall a direct justification of the local comparisons used here. On a smooth surface with $|K|\le k^2$ a radial Jacobi field with initial data $0,1$ is between $\sin(ks)/k$ and $\sinh(ks)/k$ on the short radial intervals. This follows by differentiating its Wronskian with each comparison function until any first zero, also excluding such a zero. Radial logarithmic derivatives are bounded between $k\cot(ks)$ and $k\coth(ks)$. For an embedded surface with curvature bound $|S|\le k$ the exponential map is single valued in inverse coordinates on the small balls here. Indeed a geodesic of length $s\le .3$ has chord at least $2\sin(ks/2)/k$, by projecting tangents onto the middle tangent. Restrict the exponential map on the open tangent disk of radius $.3$ to the preimage of the component of the extrinsic ball of radius $.15$ containing its center. This is a proper local diffeomorphism onto that component and has a single preimage of the center. It is therefore one-to-one there. The short triangles and their minimizing segments stay inside these charts.

In polar coordinates the radial bounds compare the lengths opposite a given included angle with those on the two constant curvature models. For the lower bound project a minimizing path to the model and for the upper bound lift the model path. Hence for fixed side lengths the model of larger curvature gives the larger angle. We use the same statements on the initial cylinder and sphere. In the small triangles crossing their join the initial curvature lies between zero and $1/b^2$. These comparisons follow also by smoothing the profile at the join, keeping the curvature in $[0,1/b^2]+o(1)$. In the intrinsic chart one may convolve $\rho$ with a positive kernel and use $K_0=-\rho''/\rho$ for the approximants. Equivalently use the round-join smoothings of the initial body. All relevant triangles at the join lie strictly within the cap. The initial distances here are local distances also in the whole ideal closed body. The ordinary short-chart argument applies by convergence from the embedded round-join smoothings. In the pure spherical comparisons all chosen points and their joining shorter arcs are in the spherical region.

### Angle arithmetic

Here are details of the comparison errors. On the constant curvature model of curvature $\sigma$ write $S_\sigma(t)$ for $\sin(\sqrt{\sigma}t)/\sqrt{\sigma}$ with its real analytic continuation, and $C_\sigma=S_\sigma'$. At a triangle angle with adjacent lengths $l_1,l_2$ and opposite length $l_3$, put $m_\sigma$ equal to its cosine. The estimates below are for $|\sigma|\le1.003$, adjacent lengths at most $.0241$, their ratio in $[1/1.61,1.61]$, and $l_3\le .049$. Use
$$
                  |\partial_\sigma m_\sigma|\le .18\,l_1 l_2 .
                                                                    \tag{3}
$$
For verification put $u,w=(l_3\pm(l_1-l_2))/2$. The half-angle identity gives
$$
 \tfrac12(1-m_\sigma)=
             S_\sigma(u)S_\sigma(w)/(S_\sigma(l_1)S_\sigma(l_2)).
$$
All four arguments are at most the larger adjacent length. By the series for $S_\sigma$, the logarithmic derivative in $\sigma$ differs from $-t^2/6$ by at most $.02t^4$ in this range. Indeed division of the series gives $-t^2/6-\sigma t^4/90$ with residual below $.001t^4$ on this interval. The derivative of the logarithm of the quotient therefore differs from $l_1l_2(1+m_0)/6$ by at most $.0001 l_1l_2$. The quotient changes by a factor within $1.001$ of one. Multiplication by $1-m_\sigma$ now gives (3), using $1-m_0^2\le1$.

For logarithmic changes of side lengths the absolute derivatives of the cosine are bounded by
$$
 1.001\left(\frac{l_1}{l_2}+|m_\sigma|\right),\qquad
 1.001\left(\frac{l_2}{l_1}+|m_\sigma|\right),\qquad
 1.001\frac{l_3^2}{l_1l_2}.
$$
These follow by differentiating the cosine law, whose first derivative with respect to $l_1$ is $C_\sigma(l_2)/S_\sigma(l_2)-m_\sigma C_\sigma(l_1)/S_\sigma(l_1)$. Each logarithmic length error is at most $.00000102$. Divide cosine errors by the minimum sine in the range. The small angle windows used below can be enlarged by $.001$ radians during the estimate. The resulting error bounds keep the angles strictly in that enlargement.

Angles used with a sign keep the orientation of the marked chart, choosing the normal accordingly. For clarity, at a vertex compare directions at a small common radius first. Directions separated by $\pi/2$ have images with angle close to $\pi/2$, hence the sign is constant by continuity as the directions rotate. It is positive for the oriented chart, since the image of the small circle has winding number one about the vertex, or by shrinking to the tangent map. Varying the angle within $[.7,2.45]$ and the lengths to their required values cannot cross angle zero or $\pi$, by the same length comparisons. One can shrink both incident segments proportionately along their initial geodesics in this argument. All nearly straight angles are split at auxiliary rays.

### Curvature on the required regions

The following are the two bounds used on regions $P$ with initial perimeter $p$,
$$
 \begin{array}{ll}
 \displaystyle \int_P K\,dA\ge\int_P K_0\,dA_0-.00405(p+.05),
   &P:\ x_1\le x\le x_2,\quad -J-x\le v\le C,\\[2mm]
 \displaystyle \int_P K\,dA\ge\int_P K_0\,dA_0-.00087(p+.125),
   &P:\ \text{spherical rectangles below}.
 \end{array}                                                         \tag{4}
$$
Use the first on the two side strips of widths $.04,.14$ from (2), and on the seven consecutive intervals starting at $A$ of lengths $.105$ six times and $.10$ once. Use the second on the two side strips and on the whole width $[A,B]$, from $C$ to $D$, and on the whole width over each of the intervals for $c,d$.

Subdivide each of the four edges into equal initial arclength pieces using the integer nearest to the edge length divided by $.005$ for the first type and $.020$ for the second. For the first type lengths are in $[.00468,.00534]$, for the second in $[.016,.024]$. The latter follows directly from the indicated lengths, with horizontal edges scaled by $\rho$. Join the consecutive vertices by geodesics, both on the initial surface and in the target.

To bound the **interior** angle change from below at a subdivision point, insert an exterior ray approximately perpendicular to the two incident directions, using the outward initial unit conormal and length $.005$ or $.015$ respectively. Subtract the two exterior angles from $2\pi$. For a spherical rectangle take all auxiliary rays in the spherical chart, including at corners. This is possible since $b\arcsin(\rho(D)\sin(A/b))>.016$. At a corner there split the exterior angle into three equal parts by two rays of length $.015$. Thus in this second estimate the excess curvature used for the upper comparison of the split angles is only $k^2-1/b^2<.0063$. This one-sided use of the curvature bound is important.

Here is the arithmetic of the angular bounds. Initial chords along the upper and lower latitudes of spherical rectangles make angle at most $.011$ with their tangents, by the spherical formula
$$
        \arctan\left(\sin(v/b)\tan(\Delta x/(2b))\right)              \tag{5}
$$
for the signed initial inclination on an increasing parallel, where $\Delta x$ is the coordinate difference. At the flat-region upper boundary $v=C$ the same bound is below $.00006$. The other edges are geodesic. Thus each split angle differs from a right angle by less than $.009$ on the first type and $.03$ on the second. The following bounds are in millionths of a radian, per split angle.

| Region | length contribution | curvature contribution | upper bound |
|---|---:|---:|---:|
| First, away from corners | 4.21 | 4.86 | 9.07 |
| Second, including corners | 4.80 | .42 | 5.22 |

For example in the first row the ratio of adjacent lengths or its reciprocal is below $1.08$, the cosine magnitudes are below $.01$ and the curvature term uses $.18(1.003)(.00534)(.005)/.999$. In the second row use ratio at most $1.61$, cosines below $.04$ and $.18(.0063)(.024)(.015)/.999$. At the four corners of the first type compare the interior angles directly with change in either direction below $.00004$, using minimum sine $.68$, ratio below $1.16$ and the curvature span at most $2.006$. The counts of interior subdivision vertices are bounded by $p/.00468$ and $p/.016$ respectively.

For completeness we bound the area error of the geodesic replacements. If a piece has initial length $h$, its initial chordal distance on the surface is at least $h(1-h^2/24)$ by equality on geodesic edges and by the spherical distance formula on parallels. For the latter use $2b\arcsin(\rho\sin(h/(2b\rho)))$ and $\arcsin u\ge u+u^3/6$, with $\rho>.80$ and $h\le .024$. The target distance between endpoints divided by the actual edge length is therefore at least $1-2.04\cdot10^{-6}-h^2/24$. For an edge of actual length $l$ and minimizing distance $d_*$, compare the edge and its geodesic at equal arclength fractions. Their distance is bounded by
$$
                       .502\sqrt{l^2-d_*^2}.
$$
Indeed in the upper-curvature comparison sphere the triangle with the two adjacent sides enlarged to $sl,(1-s)l$ gives an upper bound on the distance from the intermediate point to fraction $s$ of the opposite geodesic. The comparison follows by the radial second derivative bound for $\cos(k\,\mathrm{dist})$ along the opposite geodesic. This cosine has second derivative at most minus $k^2$ times itself by the radial logarithmic derivative **lower** bound, hence lies above its spherical interpolant. The spherical lower bound for the cosine is
$$
 \frac{\sin((1-s)kd_*)\cos(skl)+\sin(skd_*)\cos((1-s)kl)}
      {\sin(kd_*)}.
$$
At $l=d_*$ it is one. Differentiation in $l^2$ gives absolute derivative at most $1.001 k^2s(1-s)/2$. This proves the distance estimate by the cosine series. Filling by short geodesics between corresponding points costs at most $1.002l$ times the maximum width in area. This follows from the endpoint Jacobi estimate along the filling geodesics. A field with endpoint lengths at most $l$ differs from its affine interpolation in a parallel frame by at most $k^2$ times squared width times its maximum divided by eight. Thus for both surfaces together the error in the signed curvature integrals per unit initial boundary length is at most
$$
              1.03 h\sqrt{4.1\cdot10^{-6}+h^2/12},
$$
below $.000013$ and $.000180$ respectively.

By Gauss–Bonnet the change in the signed curvature integral between the two polygons equals the sum of the changes of their interior angles. One can use this modulo $2\pi$ from parallel transport, filling by the original disk and its short boundary strips, so no simplicity of the replaced polygon is needed. The congruence is equality. The magnitudes of the two curvature integrals together are below $2$ by their areas, and even using two-sided angular errors with the full curvature span in the second row gives total angle change below $1$. Combining the preceding estimates proves (4), since $2(.00000907)/.00468+.000013<.00405$ and $2(.00000522)/.016+.000180<.00087$. The separate corner budgets fit within the additive terms in (4).

## 3. A frame along each edge

We give the details of a piecewise parallel-frame estimate. Set
$$
                         s_0=.0087,\qquad \eta=.0003 .
$$
Take each vertical line used below from $v=-J-x$ up, with a subdivision point at each endpoint required in (2). For a single requested upper endpoint it suffices to take that one. Divide each of these intervals and each parallel segment into equal initial arclength pieces nearest to $.0035$ by rounding the number of pieces. The lengths are in $[.0033,.0037]$ for the intervals here. At each piece start take the target tangent along the minimizing geodesic to its other endpoint. Parallel transport it along the **actual** piece, resetting the direction at the next piece. On a vertical piece take this vector for $U$ and let $T$ be the perpendicular unit tangent in positive $x$ direction. On a parallel piece take the vector for $T$, and $U$ upward. The signs here refer to the chosen orientation of the frame. Both frames use the actual normal $N$.

We need two bounds on these directions.

* At an interior junction the signed change of frame angle differs from the corresponding initial change between geodesic tangents by less than $.0000091$ per incident side, plus $.00000003$ for parallel transport along the actual piece. To see this use the two nearly right angles to a fixed auxiliary ray of initial length $.0035$, comparing in both directions by (3). The length error per angle is below $4.21\cdot10^{-6}$ and the curvature contribution below $.18(2.006)(.0037)(.0035)/.999<.00000469$. The holonomy correction is bounded by the area comparison at the end of Section 2 for a single actual piece. At the four rectangle corners use the direct right-angle comparison with the same $.0000091$ allowance for each angle, including the inclination of the parallel chord. At a vertical start the incoming direction can be taken from a preceding $.0035$ vertical interval. On that interval the horizontal tangents are within $10^{-5}$ of $e$, and orthogonality error for the actual two unit tangents is below $.000003$ by the metric bounds. At the start the perpendicular to the arriving geodesic tangent is within $.00008$ of $e$. For example the actual incoming chord, divided by its length, has $e$ component below $.000014$ by integration. The normal at the start is within $.00001$ of perpendicular to $e$. Projection to that tangent plane and passage to the geodesic tangent cost below $.00002$ in this component. Indeed a geodesic of length $l$ has acceleration normal of norm at most $k$, so the tangent component at an endpoint of its difference from the unit chord is bounded by $k^2 l^2/6$ before chord normalization, using $|N(s)-N(0)|\le ks$. Orientation fixes the sign by the angle comparison with a short horizontal segment inside the prescribed portion.
* On each piece the integral with respect to actual arclength of the difference between the chosen unit tangent and the actual unit tangent has norm bounded even **before cancellation** by $.0027$ times the length. Here is a proof. Let $l$ be the actual length and $d_*$ the target minimizing distance. In normal coordinates at the start take the linear coordinate function in the initial target geodesic direction. Its gradient at radial distance $u$ differs from the radially transported direction by at most $.17u^2$ by the Jacobi bounds of Section 2, since the angular factor is $u$ divided by the radial Jacobi field length. Its integral change is exactly $d_*$. Thus the mean squared difference between the unit tangent and that radial direction is at most
$$
         2(1-d_*/l)+.34 l^2/3
       \le 4.1\cdot10^{-6}+(.0037)^2/12+.34 l^2/3 .
$$
Parallel transport along the actual partial path instead costs at most $.51k^2 l^2$ in angle, by the radial fan from the initial point. In polar coordinates a fan over a curve of length $l$ at radii at most $l$ has area at most $.51 l^2$ by the same Jacobi bounds. Taking the square root and adding the last angular error gives less than $.0027$.

Write $d\ell$ for target arclength. On a vertical curve use (1) and the two bounds above. Along a parallel-transport piece the ambient derivative of $T$ is normal with coefficient bounded by $\beta$ plus $k$ times the direction mismatch, since $T$ is perpendicular to the chosen direction. The initial vertical geodesics have zero turning. Including the jumps gives, at height $v$,
$$
 |T-e|,\ |N\cdot e|\le
             \int_{-J-x}^{v}\beta\,d\ell+s_0(J+x+v)+\eta .           \tag{6}
$$
If the endpoint is inside a piece, bound the last mismatch by its integral on the entire piece. Indeed the total error rate, aside from the end allowances, is bounded by
$$
      (2\cdot .0000091+.00000003)/.0033+k\Lambda(.0027)<.0083 .
$$
The margin $\eta$ covers the initial error, the initial reset and the possible last partial piece. Similarly, since the ambient derivative of $U$ along transport has coefficient at most $k$ in the normal direction, at each vertical edge $x=a,z$ we have
$$
  |(U(d)-U(c))\cdot e|\le
     k\Lambda\int_c^d |N(x,v)\cdot e|\,dv +s_0(d-c)+\eta .          \tag{7}
$$
Use a fixed choice of incoming or outgoing frame at each corner. An extra reset within the stated allowance may be used.

### The two parallel edges

On a horizontal edge at height $v=c$ or $d$ let $U_l,U_r$ be the two vertical corner vectors just used in (7), and set $p_v=\sin(v/b)/b$. The estimate we need is
$$
 \left| (U_r-U_l)\cdot e+p_v\int_a^z \tau(x,v)\,dx \right|
 \le \int_a^z\beta\,d\ell+s_0(z-a)+\eta,                            \tag{8}
$$
where on each horizontal cell $\tau$ is the average $e$ component of its two transported horizontal tangent vectors at the ends of that cell. In particular $\tau\le1$.

To verify the sign and coefficient, the initial parallel arc of coordinate width $h_x$ has initial geodesic chord inclination $\gamma$ in (5) and final inclination $-\gamma$. From the vertical frame to the first horizontal transport, and back at the last endpoint, the initial signed resets are $\gamma$. All intervening resets are $2\gamma$. Rotating a frame by $\mu$ changes $U$ by $-\tan(\mu/2)(T^-+T^+)$ in that tangent plane, where $T^-,T^+$ are the old and new horizontal vectors. For the initial angles this assigns weight $\gamma$ to each incident cell-end tangent up to a cubic error. At the two exterior ends one may replace the half-weighted pair of tangents by the cell-end tangent, with error at most $2\gamma^2$ at each end. By (5) and $\rho(D)>.80$, $|2\gamma-p_v h_x|<.00001 h_x$ and $|\gamma|<.0015$. The sum of these weight errors and the cubic errors is below $.00003(z-a)+.00002$. The angular errors in the actual jumps cost at most their absolute changes since rotation has unit speed, or at most $1.001$ times these changes using the tangent half-angle formula with the actual two end tangents. Parallel pieces contribute at most the integral of $\beta$ plus $k$ times their integrated directional mismatch. The same rate estimate as for (6), with the factor $1.001$ on jumps, proves (8).

### Upper-edge deficit

To bound $1-\tau$ on the top edge we compare with (6) at each $x$, not only at grid points. For either tangent used in that cell's average the bound is
$$
 |T_{\rm end}-e|\le
        \int_{-J-x}^{d}\beta\,d\ell+s_0(J+x+d)+\eta+.009 .          \tag{9}
$$
Here is a check on the extra angular allowance. At $(x,d)$ in the cell take an upward auxiliary segment of length $.0035$ and use the vertical construction ending at this point. The arriving and outgoing geodesic directions differ by less than $.00002$ there, including the short transport. For the horizontal cell use its ambient chord, projected onto the tangent plane at the selected point. In the initial sphere, for a horizontal offset of arclength $p$ within the cell and upward auxiliary length $q=.0035$, the squared distance $l_*^2$ from the horizontal offset to the top auxiliary endpoint satisfies
$$
                   |l_*^2-p^2-q^2|<.0031 p^2
$$
for $p>0$, with equality of the distances at $p=0$. Indeed
$$
 \cos(l_*/b)=\cos(q/b)-
     \rho(d)\rho(d+q)\big(1-\cos(p/(b\rho(d)))\big).
$$
The ratio $\rho(d+q)/\rho(d)$ is between $.9973$ and one, and the sine and cosine series on these short arcs give the stated bound. Each actual squared chord differs from its initial squared distance by at most $.000006$ times that squared distance, by length comparison and the geodesic chord lower bound, for these distances below $.0052$. Horizontal initial squared distances differ from $p^2$ by at most $.000002p^2$ as well.

Subtract the two squared-distance identities for the two cell ends against the auxiliary segment. The dot product of the actual horizontal and auxiliary chords divided by the cell length times $q$ is below $.002$ in absolute value. Indeed the two nonnegative horizontal offsets sum to the cell length $h$, so the main contribution is at most $.0031 h/(2q)$, and even $.00005$ suffices for all the small squared-length errors after division. Projecting the chords to the tangent plane and normalizing changes this bound by less than $.0001$. For the horizontal chord its normal component before normalization is at most $k\Lambda^2(p_1^2+p_2^2)/2$ by reach at the selected point. The analogous bound holds for the auxiliary chord.

The horizontal projection and the transported tangent in the cell agree in direction to within $.0001$. At the first endpoint use the geodesic chord estimate above. Projecting to the intermediate tangent plane adds only a product of the initial normal error at most $k\Lambda h$ and the normal variation at most $k\Lambda h$. Projecting the change from parallel transport onto this same plane costs at most $k^2\Lambda^2h^2$ by integrating a normal derivative. The auxiliary chord projection also agrees with its initial geodesic tangent within $.0001$. Thus the horizontal tangent and the positive perpendicular to the upward direction differ by less than $.003$. The sign follows from the right-angle comparison at the first cell endpoint and continuity of the two projected chord directions through the cell. Either transported end tangent differs from the one at this point by at most $k\Lambda h<.0038$. These costs are within $.009$ in (9).

## 4. The averaged inequality

We spell out all bounds used in the short scalar computation. For a spherical rectangle of width $w$ from $v=y$ through $y+h$ put
$$
 \begin{split}
  g&=(1.0000012\,k)^2-b^{-2},\qquad S(y)=b\sin(y/b),\\
  {\cal B}(w,y,h)&=\frac{1.000004\,r}{2}
   \left[g w(S(y+h)-S(y))
     +.00087\{w(\rho(y)+\rho(y+h))+2h+.125\}\right].
 \end{split}
$$
This bounds $\Lambda^3\int\beta\,dA$ by (1) and (4), using $dA\le\Lambda^2 dA_0$. Thus it bounds integrals on the horizontal lines averaged with $dv$, and after division by $\rho(y+h)$ also those on vertical lines integrated with $dx$. Indeed the actual line elements are at most $\Lambda\rho\,dx$ and $\Lambda\,dv$, while $dA\ge\Lambda^{-2}\rho\,dx\,dv$.

For a strip $x\in[l,l+w]$, $-J-x\le v\le C$ put
$$
 \begin{split}
   m&=J+l+w/2,\qquad p=2(m+C)+w(\rho(C)+1.414214),\\
   {\cal A}(l,w)&=\frac{1.000004\,r}{2\rho(C)}
       \left[(1.0000025\, k^2m+g S(C))w+.00405(p+.05)\right].
 \end{split}
$$
This similarly bounds the integral of $\beta$ in vertical arclength and $dx$ on this strip.

The expected coordinate width and height of (2) are $W=.64$ and $H=.50$. Use the following averages of $p_v$ at the bottom and top,
$$
                p_-=\frac{\rho(C)-\rho(.10)}{.08},\qquad
                p_+=\frac{\rho(.48)-\rho(D)}{.16}.
$$
Subtract (8) at $c$ from (8) at $d$ and apply (7) on both verticals. Since $\tau\le1$ on the bottom edge we obtain
$$
 W(p_+-p_-)\le V(A,.04)+V(.61,.14)+H_*(C,.08)+H_*(.48,.16)+L_* .    \tag{10}
$$
Here the vertical and horizontal error bounds are
$$
 \begin{split}
 V(l,w)&=H\left[1.000003\,k
  \left(\frac{{\cal A}(l,w)}w+
   \frac{{\cal B}(w,C,D-C)}{w\rho(D)}
   +s_0(J+l+w/2+.313)+\eta\right)+s_0\right]+\eta,\\
 H_*(y,h)&={\cal B}(B-A,y,h)/h+s_0 W+\eta .
 \end{split}
$$
For $V$ we enlarged the $\beta$ integral in (6) to the full vertical interval through $D$. The number $.313$ bounds $\mathbb E[(d^2-c^2)/2]/H$, using the independent uniform heights. For $H_*$ the curvature term uses the whole width, and the rate term uses the expected width. These are separate upper bounds throughout.

Finally $L_*$ bounds the expected $p_d\int_a^z(1-\tau)\,dx$. Use the seven intervals $[l,l+w]$ of Section 2 and put
$$
       Z=J+l+w,\qquad f=s_0(Z+D)+\eta+.009 .
$$
The contribution of the integral below $C$ in (9) is pointwise at most $1.000002\,k(Z+C)$ since $\beta\le k$. The estimates (6) and (9) also give an angular-distance bound with the same allowances. Indeed parallel pieces use the integral of the norm of the ambient derivative and the resets use actual angle differences. The $.009$ allowance in (9) still covers the sum of the angles from the chordal bounds there. Split this angular bound into the lower integral plus $f$, and the upper integral. The function $1-\cos(\min(\pi,u))$ on $u\ge0$ is 1-Lipschitz and at most $u^2/2$. Hence a sufficient bound is
$$
 L_* = p_+\left\{\frac{{\cal B}(B-A,C,D-C)}{\rho(D)}
      +\sum_{[l,l+w]}\left[
       \left(\frac{1.000002\,k(Z+C)}2+f\right){\cal A}(l,w)
                           +\frac{wf^2}2\right]\right\}.
$$
Here the bounds hold independently of the selected $a,z,c,d$ and we integrate over the full width. The expectation of the multiplier $p_d$ is $p_+$.

## 5. Arithmetic and conclusion

Run the [scalar check](../scripts/r940_check_the_curvature_and_tangent_transport_bounds_above_a_sloping_cylinder_cut.js) with no arguments. It evaluates (10) and no surface discretization. The V8 result is

~~~text
{"price":30010194,"costs":[3765508,19997554,1757924,1234027,2792703],"residual":462482}
~~~

SHA-256 with LF is `3fa43c605e167a92641df8d47166a711becb084d64f400171cef5df35117976e`. All entries are scaled by $10^8$. The left side and residual are rounded down and the five costs rounded up. Trigonometric series through degrees 18 and 19 on $[0,.65]$ have omitted terms below $10^{-19}$ and absolute term sums below 2. Their binary64 errors are below $10^{-13}$. All divisions outside the series have denominators at least $.04$, with at most one small width divisor in each summand. An allowance of $10^{-7}$ on the final difference is ample. Thus the left side exceeds the right side by more than $.0046$, contradicting (10).

The contradiction needs neither upper cap labels nor a prescribed normal field above the incline. In particular further release of upper terminal points while retaining the inclined strip and the same initial shoulder cannot close the four disks at the required tolerance. The proof uses the positive intrinsic curvature of this initial spherical part and the aligned directions below it. A different shoulder metric or a change of these directions is outside its hypotheses.
