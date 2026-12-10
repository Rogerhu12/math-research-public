# What a complete exterior of the fifteen-edge roll must do

Take the actual [fifteen-edge roll with entries 2 and 7 changed](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md), with the stated orientation and radians. This is the profile used for both `constant_cylinder_mouth` and `wider_tube` in the [rounded domain parameters](../computations/20261210-nonradial-rounded-material-polygon-with-a-whole-moving-straight-rim.json). The following test is for **arbitrary physical completions** of these data, allowing different exterior positions at all times and any genus. In particular it tests whether the back can be swept out by simple advancing planar arcs. The conclusions concern the actual positions on a few parts of the disk. An already specified exterior need not be retained.

Suppose the positions of the marked roll on the material disk are respected at phases $0,.43,.86$, the corresponding surfaces are closed $C^2$ embeddings and the relative Gram error with respect to one fixed metric is at most $10^{-6}$. Use the world frame of each roll, with $Y$ the axial coordinate, and use $(X,Z)$ orientation in the sections $Y=y$. The same conclusions hold with an added bump supported in material distance $.34$ from the point of polar coordinates $(4.13,\pi-.43+.01)$, displaced normally on the left flat portion, provided it remains embedded. This displacement leaves $Y$ unchanged, and the specific labels used below are off its support. It can affect the central section going through the disk.

Here are the three tests. Coordinates $a,b$ are directrix **parameters**, after planar rotation by the given phase. In each section traverse the rolled material from $(a,y)$ to $(b,y)$, then return on the rest of its section component. For regular values $y$ the component is a simple closed curve, so this return exists.

| phase | axial interval | $a$ | $b$ | return length exceeds | negative turning exceeds |
|---|---|---:|---:|---:|---:|
| 0 | $[.30,.46]$ | $-4.14$ | $3.824$ | $6.035$ | $.26$ |
| $.43$ | $[-.10,.10]$ | $-4.548$ | $3.877$ | $4.02$ | $.08$ |
| $.86$ | $[-.48,-.40]$ | $-4.16$ | $3.82$ | $6.047$ | $.26$ |

Negative turning means $\int(-\vartheta')_+\,ds$ on the returning arc with tangent angle $\vartheta$ in the oriented section and arclength $s$. In particular at initial time **even one convex return** on this interval requires common relative error greater than $.289$. These are quantitative restrictions on the rest of the surface independent of intrinsic coordinates there.

If in addition reach is at least a tenth of the initial diameter, then on every regular middle row either the return has some $|N_Y|>.15$, or its unit tangent directions do not lie in any closed semicircle. This last alternative precludes a graph in **every** direction of that plane, even allowing vertical tangents. It also raises the necessary negative turning to more than $1.02$ on that arc.

## Numerical constants from the true traces

For the three rows rotate the four material rectangle corners $(a,y_{\rm low}), (a,y_{\rm high}),(b,y_{\rm low}),(b,y_{\rm high})$ back by the listed phase. The signed distances inside all fifteen original edge lines exceed $.0107,.00229,.0027$ respectively. These tests simply use $(P_{i+1}-P_i)\times(p-P_i)/|P_{i+1}-P_i|$ in the plane. Rounding modifies only points within $.001$ of vertices, so the full rectangles belong to the disk. The bump center at each phase has polar angle $\pi-.42+\phi$. In the end rows the axial separation from the rectangle is greater than one. In the middle row the endpoint abscissae are more than $.41$ from its horizontal coordinate on the left and farther on the right.

Write $d$ for the chord length in the given section, and $2\gamma=2\pi-\theta(b)$ for the positive angle between its forward endpoint tangents through the gap. The initial tangent of the disk traversal has angle zero because $\theta(a)=0$. The arc through the disk turns by exactly $\theta(b)$, also for the normal graph on the flat part. The outward normal of the graph along that part can be continued from either end without changing the turning number.

| phase | $d$ upper bound | range of $\gamma$ | lower bound for the chord of the same material pair in another phase |
|---|---:|---:|---:|
| 0 | $2.083$ | $(1.0868,1.0870)$ | $6.03545$ |
| $.43$ | $1.817$ | $(1.0603,1.0605)$ | $4.026$ |
| $.86$ | $2.071$ | $(1.0888,1.0890)$ | $6.04758$ |

For the end rows the last column follows from axial separation alone, $(b-a)\sin(.86)$ in the opposite endpoint frame. For the middle row compare with phase zero. At $y=0$ the parameters are $a\cos(.43),b\cos(.43)$, and the absolute axial difference is $(b-a)\sin(.43)$. The chord there is greater than $4.1100$. Varying $y$ adds a common axial translation and shifts each directrix argument by at most $.1\sin(.43)$, costing at most $.2\sin(.43)$ in chord. This gives the stated bound.

For explicit ways to check the strict roundings, run the short cell recurrence in the [directrix estimate](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md) up to the desired abscissa instead of a grid label. With starting abscissa $-4.6$, the unsmoothed left values are $(.46,0),(.052,0),(.44,0)$. The three unsmoothed right triples of position and tangent angle agree within $.000002$ with
$$
 (-.9175023,1.5616051,4.1093464),\qquad
 (-.9463913,1.5171780,4.1623199),\qquad
 (-.9152271,1.5648950,4.1053484).
$$
The unsmoothed compared chord in the middle at $y=0$ lies between $4.11036$ and $4.11039$. Each directrix chord changes by at most $.00017$ upon smoothing, and the endpoint angles are unchanged at the indicated labels. For rotated abscissae one can use the degree 20 Taylor polynomials for the sine and cosine of the phase, with error at most $1/21!$, displacing abscissae by less than $10^{-16}$. For the cell recurrence the degree 34 bounds in the cited proof apply. For the inequalities below it suffices to take $3.14159265<\pi<3.14159266$.

## Material comparison and curvature in a strip of sections

Let $L$ denote return length. The material path of the return is also available at the comparison time. Its new length is at most $L\sqrt{(1+\epsilon)/(1-\epsilon)}$ and at least the new chord. At $\epsilon=10^{-6}$ this gives the displayed length bounds. This reasoning does not transport the *section plane* to any other time.

If the total signed turning of the full section is $-2\pi$, already the return has negative turning at least $2\pi+\theta(b)$. Otherwise the total is $2\pi$ by the turning theorem for a regular simple plane curve, and the return turns by $2\gamma$. Let $Q$ be its negative turning. The width of the range of a continuous tangent-angle lift is at most the positive variation $2\gamma+Q$, since either order of the two extreme values can be used. If this range has width below $\pi$, project the entire return on its middle direction to obtain
$$
 d\ge L\cos(\gamma+Q/2)
$$
whenever $2\gamma+Q<\pi$. Substitution proves all three strict lower bounds on $Q$. In the initial row $Q=0$ would require $\sqrt{(1+\epsilon)/(1-\epsilon)}\ge6.03545\cos(1.087)/2.083$, hence $\epsilon>.289$. An arbitrary disconnected set of extra section components makes no difference.

There is a corresponding surface integral. Orient $N$ continuously from $(\sin\theta,0,-\cos\theta)$ on the unmodified roll. For regular rows let $T$ be the unit tangent to the section with the specified traversal and let $m=\sqrt{1-N_Y^2}$. The projected unit normal is $(\sin\vartheta,-\cos\vartheta)$ in the section by continuity. Thus the normal curvature $\langle dN(T),T\rangle=m\vartheta'$. The coarea formula for $Y$ cancels this same factor $m$. The integral of the negative part of this normal curvature on the **complement of the marked disk**, with surface area measure, exceeds $.0416,.016,.0208$ at the three phases respectively. Indeed in each section the part of the disk is a single arc by convexity in the material plane. Its portions beyond $a,b$ have nonnegative turning and are off the bump, so contribute no negative part. Critical values can be discarded by Sard's theorem, and one may set the integrand to zero on critical points. This estimate isolates a real exterior cost even if the geometry away from the displayed bands is unconstrained.

## A stronger alternative at half phase under the actual reach requirement

The initial material points $(2.085,-3.270)$ and $(-2.314,3.303)$ have inward edge margins greater than $.003$ and lie off the bump. Their normals have zero $Y$ component. For radius $r$ below the initial reach the two **inner** tangent balls lie in the bounded region. Their centers differ axially by $6.573$, so the initial diameter $D_0$ is at least $6.573+2r$. This uses only the width of the bounded region in that direction, and is independent of the chosen normal sign. Letting $r$ increase to $.1D_0$ yields $.1D_0>.82$.

Take the middle section and suppose $|N_Y|\le.15$ on its entire return. Absolute normal curvature is at most $1/.82$. Thus $|\vartheta'|\le1/R$ with $R=.81$ since $.82\sqrt{1-.15^2}>.81$. Suppose the tangent directions lie in a closed semicircle. The continuous lift then lies in an interval of length at most $\pi$ and the net change must be $2\gamma$. Rotate the planar axes so its endpoints are $-\gamma,\gamma$. Let the actual range be $[\beta-M,\beta+M]$, $\gamma\le M\le\pi/2$.

Project on angle $\beta$. For $f(u)=\cos(u-\beta)-\cos M\ge0$ in the range, the traversal between endpoints costs at least one copy of $f$ integrated over $[-\gamma,\gamma]$ and every part beyond the endpoints costs at least two. This follows by splitting at the attained extreme angles and using $ds\ge R|d\vartheta|$ on each part, or by taking an antiderivative of $f$. Consequently
$$
 \begin{aligned}
 d&\ge L\cos M+\int f(\vartheta(s))\,ds\\
 &\ge L\cos M+R\left(2\int_{\beta-M}^{\beta+M} f(u)\,du-
                       \int_{-\gamma}^{\gamma} f(u)\,du\right)\\
 &\ge 2R(2\sin M-\sin\gamma)
     +\big[L-2R(2M-\gamma)\big]\cos M .
 \end{aligned}
$$
Here $\cos\beta\le1$ in the subtracted integral. The derivative of the last expression with respect to $M$ is $-[L-2R(2M-\gamma)]\sin M<0$ since $L>4.02$. At $\pi/2$ the expression still exceeds $2(.81)(2-\sin(1.0605))>1.826$, contradicting $d<1.817$. Thus no such semicircle exists. In the positive turning case $Q>\pi-2\gamma>1.02$ and in the negative case the earlier bound suffices.

A shape solve must therefore allow either substantial axial tilt or genuine reversal of the projected advance. A metric change confined to registration on a convex return cannot meet the tolerance. These tests do not exclude folded-back smooth physical completions with the necessary reach.
