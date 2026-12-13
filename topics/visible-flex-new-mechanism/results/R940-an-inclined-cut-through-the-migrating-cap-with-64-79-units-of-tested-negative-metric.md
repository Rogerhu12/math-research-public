# An inclined cut through the migrating cap with 64.79 units of tested negative metric

**Proved.** Start from the [complete inner walls](R940-both-complete-inner-walls-with-over-60-units-of-negative-metric-and-full-spatial-tests.md). On each arm include in the tests the **whole angular interval leaving the cap**, with a height decreasing linearly from $1.97$ to $1.2185$ and its reflection below. Together with the previous labels this gives over $64.79$ units of strictly negative common metric passing all two-end spatial tests. The smooth carriers still have
$$
           D_0<9.990,\quad \inf \operatorname{reach}>1,\quad
           \delta_{\rm mat}>3.384,\quad \delta_{\rm E}>1.397
$$
and the same three integral conditions and six independent controls. The four free disks have yet to be given a common metric.

There is a reason to reduce the height. Three high labels in the **auxiliary** rectangular extension in the linked construction force error above 4900 ppm given the initial metric, even with free placement of the rest. The new inclined domain passes the whole corresponding family of midpoint tests on the cap, including oblique lines. We leave the labels above the incline free for a future completion. The result concerns these prescribed data. Small changes to the entire old carrier which keep the excluded three positions close still face the obstruction.

## 1. Labels and an obstruction from the nearby spherical part

Use the dimensions, metric convention, labels and comparisons (1)–(3) of the complete inner walls. On the upper right disk new marks have the initial cap coordinates
$$
 C(Q-x,y),\qquad
     0\le x\le \Delta=b(F-G)=.7515,\qquad 0\le y\le E-x,\qquad E=1.92 .
                                                                    \tag{1}
$$
Here $x$ is cap arclength measured from the inner end, $y$ is height above $h=.05$ and $Q=\pi b$. The inner longitudinal coordinate continued beyond $V_i$ is $M_i+x$. At clock $t$ the inner straight reaches $M_i+b(F-t)$. Thus at $G$ the whole new interval is on the inner straight, with the two coordinates $x,y$ orthonormal there. Include the same labels in the lower disk and in both reflected disks of the other arm. As before we prove the estimates first at ideal data and then give genuine smooth realizations.

Consider for a moment the **rectangular** choice at $y=E$. Take the three labels $A_-,A_0,A_+$ at $x=0,.375,.75$ there. Their height deficit to the spherical join is $j=H_0-E=.0117$, with $H_0=1.9317$. Take a fourth material point $W$ on the initial hemisphere at the longitude of $A_0$ and meridian arclength $v=.474$ above its equator. The intrinsic distance from $A_0$ is $j+v=.4857$. To either end label it is less than
$$
 l=.60502,\qquad
 Z(.0117,.009)+ b\arccos(\cos(.474/b)\cos(.366/b))<l,              \tag{2}
$$
where $Z(p,q)=\sqrt{p^2+q^2}$. Use a diagonal cylinder segment to the equator and then the shorter great-circle arc. Distances between cap labels can be taken on the cap. Indeed reflect lower excursions into the upper half, then clip up to height $h$ in the vertical product. A trip across the middle would cost at least $2(M_i-a)$ with $a=.24$, and any remaining side excursion between contacts with $V$ pays their transverse meridian distance. This proves the distance assertion by the radial lower bound on the cap. The same reduction will be used below.

Suppose the error of both induced metrics relative to one metric is at most $\epsilon=.0049$ in squared norms. Write $\gamma=\sqrt{(1+\epsilon)/(1-\epsilon)}$. At $G$ the end labels are separated by $.75$ with midpoint $A_0$. With reach at least $r_0=.9989$, the [intrinsic lower-chord inequality](R940-a-fourth-material-point-rules-out-the-raised-sector-data-even-at-55000-ppm.md) and the Euclidean midpoint identity give
$$
 \gamma^2 l^2 \ \ge\
 \tfrac12(|W-A_-|^2+|W-A_+|^2)
 = |W-A_0|^2+.375^2
 \ \ge\ 4r_0^2\sin^2\big(.4857/(2r_0\gamma)\big)+.375^2 .
$$
The right-hand square root exceeds $\gamma l$ by over $.000043$. Section 5 gives the computation. The reach threshold is below the required tenth of the initial diameter by the actual support pair used in the linked obstruction. The inequalities are strict, so the exclusion persists for all sufficiently small changes in the initial metric and in the three final positions, by replacing the midpoint with the actual midpoint and subtracting its distance to $A_0$ in the lower bound.

## 2. The whole midpoint test on the inclined domain

On (1) take **any** two end labels $(x\pm s,y\pm w)$ and their midpoint $(x,y)$. Put $j=H_0-y$. Take $W$ on the initial hemisphere at this middle longitude and any $0\le v\le Q/2$ above the join. The corresponding necessary squared inequality at zero error is
$$
 \frac{d_0(W,A_-)^2+d_0(W,A_+)^2}{2}
 \ \ge\ s^2+w^2+4r_0^2\sin^2\big(\min(\pi/2,(j+v)/(2r_0))\big).    \tag{3}
$$
Indeed the target positions are collinear with the given midpoint, and $d_0(W,A_0)=j+v$. We claim (3) holds with a uniform strict gap.

A spherical leg from the equator to latitude $v/b$ with longitudinal separation $z/b\le\pi/2$ costs at least
$$
                       \sqrt{v^2+z^2\cos(v/b)} .
$$
To see this put $\ell=\arccos(\cos(v/b)\cos(z/b))$. As a function of $\zeta=z/b$, $\ell^2$ has derivative $2\ell\cos(v/b)\sin\zeta/\sin\ell\ge 2\zeta\cos(v/b)$ by $\ell\ge\zeta$ and monotonicity of $\sin u/u$. Use continuity at zero. In a path from a cylinder point to $W$ split at the first equator contact, project any further cylinder excursions onto the equator and clamp the contact longitude to the intervening interval. This clamping does not increase either cost. The cylinder leg also pays at least the Euclidean norm with longitude scaled by $\sqrt{\cos(v/b)}$. The triangle inequality now gives
$$
            d_0(W,A_\pm)^2\ge (j\mp w+v)^2+s^2\cos(v/b).
$$
Put $S_*=j+v$. The loss in the average relative to $S_*^2+s^2+w^2$ is at most
$$
       s^2v^2/(2b^2)\le S_*^4/(32b^2),
$$
since $|s|\le x\le j$ and $jv\le S_*^2/4$. For $S_*\le\pi r_0$ the saving in the lower-chord term is
$$
 S_*^2-4r_0^2\sin^2(S_* /(2r_0))
 \ge \frac{S_*^4}{r_0^2}\left(\frac1{12}-\frac{\pi^2}{360}\right)
 >\frac{S_*^4}{20r_0^2},
$$
by the cosine series. For $S_*\ge\pi r_0$ use $S_*^2-4r_0^2>\Delta^2\ge s^2$. This proves the claim, since $S_*\ge.0117$. The compact strict inequality also survives sufficiently close smooth data, using the actual target midpoint and actual initial intrinsic distances. These are necessary tests only.

## 3. Transport through the moving join

For the remaining tests write **product route** for the straight segment in target perimeter arclength and height. Its normal angular speed is below one. A **strict price** means the supremum in (2) of the complete inner walls, including both angular charges. We keep its notation for $M(d),V_o(j),V_i(j),O(m),I(n,y)$ and the two vertical lead marks. In the initial upper disk one final cap leg suffices for a path coming to a new mark from the side. For two cap marks, including any original low cap mark, the unrolled product lower bound holds because a hemispherical excursion between equator points pays their angular distance. It gives the product route even when one or both marks have moved off the cap.

### From any inner vertical mark

Write $c=M_i-n$ and $y_0$ for that mark's height above the low rim. Through $V_i(j)$ on the cylinder the two costs are at least $Z(c,j-y_0)$ and $Z(x,j-y)$. For $j\ge H_0$ use $Z(c,H_0-y_0)$ and $Z(x,H_0-y)$. The latter follows by first arrival on the equator from the new label, since the remaining longitude difference can be clamped to at most $x/b<\pi/2$ and the sphere pays its angular length. Thus the product route of cost $Z(c+x,y_0-y)$ suffices.

Through $V_o(j)$ on the cylinder use $Z(c,U-y_0-j)$ and $Z(Q-x,j-y)$. They pay strictly more than the product route since $Q-x>x$ and $U-y_0-y\ge |y_0-y|$. Above the cylinder use $Z(c,U/2-y_0)$ and $Z(Q/2,H_0-y)$. The latter follows by reducing the angular distance $Q-x$ to $Q/2$ in the first-contact argument. Again the sum strictly exceeds the product cost.

### From the middle cut or an outer lead through the inner edge

The longitudinal start is $z_0\le P$. Let $d_0$ be the starting transverse value, with $d=0$ on the outer rim and $d=U$ on the inner rim. If $d_0\ge U-H_0$ we already have the inner vertical case, allowing $y_0$ up to $H_0$. The two inequalities there using $U-y_0-y$ and $U/2+H_0-y_0-y$ remain true. Otherwise take the last contact $V_i(j)$ with transverse value $d_v=U-j$.

If $d_v<d_0$ then $V_i(j)$ is above the cylinder. We can replace $d_v$ by $d_0$. Raise the smaller transverse coordinates along the preceding side route to $d_0$, decreasing the metric coefficient in (3) of the complete inner walls. This lowers $j$, and the shortest remaining cap cost does not increase. Indeed after clamping the equator contact, the residual angle is at most $x/b<\pi/2$, so the spherical cosine formula gives monotonicity in $j$ for each contact. We may therefore assume $d_v\ge d_0$.

On the side use the nondecreasing longitudinal and transverse coordinates of Section 2 of the complete inner walls. In making $d$ nondecreasing one needs a small qualification when $d_v<U-H_0$. If the running maximum would exceed $d_v$, increase the chosen $d_v$ to the largest transverse value reached on the side, up to $U-H_0$. This again decreases $j$ only down to $H_0$, so cannot increase the remaining cap cost. When the maximum is still larger, clamping to $U-H_0$ keeps the coefficient $f$ zero. This proves the required reduction.

Set
$$
    f(d)=b(1+\cos(\min(\pi,(d-H_0)_+/b))),\qquad
    \delta=b(F-t),\qquad \sigma=f(d_v)/b\in[0,1].
$$
The side transport in that proof uses the same $d$ and sets the longitudinal speeds equal in the sense
$$
              dz_*+f\,d\theta_*=dz_i+f\,d\theta_i ,
$$
where the inner tangent angles are $\theta_i$ and $\theta_*$ in the initial and target turns. Its formula (4) gives $z_*-M_i\ge f(d_v)(F-t)=\sigma\delta$ at the end of the side, since $\theta_i=F$ and $\theta_*\le t$. Stop the target longitudinal motion at $M_i+\sigma\delta$ and finish any remaining transverse change there. This point is on or before the target meridian $M_i+\delta$.

If $j\le H_0$ we have $\sigma=0$ and can continue by the straight cylinder segment in unrolled coordinates to $(M_i+x,y)$. Suppose $j>H_0$. On the initial hemisphere the shortest leg from $V_i(j)$ to a chosen equator contact in the intervening interval follows a great-circle arc, with longitude nondecreasing toward the mark and latitude nonincreasing. For instance the sine interpolation from latitude $\beta$ to the equator through central angle $\ell\le\pi/2$ has vertical coordinate $\sin\beta\,\sin(\ell-s)/\sin\ell$ at spherical distance $s$ on the unit sphere. Its horizontal projection has monotone argument by the increasing ratio of the two interpolation coefficients. Finish by an unrolled cylinder segment. This describes a minimizing cap route by minimizing over the equator contact. At the pole use the limiting meridian argument.

Let $w$ denote initial cap arclength from the inner edge along the equator, increasing from zero to $x$. Throughout this cap route the longitudinal coefficient for $dw$ is $1-f(d)/b$ and $0\le f(d)\le f(d_v)$. This follows from the cosine of latitude on the hemisphere and $f=0$ on the cylinder. On the remaining target straight start at $M_i+\sigma\delta$, preserve the transverse coordinate, and use
$$
                           dz_*=(1-f/b)\,dw .
$$
Until reaching the target cap, for $w\le\delta$ we have $z_*-M_i-w\ge\sigma(\delta-w)\ge0$. If $x\ge\delta$, the target cap is reached by $w=\delta$. Once on it use $dz_*=dw$, since the cap coefficients agree there. Clamp any surplus longitudinal travel at $M_i+x$, including surplus already on the side when $x<\sigma\delta$. Clamping only removes speed, and the final transverse value gives the required mark. At the pole, zero angular cost simply leaves $z_*$ on the target pole during the choice of meridian. We have obtained a genuine curve comparison through the moving join. Its initial side portion crosses an open part of the target bend, so it cannot be straight.

## 4. Other routes

### From an outer lead through the outer edge

Take the initial lead coordinate $s\in[a,P]$, height in $[0,E]$. On the side the cost to $V$ is at least
$$
                           M_i-s+1.12 .                             \tag{4}
$$
In the traversal of the turn take maximum transverse coordinate $q$, as in Section 3 of the four-lead proof. If $q\le3.96$ the extra longitudinal cost alone is at least $(\rho(3.96)-r)F>1.13$, where $\rho=r+f$, $r=B-b$. Otherwise up to first reaching $3.96$ on the turn one can use the angular covector coefficient $r$ and transverse coefficient $.75$, since $\rho(3.96)>1.566$. After that keep the angular coefficient only. On the preceding straight use the unit covector with transverse coefficient $.75$. The supplement is at least
$$
             .75(3.96-E)-(1-\sqrt{1-.75^2})(P-a)>1.122 .
$$
This proves (4) including any transverse backtracking before the turn. The final cap cost through $V_o$ is at least $Q/2$ by the angular separation and projection onto the equator in the cylinder. Section 5 checks the strict price at $s=P$ with height difference $E$. The price is convex and even in that difference, as both normal lines are horizontal. Decreasing $s$ raises (4) by the full possible displacement change.

### From the cut through the outer edge and from the remaining outer rim through either edge

Write $d'$ for the initial transverse coordinate at $V$, so $d'=j$ on $V_o$ and $d'=U-j$ on $V_i$. For the side approach from $M(d)$ use the maximum of
$$
         Z(M_i-a,d-d'),\qquad
         M_i-a+\max(0,\min(.82,.58(4-d)-.23)).
$$
These are the inner product projection and the supplement (5) of the [middle-cylinder calculation](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md).

For $O(m)$ with $P\le m\le T$, put $R=B+b$ and
$$
 \xi(m)=
 \begin{cases}
 P+r(m-P)/R,&m\le T-L,\\
 m-2bF,&m\ge T-L .
 \end{cases}
$$
The side pays the maximum of
$$
 Z(M_i-\xi(m),d'),\qquad
 T-m-2b\big(\min(F,(T-L-m)/R)-1.93\big)_+ .
$$
Use the same product projection and the terminal loss bound of Section 4 of the [central assignment proof](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md). For $m\ge T-L$ and a cylinder contact on $V_o$ we use the product comparison directly. The two legs pay $Z(T-m,j)+Z(Q-x,j-y)$ by clamping to the final straight and unrolling. The resulting product route contains a curved part of the target cap.

In all other cases use the cap cost of Section 3 of the [sector calculation](R940-two-terminal-sectors-through-both-shoulders-and-exact-projection-bounds-on-smooth-spheres.md). For longitude separation $u=Q-x$ or $x$ on the outer or inner approach respectively, this is $Z(u,j-y)$ on the cylinder. For a contact with $j\ge H_0$ it is bounded below by
$$
 \min_{0\le s\le u}\big[
       Z(s,H_0-y)+b\arccos\big(\cos((j-H_0)/b)\cos((u-s)/b)\big)\big].
                                                                    \tag{5}
$$
The formula uses first arrival from the mark at the hemispherical equator. Each term is nondecreasing in its share of $u$. These lower bounds plus the side bounds pay a strict price in the checks below. Whenever the strict price is used the route length is above $\pi/2$, by the side length to the cut, the outer angular separation $Q-x$ or the transverse cost to $V_i$ from $O(m)$.

## 5. Finite verification

Run the [JavaScript calculation](../scripts/r940_check_a_sloping_height_limit_for_the_terminal_wall_that_changes_sides.js) without arguments. The V8 result is

~~~text
{"tests":[[979415,1077876,2405769,2748738,0,4],[93349,180819,3138482,3804964,0,92],[1250797,1303062,2405769,9948649,0,35]],"lead":26437,"sphere":[186,4324]}
~~~

The SHA-256 with one LF is `fedb14e3b5d9eea574428600fc63173503d13c4ce60258311d8f457390720318`. The three rows use $M(d)$ through $V_o$, then $O(m)$ on $[P,T-L]$ and $[T-L,T]$ through both edges except for the product cases specified above. They report least margin, least margin before charging label widths, cap parameter $Q-x$ and other label at a worst cell, all multiplied by $10^6$ and rounded down, then the indices for height and contact. The lead entry is the retained margin for (4) and the cap cost $Q/2$ in the same scale. The last pair, in scale $10^8$, gives the cosine difference proving (2) and the square-root excess in the obstruction.

Use 40 intervals for $Q-x$, 88 for the other label and 128 for $d'$. For the inclination take the largest allowed height in each cap parameter interval. For the cut divide the resulting full height interval into five parts, using both ends for the strict price by convexity. For the outer rim take the largest height by even convexity. The lower bounds use whole label and contact intervals. In (5) use the least $u$ and split $[0,u]$ into 64 intervals, taking the smaller $s$ for the norm and the larger for the spherical angle, as in the sector calculation. At the join allow both types. For the separate lead bound use 256 intervals in $Q-x$.

The nine price splits, 24 clock intervals with inserted changes of pieces, interpolation allowance $256((F-G)/24)^2/8$ and label charge of twice each half-width use Section 4 of the complete inner walls. The extra knot for the new mark is $F-x/b$. The two endpoints of a height interval are evaluated at fixed heights throughout each label cell, which covers the inclined bound by enlargement. The binary64 analysis there and the spherical angle bound in the sector calculation allow $.0002$ on (5) and $10^{-4}$ on each price. There is no primitive integration in this check. The cosine and root residual estimates of those proofs allow $10^{-8}$ on each expression in the last pair, with trigonometric arguments below 1 and both positive square roots used in the separation bounded away from zero. All required gaps are strict.

## 6. True common charts and equality paths

Use the same smooth preparations as in Section 5 of the complete inner walls. Keep the solution on an open neighborhood of (1) using inner arclength $M_i+x$ and height $h+y$ as material parameters. The extra rectangular high extension in that proof can now be cut back above the inclined line. For example round the corner at $x=0$ inside a strip of height $.001$ above the piecewise linear upper bound and keep a small open buffer through $x=\Delta$, interpolating back to the low prescription only outside it. The balanced solutions were available throughout the full larger widths. For fixed cutoffs their changes in two derivatives can be made as small as needed. The connected free disks and the supports for the three integral corrections are as in the complete inner walls. The extra tested area in the limit is
$$
             4\int_0^\Delta (E-x)\,dx=4(E\Delta-\Delta^2/2).
$$
Adding this to the previous limiting negative area above $60.1575$ gives over $64.799$. The same strict lower bound $64.79$ holds for sufficiently close choices.

The excursion argument of the complete inner walls proves the two-end tests on the ideal body. To retain the exact tests on smooth carriers, consider the equality paths. Every strict price excludes equality. A curve comparison must be straight with no unused length. The transport across a nonzero part of the bend and the product routes passing through a curved cap interval exclude this possibility. A vertical product comparison at a fixed cap longitude is already in the new interval. For a product route of positive longitudinal extent to one of the new marks to be straight, all the cap labels it traverses must already lie on the inner straight at the target clock. Thus all their initial $x$ are in $[0,\Delta]$.

For two such cylinder marks equality forces an initial straight segment in unrolled cylinder coordinates. An excursion to the hemisphere would have excess transverse travel, since the two heights are strictly below $H_0$. For an inner side label to a new mark, the approach through $V_o$ was strict. Through $V_i$ an above-cylinder excursion has excess by the same height comparison, apart from a possible cut point at height $H_0$ whose target route already crosses the bend. A cylinder contact forces the initial inner product segment continued by its straight unrolling. As in Section 6 of the complete inner walls, any collapsed side excursions at equality require zero longitudinal travel. All these segments in the new part remain under the incline. Indeed their heights over $x\ge0$ obey the affine inequality $y\le E-x$ at both ends, using height at most $E$ on the preceding inner straight. For the earlier tests, the one case requiring a neighborhood beyond $M_i$ was a straight segment from an inner label to a migrated rim mark. Those segments also lie under the same incline, since the rim endpoint has height zero and $E>\Delta$.

This proves that the old and new ideal equality paths all have open common neighborhoods even with the height reduction. The compactness argument of the linked proof applies before relative area registration. A sequence of violations would have bounded lengths, converge along a subsequence to an ideal equality path and eventually be inside its open common neighborhood. Actual transport there has unchanged length and normal angular speed strictly below one, excluding the violation. The registration fixes these charts and the tests involve every initial path, so it does not alter this conclusion. No claim of a full common metric on the remaining disks follows from these comparisons.
