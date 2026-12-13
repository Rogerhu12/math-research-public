# A whole short-distance chart across the transverse shoulder on a new closed torus

**Proved.** The [first widened through arms](R940-the-through-arms-and-fixed-shoulders-of-the-closed-rolling-torus-carry-more-than-84-square-units-of-one-exact-metric.md) force relative metric error greater than $.032$ for any filling with the required reach. A single pair across the transverse arm suffices. The [moving curved $x$ shoulders](R940-positive-and-negative-moving-Gaussian-curvature-on-the-wide-shoulders-of-the-smooth-closed-rolling-torus.md) alone retain this pair.

Change the physical waist, the transverse rise and the oblique clipping plane. The resulting smooth closed torus keeps $D_0<9.996$, reach at least $1.0005$ at all times, marked displacement above $3.003$ and unmarked displacement above $1.046$. The new exact common metric has area greater than **$89.35$**, including both sets of moving principal curvatures with $K>.38$ and $K<-.38$ on areas greater than $3.7$ each. The old obstructing pair and a neighborhood of pairs now have actual common intrinsic distances on the full closed surfaces. We prove this using a uniform energy comparison with every competing path.

The remaining eight disk interiors still have no common metric estimate.

## A necessary change on the transverse arm

We use the old $y$ arm and measure waist arclength $m$ from the positive $y$ tip toward positive $x$. Take
$$
 m=1.08,\quad z=.0058,\qquad u=.96,\quad w=.90
$$
for the two labels, the first on the waist and the second on the upper arm. They are interior labels, since the old half-width at $u=.96$ exceeds $.91$. Work in the zero-smoothing limit. Both positions are specified below in the order (axial radius, transverse coordinate, height).

At the initial time the old waist core has $R=3.99$, $b=3.976$. With $d_0=\sqrt{R^2-b^2}$, $\alpha=\arccos(b/R)$, the initial first label is
$$
 \big((R+s)\cos v,(R+s)\sin v,z\big),\qquad
 v=\alpha+\frac{m-d_0-s\alpha}{R+s}.
$$
Indeed it is on the circular arc after the end of the clipped tip and its radius-$s$ rounding. Through this arc the horizontal transverse coordinate on the core stays below $.86$. The cut $x+.4y\le X+.005$ is inactive, and in the diagonal $m_*x+y\le c_*$, the [perimeter bound (1)](R940-the-through-arms-and-fixed-shoulders-of-the-closed-rolling-torus-carry-more-than-84-square-units-of-one-exact-metric.md#a-bound-from-the-prescribed-perimeter) gives $m_*<1.149,\ c_*>5.46$. At the terminal time the corresponding bounds are $m_*<.5234,\ c_*>2.6514$, so $m$ is in the flat part at $b=2.028$, giving position $(b+s,m,z)$. The other cuts are strictly inactive on that interval.

For the old transverse rise the roots at the initial and terminal times satisfy
$$
 .013636<\beta_y(0)<.013639,\qquad
 .803220<\beta_y(1)<.803224 .
$$
These and the initial and terminal $x$ roots $1.274282,.026509$ accurate to $.000002$ give the diagonal bounds above by substitution in the [old length equation](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md). The initial arm label is on the sloped segment. Use $\phi=\operatorname{atan2}(Y-A,H-Z_y)$ and $v_*=L_y+s\phi-u$, so its initial position is
$$
 (A+s\cos\phi+v_*\sin\phi,\ w,\ H+s\sin\phi-v_*\cos\phi).
$$
At the terminal time it is on the outward bend, giving position
$$
 (b+C-(C-s)\cos\xi,\ w,\ h_y+(C-s)\sin\xi),\qquad \xi=(u-h_y)/(C-s).
$$
The following centers are accurate to $.00002$ in every coordinate by these formulas, with the exact roots bracketed by bisection. Taylor inequalities through degrees 18 and 19 on angles below $1.6$ suffice.
$$
\begin{array}{c|c|rrr}
 t&\text{label}&y&x&z\\ \hline
 0&\text{waist}&4.874521&1.071973&.005800\\
 0&\text{arm}&4.594092&.900000&.846052\\
 1&\text{waist}&3.029000&1.080000&.005800\\
 1&\text{arm}&3.074659&.900000&.955395
\end{array}
$$
Consequently the initial chord is shorter than $.90244$ and the terminal chord exceeds $.96750$, also for sufficiently small smoothing. The old initial waist has opposite $y$ tips of limiting distance $2(3.976+s)>9.95$. Hence $r=.995$ is available for the required tube. The [short chord comparison](R940-an-endpoint-normal-improvement-of-the-short-chord-bound-rules-out-the-first-fixed-shoulder-filling.md) puts the initial intrinsic distance below $2r\arcsin(.90244/(2r))<.93665$. The terminal to initial ratio exceeds $\sqrt{1.032/.968}$. Thus the old prescribed geometry is excluded irrespective of the eight new interiors.

## The actual replacement

Use the [closed two-slab construction](R940-a-smooth-closed-rolling-torus-keeps-the-inner-shoulders-both-waists-and-four-complete-through-arms-exactly-isometric.md) with these changes. The new transverse row, outer core quarter perimeter and fixed-direction cut are
$$
 b=3.83-1.802t,\quad h_y=.30+.37t,\quad L_y=2.875,\quad
 P=5.55,\qquad x+.414 y\le X+.005 .
$$
As in that construction these are absolute coordinates. The $x$ row, the hole, the two horizontal levels and the sphere and cylinder bounds stay the same. Determine the new moving diagonal by the new perimeter. In particular this changes the physical sections throughout the motion.

In each meridian let $T_i=L_i+\pi s/2$ with the new $L_y$ and $j=T_i-u$. Use the transverse half-widths
$$
 W_x(u)=\max\{.009,\min(1.575,1.780-.47j,3.79-2.39j)\},
$$
$$
 W_y(u)=\max\{w(u),\min(1.184,1.234-1.93j)\},
$$
where $w$ interpolates the table linearly and then remains constant.
$$
\begin{array}{c|rrrrrr}
 u&0&.80&1&1.2&1.4&1.46\\ \hline
 w&1.082&1.082&.945&.630&.184&.012
\end{array}
$$
On each stationary flat shoulder replace the old polygon by the hull of $(\pm B,\pm1.575),(\pm1.184,\pm B)$ outside the same hole. Retain the entire inner wall with its rounds, the outer belt of height $.012$ and the full horizontal extensions to $B$.

## Joint tube and whole width checks

The [combined checker](../scripts/r940_prolong_the_actual_transverse_rise_and_the_entire_exact_wide_waist_on_a_closed_torus.js) at commit `33f1a1f52fb8ce28f2d9ff7b4b1965945dc1f2fb` uses both the solid and the width inequalities with the changed values. Run under Node without arguments. The single JSON line including LF in V8 had SHA-256 `0f81bc7149fa3494e9338acb392ecc5caa40b5aa318f91e43f82429cf1bc22bf`.

For clarity, here are the changes in the proof. The quarter perimeter still lies below $a+b$ for every time. The diagonal lower and polygon upper choices for the adjustment still bracket the new prescribed perimeter. In the lower estimate on the largest available perimeter use the new plane coefficient $.414$ in the two axial extents. The new bound $Y>2.56$ suffices at the central hole, since
$$
 \frac{3.454(2.554)}{\sqrt{3.454^2+2.554^2}}>2.05>2.017 .
$$
The new stationary polygon also contains the same collar of the hole, its oblique sides being at distance greater than $2.2$. In the rise versus slope comparison use $k=.414k_y$ and the term $.414 A$. In the steep sphere test use the transverse bound $(X+.005-x)/.414$. Its squared term has second derivative $2/.414^2$ still more than sufficient against $-2h_x/(C\sin^3 v)$ on $v\ge1.03$. The disk at the slope corner now uses transverse distance at most $.005/.414<.0125$. The rise versus the perpendicular slope in the other order uses the new perimeter. The waist has the same vertical space below the first rises. These are all the changes to the solid normal comparisons.

For the widths, the moving diagonal lower bound (1) of the width construction uses the new perimeter and the same algebra. The shoulder portions increase with $u$, while the new $w$ is nonincreasing. Thus the checker uses its value at the left endpoint of a station interval, combined by maximum with the shoulder value at the right endpoint. The slope station and rising center bounds are unchanged in form. The numerical proof and arithmetic guards in the two cited checks apply with the new inputs. In particular the diagonal denominators now exceed $2.55$, still exceeding the $2.5$ sufficient for the same $10^{-8}$ padding. The minimum true difference between the two initial squared radii $R^2-b^2$ is now larger. The piecewise linear widths have smaller maximum absolute slopes than the bounds used previously.

There are 4096 time cells and 5748 and 4555 station cells for the two arms, or $42\,201\,088$ joint cells. The following are lower bounds on the checked margins.

| Check | Margin above |
|---|---:|
| Length root and slope angle signs | $6.02\cdot10^{-8},\ 6.12\cdot10^{-7}$ |
| $H-Z_i-.01$ | $.00843$ |
| Corner gap to sphere after reserving $.01$ | $.01532$ |
| Two quarter perimeter tests | $.00373,\ .00207$ |
| $x$ rise versus $y$ slope | $.11263$ |
| $y$ rise versus $x$ slope | $.04957$ |
| Steep $x$ arc sphere clearance | $.34492$ |
| Entire $x,y$ widths | $.00127,\ .00359$ |

The offset, smoothing and arclength restoration in the closed solid proof now give the same whole-time tube and end bounds. The proof of the marked and unmarked motions uses the unchanged limiting outer $x$ marks and the same initial containing sphere.

## Area and moving curvature

With these widths the two axial integrals exceed $1.94448$ and $1.73514$, respectively. The breakpoints from the shoulder ends are $.205/.47,\ 2.010/1.92,\ 3.781/2.39$ on $x$ and $.050/1.93,\ 1.222/1.93$ on $y$. The fixed planar area outside the hole on the two shoulders is at least
$$
 2\left(4B^2-2(B-1.575)(B-1.184)-\pi(2.017)^2\right)>5.43298 .
$$
The same width-area calculation now gives
$$
 54.2488+5.43298+8(1.94448+1.73514)
   +8(.006)(5.55+s\pi/2-.009-1.082)>89.408 .
$$
Use the same compensated slope bending as in the moving curvature construction. Its axial angle proof is unchanged because the full $x$ row stays the same. The available area per transverse sign on each slope now involves
$$
 \int_{.515}^{1.315}\left(\min\{1.53,1.780-.47j,3.79-2.39j\}-.03\right)\,dj>.986 .
$$
Thus the two signs of moving curvature and the endpoint ratios of the material principal curvatures proved there still apply. The four pairs of transition strips cost less than $.026$ as before. Taking all smoothings sufficiently small and a sufficiently large fixed bending frequency gives the stated $89.35$ lower bound.

## Exact intrinsic distances across the former gap

For a general closed smooth surface of reach at least $r$, take any constant-speed geodesic $\gamma$ parametrized on $[0,1]$ of length $l<\pi r$. For every other piecewise smooth curve $\sigma$ in the surface with the same endpoints,
$$
 \int_0^1|\sigma'|^2-l^2
 =\int_0^1 |(\sigma-\gamma)'|^2-2\int_0^1\gamma''\cdot(\sigma-\gamma)
 \ \ge\ (\pi^2-l^2/r^2)\int_0^1|\sigma-\gamma|^2 . \tag{6}
$$
Indeed $\gamma''$ is normal with magnitude at most $l^2/r$. The two signed normal balls give $2|N_\gamma\cdot(\sigma-\gamma)|\le|\sigma-\gamma|^2/r$. Use the Dirichlet interval inequality componentwise. Reparametrizing competitors at constant speed proves that $\gamma$ is the unique shortest geodesic.

In the new $y$ waist the entire flat tip extends past $1.082$, by the width check at $u=0$. Thus the old waist label becomes $(u,w)=(.0058,1.08)$ in the product chart of the new transverse arm. The other label remains $(.96,.90)$. The whole straight segment in that chart lies strictly inside the prescribed part. This follows for $u\le.80$ from the first plateau and for $.80\le u\le.96$ by comparing the two endpoints with the linear width. The segment is a geodesic of the true full smooth surface for every time. Its length is
$$
 \sqrt{(.96-.0058)^2+(.90-1.08)^2}<1 .
$$
Formula (6) applies with $r=1.0005$ and proves that this is the exact full intrinsic distance, even against paths traversing any of the free disks. The strict room gives a neighborhood of pairs with the same conclusion. In fact every pair inside the rectangular portion $|w|<1.082,\ |u|<.80$ has this property because its diagonal is below $\pi r$. This is a control on an entire set of actual distances, with no assertion about the unresolved metric inside the disks.
