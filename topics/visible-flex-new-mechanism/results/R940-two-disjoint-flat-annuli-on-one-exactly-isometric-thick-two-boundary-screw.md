# Two disjoint flat annuli on one exactly isometric thick two-boundary screw

**Proved.** There is a genus-one surface with two boundary components and one fixed metric carrying an exactly isometric family of $C^2$ embeddings continuous in $C^2$. The motion keeps the [two old endpoint witnesses](R940-the-central-material-curve-alone-certifies-both-motions-on-an-arbitrarily-narrow-open-screw-band.md), initial diameter $<8.655$ and the two opposite-center tests on its full material at radius $.87$. Two disjoint complete transverse annuli in this surface are intrinsically flat. Both meet the longitudinal strip on actual open rectangles. All widths are positive and fixed over the motion. In particular the metric error at these two joints is exactly zero. The construction leaves two free boundary curves and does not yet give the two thick filling disks.

Use the [flat geodesic meridian](R940-a-complete-flat-geodesic-meridian-on-the-thick-moving-screw.md) at $121\pi/48$ as the first return. At the second station
$$
 w_2=\pi/192
$$
the principal direction of the flat substitution varies substantially with pitch. Instead of trying to develop in a single direction all the way around, we use the screw direction for the flat crossing, then change direction in a genuinely planar part. This time the central material loop need not be a geodesic.

## The physical stadium

Write $R=.87$, $a=.88$, $l=.09$. At the old unmodified station let $P=X(w_2)$, $N=N(w_2)$, $T$ the unit screw direction, $V=N\times T$, and
$$
 D=\cos(81^\circ)T-\sin(81^\circ)V,\qquad E=N\times D,\qquad O=P-aN.
$$
In the plane spanned by $D,N$ about $O$ take the boundary of the radius $a$ neighborhood of the segment $[-l,l]D$. The normal is the outward planar normal. The top central segment is $P+[-l,l]D$. Its signed centers in the same frame are the two stadia about this same segment of radii $a\pm R$. The distance to the central segment is 1-Lipschitz. Equality at distance $2R$ for opposite centers forces both to project to the same point of the segment on the same ray, hence to come from the same material foot. This uses uniqueness of the nearest point of a closed convex set and positivity of both radii.

For the old center $C_\sigma=X(w)+\sigma R N(w)$ let $Z=C_\sigma-O$. Write
$$
 z=Z\cdot N,\qquad p=\sqrt{z^2+((|Z\cdot D|-l)_+)^2},
 \qquad b=a-\sigma R,\quad c=a+\sigma R.
$$
The exact squared minimum against the opposite stadium is
$$
                    (Z\cdot E)^2+(p-b)^2.
$$
Indeed $p$ is the planar distance to the segment. Following the segment projection ray gives equality in the Lipschitz lower bound. When $p=0$, the perpendicular direction in the plane gives equality.

## Removing the common zero and pricing the remote pairs

Use the [directed checker](../scripts/r940_a_second_flat_annular_return_with_an_oblique_stadium_on_the_revised_screw.js) once for each integer argument 0 through 9 with Node. It covers $-.245\le h\le1.557$. For $u=w-w_2$ put
$$
 U=(C_\sigma(w)-C_\sigma(w_2))/u,\qquad P_2=N\cdot U/u.
$$
As $N(w)\cdot C_\sigma'(w)=0$,
$$
 P_2=-\int_0^1\int_0^s N'(w_2+tu)\cdot C_\sigma'(w_2+su)\,dt\,ds.
$$
This identity uses both variables in the product, including on the negative side of the anchor. The implementation takes intervals $A_i,B_i$ for $N',C_\sigma'$ in successive cells. In cell units accumulate the vector $G_i=\sum_{j<i} A_j$ and twice the triangular integral $H_i$ starting at zero. Through fraction $t$ of cell $i$ the numerator for $P_2$ is enclosed by
$$
 H_i-2t G_i\cdot B_i-t^2 A_i\cdot B_i
$$
and the denominator is $2(i+t)^2$. Update at $t=1$. Divide corresponding degree-two Bernstein coefficients and take their hull for $i>0$, and use $-A_0\cdot B_0/2$ for $i=0$. The average $U$ uses the linear version. The derivative boxes use the [signed double-root Taylor jet](R940-two-disjoint-complete-meridians-divide-the-moving-thick-screw-into-two-disk-filling-problems.md#an-interval-jet-at-the-meridian-near-a-moving-double-root). In the local cylindrical basis the angular speed is
$$
 \omega\left(L'-\frac{h N_r\sqrt{K_m}}{j\sqrt{j^2-h^2}}\right).
$$
This follows from the radius and primitive height in the physical screw equations. Integrating from the true second station locates the signed normal jets in one frame. The program uses the complete $4\pi$-periodic lift across zero.

Now $z=c+u^2P_2$ and $p^2=z^2+u^2 A^2$ with $A=(|D\cdot U|-l/|u|)_+$. On the first cell the algorithm checks whether $A=0$ throughout, or uses the trivial interval from zero to the maximum of $|D\cdot U|$. Where $p+z>0$ the exact squared residual after dividing out $u^2$ equals
$$
 (E\cdot U)^2+(p+c-2b)\left(P_2+\frac{A^2}{p+z}\right).
$$
On any cell avoiding zero one can also divide the elementary squared residual by $u^2$ directly. All cells adjacent to the anchor pass the normalized test.

The remote test takes $p$ directly. For $p>0$ the squared distance is differentiable even on $|Z\cdot D|=l$. Its half derivative uses the signed soft threshold $\operatorname{sgn}(Z\cdot D)(|Z\cdot D|-l)_+$ in the $D$ term. The program accepts a positive direct gap, exclusion of a periodic stationary minimum by a strict derivative sign, or the positive midpoint gap less the cell width times an upper bound for the absolute half derivative. The old curve is periodic, so any off-anchor nonpositive minimum after the local test would be detected.

The 322 pitch visits gave 253 positive leaves, none unresolved. Here are the actual coverage counts.

| Part | Pitch times 1000 | Visits | Leaves |
|---:|:---|---:|---:|
| 0 | -245 to -185 | 15 | 15 |
| 1 | -185 to 0 | 15 | 15 |
| 2 | 0 to 420 | 20 | 20 |
| 3 | 420 to 850 | 16 | 16 |
| 4 | 850 to 1150 | 15 | 15 |
| 5 | 1150 to 1320 | 14 | 14 |
| 6 | 1320 to 1440 | 24 | 21 |
| 7 | 1440 to 1510 | 64 | 44 |
| 8 | 1510 to 1540 | 58 | 44 |
| 9 | 1540 to 1557 | 81 | 49 |

The near lower bounds are $4.2437,.3125$ for old plus and minus respectively. The direct and midpoint remote tests have lower squared gaps $>.2838,>.00000382$ in the same order. The latter bounds concern the tests that explicitly compare distances. A cell eliminated by stationarity need not have a reported lower value. The nonzero principal curvature in the new flat window at the second anchor lies in $(-.970,-.0056)$. All the diagonal direction determinants below exceed $.04235$, and the cross coefficient exceeds $.18530$.

## Two disjoint warp substitutions and a change of direction

Use the same construction of an exactly affine warp in the intrinsic arc variable $\rho$ as in the [first flat crossing](R940-a-complete-flat-geodesic-meridian-on-the-thick-moving-screw.md#an-exact-flat-crossing). The four small windows around the two stations and their $2\pi$ translates are disjoint. All coefficients except $j$ are retained in $d\rho^2+j^2(d s+dL)^2$. At the second station $q=-\omega\sqrt{j^2-h^2}N_r/j^2$ never vanishes. The shape convention is $S=-dN$. The new flat limiting form is
$$
 S_f=\begin{pmatrix}q&m\\m&m^2/q\end{pmatrix},\qquad m=h\omega/j^2.
$$
The original form $S_o$ replaces $m^2/q$ with $(K_G+m^2)/q$. At the translated station the two diagonals change sign, so the focal bound is unchanged. The cutoff and first-jet estimates from the first flat crossing apply. The common screw metric, periodic closure and uniform convergence of positions and normals hold with all four substitutions.

Let $W=T$. In the developed plane around the second station use the line along $W$ for the crossing of the old strip. The ruling label, measured by arclength along the same line through the anchor, has derivative one on this line. The old material curve crosses the line transversely since its $V$ component is nonzero. Use the [ruling rotation](R940-four-exact-planar-outlets-and-twenty-four-terminal-rigid-controls-on-the-thick-revised-screw.md#developing-and-flattening-the-four-tongues) on both sides, with the curvature multiplier one through ruling labels of absolute value $\nu^2$ and zero from $\nu$ on, smoothly interpolated by a fixed cutoff of $\log(|t|/\nu^2)/\log(1/\nu)$. Choose both strip widths $o(\nu^2)$, so the physical overlap is unchanged. Let $s_0$ be a second length with $\nu=o(s_0)$ and $s_0=o(\delta^2)$, where $\delta^2$ is the radius of the affine warp window. Continue straight along $\pm W$ to $s_0$, then turn into $\pm D$ in the respective flat planes. Round the turns in small planar sectors of radius $o(s_0)$, further reducing strip width. The material centers of the two outgoing paths have developed positions of the form
$$
                      \pm (x W+yD),\qquad x,y\ge0,
$$
and continue along $\pm D$ to the straight central segment of the stadium template. One may take the planar center path smooth, with nonnegative velocity components in the two spanning directions throughout the turn. This path and both planar coordinate identifications are fixed on the material, including the translation offsets from the short $W$ parts.

Make a smooth convex arclength template for the stadium. Its curvature before smoothing is zero on the two straight segments and $1/a$ on the circular arcs. Convolution on the period with a positive smooth compactly supported kernel preserves the half-period symmetry and integral of turning on each half. Keep most of the two straight segments and introduce further arbitrarily short straight intervals on circular parts by smooth cutoffs. Restore the lost turn away from these intervals preserving the half-period symmetry. This gives a closed convex template with maximum curvature below $1/.875$, converging uniformly in first jet. Include six bending zones on the additional intervals. The [endpoint differential](R940-a-complete-flat-geodesic-meridian-on-the-thick-moving-screw.md#closing-the-two-planar-ends-exactly) is invertible by choosing both triples within a single semicircle and computing moments about its own center. The opposite additional intervals needed for half-period symmetry may be inactive.

Keep the open ends of the template in its top straight segment, one on each side of the anchor. The new outgoing planes carry their own straight segments with the same fixed Euclidean end charts. With the positive frame fitted, the negative frame and position differ by $O(s_0+\nu)$ from the target. Indeed the only additional translations are from the two short $W$ pieces and the steering changes the frame by $O(\nu)$. For fixed template and sufficiently small crossing scales the six controls therefore fit both ends exactly. The corrections can be made arbitrarily small in $C^2$, continuously in pitch. The resulting annulus is flat throughout, with a single fixed metric even on the turning sectors. The use of different center paths in this annulus and in the first one does not require their translational periods to agree.

## Uniform mixed estimates through the two planar turns

Write $e$ for the old centerline unit tangent at the second station. For a symmetric form $S$ let $A_S=1-R^2|Se|^2$ and $u_\pm=e\pm RSe$. Against a flat comparison point with tangent displacement $z$, the limiting opposite-center residual is
$$
         A_S r^2-2r\,u_\pm\cdot z+|z|^2
$$
for old tangential displacement $r e$. The script checks $A_S-(u_\pm\cdot D)^2>0$ for both $S_o,S_f$. At $S_f$ it also checks
$$
 A_{S_f}-(u_\pm\cdot W)^2>0,\qquad
 A_{S_f}(W\cdot D)-(u_\pm\cdot W)(u_\pm\cdot D)>0.
$$
Consequently the test is strictly positive at every nonzero pair of displacements with $z$ in either of the two indicated closed sectors, by expanding the determinant in $x,y$. This is why the turn is possible on both sides of a crossing at a fixed material angle.

To see the full limiting argument, take a hypothetical sequence of failed pairs converging to the joint and scale lengths by the larger $\sigma$ of the old centerline displacement and new arclength from the crossing. At $\sigma=o(\nu^2)$ the common complete chart applies to both. Otherwise, after extraction, transverse widths are $o(\sigma)$. At scales $O(\nu)$, the new displacement is along $W$, the old form tends to $S_f$, and the new scaled normal and height are governed by a common multiple $\lambda S_f$ for $0\le\lambda\le1$. In fact at every fixed nonzero fraction of the new displacement the cutoff has the same limit as at the endpoint because the logarithmic transition derivative tends to zero in log scale. The first two moments of the bounded second form thus have that same multiplier. Displacements negligible at the chosen scale contribute zero in both orders. The two residuals are concave in $\lambda$. At zero they pass by the $W$ test, at one they equal
$$
            |r e-z|^2-R^2|S_f(r e-z)|^2,
$$
strictly positive by transversality and the focal margin.

At larger scales with $\nu=o(\sigma)$ the steering errors in normal and height are $O(\nu)$ and $O(\nu\sigma)$. Through the planar turns the old limiting form is $S_f$ since $s_0=o(\delta^2)$, so both sector tests apply. At scales much larger than $s_0$ the normalized new displacement is along $D$. The old log cutoff gives a limiting form between $S_f$ and $S_o$ with the same first and second moment argument. Concavity now uses the two $D$ tests. The stadium has a fixed straight segment at the crossing, so no further curvature transition is encountered on vanishing scales.

For pairs on the new strip itself converging to the joint, if both are on the incoming $W$ parts the single complete steered extension applies. It extends on a disk of radius a large constant times $s_0$ inside the affine window. For two points after steering on the same side the actual implementation is a common plane near the turn. For a point in the steering region and a point past a turn, or for two opposite sides with at least one beyond a turn, tangential separation is bounded below by a fixed fraction of the larger distance to the crossing since $W\cdot D>0$. Then $\nu=o(s_0)$ makes the normal and height errors negligible. Changes at the fixed widths $o(\nu^2)$ do not affect these arguments by the curvature bound. Other same-sheet near pairs use the uniform smooth extended charts and strict focal margin. In particular the rounding of the stadium uses bounded curvature even though derivatives of that curvature need not be uniformly bounded. The isometric cylinder charts extend on a fixed small longitudinal and transverse neighborhood there. The active zones can be made arbitrarily close in $C^2$ at each fixed template before taking the next smaller template widths.

## Two returns at once

For the initial comparison to old inward centers on the remote cells the script bounds $|C_--O|+a-R+l$ by $5.818$. In the near tests $|w-w_2|<.50$. There $|X_w|<4.6$ directly from the trigonometric inputs ($j<3.25$, $|L'|<1.23$, $\sqrt{K_m}<2.04$). Thus
$$
 |C_--O|+a-R+l\le .50(4.6)(1+.87/.92)+2(a-R)+l<4.60 .
$$
Use the [two old centers](R940-two-disjoint-complete-meridians-divide-the-moving-thick-screw-into-two-disk-filling-problems.md#two-actual-disks-and-the-remaining-thickness-requirement) of circles of radius $.90$ at $121\pi/48$ and $\pi/48$. Their separation is $>4.80050$ throughout and $<4.947$ initially. The second center moves by at most $.05(4.6)(1+.90/.92)+.02<.476$ on changing to the new station and radius. The two orders of opposite-center offsets from the two origins cost at most
$$
 \max\{.90+R+a-R+l,\ .90-R+a+R+l\}=1.87 .
$$
This leaves separation above $2R$ throughout. The initial inward pairs between the two annuli cost at most $4.947+.476+.03+.10<5.56$. The first annulus already passed its old comparisons. All strict margins persist under the two localized warp changes, template smoothing, endpoint fitting and a sufficiently small uniform positive width. The resulting initial surface diameter is below $8.655$. Both complete old longitudinal comparisons and both endpoint material bounds persist by their strict margins. A positive-width analytic piece of the original screw survives, so the [pitch packing test](R940-an-area-packing-rule-for-unmarked-motion-with-arbitrarily-thin-screw-data.md) still applies to a future closed completion.

Topologically start with the longitudinal annulus and add two untwisted transverse handles across opposite sides at two disjoint stations. The first gives a once-punctured torus. The second attaches twice to its single boundary, giving genus one and two boundary components. Upon cutting the longitudinal loop at the two transverse loops, the two open longitudinal parts each retain the two sides of one disk problem. The construction has not supplied a common metric with the required rolling thickness on these two disks.

## Two actual disjoint compressing disks

Both annular core curves may be taken $C^2$, using a rounded center path in the planar turns. Each bounds a disk on the inward side, and the disks can be taken disjoint. Here are details for the oblique entrance at the stadium.

Project a core orthogonally to its reference plane. Away from the shrinking crossings the position, oriented unit tangent and outward normal converge uniformly to those of the planar convex model. In the second crossing the projected positive tangent on the straight $W$ part approaches $(W\cdot D)D$, with $W\cdot D=\cos(81^\circ)>0$. Throughout a rounded planar turn the unit velocity is a normalized nonnegative combination of $W,D$ on positive traversal, so its projection has $D$ component at least $\cos(81^\circ)-o(1)$, and $N$ component $o(1)$. The first crossing uses $D$ itself in its own reference frame. Thus each projected curve has nonvanishing derivative, with direction close to the model's oriented tangent. The polar angle about the model origin varies strictly monotonically, since the supporting tangent lines of either model stay a positive distance from that origin. Its winding has magnitude one by uniform positional convergence under the correspondence along the model and across the shrinking intervals. Hence the boundary is a graph over a star-shaped planar curve. Its height tends uniformly to zero. Its angular derivative is uniformly bounded, including in the two oblique turns, though it need not tend to zero.

Extend the boundary height onto the planar domain by multiplying it by a smooth radial cutoff zero through radius $.2$ and one from $.5$ on. This gives an embedded disk. The extension even to the whole plane has one uniform Lipschitz bound $M$ by the angular estimate. At a planar interior point take a nearest projected boundary point at distance $r$. The displacement from this boundary point is precisely $r$ times the inward planar normal. The true surface normal there approaches the outward planar normal uniformly, including at the oblique turn. Thus the three-dimensional displacement $\Delta$ from the corresponding true foot to the point of the disk has
$$
 |\Delta|\le (1+M)r,\qquad \Delta\cdot N_{\rm true}\le -(1-o(1)(1+M))r .
$$
For all sufficiently small $r>0$ this puts the interior disk point in the inward open ball of radius $R$. At positive distances from the boundary this holds by the strict coverage of each model interior by its own boundary's inward balls and compactness. Indeed for the stadium, at planar distance $d<a$ to its axis segment, the distance to the inward center locus is $|d-(a-R)|<R$, also for $d=0$. For the circle the same calculation uses a point segment. The ordinary ball tests therefore exclude the entire material surface from either disk interior. The two disks are inside balls of radii $a+l+o(1)$ and $.90+o(1)$ about the respective origins, which are separated by more than $4.32$ for small choices. These disks have transverse boundaries on the annuli. Their constructions vary continuously with pitch and may be parametrized on fixed disks by a radial interpolation making the parametrization linear near the origin. They give compression across the two annuli, not a metric filling along the two free edges.
