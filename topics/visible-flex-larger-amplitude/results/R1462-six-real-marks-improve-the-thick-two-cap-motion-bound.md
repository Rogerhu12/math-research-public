# R1462 — Six actual material marks improve the thick two-cap motion bound

**已证明。** On the complete R1452 closed family, the material displacement under arbitrary translations and orthogonal transformations is greater than $.3904079$. Since that same family's actual initial diameter is below $1.699$, its normalized material displacement is greater than $.2297$. This strengthens the material bound on the existing physical family. Its two disks and signed collars have their registered common metrics; the remaining annulus still does not have a common metric. No new full-metric conclusion follows here.

## An exact six-point registration lemma

Let $a,b>0$, let $z_A,z_B$ be real, and write
$$
 d=z_A-z_B,\qquad L=\sqrt{(a-b)^2+d^2}.
$$
Four labeled source points are
$$
 (\pm a,0,z_A),\qquad (0,\pm b,z_B).
$$
Their labeled targets are respectively
$$
 (\pm b,0,z_B),\qquad (0,\pm a,z_A).
$$
Two additional labeled points are fixed between source and target. They lie on the same vertical line and their separation is $H$. Suppose
$$
 ab\ge d^2/2,\qquad H\ge\sqrt2 L.
$$
Then the minimum, over all $O\in O(3)$ and translations $t$, of the largest of the six registration errors is exactly $L$.

To prove the lower bound, put $\bar z=(z_A+z_B)/2$ and absorb the effect of this common center into $t$. For the first four labels the mean squared error is
$$
 (a-b)^2+ab(2-O_{11}-O_{22})
       +\frac{d^2}{2}(1+O_{33})+|t|^2.                 \tag{1}
$$
The identity follows by averaging each antipodal pair and then the two pair centers. It does not optimize the translation or assume the fitted rigid motion respects the poles.

Set $z=O_{33}$. The upper left $2$ by $2$ block of an orthogonal matrix has singular values $1$ and $|z|$. Indeed its Gram matrix is $I_2-ww^\mathsf T$, where $|w|^2=1-z^2$. Therefore
$$
 O_{11}+O_{22}\le1+|z|.
$$
When $z\ge0$, (1) is at least
$$
 (a-b)^2+ab(1-z)+\frac{d^2}{2}(1+z)
 =L^2+(1-z)(ab-d^2/2)\ge L^2.
$$
At least one of the four errors is at least $L$.

When $z<0$, subtract the residual vectors of the two fixed pole labels. Their difference is $H(Oe_3-e_3)$. If every label had error at most $\varepsilon$, the triangle inequality would give
$$
 2\varepsilon\ge H\sqrt{2-2z},\qquad
 \varepsilon\ge H\sqrt{(1-z)/2}>H/\sqrt2\ge L.
$$
This covers both components of $O(3)$ and every translation. The identity registration has error exactly $L$ at each of the first four labels and zero at the two poles, proving the asserted exact minimax for this six-label set. For an entire material surface it supplies a lower bound; it does not assert a matching upper bound for every other material point.

## The actual R1452 labels

Use the retained northern disk of [R1452](R1452-two-active-polar-disks-on-one-thick-marked-sphere-family.md) in its original Cartesian material coordinates. Both opposite endpoints of each material axis at radius $R=401/1000$ lie in that disk, including its true boundary. Put
$$
 v=\sqrt{8/9},\qquad
 A=\sqrt{\frac{v+1/2}{v-1/2}},\qquad B=A^{-1},\qquad c=A+B.
$$
At the two endpoint times the northern shape parameter interchanges $A$ and $B$. From the exact polar map, its positive axis horizontal radius and height at parameter $j\in\{A,B\}$ are
$$
 r_j=2R\left(1-\frac{R^2}{3}-\frac{2j^2R^2}{3}\right),\qquad
 z_j=\frac4{3c}\left[1-(1+j^2)R^2\right]^{3/2}.        \tag{2}
$$
Thus the lemma's $a,b,z_A,z_B$ are the actual $r_A,r_B,z_A,z_B$ in the same ambient placement. The labels do not move from one material chart to another.

The sixth label is the existing south pole. The north pole is at height $4/(3c)$ at both endpoint times, since $c$ is unchanged. R1452 places its south pole at height $-.31$ for the whole movie:
$$
 G_z=-.31+\mu\left(\frac4{3c_S}-F_{S,z}\right),\qquad \mu=.45.
$$
At its material origin $F_{S,z}=4/(3c_S)$, so this pole is fixed even though the southern cap parameter changes. The six-point separation is consequently the actual
$$
 H_0=\frac4{3c}+.31.
$$
No extra rigid mark, auxiliary body, or assumed registration has been appended to the surface.

The pure directed 64-bit integer kernel [quarter_cap_two_poles_check.js](../scripts/quarter_cap_two_poles_check.js) encloses the radicals in (2). It proves $r_A r_B>(z_A-z_B)^2/2$ and even the stronger-than-needed pole condition with
$$
 H_*=\frac4{3c}+.36-.092 < H_0,\qquad H_*>\sqrt2 L.
$$
Its complete original scalar calculation returned
$$
 \frac{7201756105460436705}{18446744073709551616}
 \le L\le
 \frac{7201756105460436733}{18446744073709551616}.
$$
In particular $L>.3904079$, and $5L>1.952039$. The kernel uses directed division, products and integer square roots throughout. Its source SHA-256 is
**4129d99c30d04f9a22a0350ab645357ed896a18712c51de33d1473db3cf8517d**.
Cold command: `node quarter_cap_two_poles_check.js`. The original complete computation was done in V8; this registration uses that result and its full source, without replacing or rerunning an earlier budget.

The supremum of the registration error on the entire surface is at least the maximum on these six actual material labels, for each rigid motion. Taking the infimum preserves that inequality. With the same R1452 physical family and its proved diameter upper bound,
$$
 \delta_{\rm mat}\ge L>.3904079,\qquad
 \frac{\delta_{\rm mat}}{D_0}>
 \frac{.3904079}{1.699}>.2297.
$$
The earlier all-time reach bound $.170$ and positive image displacement remain those of R1452. The exact six-point minimax does not supply the outstanding annular common metric. A different fitted shoulder, pole placement or initial body must pay its own diameter, tube and metric bounds.

## A noncollinear-pole variant

For future actual placements, suppose the fixed pole separation vector is $V=H_z e_3+w$ with $w\perp e_3$. For $O_{33}<0$ the same subtraction and $|(O-I)w|\le2|w|$ give
$$
 \varepsilon\ge H_z\sqrt{(1-O_{33})/2}-|w|.
$$
Hence the identical six-point conclusion remains valid if
$H_z/\sqrt2-|w|\ge L$, along with $ab\ge d^2/2$. This is a lemma about specified point positions, not a certificate for a new closed family. The R1452 application above uses $w=0$ and its existing two genuine poles.
