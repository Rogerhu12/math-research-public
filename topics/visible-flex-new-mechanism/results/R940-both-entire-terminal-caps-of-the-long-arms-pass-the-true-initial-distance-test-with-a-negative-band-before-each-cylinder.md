# Both entire terminal caps of the long arms pass the true initial distance test with a negative band before each cylinder

**Proved.** In the [connected disk with both chord comparisons](R940-the-true-initial-distance-passes-both-chord-tests-on-an-entire-connected-disk-from-one-radial-tip-to-the-other.md) one can keep **both entire terminal caps** from axial-arm parameter $x=6.61$ to the tips. This adds a complete circle of material at each cross section, including the faces looking directly into the gap. Each terminal disk has area greater than $10.73$ and is rigidly moved. A narrow region on the outside of the arms still connects them through the exact saddle strip. The full assigned region is one disk with a common metric, and the initial distance $d_0$ on the actual whole sphere still satisfies
$$
        c_q\le d_0,\qquad
        d_0\le 2\arcsin(c_q/2)\ \text{when }c_q<2                          \tag{1}
$$
for every pair of its points at every phase. The same sphere has reach above one, initial diameter below $9.9304$ and simultaneous end changes above $3.052$ marked and $.487$ unmarked.

Outside an arbitrarily small angular window containing the connection one can also give the true initial surface strictly negative Gauss curvature immediately before each of the two full cylinders, over an axial length of $2.9$. Thus the initial flat generators of these cylinders need not extend to the critical inside return. The open disk that remains has no common metric estimate here.

## 1. Opposite terminal caps

We use the limiting carrier and notation of the preceding proof, $H=2.4$, $b=1.005$, $L=6.30$, $0\le q\le .63$. The end rods have center lines $x n_{\pm q}\pm HE$ for $b\le x\le b+L$. Let
$$
                       x_*=6.61 .
$$
On the true shell over $x\ge x_*$ each terminal cap consists of a round cylinder of radius $b$ followed by the terminal hemisphere. Its limiting area is
$$
                    2\pi b(b+L-x_*+b)>10.7348.
$$
All neighborhoods involved in this description, up to slightly past the inner boundary, rotate rigidly. The rods here have a fixed positive separation in their own parameter from the two-dimensional part of the core. Projection onto the corresponding rod gives all directions perpendicular to it at interior points and all outward hemisphere directions at the tip. By the global normal inequalities of the [pinched core](R940-a-twisted-strip-with-two-long-radial-ends-and-a-true-tube-has-over-six-units-of-tip-chord-gain.md), the rod projections are also projections on the full core. Thus the radial convolution preserves rigidity on these neighborhoods.

Identify the transverse plane with the complex plane in the frame $n_0,e_0$. A pair of points on opposite caps has transverse positions
$$
                  (x+i u)e^{iq},\quad (X+i v)e^{-iq},
    \qquad x,X\ge x_*,\quad |u|,|v|\le b .
$$
Write $y,Y$ for their positive absolute heights. Any initial path between them crosses the middle plane at a point of first transverse coordinate $\rho\le2b$. Reflecting the first transverse coordinate of one part of this path, and summing the length bounds of the two parts, gives the squared lower bound
$$
             (y+Y)^2+(x+X-4b)^2+(u-v)^2 .
$$
It strictly exceeds every moved squared chord. Indeed after subtracting $(u-v)^2$ the moved horizontal squared distance is
$$
       (x-X)^2+4(xX+uv)\sin^2 q+2(Xu-xv)\sin(2q).
$$
The maximum over $u,v$ occurs at $u=b,v=-b$ since $x_*>b\tan q$. There it increases with $q$. The difference from the comparison term $(x+X-4b)^2$ in favor of the bound increases separately with $x,X$, since
$$
             x_*\cos^2(.63)-2b-b\sin(.63)\cos(.63)>0 .
$$
At $x=X=x_*$ the difference divided by four is
$$
          (x_*-2b)^2+b^2-(x_*\sin(.63)+b\cos(.63))^2>.0206 .
$$
This proves a uniform strict comparison for the two complete caps.

## 2. A whole terminal cap against the opposite arm

A point on the opposite connecting meridian has data $(x,y,T)$ from (2) of the preceding proof. For the other point take the larger set of data
$$
      x_*\le X\le L+2b,\qquad Y=H+w,\qquad w^2+v^2\le b^2
$$
with $v$ its transverse tangential coordinate. As in Section 1, only actual points on the surface need a comparison. The enlarged set is used in the algebra below. At the initial phase project the part of a shortest path between the meridian and the middle plane by the angle $a$ as in Section 1 of the preceding proof, and the part between the plane and the terminal cap by the fixed angle $\beta=\pi/3$. We omit the end tangent penalty on this second part. For $a+\beta\ge0$ this gives the length lower bound
$$
                  J_a(x,y,T)+(H+w)\cos\beta+(X-2b)\sin\beta.               \tag{2}
$$
Here
$$
 J_a=y\cos a+(x-2b)\sin a+g-\sin g,\qquad
                    g=\big|\pi/2-|T-a|\big| .
$$
The same derivation applies in the other order of the two arms. The cap's tangential coordinate does not enter either projection.

We provide the arithmetic for strictness on all of this set. The actual moved squared chord is bounded above by
$$
    D^2+2(y+H)w+2(.9521)x|v|,\qquad
    D^2=(y+H)^2+x^2+X^2-2(.3058)xX+b^2
$$
using $\cos(2q)>.3058$, $|\sin(2q)|<.9521$. The upper tangent to the square root at $D^2$ and Cauchy-Schwarz on the disk in $w,v$ give a lower bound for (2) minus the moved chord,
$$
    J_a+H\cos\beta+(X-2b)\sin\beta-D
         -b\sqrt{\left(\cos\beta-\frac{y+H}{D}\right)^2+
                            \left(\frac{.9521x}{D}\right)^2}.              \tag{3}
$$

Use the meridian vertices from the preceding proof. Their first eight intervals use $T=-\pi/2+i\pi/16$, the next 48 use $x=b+L(i-8)/48$ and the last eight use $T=(i-56)\pi/16$. In the table set $a=k\pi/36$ and use both endpoints of the indicated vertex range and **every vertex between them**, each at both $X=x_*$ and $X=L+2b$. The last column is a strict lower bound for (3).

| Vertex range | $k$ | Lower bound |
| --- | ---: | ---: |
| $0$ to $3$ | $-9$ | $.066$ |
| $3$ to $6$ | $-7$ | $.226$ |
| $6$ to $8$ | $-2$ | $.221$ |
| $8$ to $23$ | $0$ | $.116$ |
| $23$ to $27$ | $2$ | $.044$ |
| $27$ to $30$ | $3$ | $.030$ |
| $30$ to $36$ | $4$ | $.036$ |
| $36$ to $56$ | $6$ | $.110$ |
| $56$ to $64$ | $11$ | $.705$ |

These inequalities can be checked by substitution with $\pi$ between $3.14159265358979$ and $3.14159265358980$, sine and cosine through degree 16 with the first omitted terms, and bounding each square root by adjacent multiples of $10^{-10}$ by squaring. In (3) use the upper endpoint for the subtracted $D$, and use both endpoints when bounding the absolute difference inside the root.

For fixed $v,w$ and fixed pose, (2) minus the **actual** chord is concave as $X$ varies and concave along each straight meridian interval. Its second derivative on an angular interval is bounded above by $2b+1$ as in the earlier proof. Hence the interpolation loss is at most $(2b+1)(\pi/16)^2/8<.015$ and we have uniform strict slack.

## 3. Passing to actual smoothings and the thick disk

The remaining comparisons involve the axial connecting strip or material of the same rigid arm. In the limiting carrier a point of a terminal cap and a point on the contact axis have constant mutual chord. Their initial intrinsic distance strictly exceeds that chord, since at the axis the initial normal $-n_0$ pairs strictly with the chord. This holds even at either axis endpoint. The separation is uniform by compactness.

For all these new comparisons with a point outside the same rigid arm, the limiting chord is greater than two. Across opposite arms this follows from the height difference, at least $2(H-b)>2$, and against the axis from the horizontal separation. Thus in these comparisons the second implication of (1) does not require a further estimate. On a single rigid arm, $c_q=c_0$ and both requirements follow from the initial surface. Indeed at radial distance $s<2$ from a point of a surface with reach at least one, the tangential gradient of this radial distance has norm at least $\sqrt{1-s^2/4}$ by the normal ball inequality. Following its descending direction gives the stated arcsine upper bound by integration.

By first jet convergence in the [actual installation](R940-one-fixed-disk-from-tip-to-tip-of-the-long-radial-arms-with-a-saddle-strip-through-the-pinched-core.md) all the strict comparisons persist for sufficiently large fixed $N$ and on positive-width neighborhoods of the connecting meridians and axis. At the joins to the rigid arms one may cover the connecting line by the two overlapping neighborhoods, since the strict axial comparisons hold up to its endpoints. On each end take the entire smoothed terminal cap from $x_*$ and join the narrow disk of the preceding proof to it along a small arc at the outside of that cylinder. The narrow disk can be taken arbitrarily thin. Choose the joining arc and round its ends inside the open rigid neighborhood, keeping the entire terminal cap. The enlarged closed disk has one exact metric. The old center comparisons and the new cap comparisons give (1) throughout. The limiting cap areas have enough margin for the claimed area.

## 4. Interrupting the flat generators on the unassigned part

We describe an optional physical change on this same sphere, retaining all the assertions. The distance smoothing leaves an exact round cylindrical band of constant radius $b_*=b+o(1)$ over $3.65\le x\le6.7$ on each arm. This follows from radial convolution of the distance to a line on the interior cylinder. Write the circle direction as $U(\lambda)$ in the plane spanned by the axial outward direction and the rotating transverse tangent, with $U(0)$ pointing axially outward. Fix an arbitrarily small open angular window about zero, choosing the connecting passage well inside it. Choose a smooth nonnegative periodic function $g$ which vanishes on a smaller closed window containing the passage and is strictly positive outside the original window.

In this cylindrical band replace the radius by
$$
          R=b_*+\eta\,F(x)g(\lambda).
$$
Take $F=0$ for $x\ge x_*$, $F=\exp(-10/(x_*-x))$ for $3.70\le x<x_*$, and cut it off smoothly before $3.65$ on the left. Then $F''>0$ on $3.70<x<x_*$ since $x_*-x<5$. Use the same shape in each rotating arm frame. With unnormalized normal $U-R_x n_{\pm q}-(R_\lambda/R)U'$, the two diagonal second form entries are
$$
                 R_{xx},\qquad R_{\lambda\lambda}-R-2R_\lambda^2/R .
$$
At all stated points outside the window the first is strictly positive and the second is strictly negative for fixed positive sufficiently small $\eta$. Thus $K<0$ throughout that full open band of length $2.91$, right up to the rigid cylinder.

The small $C^2$ change preserves the strict geometric margins, and is supported outside the assigned disk except possibly at its boundary where all derivatives match. To see that (1) also persists, use the open alternatives of Sections 2 and 3 of the preceding proof. Strict margins persist, and rigid-arm comparisons are unchanged. For pairs whose shortest paths all lie inside the open common region, shortest paths for sufficiently small perturbations stay in that region by compactness of minimizing paths. The changed region near the cap is itself in the open rigid motion of that arm, including a collar across the boundary. In using the alternative one can first choose a slightly larger open connecting passage avoiding the perturbation. For the second implication, use the same alternatives of Section 4 there, namely chords strictly above two or shortest paths of length strictly below $\pi$ in a common neighborhood. Cover the compact set of pairs by finitely many such neighborhoods. This proves persistence for some fixed $\eta>0$. Taking it small enough also keeps the initial diameter bound and the stated strict tip comparisons.
