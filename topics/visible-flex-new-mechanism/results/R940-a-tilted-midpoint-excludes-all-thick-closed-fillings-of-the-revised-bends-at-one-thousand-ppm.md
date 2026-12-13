# A tilted tangent test excludes every thick closed filling of the revised oblique strips at .001

**Proved.** For the [revised angular data with lead .47](./R940-a-revised-oblique-four-strip-motion-with-different-angles-and-an-integrated-bound-for-neighboring-bends.md), retain the indicated common material surface with its two placements at $0,17/24$, using sufficiently small fixed rounding and widths. In **any** closed completion with the stipulated reach, the common relative squared metric error must exceed $.001$. This is compatible with the two full normal center tests on the prescribed open surface. A closed surface also has to contain the short minimizing arcs used here.

The test that follows uses the signed normals of a connected prescribed piece. It keeps the *same middle tangent and middle normal* in seven different projections. In particular it does not replace the unknown middle tangent by the chord direction.

## Signed projections of the two halves

Scale to a unit lower bound on reach. Write $l e$ for the chord, $e$ unit, $N_1,N_2$ for the oriented endpoint normals, $2H$ for intrinsic distance, and $V,W$ for the oriented tangent and the surface normal at the midpoint of a shortest geodesic. A closed embedded surface is orientable, and we use the sign agreeing with the connected prescribed piece. In this application
$$
 h=.8749\le H<.987,\qquad e\cdot V>.920,\qquad W\cdot N_i>.551 .    \tag{1}
$$
The estimates giving this range are below. For each
$\beta\in\{0,\pm .04,\pm .08,\pm .12\}$ use
$$
             A=V\cos\beta-W\sin\beta,\qquad c=\cos\beta.
$$
On either half measure $v$ from the midpoint, keeping the forward unit tangent $T$ oriented in chord order on both halves. Write $N$ for the normal and $B=N\times T$. Put $\theta(v)=\arcsin(A\cdot N(v))$. This angle is 1-Lipschitz, starts at $-\beta$ and ends at $\alpha_i=\arcsin(A\cdot N_i)$. The geodesic frame has $T',B'$ normal with $|T'|^2+|B'|^2\le1$. Hence
$$
 (A\cdot T-c)^2+(A\cdot B)^2\le I(v)^2,\qquad
 I(v)=\int_0^v |\sin\theta(w)|\,dw .
$$
Squaring out the left gives the necessary inequality
$$
 l e\cdot A \ \ge\
  2Hc+\frac{2H\sin^2\beta-J_1-J_2}{2c},\qquad
        J_i=\int_0^H (\sin^2\theta+I^2)\,dv.                         \tag{2}
$$
For $\beta=0$ this also improves the [untilted comparison](./R940-a-common-midpoint-tangent-excludes-every-thick-closed-filling-of-the-four-diagonal-strips.md). Indeed, writing $a=|\alpha_i|<H$, $p=(H+a)/2$, $d=(H-a)/2$, the extra term on this half, by using the actual angle envelope in $I$ instead of $1-\cos v$, is
$$
       2\cos p\left[(1-\cos p)(d-\sin d)
                        +\tfrac12\sin p(1-\cos d)^2\right].
$$
To check this, on $v=p+x$ the envelope integral is $1-2\cos p+\cos(p-x)$. Subtract its square from $(1-\cos(p+x))^2$ and integrate half the difference from $0$ to $d$.

## Exact scalar maximization for (2)

Reverse both endpoint angle signs if necessary so the start is $-b$, $b=|\beta|$. Write $a$ for the signed end after this operation. In the ranges used, $|a|\le .68$ and $b\le .12$. In particular both ends are feasible already at length $h$. All possible angles have absolute value less than $\pi/2$.

For $a\le0$, the largest $J$ is given by the lower piecewise-linear envelope of the signed angle, namely the two slopes $-1,+1$ meeting at the negative extremum. Its absolute value dominates every admissible absolute angle by the Lipschitz condition. For $a\ge0$ it is enough to maximize over the two extreme paths, the lower and upper envelopes. To prove this, choose any zero at time $r\in[b,H-a]$. On each side the absolute angle is bounded by the nonnegative two-slope function with the specified absolute end values and slopes $+1,-1$. The peaks are
$$
                   m=(r+b)/2,\qquad n=(H-r+a)/2 .
$$
The resulting cost is convex in $r$. For the squared sine part its second derivative is $(\sin(2m)+\sin(2n))/2$, by integrating along the four legs. For the integral-square part, differentiate $I$ twice in $r$. On the four successive legs the second derivatives are
$$
        0,\qquad \tfrac12\cos m-\cos(r-v),\qquad
        \tfrac12\cos m+\cos(v-r),\qquad
        \tfrac12(\cos m+\cos n).
$$
These follow by integrating the sine on each leg. $I$ and its first parameter derivative agree across the moving joins. Only the second leg can cost a negative term, of size at most $4m(1-\cos m)$ in the second derivative of $\int I^2$, since that leg has length $m$ and $I\le1+\cos b-2\cos m$ there. For $m\le .554$, $\sin(2m)/2\ge4m(1-\cos m)$ by the decreasing sinc bound at $1.108$ and $1-\cos m\le m^2/2$. Also $n<\pi/2$. Thus the greatest value occurs at $r=b$ or $H-a$, as claimed.

For fixed signed ends the right side of (2) with these maximum costs is increasing in $H$ on (1). On each of the two extreme paths, increasing $H$ leaves the first leg unchanged, and the angle changes at speed at most one on the final leg. Here a leg can cross zero. The derivative in $H$ of the integral of the squared sine alone is the squared sine at the turn, by direct integration. It is at most $\sin^2(1.107)$. Also $I\le .12H+H^2/2<.608$ and $|\partial_H I(v)|\le v$. Hence the cost derivative is at most
$$
        \sin^2(1.107)+.608^2+.608(.987)^2<1.77<2-\sin^2\beta.
$$
This bound passes to the maximum by taking differences. It proves the assertion, so the computation can use just $h$.

## Material input and numerical margins

Use [the verification script](../scripts/r940_certify_a_tilted_tangent_for_the_revised_oblique_bends.js) with Node without arguments. Its anchor routine fixes the revised input at revision 3bb5f2d73f8b. Use the midpoint of the fifth bend and the station $5\pi/16$ into the middle turn of the positive $x$ meridian. Direct the chord from the bend towards the meridian. The horizontal radius of the ninth corner at the initial time is also used. The two trial chord lengths at $0,17/24$ are $1.62400590,1.54652651$ and the initial trial radius is $4.63841498$. In chord coordinates the three trial inner products $e\cdot N_1,e\cdot N_2,N_1\cdot N_2$ at $17/24$ are within $10^{-6}$ of
$$
                  p=.00106713,\quad q=.121574605,\quad r=.899598934.
$$
Use the same trial arithmetic and partial middle integral as in the earlier test with the changed bend fraction and meridian station. The absolute error in each displayed trial quantity is below $10^{-6}$. Both times are actual anchors of the 6144-box continuation. The true correction coordinates have magnitude at most $6\cdot10^{-8}/(1-.159)$ by the endpoint residual and contraction. The two angular weight sums are below $11,29$ respectively. The normal change is thus below $.0000021$, the position change below $.0000093$ by integrating the frame over length below $4.4$. Consequently after sufficiently small fixed rounding, the chord lengths before scaling are above $1.6239$ initially and below $1.54661$ later, the three actual inner products are within $.00002$ of the numbers above, and the opposite ninth corners force $D_0>9.27$.

Use reach unit $.927$. If the squared metrics are both within $.001$ of one metric, then by comparison of lengths on every path
$$
         H\ge\frac{1.6239}{1.854}\sqrt{.999/1.001}>.8749,\qquad
         l<1.54661/.927<1.66841.
$$
The short chord argument in the preceding test gives $H\le\arcsin(l/2)<.987$ and $l e\cdot V\ge2\sin H$. Thus $e\cdot V>.92001$ and the normal speed bound gives $W\cdot N_i\ge\cos H>.551$. This proves (1). Also $|\alpha_i|\le\arcsin(.122)+\arccos(.920)+.12<.68$.

Use coordinates $e=(1,0,0)$ and nominal normals
$$
 (p,X,0),\quad(q,Y,Z),\qquad
 X=\sqrt{1-p^2},\quad Y=(r-pq)/X,\quad Z=\sqrt{1-q^2-Y^2}.
$$
Take the same coordinate convention for the actual three inner products. The errors in $X,Y,Z$ are below $.000001,.000024,.000061$ respectively by the formulas with $X>.9999,Z>.419$. Thus each actual normal is within $.00010$ radians of its nominal value. The signs are common along the strip, which carries a continuous choice of normal across the lead.

## Exhaustion of frames

Parametrize all remaining possibilities by
$$
 \begin{aligned}
 V&=(\cos x\cos y,\sin x\cos y,\sin y),\\
 W&=(-\sin x,\cos x,0)\cos t+
                 (-\cos x\sin y,-\sin x\sin y,\cos y)\sin t .
 \end{aligned}
$$
Here $|x|,|y|\le.41$ by (1), and we can take $|t|\le1.58$. Indeed $\cos t\le0$ would force the second component of $W$ to be at most $\sin^2(.41)$, inconsistent with the first endpoint normal. These coordinates use $t$ as a frame angle only.

The script bisects the initial box. For half widths $u,v,w$ the angular changes from the box center of $V,W,A$ are bounded by $u+v,u+v+w,d=u+v+|\sin\beta|w$, respectively, by the rotation formulas. For any positive central first component $f$ and angular increment at most $d$ the first component is bounded above by $\min(1,f+\sqrt{1-f^2}\,d)$, by the decreasing slope as one moves toward $e$. The centers have positive first component for $V,A$. Discard boxes failing the first component or normal tests in (1), using the relaxed cutoffs $.91999,.549$. For each trial projection enclose the signed end angles by the central nominal values enlarged by $d+.00035$ and intersect with $[-.68,.68]$, changing signs together as above.

For an end interval $[a_-,a_+]$ the routine tentBound uses the following upper enclosure of the scalar maximum at length $h$.

* For the path through a negative minimum, take the negative part for end $a_-$, stopping at zero if necessary, followed by the largest possible positive terminal piece, of length $\max(a_+,0)$. This can overcount length. It dominates the actual cost because the entire negative part has a pointwise larger absolute value up to its end and lasts at least as long. The positive terminal piece increases from zero at unit speed, and the incoming value of $I$ can only have increased. The same applies if the negative part never reaches zero, by starting the additional leg with the accumulated $I$ retained.
* If $a_+>0$, also test the path through a positive maximum at end $a_+$. Its initial leg to zero is fixed and the subsequent absolute angles increase pointwise with the end value.

Each nonnegative leg from $v$ to $w$ with slope $\sigma=\pm1$ and incoming integral $I_0$ adds exactly
$$
    (1+C^2)\sigma(w-v)-2C(\sin w-\sin v),\qquad C=I_0+\sigma\cos v
$$
to $J$, with outgoing integral $C-\sigma\cos w$. This follows by expanding the two squares. An empty angle enclosure is given a large cost so cannot cause spurious exclusion.

There are **21585** visits. The 578 geometric rejections and 10215 projection rejections account for every leaf. In the latter the computed lower bound for the right side of (2) exceeds the upper bound for the left by more than $.00001$ for at least one trial. For numerical margins the sine and cosine polynomials used in the verification have error below $10^{-13}$ including arithmetic on these arguments of magnitude at most 1.6. The arcsine routine keeps terms through degree 111 at checked arguments of magnitude below .75, so its tail is below $.75^{113}/(1-.75^2)<2\cdot10^{-14}$. Rounding in its positive-coefficient recurrence and dot product inputs contributes below $10^{-10}$ by the geometric sum and the derivative below 2. The square root for the first-component bound includes $10^{-10}$ inside it, larger than the error of the computed squared component. The box centers arise from at most 21 bisections. Their rounding is below $10^{-13}$ and is absorbed by the enlarged angle radii and relaxed tests. For the leg formulas, even input angle errors of $10^{-9}$ change each accumulated integral by less than $10^{-8}$ per leg and each cost by less than $4\cdot10^{-7}$ per leg by the displayed formula ($|C|<3$, lengths below 2, at most three legs). The bound also applies across a zero-size leg by continuity. The total is within the projection slack. This proves the stated exclusion without fixing any external filling. Changing the lead or the angular guide data requires a new comparison.
