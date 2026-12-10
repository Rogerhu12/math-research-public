# An even roll, four midpoint equations and just one free disk

Use the [two flat openings](./R940-a-mixed-difference-of-body-moments-detects-image-motion-on-two-flat-openings-without-assumptions-on-the-lids.md), with two physical changes.

* Take the convex hull of those fifteen vertices **and their negatives** in the original plane. Round the resulting corners in opposite pairs by the same $.0005$ convention.
* Of the 36 zero-based curvature entries use $.18$ on 10 and 25, $.9995$ on 11 through 24, and zero elsewhere. Smooth as before. Use $a=-4.11$, $b=4.11$, period $P=21$ and half-width $W=.24$ in the [flat return](./R940-a-scaled-roll-with-two-large-material-witnesses-and-a-six-condition-developable-return.md). Both directrix ends now have zero curvature. Omit the one-sided entrance taper, so that $L=(P-(b-a)/c-\sum f_j)/18$.

These changes give an exact reduction to four scalar closing equations with nine pairs of controls per phase and **one** complementary disk. No choice of caps is assumed to exist. We give sufficient geometric and metric equations that retain the other target properties including noncongruence. They may be used without imposing any reflection symmetry separately on the free disk.

## Amplitude and the two rigid windows

All hull projections satisfy $|x|<4.106$ by the endpoint and stationary-angle test on the original vertices and their negatives. The weighted lists of the cited flat return remain inside. By the same Schur-pivot recipe with threshold $2.773$, this time with the new entries and multiplier one, the following numbers are accurate within $.00002$.

| sign | $V$ | pivot 1 | pivot 2 | pivot 3 | pivot 4 |
|---|---:|---:|---:|---:|---:|
| $+$ | 14.512923 | 1.411649 | 1.097779 | 2.013944 | .863909 |
| $-$ | 11.631538 | 4.162656 | .786304 | .736089 | .005515 |

Use the same $35(.00002)^2$ smoothing bound on each position. Thus $\delta_{\rm mat}>2.7729$ at the final time, and initial diameter strictly below $9.243$ suffices. The two radius-$.1$ windows of the mixed-difference lemma are still in the flat regions as the new curved portion is contained in $|x|<1.725$. For the same center labels the distance now goes from $(2.1619,2.1621)$ to $(5.2034,5.2036)$ by the cell formula. Thus the four choices in that lemma still suffice, since the initial and final layer distances have disjoint ranges. Make this change **after** doubling the cap. No symmetry is required of the two new protrusions.

## A single fixed half turn

In world coordinates put the origin at the directrix point with $x=0$ and axial coordinate zero. With $\theta$ the integrated smoothed turning, set
$$
 e=(\cos\theta(0),0,\sin\theta(0)),\quad Y=(0,1,0),\quad
 H=(-\sin\theta(0),0,\cos\theta(0)),\qquad A=2HH^T-I .
$$
The curvature is even, so the directrix tangent projected on $e$ is even and on $H$ is odd. The position projections are therefore odd and even, respectively. In the material coordinates $(u,v)=R_{.43}p$ we have
$$
 F(-u,-v)=AF(u,v)
$$
on the whole initial roll for every time, with a **time-independent** $A$. The normal transforms by $A$ and both material tangents by $-A$.

For the return choose $k_{19-j}=k_j,\ q_{19-j}=q_j$, $1\le j\le9$, with the equal outer gap values $q_0=q_{19}=-\tan t$. Require $L>2e_0$ where $e_0=.00072$ is the ramp length. The actual functions $k(s)$ and $q(s)$ are then even about $s=P/2$, the middle of the gap between curved portions 9 and 10. For the integrated position and normal at **that midpoint** impose just
$$
 X\cdot e=X\cdot Y=N\cdot e=N\cdot Y=0.
$$
In particular $N=H$ or $-H$ and both $T,V$ lie in $H^\perp$.

Indeed, map a solution of the frame equations on the first half to the other half by
$$
 (X,T,V,N)(P-s)=(AX,-AT,-AV,AN)(s).
$$
Evenness gives the frame equations by direct differentiation. At the midpoint the right and left values agree by exactly the four equations. Uniqueness for the linear frame equations and integration of $X'=T$ show that the full solution has this symmetry. Its other endpoint therefore has precisely the left roll's position and frame. The formula $F(s-qv,v)=X+v(V-qT)$ extends the symmetry through the full strip because $q(P-s)=q(s)$. Conversely if the full circuit closes with these controls, the reflected solution has the same initial data by the roll symmetry. Uniqueness gives back the four equations. The gap-center evaluation uses half its actual length, not either adjacent arc endpoint.

## One disk and the tests across the two copies

The material annulus is symmetric under $I(u,v)=(-u,-v)$ modulo $P$. If needed, take a slightly smaller smooth annulus with rounded junctions inside its chart, keeping both windows and all displacement labels, and choose each trimming together with its image by $I$. In fact the compact witnesses and the windows have positive clearance in the convex central region. The two boundary circles are exchanged since the remaining portions off the flaps have $v=W$ and $v=-W$. Fill just the upper boundary by a regular $C^2$ disk continuous through time in $C^2$, matching value and two derivatives in the common seam charts. On the second disk use a fixed copy of the first, applying $A$ to its world position and using $I$ on the seam. Consequently the second seam matches automatically and the second disk has the same induced metric as the first. An exact or relative tensor bound on one disk therefore transfers to both, as long as the target fits the annulus across the seam. The doubled material surface is a sphere.

Here are explicit checks reducing the remaining two-point tests to the first disk and the whole band. Write positions as $(h,w)$ using $H$ and $H^\perp$ and normals as $(n,z)$ in this splitting. Within the union of the band and the first disk check distinct positions of distinct material points, the initial diameter bound and, at all times, for both signs
$$
 |X'-X|^2\ \ge\ 2R\,|N\cdot(X'-X)|
$$
for ordered pairs including the seams. In addition for two points on the first disk including its boundary check
$$
 d_*^2=(h'-h)^2+|w'+w|^2>0,\qquad
 d_*^2\ge 2R\,|n(h'-h)-z\cdot(w'+w)|
$$
and at the initial time also $d_*<9.243$. Include identical labels here. Their partners are distinct on the opposite disk, and in particular this check forbids an extra disk point on the half-turn axis. For a smaller desired initial diameter replace both diameter tests by that smaller bound. These formulae use $R$ strictly above one tenth the resulting initial diameter for an open margin.

All other ordered pairs follow by applying $A$, which preserves the whole band. Compactness and regularity give an embedding by injectivity. The two-point inequalities imply reach at least $R$, since two distinct nearest points at a smaller distance would yield equality in the corresponding ball equation with that smaller distance, by normality and equality of squared distances. With strict diameter and reach margins, the two rigid windows supply noncongruence as above while retaining a common metric on their supports. If a numerical approximation is used, convergence at a frozen metric, fixed support parameters, physical construction parameters and full time interval still has to be proved or demonstrated according to the question. The four equations alone are a circuit condition and do not solve the one free disk.
