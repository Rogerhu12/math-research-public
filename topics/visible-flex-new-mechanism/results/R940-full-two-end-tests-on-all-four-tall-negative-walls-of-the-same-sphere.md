# Full two-end tests on all four tall negative walls of the same sphere

**Proved.** Include the four tall rectangles of [the negative-wall construction](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md) in the marked set. All the two-end projection tests hold with zero loss on the smooth carriers, including paths leaving the common metric regions and returning. In particular they apply to every pair in the more than 22 units of strictly negative material, with the actual spatial positions and normals. The rest of the low band and the full middle cylinder are included at the same time.

The closed surfaces retain $D_0<9.990$, reach above 1, $\delta_{\rm mat}>3.384$, $\delta_{\rm E}>1.397$, the two independent arm clocks, the four independent lead controls and the three integral conditions of the linked proof. The raised terminal sectors remain released. This step does not assert that the remaining four disks have one common metric.

## 1. Added labels

Use the [middle-cylinder calculation](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md) and its notation
$$
 \begin{gathered}
 B=2.005,\ b=1.002,\ P=1.444,\ L=2.946,\ F=2.01,\ G=1.26,\
 H=1.9817,\ h=.05,\ a=.24,\\
 S=P+BF+L,\quad R=B+b,\quad r=B-b,\quad Q=\pi b,\quad
 T=S+bF,\quad M_i=S-bF,\quad H_0=H-h,\quad U=2H_0+Q .
 \end{gathered}
$$
Subtract height $h$ and first work on the right upper disk of the ideal body. In addition to the cut and rim labels $M(d),O(m),I(n),C(u)$ mark
$$
 \begin{array}{ll}
        S_o(x,y)=(x,-b,y), &\text{transverse coordinate }d=y,\\
        S_i(x,y)=(x,b,y),  &\text{transverse coordinate }d=U-y ,
 \end{array}
 \qquad a\le x\le P,\quad 0\le y\le E=1.92 .
$$
Both have normal line in the second coordinate. These points are stationary in the ideal comparison. For the actual smooth negative walls use outer or inner arclength $x$ along the respective lead and the material parameter $v=h+y$ as in the negative-wall proof. Include the reflections in height and the other arm.

For every initial path of length $l$ between marked points the test at every target pose is
$$
 |e\cdot(X_2-X_1)|\le
 \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds,\qquad
                 \phi_j=\arcsin|e\cdot N_j|                          \tag{1}
$$
for each unit direction $e$, with $X_j,N_j$ the actual positions and unit normals. We again use the two sufficient comparisons of the middle-cylinder proof. The curve comparison joins positions and normal lines in the given time at speed at most one with a perpendicular normal line of angular speed at most one. The full price comparison requires
$$
 {\cal P}=\sup_{|e|=1}\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}
        \le l,\qquad \lambda(s)=s-\sin s .                           \tag{2}
$$
Here we use the full price only with a strict gap. For a new mark paired with a rim label this price is even and convex as a function of $y$, since both normal lines are horizontal. Hence its maximum over the allowed heights is at $E$.

## 2. Product routes

The initial side is a product up to longitudinal station $P$, a bend of angle $F$ with transverse radius
$$
     \rho(d)=B+b\cos(\min(\pi,(d-H_0)_+/b)),
$$
then a product straight of length $L$ ending at the far meridian $V$. Write $Z(c,j)=\sqrt{c^2+j^2}$. From a new mark to another new mark or a middle-cut point the side pays the Euclidean product distance in the two parameters $x,d$ by longitudinal clamping. A detour through $V$ pays at least $2(M_i-P)>Z(P-a,U)$. A straight parameter segment on the **true central cylinder** therefore gives a curve comparison, using the ideal product. This also covers both walls up to $P$.

For other rim points let the perimeter spacing from the longitude of a new mark to the rim point, along the same arm, be $c$. A price $Z(c,y)$ suffices by a straight segment in target perimeter arclength and height, with the normal taken from the perimeter. The curvature of that perimeter is at most $\max(1/b,1/r)<1$.

First use paths wholly on the side. The inner product projection pays $Z(n-x,y)$ from $S_i$ to $I(n)$. From $S_o$ to $I(n)$ the product projection pays $Z(n-x,U-y)$, and the separate full-price check below applies for $n\ge P$.

For the outer label $O(m)$, $m\ge P$, take the selected turn traversal of Section 2 of the middle-cylinder calculation, with transverse maximum $q$. A final vertical return to 0 in transverse coordinates is included in a partial turn. From $S_o$ the product price holds when $q\le H_0$ by projection onto the outer length and transverse coordinates. In fact it also holds for $w=m-P\le2.80$ and $q\ge H_0$. A lower bound in the latter range is
$$
        Z(P-x+w\rho(q)/R,2q-y).
$$
The gain in transverse squared length compared with $Z(m-x,y)$ is $4q(q-y)\ge 4(q-H_0)^2$. The longitudinal squared loss is at most
$$
     \frac{2(P-a+w)w}{R}(R-\rho(q))
       \le\frac{(P-a+w)w}{bR}(q-H_0)^2<4(q-H_0)^2
$$
when $q>H_0$, and zero at $q=H_0$. The remaining outer routes are in the turn verification below.

## 3. Routes through the terminal cap

We use the same cap reduction as in Section 3 of the middle-cylinder proof. The two halves of $V$ have transverse coordinates $j,U-j$ for $V_o(j),V_i(j)$, $0\le j\le U/2$. Between two side points the only extra alternative to a side path is a transfer between opposite halves costing at least $Q$. To the cap label $C(u)$, $0\le u\le Q$, one last cap leg is sufficient. Its angular length parameter is $w=u$ from the outer half or $w=Q-u$ from the inner. On the cylinder $j\le H_0$ this leg pays $Z(w,j)$. For $j\ge H_0$ it pays at least
$$
                     \max(j,\min(Z(w,H_0),U/2)).                    \tag{3}
$$

### Same-wall cap approach

From $S_i$ through $V_i$ the side pays $Z(c,j-y)$ for $c=M_i-x$. From $S_o$ through $V_o$ it pays the same bound with $c=T-x$ whenever $q\le H_0$. The cylinder case gives $Z(c+w,y)$ by the triangle inequality. For (3) it suffices to check
$$
             c+\min(Z(w,H_0),U/2)\ge Z(c+w,y).
$$
The branch $Z(w,H_0)$ is enough by the triangle inequality and $H_0\ge y$. On the other branch the worst case is $w=Q$, $c=M_i-P$, $y=E$ since $Z(c+Q,E)-c$ is nonincreasing. There the inequality has gap greater than $.13$. Thus a perimeter product comparison works throughout these cases.

### Opposite-edge transfers between side points

The side from $S_i$ to $V$ costs at least $M_i-x$, and the side from $S_o$ to $V$ costs at least $M_i-x+.98$. For the latter use the argument of (5) in the middle-cylinder proof with $P-x$ as the first straight length. Indeed if $q\le4$ the gain is at least $(\rho(4)-r)F>1.05$. If $q>4$ the gain is at least
$$
             .58(4-E)-(1-\sqrt{1-.58^2})(P-a)>.98 .
$$
Call the gain used $J_i=0,J_o=.98$.

For transfers to the inner wall the side beyond the transfer pays $M_i-n$. To the outer wall with $m\ge1.83$ it pays $T-m$ by the terminal loss estimate in Section 4 of [the central assignment proof](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md). It therefore suffices to check at $I(M_i)$ and $O(T)$ that
$$
 \sup_e \big(e\cdot(X_{\rm end}-S_\sigma(x,y))+
                       \lambda(\phi_{S_\sigma})\big)+\pi/2-1
                  \ <\ M_i-x+J_\sigma+Q .                          \tag{4}
$$
The largest possible rim charge is already included, and the remaining side length handles the changed rim position by perimeter arclength. For (4) use just $x=P$ and $y=E$. Indeed decreasing $x$ increases the right side by exactly the change of $x$ and the left side by at most that change. For $m<1.83$ the total charge is bounded by $1.83-a+2b+E+\pi-2<M_i-P+Q$.

## 4. Direct and turn checks

Use the [verification program](../scripts/r940_test_all_initial_paths_from_the_four_tall_leads_of_the_negative_wall_sphere.js). The first test compares $Z(n-x,U-E)$ from $S_o$ to $I(n)$ with (2). Use 128 intervals in $n\in[P,M_i]$ and 32 in $x\in[a,P]$. Rounding to centers costs at most three half-widths in $n$ and two in $x$, since the initial cost is 1-Lipschitz per variable and only $n$ changes a normal line. The next four tests are (4), first for $o$ then $i$, each to $O(T)$ then $I(M_i)$.

The turn cases use perimeter labels $m$ for $O(m)$, $T+u$ for $C(u)$. The table specifies the turn $\omega$, final straight length $f$, terminal transverse value $z$ and extra lower cost $B_0$.

| Type | Perimeter label | $\omega$ | $f$ | $z$ | $B_0$ |
|---|---|---:|---:|---:|---:|
| 0 | $P\le m\le P+RF$ | $(m-P)/R$ | $0$ | $0$ | $0$ |
| 1 | $P+RF\le m\le T+Q$ | $F$ | $m-P-RF$ | $0$ | $0$ |
| 2 | $T+u$ | $F$ | $L$ | $H_0$ | $H_0$ |
| 3 | $T+u$ | $F$ | $L+Q-u$ | $U$ | $0$ |
| 4 | $T+u$ | $F$ | $L$ | $[U/2,U-H_0]$ | $\min(Z(Q-u,H_0),U/2)$ |

Use types 0–2 from $S_o$ with $q\ge H_0$, omitting $m-P<2.80$ in type 0 only where covered by the analytic argument. Repeat these three from $S_i$ for all $q$ and the entire indicated ranges. Then use types 3–4 from $S_o$ for all $q$. Type 1 includes an approach via the outer cylinder. The last straight and the leg costing $Z(u,j)$ combine by the triangle inequality to give longitudinal length $L+u$ ending at transverse value zero. Type 3 does the same from the other half. For type 2 spend $j-H_0$ of (3) to bring the terminal contact to transverse value $H_0$, retaining $H_0$ separately. Type 4 uses the other branch of (3) with all terminal transverse values on the inner half above the cylinder.

For the first straight put $p=P-x$ and let $d$ range over $[0,E]$ from $S_o$ or $[U-E,U]$ from $S_i$. With $q_-\le q\le q_+$ the two lower bounds before adding $B_0$ are
$$
 \begin{split}
 &Z\big(p+f+\omega\rho(q_+),\max(|d-z|,2q_- -d-z)\big),\\
 &\alpha\omega+\mathcal L(p,d)+\mathcal L(f,z)-2G_\alpha(q_-).
 \end{split}
$$
Use Section 4 of the middle-cylinder proof with $0\le\alpha\le\rho(q_+)$, $G_\alpha(v)$ the integral from $v$ to $q_+$ of $\sqrt{1-\alpha^2/\rho^2}$, and $\mathcal L(c,j)$ the minimum of $Z(c,s-j)+G_\alpha(s)$ over $0\le s\le q_+$. Use least straight lengths and angles, independently minimizing the transverse bounds on the given intervals. The zero terminal leg in type 0 contributes exactly $G_\alpha(0)$. The transverse grid size is 2048.

For the price calculation use the nine splits, arctangent computation, 24 clock intervals with extra knots at changes of pieces and the interpolation allowance $64(\Delta t)^2/8$ of that proof. The added lead coordinate changes the displacement at speed one, keeping both normals fixed. The same clock allowance is valid since the old displacement bound on the inner turn still holds, using $x\in[a,P]$. In each box enlarge the price at central labels and height $E$ by twice the perimeter half-width and once the lead half-width.

Run the program with no arguments. The V8 output is

~~~text
{"checks":[142155,89354,1648314,611346,2492454],"tests":[[22873,18405,10751,3000],[4077,3562,853,3268],[529,461,169,3478],[681,596,157,3246],[4297,3760,741,3028],[153,134,61,12163],[1753,1534,309,3328],[433,379,197,5336]],"profiles":419,"packets":594}
~~~

SHA-256 with LF is `f9f696cfa9acbb58330abc573f0c910e765e23337c90a31225396e16a8388c36`. The direct checks give lower margins. The eight turn rows in the order above count visits, certified leaves, clock-price centers and minimum retained margin. Margins are multiplied by $10^6$ and rounded down. The last two counts are for stored perimeter profiles and turn primitives. Apply the binary64 bounds of Section 5 of the middle-cylinder proof. At $p=0$ a searched leg norm is either exactly zero or at least the transverse grid step. Positive first straight lengths are at least $(P-a)/2048>.00058$. Thus the checked squared-root residual and input errors still cost less than $4\cdot10^{-10}$ on each searched norm. The earlier $.0012$ allowance on primitive and leg bounds and $10^{-4}$ on price and compact tests suffice. Every certified gap remains positive.

## 5. From ideal equality to the exact smooth test

Within one upper disk the old cut and rim alternatives are unchanged, and the new alternatives are either curve comparisons or strict full prices. The latter all have length above $\pi/2$. In the turn tests this follows by reaching $q\ge H_0$ before ending at 0, by the extra cost $H_0$, by a full turn and straight, or by the transverse change from the inner wall to the outer. The direct costs have the same property. The decomposition and transport argument of the middle-cylinder proof applies at all hard contacts. Therefore (1) holds on the ideal input. Every endpoint or junction on the new rectangles uses its true position.

For equality use Section 4 of the [sector proof](R940-two-terminal-sectors-through-both-shoulders-and-exact-projection-bounds-on-smooth-spheres.md) with the raised terminal labels removed. The old-label paths at equality stay in the hard band, the middle cylinder and the central straight triangles. In the new comparisons all strict-price cases exclude equality and all curve comparisons have angular speed strictly below one. Hence equality again forces each comparison curve to be straight with no excess time.

A perimeter product route from an added label to a point beyond the central straight necessarily includes some of the bend. In particular even the routes to a migrated cap label traverse the bend, since the inner and outer starting coordinate is at most $P$. They cannot be equality cases. For pairs in the central product, a straight comparison segment has either constant transverse parameter or a transverse interval in a single vertical part of the profile. The ambient initial chord already equals the product distance in these cases, so the original path is this same straight segment. Thus the only additional regions needed for equality are the lead rectangles and the triangles joining their high edges to the old middle cut. In terms of the ideal lead coordinate $x\in[a,P]$, every such point satisfies
$$
                |y_{\rm world}|\le
                 H-(H-1.97)\frac{x-a}{P-a} .                        \tag{5}
$$

For this step adjust the cutoff margins in Section 4 of the negative-wall construction. Keep the vertical reference product through $|v|\le H-.000005$, by decreasing the shoulder smoothing width first. Use the tall substitution through $|v|\le H-.000020$, tapering back before $|v|=H-.000010$. The balanced systems there were solved through width parameter $V=2$, and the changes in two derivatives can be taken arbitrarily small for any fixed cutoffs. Formula (5) at $x\ge.244$ has height at most $H-.000038$, while the straight central part is unchanged up to $.245$. This gives uniform open neighborhoods with one common metric containing every possible equality path, including endpoints at the upper corners. The longitudinal cutoff at 1.46 is beyond $P$. The corrections of area and the two remaining integrals avoid these neighborhoods.

To finish, take the smoothings tending to the ideal reference and the parameter changes sufficiently small in the order given in the negative-wall proof. A sequence of violations would have bounded initial lengths by (1) and the uniform position bound. A subsequence would limit to an ideal equality path by lower semicontinuity of length. Its approximating paths must then lie in the indicated genuine common neighborhoods. On them the target path has its initial length and normal angular speed per unit length below one by strict reach. This proves (1) there directly. One can make the comparison before final area registration, which fixes the new labels. This contradiction establishes the simultaneous exact test for a single smooth choice and all its clocks. It does not give the common metric on the interiors of the remaining four disks.
