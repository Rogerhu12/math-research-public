# An end-normal obstruction and a different half-diameter equator passing it on all pairs

**Proved.** The [previous half-diameter arm](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) passes the full chord test but its initial metric does not pay for the two final normals of the farthest separated marks. Keeping those data in the indicated limit would require more than $28000$ ppm. Changing both lengths and angles gives smooth closed carriers with
$$
 D_0<9.972,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>5.012,\qquad\delta_{\rm E}>3.044 .
$$
The same last pose witnesses both displacements. The new equator pays the whole horizontal projection with the two end-normal terms, **and** the full ordinary Euclidean chord, for every pair through two independent clocks, with arbitrarily small loss. This includes both terminal seam crossings. The initial intrinsic distance between either pair of corresponding marks giving the ideal final diameter has over $.14$ extra length beyond the end-normal price at radius one in the limiting comparison.

The entire equatorial band of width $.10$ has a common metric. The same fixed-width signed controls and the three integral conditions of the previous result are available. There remain two open disks to give the common metric. Only one projection is tested here with the extra normal terms. The ordinary chord test uses the complete displacement vector.

## 1. Price of an endpoint and the old input

Let $e$ be a unit vector, $N$ the surface normal, $r_0$ a rolling radius. Set
$$
   \phi=\arcsin|e\cdot N|,\qquad \lambda(\phi)=\phi-\sin\phi.
$$
A rectifiable path of length $l$ on the surface satisfies
$$
 l\ge |e\cdot(X_2-X_1)|+r_0(\lambda(\phi_1)+\lambda(\phi_2))
 \quad\text{if}\quad l\ge r_0(\phi_1+\phi_2).                       \tag{1}
$$
Indeed the normal angle to the great circle perpendicular to $e$ varies at speed at most $1/r_0$ in arclength by the curvature bound. The absolute projected speed is at most $\cos\phi$. Integrate from either end over $r_0\phi_i$, where the angle is at least $\phi_i-s/r_0$. Those portions are disjoint by the hypothesis. We will also use the same argument with only one end.

In the previous nominal geometry take the two reflected labels with absolute radial angle $\alpha=\pi/2$ at the final time and height $h=.05$. Their half separation exceeds $8.25349$ and the two normal lines are parallel to the separation. The initial diameter of the ideal surface is exactly $\sqrt{7.01^2+4(1.84)^2}+2.04>9.957$. The upper bound in the previous proof is attained by opposite stations at turn angle $\pi/2$, with opposite vertical extremes of the core and the ball offsets in the direction of the displacement. A radius of $.995$ is therefore necessary even allowing small changes. The final intrinsic half distance is greater than $8.8214$ by (1).

Here is an initial path with half length less than $8.575$. At the middle take outer-to-inner meridian coordinate $v=4.78$. Follow the first straight at this value, interpolate $v$ linearly over four equal turn angles to the successive values $4.75,4.63,4.37,3.70$, then go linearly in the terminal product rectangle to the height-$h$ label. Its remaining longitudinal length is $2.84-1.02(2.02-\pi/2)$. The script below uses 256 upper rectangles on each turn piece, taking the greater radius at the smaller $v$. Reflect to obtain the other half.

For two metrics within relative squared error $\epsilon$ of a single metric, the ratio of intrinsic distances is at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$. The preceding strict bounds require $\epsilon>.028$. This obstruction uses the initial path length and the final endpoint data only. It persists on a sufficiently close neighborhood of the two sets of data, including the smooth versions of the previous construction with all its first-jet perturbations sufficiently small.

## 2. Changed dimensions and statements of the tests

Retain the notation of the [earlier comparison](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) and take
$$
 B=2.011,\quad b=1.005,\quad F=2.02,\quad G=.90,\quad
 L=3.115,\quad P=1.554,\quad H=1.765,\quad h=.05 .
$$
The right axial turn has fixed arclength $D=BF$ and varying angle $t$ from $F$ to $G$. Its radius is $D/t$. The two straights have lengths $P,L$. The left arm uses the reflected construction and may have its own $t$. As before $S=P+D+L$, $Q=\pi b$, $W=2H+Q$, $A=W/2$, $U=W-2h$, $R=B+b$, $r=B-b$, $M_o=S+bF$, $M_i=S-bF$. The endpoint
$$
 E(t)=\big(P+D\sin t/t+L\cos t,\ D(1-\cos t)/t+L\sin t\big)
$$
has initial coordinates in $(2.01281,2.01282)\times(5.69024,5.69025)$ and final first coordinate above $7.02592$. The same hull estimate gives initial diameter below $9.97080$. The planar normal argument now works through $2.008$, since $B>2.008$ and $E_1(F)>2.008$. Also $b+1.002<2.008$ and the section has rolling radius $b$. Thus the spatial strict normal margin persists. The displacement bounds follow as before from $E_1(G)-E_1(F)>5.01310$ and the last diameter at least $2(E_1(G)+b)>16.06184$.

Use $e$ along the horizontal line joining the two reflected arms. On the equator write $x$ for the signed first coordinate. If $\alpha$ is the tangent angle of the planar trace then $\phi=\operatorname{dist}(\alpha,\pi\mathbb Z)$. Write
$$
             B_{12}=|x_2-x_1|+\lambda(\phi_1)+\lambda(\phi_2).
$$
Let $s$ be the shorter arclength between the two longitudinal labels on the equator. We prove the following tests on the ideal input, using the whole initial closed intrinsic distance $d_0$.

* Any two points of the band satisfy $d_0\ge|X_2-X_1|$ at every placement.
* Any two longitudinal labels on the band, including at different heights, satisfy
$$
         d_0\ \ge\
          \begin{cases}
           s,&s<\pi,\\
           \max(\pi,B_{12}),&s\ge\pi .
          \end{cases}                                               \tag{2}
$$
For the second test one can project any initial path by reflection in height and then raise heights below $h$ to $h$ on the vertical product. This preserves or decreases length and gives endpoints on the height-$h$ circle. Thus only the upper disk bounded by that circle enters the second comparison. In particular when the two endpoints are on this circle and $s<\pi$, its shorter arc already realizes their initial distance and has the same length on every prescribed target. If $s\ge\pi$, (2) pays the disjoint-interval test (1) in the horizontal direction at unit radius.

## 3. Full chord comparison

The geometry, reduction and proofs of Sections 2–6 of the earlier comparison apply with the following changes. We give the bounds and computational details to specify the new verification fully. Use the same virtual $M$ cut
$$
                    z(v)=\min(v-h-b,W-h-v+b,2.7).
$$
The terminal cap comparisons hold because $(H-h)/b>\pi/2$. The product comparison from $I$ to $M$ uses $2(M_i-U+2b)\,2b<(U-2b)^2$. The angular threshold separating the two outer-to-cap tests is now the **material label $m=3.3$**, replacing $3.2$ throughout the short remaining-turn calculation. The remaining angle bound in check 7 is $(P+RF-3.3)/R$.

For the monotonicity of outer distance from $M$, the only change in the derivative proof is a possible negative value of
$$
       \frac{D}{t^2}(t\sin t-1+\cos t)+f\cos t,\qquad 0\le f\le L.
$$
It stays positive through $1.7$ by the lower endpoint-of-range estimate at $1.7$ on $[\pi/2,1.7]$. For $1.7\le t\le1.85$ a negative value requires $f>.8$, since the positive term at $1.85$ exceeds $.59$ and $|\cos t|<.28$. In that case $R(1-\cos1.7)+.8\sin F>3.705$. For $t\ge1.85$ already $R(1-\cos1.85)>3.705$. Thus whenever the second component decreases it still exceeds every shift $z+b$, as required. The terminal tangent projection used to move inward on the cap is bounded below by $P\cos F+B\sin F+L-2.7>1.54>b(F-G)/2$. The end target $|E(G)-(0,z(v))|+b$ is less than $M_o$.

The [new script](../scripts/r940_charge_both_end_normals_and_the_full_chord_on_every_pair_of_the_variable_turn_equator.js) repeats all eight compact checks of the earlier proof at these dimensions. Their respective gaps are greater than
$$
             6.61,\ .666,\ .096,\ .394,\ .601,\ .695,\ .455,\ .125.
$$
The 128-interval rounding losses in checks 0–6 are below $.42,.214,.071,.183,.156,.156,.156$ respectively. Here the endpoint speed in $t$ is at most $D/2+L<5.147$, $|E''|\le D/3+L<4.47$, and check 0 uses the same linearity in $z$. For check 7 the absolute derivatives of the two expressions in the section angle are below 86 and 26, giving loss under $.067$ for 2048 intervals. For the $M$-to-$O$ comparison the same two projections, turn primitive, and straight-leg minimizations of equation (7) of the earlier proof give 26,416 leaves with gap above $.002$ before arithmetic allowances. This includes the separate stronger terminal target for the cap. The arithmetic bounds in that proof apply unchanged, as $U<7$, $r>1$ and $L/4096>.00069$. This proves the first test for the whole band.

## 4. The minimum initial distance to the whole middle cut

For a height-$h$ label $Y$ on one arm let $a(Y)$ be its initial distance within that arm to the whole transverse cut $M$. The target first coordinate on the right is $x\ge0$. We claim
$$
                         a(Y)\ge x+\lambda(\phi).                    \tag{3}
$$
Here $O(m)$, $I(n)$, $C(u)$ have the same initial meanings as in the earlier proof, with $0\le m\le M_o$, $0\le n\le M_i$, $0\le u\le Q$.

For $I(n)$ the side product bound is $n$. For an $O$ label whose side length to $M$ is at least $m$, the bound is $m$. Each of these lengths is paid by the corresponding **target** perimeter arc from the appropriate middle mark, including when the material point has moved onto the cap. The unit-speed planar arc has curvature magnitude below one, starts at angle zero to the horizontal line, and ends at angle $\phi$ to that line. Its length is at least $\phi$. Integrating the end cost as in (1) proves (3) whenever this arc length is available. A route between side labels and $M$ that goes through the cap can either be replaced by a side route or costs at least $Q+M_i>9.85$, by (5) of the earlier proof and longitudinal projection from the terminal station to $M$. For comparison,
$$
                         x+\lambda(\phi)\le E_1(G)+b+\pi/2-1<8.602.  \tag{4}
$$
Indeed at any fixed axis station the tangent angle decreases weakly as the turn is reduced. The first coordinate is therefore largest at $G$, where it increases along the entire axis. Every perimeter mark is within $b$ of an axis point.

We now treat the sharper side comparison for $O(m)$. Its horizontal price $x+\lambda(\phi)$ is maximized at $G$. To prove this use the tangent angle $\gamma$ and length variables of (3) of the earlier proof. In a partial turn the price derivative in $t$ is
$$
 \gamma'\left[1-\cos\gamma
     - (D/t+b)\left(\frac{\sin\gamma}{\gamma}-\cos\gamma\right)\right]
$$
when $\gamma\le\pi/2$. The elementary bound $\sin\gamma/\gamma\ge(1+\cos\gamma)/2$ follows from $2\tan(\gamma/2)\ge\gamma$. Thus the derivative is nonpositive. For a full turn followed by a straight length $f$ the derivative up to $\pi/2$ is
$$
           1-\cos t-\frac{D}{t}\left(\frac{\sin t}{t}-\cos t\right)
                                 - f\sin t\le0
$$
since $D/t\ge B>2$. Beyond $\pi/2$ both terms $x$ and $\lambda(\phi)$ are nonincreasing. On the terminal cap $\alpha$ is fixed and $E_1(t)$ decreases. Continuity completes the claim.

For $m\le P$ clamping gives the full $m$. Otherwise use the earlier straight and turn decomposition starting from $O(m)$, with $f=(m-P-RF)_+$, $\gamma=\min(F,(m-P)/R)$, and $q$ the greatest transverse value on the selected turn portion. If $q\le H$ the full $m$ is paid. For $q\ge H$ use the larger of
$$
 \begin{aligned}
 &P+\sqrt{(f+\gamma\rho(q))^2+(q-h)^2},\\
 &P+\gamma p+
         \min_{h\le w\le q}\{\sqrt{f^2+(w-h)^2}+G_q(w)\},
                                    \qquad 0\le p\le\rho(q),         \tag{5}
 \end{aligned}
$$
where $\rho(w)=B+b\cos(\min(\pi,\max(0,(w-H)/b)))$ and $G_q(w)$ is the integral of $\sqrt{1-p^2/\rho^2}$ from $w$ to $q$. Use $G_q(h)$ for the last term for an initial point in the turn. For the first bound the approach from the wall through the end of the turn portion pays transverse variation $q-h$ as well as the projected horizontal length. In the second, integrate $p|d\theta|+|dG_q|$ up to the visit to $q$ and retain the horizontal contribution after it. Only $P$ is required from the remaining straight since the point on $M$ is free.

The script checks (5) against the horizontal price at $G$ on the same 4096-interval grids in $m,q$. The target has Lipschitz bound 2 in $m$ since the angle speed in arclength is less than one and $\lambda$ is 1-Lipschitz. The code uses the midpoint plus the full box width in $m$. It adds $.07$ whenever the box meets $m\ge S+bG$. On boxes ending at $M_o$ it also takes the maximum with the global cost $E_1(G)+b+\pi/2-1$. There are 974 nontrivial boxes visited, all leaf gaps above $.003$. The same minorant and rounding rules as for the two-leg primitive apply, using one leg instead of two. The added $.07$ and the terminal estimate are immediate for $q\le H$ since $S+bG>9.63$. This proves (3) for the outer labels, with $.07$ extra through the entire indicated range of $m$.

Finally for a cap label $C(u)$ the outer approach from $M$ must pay at least the cost from $M$ to $O(M_o)$ by radial projection of its last leg. Thus (4) suffices by the terminal part of the check just made. The inner approach must pay $M_i+Q-u$ by longitudinal projection and the cap angular cost. This is its arc length on the target perimeter from the inner middle mark, so it also pays (3).

Any two labels on opposite arms must pay the sum of their distances to $M$. By (3) this pays $B_{12}$ at **independent** arm clocks. In particular at the last pose the two marks with $\alpha=\pi/2$ have initial outer label $m=S+b\pi/2$, in the interval with the extra $.07$ on each side. This proves the asserted extra $.14$, since there is also strict box slack. To check the short-path case of (2), any visit to the terminal cut from $M$ costs at least $M_i>\pi$. If the labels are on opposite kinds of wall and the path avoids the terminal cuts, it costs at least $U>\pi$ by transverse variation. For two inner labels use the sum of their inner lengths. For an outer label either the length $m$ is paid or the turn visit with $q\ge H$ in (5) costs at least $P+H-h>\pi$. Thus an opposite-arm path shorter than $\pi$ pays at least the shorter perimeter length.

## 5. Same-arm pairs, including the moving seams

Consider upper-disk paths staying in one arm. If a path visits the middle cut, the two separate costs (3) again suffice, since $|x_2-x_1|\le x_1+x_2$. The short-path argument there applies on one arm as well. A path leaving the arm necessarily visits the middle cut.

For a path avoiding the middle, follow the side and terminal reductions of Sections 3–5 of the earlier proof. Whenever the estimate pays a perimeter route, (2) follows. In fact that route has length at least $s$. If $s\ge\pi$ both end allowances fit inside it, and the true planar trace has absolute curvature below one. Apply (1) on that trace with $r_0=1$. The perimeter cases include both labels on the cap, two outer labels or two inner labels using only the side, and a wall label approaching the cap by its own edge except for $O(m)$ with $m<3.3$.

The five other lower bounds are listed below. They are all greater than $\pi$ because $Q>\pi$, $U>\pi$, $M_o-3.3>\pi$ and $U-u+u=U$. Thus in those cases it suffices to pay $B_{12}$. Write $f=f_o(m)=m-2b\min(F,(m-P)_+/R)$ and use the $L_o,L_i$ half-rim distances of Section 3 of the previous proof.

| Labels and route | Initial lower bound | Grid gap above $B_{12}$ |
|---|---|---:|
| Two wall marks $X,Y$, opposite-edge cap transfer | $L_o(X)+Q+L_i(Y)$ | $.427$ |
| $O(m)$ via outer edge to $C(u)$, $m\le3.3$ | $M_o-m$ | $2.575$ |
| $O(m),I(n)$ on the side | $\sqrt{(f-n)^2+U^2}$ | $.494$ |
| $O(m)$ via inner edge to $C(u)$ | $\sqrt{(M_i-f)^2+(U-Q+u)^2}+Q-u$ | $2.533$ |
| $I(n)$ via outer edge to $C(u)$ | $\sqrt{(M_i-n)^2+(U-u)^2}+u$ | $1.244$ |

For the second row the test at $m=3.3$ suffices. Up to this label the outer angle is below $\pi/2$ and its end term increases with $m$. The horizontal separation changes by at most the label change. Thus the gap cannot decrease when moving to an earlier mark.

The script uses the same 128 intervals in each active variable, now evaluating the two penalties as well. The angle speed of any label in $t$ is bounded by $D/(D-bF)<2.01$, from the parallel formulas or the constant cap angle. Its speed in perimeter position is at most one. Each gap therefore has Lipschitz bounds 3 in each label and $2(5.147+2.01)$ in $t$. The worst rounding loss is below $(6M_o+2(5.147+2.01)(F-G))/256<.316$, including the ordered first row. The extra angle computation takes the distance of a real angle to $\pi\mathbb Z$, continuous even at rounding ties. The same $10^{-4}$ absolute arithmetic allowance as for the compact chord tests suffices. This proves (2).

## Reproduction and smooth transfer

With the linked JavaScript and no arguments the V8 output was

```
{"price1e5":[42760,257506,49487,253322,124465],"old1e6":8574368,"payBoxes":974,"payLow1e6":3005,"grid1e5":[661414,66660,9694,39416,60121,69517,45538,12596],"n":4096,"boxes":30355,"leaves":26416,"packets":2187,"minimum1e6":2003}
```

SHA-256 including one LF is `7e60f0ff5b9680d4ca48ad5255bcca52ab010c6f7edffcacd44223fb560d5621`.

The fields for the long-bar primitives count the shared slope packets over both the ordinary and end-normal comparisons. The old-path upper sum uses the same trigonometric bounds. All roots in its upper sum have radicands with square roots above $.001$. Even a $10^{-4}$ allowance on the sum retains the claimed bound.

Use the axis, section and terminal smoothing and full fixed-width registration of Section 7 of the earlier result. Here the old absolute curvature maximum is at most $\max(1/b,1/r)<.9951$. Choose graph smoothings with curvature bound $.996$, then use the upper end of the signed control range only with a strict margin as there. For the mean-zero spike construction the overshoot below or above the baseline is at most $.002$ with minimum $-.001$ of the bump, so use $.9985<L_*<1-\mu^2$ with $\mu<.01$. The common angular sector still contains a neighborhood of $\pi$, and every needed pose and integral correction has the same independent derivatives as before. This gives all the stated smooth geometric and area assertions. It is enough to choose the two arm angles equal at both endpoint poses for the two displacements.

For clarity, the smooth version of (2) is available with any prescribed additive loss, comparing the same limiting longitudinal labels. Its price uses the actual endpoint normal lines and first coordinates on the smooth carriers. Identify perimeter parameters by constant scaling of the arclength period through the small initial smoothing. The hard placements and first jets tend uniformly to the ideal ones. Any fixed excess over the permitted loss would give by compactness a limiting pair and a limiting initial path violating (2). At the transition $s=\pi$, the price already fits on a planar arc of length $\pi$ by (1), so the test is continuous there. For distances bounded below the loss can equivalently be made relative. At the two final diameter labels the strict extra margin persists for sufficiently small changes. The ordinary chord comparison retains arbitrarily small **relative** loss on all hard pairs by the larger product neighborhood and the later first-jet argument of the previous proof. These statements concern the geometric consistency of the prescribed band with an initial metric. They do not impose the common metric on the two free disks.
