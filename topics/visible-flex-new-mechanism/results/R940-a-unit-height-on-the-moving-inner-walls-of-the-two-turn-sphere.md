# A unit of height on both moving inner walls of the two-turn sphere

**Proved.** The [two-turn sphere](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md) can keep one exact metric on a band with different heights on its two sides. On **each** arm use the entire inner wall up to absolute height parameter $1$, and the entire outer wall up to $.10$. Retain the complete terminal caps and the central cylinder. On the four moving walls alone over $27.8$ units of area have the common constant curvature $K=-\mu^2<0$. All these marks together pass the two-normal spatial projection test exactly on every initial path between them. The independent arm clocks, fixed area form, volume and integrated mean curvature can be retained, with
$$
 D_0<9.982,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.509
$$
for smooth embedded spheres with simultaneous final displacements. The common metric still has to be extended over four disks. The extension in height is compatible also with replacing the central cylinder by the independently moving intersecting annuli, in which case there are more disks.

There is a quantitative reason to use different heights. On the unchanged original wall labels an increase of the **outer** height to $.25$ already forces more than $1300$ ppm in any common metric if one retains the indicated initial path length, final two marks with normals, and the required reach. This last test concerns that specific input.

## 1. The new sides and the projection inequality

Use the geometry, signs and notation of Sections 1–2 of the two-turn proof. In particular $P=.97$, $D=3.25$, $F=1.95$, $A=1.605$, $J=.345$, $L=.78$, $b=1.004$, $H=1.91$, $a=.10$. The initial bend radii are $B=D/A$ and $C=D/J$ in this order. Write $R=B+b$, $r=B-b$, $Q=\pi b$, $T=10.2078$, $M_i=6.2922$. The central cut is at $a$ and the terminal cut is at the end of the last straight. The outer and inner arclengths between these cuts are $T-a$ and $M_i-a$. Put
$$
 h_o=.10,\quad h_i=1,\quad H_o=H-h_o,\quad H_i=H-h_i,\quad
 U_a=H_o+Q+H_i,\quad U=2H_o+Q .
$$
On one upper free side let $O,I$ denote the two raised rims and $M,V$ the remaining meridians on the central and terminal cuts. For a transverse coordinate $d$ measured from either rim put $H_*=H_o$ or $H_i$ according to the starting rim, and
$$
 \theta(d)=\min(\pi,(d-H_*)_+/b),\qquad
 Y(d)=\min(H_*,d,2H_*+Q-d)+b\sin\theta(d),\qquad 0\le d\le U_a.
$$
The height $Y$ is relative to the chosen rim and can be negative. Use the normal and parallel offsets of the two-turn proof in the corresponding directions. The lower free side uses reflection in height.

For any initial path of length $l$ between marked points, any spatial unit vector $e$, and the target end positions and normal lines $X_i,N_i$, put $\phi_i=\arcsin|e\cdot N_i|$. The test is
$$
 |e\cdot(X_2-X_1)|\le
 \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds .             \tag{1}
$$
For excursions in the free sides use true curve comparisons and the sufficient test for lengths at least $\pi/2$,
$$
 {\cal P}=\sup_{|e|=1}\{ e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}
             <l,\qquad \lambda(u)=u-\sin u.                         \tag{2}
$$
The concatenation proof in the [middle-cylinder result](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md), Section 1, applies unchanged.

For $M$ to $V$ we can use the previous two-turn result on exactly the same ideal body. The new meridians are subsets of the old ones, and every new excursion was already allowed. The same-cut meridian comparison and the $I$ to $I$ projection still apply. Section 2 there compares $M$ to $I$ and $V$ to $O$ by monotone longitudinal travel and a nonincreasing transverse weight, using only the transverse interval between the cut mark and the appropriate rim. The same construction works on the truncated meridians here. We prove the other comparisons below.

## 2. Length bounds charging the turns

Throughout, $Z(x,y)=\sqrt{x^2+y^2}$. We describe the extra estimates in the [program](../scripts/r940_raise_the_inner_walls_to_unit_height_in_the_two_turn_sphere.js). Row 0 concerns $M$ to $O$, and row 1 concerns $V$ to $I$. The longitudinal coordinate $m$ in either row starts at the first turn in the direction of travel from the cut, on the relevant rim. Thus the lead is $s=P-a$ in row 0 and $s=L$ in row 1. For labels still in the lead use the product comparison. Clamping the longitudinal variable to the endpoints and taking the running maximum allows monotone travel for all the lower estimates, as in Section 2 of the two-turn proof.

### From the inner rim into either turn

In inner arclength and transverse distance $w$ from $I$, a turn of initial radius $B_*=B$ or $C$ has longitudinal coefficient
$$
 1+\frac{b(1-\cos\theta(w))}{B_*-b}\ \ge\
 R_i(w)=1+\frac{b(1-\cos\theta(w))}{C-b},
 \qquad H_*=H_i .
$$
Suppose travel from $I$ to transverse label $d$ has inner projection consisting of straight length $s_0$, turns of total projected length $X$, and straight length $s_1$. Clamp $w$ above at $d$ and take its future minimum. This gives nondecreasing transverse travel with no increase of length, since lowering $w$ decreases the coefficients. Put $Z_*=Z(s_0+X+s_1,d)$ and $\tau=(s_0+X+s_1)/Z_*$. In the turns use the covector with longitudinal component $\tau$ and transverse component $\sqrt{1-(\tau/R_i(w))^2}$. Its norm is at most one. Take $G(0)=0$ with $G'$ equal to the **left** endpoint values of this increasing transverse component on 64 equal cells in $[0,d]$. If $u\le v$ are the two transverse values at the ends of the turns, the length is at least
$$
  Z(s_0,u)+\tau X+G(v)-G(u)+Z(s_1,d-v).
$$
Thus a lower bound is the maximum of $Z_*$ and
$$
  \tau X+\min_{0\le u\le d}(Z(s_0,u)-G(u))
        +\min_{0\le v\le d}(Z(s_1,d-v)+G(v)).                       \tag{3}
$$
For mesh $\Delta=d/64$, evaluating either minimum on the grid costs at most $\min(\Delta,\Delta^2/(8s_j))$ for positive $s_j$, by the Lipschitz bound two and the second derivative bound $1/s_j$ on each cell. At $s_j=0$ it is exact by linearity. For $s_j<10^{-10}$ one may allow $10^{-10}$ by comparison with the linear function.

Row 1 uses (3) for $d\ge2.3$, with $s_0=(m-2D+bF)_+$, $X=m-s_0$ and $s_1=L$. At smaller $d$ it suffices to use $Z(L+m,d)$.

For $O$ to $I$ use the two full parallel coordinates $m,n$ from the middle. Let $x=m-2b\alpha$ be the initial inner coordinate at the station of the outer point, with $\alpha$ the initial angle there. The lower bound $Z(x-n,U_a)$ always holds. When $x-n>s_0+s_1+.01$ with $s_0=(P-n)_+$ and $s_1=(m-P-2D-bF)_+$, the inner point precedes the outer station and the interval contains turns. Apply (3) with $X=x-n-s_0-s_1$ and $d=U_a$.

### From the outer rim through the second turn

Here enlarge the allowed initial transverse interval to $[0,U]$, measured from $O$. The first turn and lead lower bound (5) in Section 4 of the two-turn proof applies, with $H_0$ there replaced by $H_o$. For a label past the join, at excess outer length $x$ from that join, write
$$
 t=\min(J,x/(C+b)),\qquad f=x-(C+b)t,\qquad
 \rho(v)=C+b\cos\theta(v),\quad H_*=H_o .
$$
From join height $q$ the lower bound $Z_0=Z(f+t\rho(q),q)$ holds by (6) there since $2H_o>J(L+J(C+b))$. For $x\ge.2$ and $q>H_o$ put
$$
   \tau=\min(C-b,\rho(q)(f+t\rho(q))/Z_0).
$$
Then another lower bound on this part is
$$
    \tau(t+f/(C+b)) + \int_0^q\sqrt{1-(\tau/\rho(v))^2}\,dv .        \tag{4}
$$
Indeed take longitudinal coefficient $\tau$ in the angle on the turn, and $\tau/(C+b)$ in distance on the straight. Use the negative of the integrand as the transverse coefficient on both pieces. This covector has norm at most one for **all** $v$, even if the path rises past $q$. Use the constant integrand up to $H_o$ and 24 right endpoint cells on the rest.

Use the larger of these lower bounds. As in Section 4 of the two-turn proof, the shared meridian has 64 intervals, spacing $\delta=U/64$. Minimize the sum over this grid. The loss for off-grid minimization is at most the smaller of $1.1\delta$ and $(3+1.2/l_0)\delta^2/8$, $l_0=x(C-b)/(C+b)$ for $x>0$. This follows from the upper second derivative bound for the **actual** distances there. The lower bounds used at the nodes need no derivative estimate.

For $O$ to $O$, append the missing outer rim segments and use the full first and second turn bounds with their respective leads. In the first turn use the additional restriction of reaching at least $H_o$ in the transverse variable. The threshold may be rounded down one fine node. The restricted first distance remains 1-Lipschitz in its end coordinate by appending meridian travel. The second is 1-Lipschitz too, so the program allows $1.1\delta$. It proves strict excess over $T-a$. If the first turn stays below $H_o$ the first part already has the product lower bound, and the second part has that bound by $Z_0$ since $q\le H_o$. This gives the full comparison and the equality condition of the two-turn proof.

## 3. Verification and reproduction

For each pair $(u,d_*)$ in the two arrays called `boxes` in the script, use the rectangle $0\le m\le u$, $0\le d\le d_*$. Here $d_*u/(s+u)<H_*$ by a margin greater than $.0018$. Thus a straight developed segment from the cut to the rim is already in the vertical portion by the start of the target bend. Its length is $Z(s+m,d)$. The initial lower bound is immediate by inner projection for row 1. For row 0 apply Section 3 of the two-turn proof over the enlarged transverse interval. Explicitly with $Z_*=u(s+u)/(bR)$ and maximum transverse value $q$ on the first turn, one either has
$$
    4q(q-d)>Z_*(q-H_o)^2
$$
for $q>H_o$ or checks the covector inequality
$$
 \frac{B+b\cos\theta(q)}{\sqrt{1+((d-q)_+/s)^2}}
     \ \ge\ \frac{R(s+u)}{Z(s+u,d)}.
$$
For $d\le H_o$ use $Z_*<4U/(U-H_o)$, exactly as there. For $H_o\le d\le d_*$ the quadratic difference on the first line is nonpositive at $H_o$ and exceeds 10 at $U$ in each rectangle, so the part still needing the covector test is an initial interval. The function `analyticCheck` uses cells of side $.002$, interval endpoint bounds in the first test, and adverse endpoints separately in the second. More precisely the lower bound on the first left side when $q\ge d$ is $4q_{\min}(q_{\min}-d_{\max})$. The right side uses $q_{\max}$. A cell is skipped only at strict excess above $.00002$.

Outside the rectangles row 0 uses the first turn table and (4) as applicable. Row 1 uses (3) or inner projection. The nominal labels outside the rectangles have initial length greater than $2.28$, using $Z(s+mr/R,d)$ in row 0 and $Z(s+m,d)$ in row 1 at the lower corners of the remaining ranges. Hence (2) suffices. Use the same spatial coordinates, one-end maximization, nine splits of the displacement and interpolation proof as in Section 5 of the two-turn calculation, substituting the transverse formulas from Section 1 above. The transverse interpolation knots include $H_*$ and $H_*+Q$ in the respective directions. At fixed target clock the sum of the price and initial distance interpolation coefficients is bounded by 19 in the transverse coordinate, 4 or 19 in the rim coordinate in row 0 or 1. For affine moving clock endpoints the rim coefficient is 255. The same clock coefficients 40 and 124 apply, with their stated shorter-arc improvements. These follow from the same rotated-normal estimate (7) there, since the radius bounds, clock derivatives and bound 14 on the displacement are unchanged. The curvature lower bound $-1$ for distance interpolation still holds and both new rims are inside vertical products.

For mixed $O,I$ use (3) as specified above and the actual two normal lines, with height difference $h_o-h_i$. At the center of a cell the script uses the best of the nine upper bounds on (2). It charges three per unit of either label for the distance and price combined, and $9.7$ per unit clock for the price. Indeed the distance is 1-Lipschitz in each label, the point speed in its label is one, and the normal speed is less than one. The clock rate is bounded by $2D+D/(D+bJ)+D/(D-bA)<9.7$ as before. These bounds for the true distance and price allow different winning splits on different cells.

Running the script without arguments on V8 gives

~~~text
{"tests":[[0,55038,27527,4647,35052,2601],[1,608780,304513,13541,345646,1000]],"extra":[509646,7138],"mixed":[8641,4321,3031],"witness":[705631,706765],"scans":3325104}
~~~

SHA-256 including one LF is `f229eabb6417011e5e9e46d95bf6b10cec014f4eaf7a1d34393be6e10eac1086`. Rows list index, visits, accepted cells, different spatial nodes, different clock samples at those nodes and lower gap in millionths rounded down. The extra gaps are the full outer comparison and the angular covector test. The mixed counts give visits, accepted cells and gap on the same scale. The last count is the number of fine intervals or interval blocks visited for the turn bounds.

The arithmetic allowances of Section 5 of the two-turn proof apply. In particular the actual turn lower bound using the 1024-cell table allows $.0011$ per use, with at most two uses for the outer comparison and one for row 0. Row 1 and the mixed test need no such table. The squared transverse slope errors in (3) and (4) are below $10^{-9}$ using the degree 36 and 37 trigonometric polynomials there, since the arguments are within $5.17$, all bend radii are below 11, the ratios in the square roots have denominator at least one and $\tau$ in (4) uses $q>1.81$. More explicitly on the angular arguments of these slopes, which are at most $\pi$, the Taylor remainders are below $10^{-20}$ and the elementary roundoff and angle formation errors below $10^{-11}$. After the checked square root this allows $.000033$ in the integrand. Thus $.00045$ suffices for the two terms involving $G$ in (3) and $.00023$ for the primitive in (4). The positive minimum of $s_j$ is unnecessary in (3) since division is used only in the error bound capped by $\Delta$, and whenever that quotient improves the bound the denominator is at least $\Delta$ after multiplication by eight. Allow the original $.0001$ for prices and cell arithmetic. These losses are below the retained gaps, including the $.001$ threshold in row 1.

## 4. Smooth realizations

Perform the smoothing and the longitudinal preparations of Section 6 of the two-turn proof. In the wall charts use the hyperbolic Cauchy construction there through the new absolute heights with open buffers. This is allowed for all the prescribed smooth data since the width proof permits height through 2 by choosing $\mu$ sufficiently small. Retain also the equality wedges (8) there, now with $h_o,H_o$ on the outer walls and $h_i,H_i$ on the inner walls. In each case the heights on the fixed straight parts stay a positive distance below $H$ away from the rigid collars. Within the collars the product and transition are common. All equality paths of the ideal comparison thus have larger common neighborhoods by the same reasoning. In particular $M$ to $V$ still has the old strict test. The strict tests in the other rows exclude equality except on the product comparisons, where a straight target segment in the vertical wall cannot have nonzero longitudinal travel over a true bend.

The area claim uses only the intervals from $.16$ after the middle to $.16$ before the terminal cut on each wall. With arbitrarily close smoothing the limiting lower bound in the common charts, since $\cosh(\mu v)\ge1$, is
$$
                  4((T-.32)h_o+(M_i-.32)h_i)>27.84 .
$$
The initial removal of the extra vertical strips takes a constant area from each ideal free side since both total parallel lengths are separately constant. The same three independent integral corrections per free disk can be made on the free upper or lower portions. In particular put the outer planar correction at distance $.36$ back from the terminal cut and absolute height $1.60$, above the outer equality wedge. Use the same two opposite round profile corrections as before. Strict reach and both displacement estimates persist, and the compactness proof of (1) before relative area registration is unchanged. This proves the assertions with the central cylinder retained.

For the version with the [intersecting annuli](R940-closed-hyperbolic-transverse-annuli-with-independent-spatial-poses-on-the-two-turn-sphere.md) use its stationary preparations and controls only inside the center. Retain the higher inner and outer marks on the corresponding bands there. The moving wall charts through height $1.67$ already contain these labels. For clarity, the following are the changes to the equality localization in Section 6 of that proof.

* Put the correction sites in the gap sections on the vertical portions at absolute height $1.20$ instead of $.40$ and keep their supports above $1.10$ in absolute height. The same curvature rank holds.
* In each cell low-band endpoints have absolute height below $1.01$, and all the points there have absolute height below $2.93$, by the closeness to the product. For the axial coordinate $X$ use the threshold $.049d_0$ for a low endpoint to be inside the stationary wall solution. This follows from $|X|\ge.99|x|$ and the low height. No straight segment can have such an endpoint.
* For farther low endpoints use the crossing of $|X|=.048d_0$ in the same argument. A straight segment meeting the central support with one such endpoint and one annulus endpoint has height in absolute value at the crossing at most
$$
            1.01+(2.93-1.01)\frac{.073-.048}{.073-.002}<1.69.
$$
With two such low endpoints it has height below $1.01$. The crossing therefore lies strictly in the stationary wall chart, excluding both cases. The case of two endpoints on the marked annulus is unchanged.

This gives the same support alternatives and proof for the larger marks. It works also for the [fixed-width curvature controls](R940-fixed-width-for-oscillating-curvatures-on-the-intersecting-closed-annuli.md), since that proof only uses convergence of the first jets at this step. The four exterior and $2(N-1)$ interior disks remain to be solved on this version.

## 5. A conflicting outer mark

Now change only the proposed outer height to $.25$. Use a particular mark on $M$ at transverse distance $d=3.71$ from this new outer level and one on $O$ at outer arclength $6.50$ after the lead. The initial clock is $A$ and the target clock $J$. The function `witness` in the script gives an explicit upper comparison path. On the initial lead change distance linearly from $3.71$ to $3.963$. On the first turn use angle in units of $A/16$ and on the second angle in units of $(6.50-AR)/(16(C+b))$. The fourteen-piece linear interpolation in the script uses index 16 at the join and 32 at the endpoint. On each of the 128 equal parts of each piece, the larger longitudinal radius is attained at the smaller transverse coordinate. The sum using those radii is below $7.0564$.

Use the spatial unit direction proportional to $(.936,.118,-.331)$ in the coordinate order of the two-turn proof. At the final clock the projected displacement exceeds $6.879$ and the two normal angles exceed $1.058$ and $.24$ respectively. More precisely, charging just these two angles at a normal radius $.998$ gives
$$
    e\cdot(X_2-X_1)+.998(\lambda(1.058)+\lambda(.24))>7.0675 .
$$
The script checks the angles by positive sine inequalities and the last inequality directly. The two entries under `witness` round the upper and lower lengths outwards in units of $10^{-5}$. The same polynomial and square root estimates as above allow $10^{-5}$ for these length computations. The slope integrals and distance minimizations of the previous sections are not involved.

For the ideal body the diameter bound of Section 1 of the two-turn calculation is attained on the first arc of the opposite arm and the axis endpoint, before thickening. Indeed the extension from $E(A)$ through the center $(-P,B)$ reaches the far first arc at an angle between $0$ and $\pi/2<A$. Adding the opposite vertical extremes and then the ball gives
$$
 D_0\ge 2b+Z(2H,B+|E(A)-(-P,B)|)>9.981.
$$
Consequently for sufficiently close smoothings the required reach is at least $.998$. On a target with reach at least $.998$ the actual transported length is at least the projected displacement plus both charges at that radius, by the endpoint normal speed bound. The two truncated losses are disjoint, since even the projected displacement is larger than $.998\pi$.

These strict estimates persist with initial path length below $7.057$ and required final length above $7.067$ for sufficiently close preparations. For the comparison path one may round the passage through the joins or use the same piecewise linear transverse prescription in initial station coordinates under the smoothing. The coefficients are bounded and converge away from the finite set of joins. If both phases have relative Gram error at most $e_0$ to one fixed metric, lengths increase by at most $\sqrt{(1+e_0)/(1-e_0)}$. Hence
$$
       e_0>\frac{7.067^2-7.057^2}{7.067^2+7.057^2}>.0013 .
$$
Any use of these higher outer labels at the required tolerance must therefore change some of the input to this test, for instance the initial lengths in the remaining disk.
