# Two complete isometric transverse crossings of the moving U with both rolling-ball signs

**Proved.** On the [wide U](R940-every-path-between-two-marked-points-of-a-wide-U-passes-the-chord-test-in-every-other-pose.md) one can join the outside and inside walls with a genuine positive-width strip of exactly fixed metric, starting at a straight leg and ending across the moving turn. One can do so on both faces simultaneously. The turn supplies $.95$ radians of relative rotation between the two stations, in addition to a change in their distance from $2.010$ to more than $2.583$ in the reference limit. Each crossing has material length $8.0373006\ldots$ along its middle. The two upper and two lower junctions have true flat collars. The entire central annulus, the two bridges and their collars have one common metric and both signs of rolling-ball separation at radius one. The annulus includes both signs of Gauss curvature and the activated parts of both bridges have negative curvature.

The four remaining boundary curves can be filled to give a continuous family of $C^2$ embedded spheres with
$$
              D_0<9.980,\qquad
              \delta_{\rm mat}>3.059,\qquad \delta_{\rm E}>.805 .
$$
For the **fillings** neither a common metric nor the unit rolling radius is proved. Our separation assertion for the prescribed portion is that with the inward normal $N$,
$$
           |P+N(P)-Q+N(Q)|>2\qquad(P\ne Q),                                  \tag{1}
$$
for all its ordered pairs. This leaves a simultaneous extension problem for four disks.

## 1. The stations and the two twists

Use
$$
 a=2.04,\quad b=1.005,\quad r=a-b,\quad R=a+b,\quad H=3.65,\quad e=.04,\quad
 W=2.49,\qquad Z=.05 .
$$
The left leg height $h$ decreases from $H$ to $e$ while the right one is $2H-h$. The spine and the reference level are as in Section 1 of the wide U proof. Use its entire outline times $[-Z,Z]$. Retain the two arclength marks of that proof at $z=0$ for the material displacement. For the new crossings choose the outer and inner marks initially at the **same** height of the left leg,
$$
        t_*=\frac{.95\,rR}{2b}=1.48955037\ldots,\qquad
                             y_*=H-e-t_* .
$$
Their distances measured along the walls from the junctions at the left terminal are equal. Before they enter the turn, the two stations translate together with the left tip. Thereafter their common distance into the turn is $t=H-h-y_*$ and their two angles are
$$
       \alpha=t/R,\qquad \beta=t/r,\qquad
                         0\le w=\beta-\alpha\le .95 .
$$
In the horizontal plane let $e_\theta=(\cos\theta,\sin\theta)$, $f_\theta=(-\sin\theta,\cos\theta)$. The two positions are $A=-R e_\alpha$ and $C=-r e_\beta$. The inward normals are $e_\alpha$ and $-e_\beta$. Before entry use zero angles and the common translation in the following formulas. Write
$$
   C-A=\ell e_\phi,\qquad
   \ell^2=4b^2+2Rr(1-\cos w),\qquad
   v=W-Z-(\ell-2b)/2 .
$$
Choose $\phi$ continuously from zero. The difference $\alpha-\phi$ is $\arctan(r\sin w/(R-r\cos w))\ge0$, and $\beta-\phi=w+\alpha-\phi$. Both are increasing here, since $R\cos w>r$. At the maximum angle,
$$
         2.5839<\ell<2.5840,\qquad
         v>2.1530,\qquad \beta-\phi<1.282 .
$$

First construct the middle of the upper crossing with its frame. Use upward coordinate $z-Z$ and horizontal axis $e_\phi$ from $A$ to $C$. Rise vertically from the outside mark through height $v$. Turn in the vertical plane on a quarter circle of radius $b$, run horizontally through length $\ell-2b$, turn on a second quarter circle of radius $b$ and descend vertically through $v$ to the inside mark. The length is exactly
$$
                    S=2(W-Z)+\pi b ,
$$
independent of pose. On the two quarters the normal points toward the respective circle center. On the horizontal portion it points down. On either straight lead write $s$ for height above its foot. At the first lead rotate the horizontal normal from $e_\alpha$ toward $e_\phi$, and at the last from $-e_\beta$ toward $-e_\phi$ in order of increasing height. Use constant angular speed over
$$
                         .83\le s\le v-.008
$$
and zero elsewhere. The angular rate is less than
$$
                    \Omega=.976
$$
by the preceding bounds. Let $E$ be the unit tangent along the whole path from outside to inside and $T=E\times N$. Then $T$ starts at $f_\alpha$ and ends at $f_\beta$. In particular the transverse material directions at the two seats fit the annulus, one opposite and the other along the positive traversal of its outline. The geodesic frame equations
$$
 E'=kN,\qquad T'=mN,\qquad N'=-kE-mT                                      \tag{2}
$$
hold piecewise with $k\ge0$ and $\sqrt{k^2+m^2}\le1/b$. Only one control is active at a time. The vertical leads carry the twist, and the quarter circles carry the bending.

## 2. Opposite centers for the middle paths

The vertical product of the original outline has the required separation. Indeed its plane curve has reach at least $b$ by the planar version of the core estimate. The two signs of balls at that radius occupy opposite sides. On reducing to radius one the center inequality becomes strict for distinct points. Equality would require the two centers and the two displacements under radius reduction to be collinear in the equality case of the triangle inequality, giving the same contact point. Different vertical coordinates only increase squared distance.

Compare any new lead station of height $s>0$ with the old annulus. If $s\le .83$, the two opposite centers have planar distance at least two and vertical separation at least $s$. Above this height the horizontal normal has changed by at most $\Omega(s-.83)$ in norm. If $s\le2$ the distance is at least
$$
        \sqrt{(2-\Omega(s-.83))^2+s^2}
          \ \ge\ \frac{2+.83\Omega}{\sqrt{1+\Omega^2}}>2.011 .
$$
For $s>2$ just use height. On the quarters the smaller center height above $Z$ is $v+(b-1)\sin\theta$ at turning angle $\theta$ from that lead. On the central straight piece it is $v+b-1$. Hence these parts also clear the annulus.

For the bridge itself use coordinates in the $e_\phi$ direction, its horizontal perpendicular and the vertical. We check all pair types.

* On either single lead the squared opposite distance is $4+(s_1-s_2)^2-|N(s_1)-N(s_2)|^2$, strictly greater than four for distinct heights. Two stations on the planar turning portion satisfy the ordinary two-sign inequality with strict margin for distinct stations, since they belong to the planar radius $b$ parallel of the central segment between the two quarter-circle centers. At zero segment length use the circle.
* Consider a lead and its own quarter, placing the lead at horizontal coordinate zero and the quarter center at $(b,0,v)$. The lead normal makes angle $\delta$ with the positive horizontal axis. For lead sign $\epsilon=\pm1$ the squared distance is
$$
 \big(b-\epsilon\cos\delta-(b+\epsilon)\cos\theta\big)^2+
  \sin^2\delta+\big(v-s+(b+\epsilon)\sin\theta\big)^2 .
$$
  It is nondecreasing in $0\le\theta\le\pi/2$, and strictly above its value at zero for $\theta>0$, by expansion using $b>1$. The endpoint case is covered by the single lead estimate.
* For a lead and the horizontal portion, the exterior center there is at height $v+b+1$ when the normal sign is negative. In the opposite ordering the lead center has horizontal coordinates $(-\cos\delta,-\sin\delta)$ and the facing center has first coordinate at least $b$. Thus squared distance is at least
$$
    b^2+1+2b\cos\delta+(v-s)^2
                   \ge(b+1)^2+(1-b\Omega^2)(v-s)^2>4 ,
$$
  using $|\delta|\le\Omega(v-s)$. Coordinates are reversed for the other lead.
* For a lead and the opposite quarter, a positive lead sign gives first coordinate difference at least $\ell-b-\cos\delta+(b+1)\cos\theta$ and vertical difference at least $(b+1)\sin\theta$. The first constant term is positive. For negative lead sign the squared distance is at least
$$
              (\ell-b)^2+1+2(\ell-b)\cos\delta .
$$
  This follows by dropping the extra nonnegative horizontal and vertical components of the smaller arc of radius $b-1$. In either orientation $|\delta|\le\beta-\phi<\pi/2$.
* For the two leads the normals in the common frame are $(\cos d_1,\sin d_1,0)$ and $(-\cos d_2,-\sin d_2,0)$ with $0\le d_1\le\alpha-\phi$, $0\le d_2\le\beta-\phi$. The horizontal distance for either order is $|\ell e_0+e_{d_j}-e_{d_k}|$ for one of the two permutations $j,k$.

The last two tests both follow from
$$
    |\ell e_0+e_\delta|^2
       \ge\ell^2+1+2\ell\cos(\beta-\phi)
       =1+(R^2-r^2)/r+(1-1/r)\ell^2\ge(1+2b)^2 .
$$
Here $\ell\cos(\beta-\phi)=R\cos w-r$ and $r>1$. Subtract at most $b$ in the opposite quarter case and one in the two-lead case. This proves all the strict inequalities. In particular these checks allow the two leads to meet at different heights.

The lower crossing is obtained by reflection in $z=0$. All signed centers of the upper crossing have positive height, so reflection strictly increases every upper-to-upper opposite distance when just one point is reflected. This also handles the case of reflecting a point paired with itself.

## 3. Smooth framing and exact geodesic strips

We first smooth (2) while preserving the two end poses. On the turning part convolve its nonnegative planar curvature as a function of arclength with a nonnegative smooth even kernel, continuing by zero into the straight leads. The two equal quarter arcs and their intervening horizontal part are symmetric, so total angle stays $\pi$ and the two feet stay at equal height. To obtain exactly $\ell$ in horizontal displacement, vary the common quarter radius $b'$ near $b$, keeping the central segment length $\ell-2b$ and the total length $S$ fixed. This subtracts $\pi(b'-b)/2$ from each lead length. Before convolution the displacement is $2b'+\ell-2b$ with radius derivative two. That derivative converges uniformly under smoothing, even at $\ell=2b$. Indeed the direction angle is the integral of the two curvature boxes. Its radius derivative is bounded and piecewise affine with finitely many jumps, obtained by differentiating the ramp functions and their moving breakpoints. Convolution commutes with this derivative in $L^1$, with uniform convergence in that norm from the uniform bound on total variation. The displacement integral therefore has the stated derivative convergence. The implicit function theorem gives a continuous choice of radius uniformly near $b$, and the curvature is still strictly below one. Smooth the two angular speeds on their vertical leads by the same kind of convolution preserving their integrals. Take the changes sufficiently small that the twist and turn supports have a fixed gap greater than $.004$, and the first $.75$ of each lead stays exactly straight and untwisted.

The signed-center inequalities persist for the smoothed curves. On longitudinal separations bounded below by $.003$ use uniform convergence of positions and normals and compactness. On shorter intervals the motion is either pure twist or planar bending, including straight continuations. For twist the single lead bound applies. For the planar part with $0\le k\le c<1$ the usual planar offset test can also be seen directly. If the two endpoint tangents make angle $\omega>0$ over this short interval, the projection of the chord onto their unit angle bisector is at least $2\sin(\omega/2)/c$, by changing from arclength to turning angle on the increasing parts and retaining the nonnegative contribution of straight parts. The normal sum is perpendicular to this bisector and has length $2\cos(\omega/2)$. For clarity, a possible component of the chord perpendicular to the bisector must also be accounted for. Write the chord as the radius-one circular chord plus the integral of the tangent against the positive measure $(1-k)\,ds$. The radius-one contribution added to either signed normal sum has length two and is perpendicular to one of the two endpoint tangents. Its dot product with every tangent along the short arc is nonnegative for that order, since those directions turn monotonically through angle less than $\pi$. Thus adding the remaining integral strictly increases the squared length, using its positive projection onto the bisector. If $\omega=0$, a straight interval gives the strict inequality directly. Comparisons with the annulus only need compactness outside the unchanged vertical starts.

Detach the first $.70$ of each lead, leaving two flat vertical extensions of the annulus to be attached later. The remaining controlled curve is nonstraight at every pose, has $k\ge0$, $k^2+m^2<1$, and has uniform strict two-sign separation for separated stations. Apply the [logarithmic switching construction](R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md) with $B=1$. Its proof also permits arbitrarily small continuous changes of both end poses. Indeed first make the positive shift there and reserve the six control variations on the positive curvature part. After that choice the endpoint map in these variables has a uniformly invertible derivative on a small neighborhood. Small perturbations of the initial frame and position change the integrated curve by the corresponding rigid motion, and small changes of the desired terminal data enter the same endpoint equations. The same contraction argument applies with these additional errors taken sufficiently small. The strict separation on compactly separated pairs and the short-pair estimates in that proof remain in force. The result has exact length $S-1.40$, common metric, flat end seats, and full separation (1) on some common positive width.

We check reattachment of the straight extensions, also at distances tending to zero at a join. On a fixed small initial portion after either cut the ideal tangent, taken away from that end, is $e_z$. In the logarithmic construction the derivative norm of the normal along the middle is bounded by a fixed $\rho<1$, chosen above the smoothed control norm. Require tangent approximation so close that the height derivative is greater than $(1+\rho)/2$. Then both signed centers have strictly increasing height from the seat. By continuity this holds on a small positive width as well. Consequently moving a comparison point from the seat vertically down along its flat extension can only increase the squared opposite distance to that portion. Comparison on the seat itself is already included in the strip estimate. For separated pairs involving the extensions use the strict ideal comparisons of Section 2 and compactness, except within a common flat piece where the assertion is immediate. This proves (1) for the strips extended by the two vertical starts. All their centers are still at positive height in the upper copy, by the original bounds and the uniform approximation. The reflected copy again clears them.

## 4. Matching actual flat seats on the two walls

We give the details of the small change in seat data needed in Section 3. Use the arclength parameter of the original U outline and cut out two short fixed open station intervals around the chosen attachment marks. We may prescribe an exactly straight seat on each of these intervals, keeping the closed planar curve arbitrarily close in $C^1$, the length and all material origins fixed, and the absolute planar curvature below $.996$.

Here is a construction which also allows a nonflat annulus. Use the two sign changes on the inside walls at distance $.01$ from the terminal arcs as in [the annulus proof](R940-a-full-isometric-annulus-through-both-inflections-of-a-travelling-U.md). The two seat intervals are disjoint from those two stations. In every remaining sector between the four seat ends and the two sign changes choose a signed polynomial $\psi$ of the desired sign, vanishing to order four at both ends and nowhere else. Use zero throughout each seat. Approximate the signed curvature step function as in Section 2 of that proof, fading it to zero in small neighborhoods of the cuts before division by $\psi$. On the sectors use positive polynomial approximations of the resulting nonnegative quotients plus a small positive constant, for instance Bernstein polynomials with coefficients depending continuously on pose. Multiply by $\psi$. The curvature error is arbitrarily small in $L^1$ by first taking the seats and the cutoffs short. The same three multiplicative variations give exact closure since an open fixed subarc of the first terminal arc is still available and curved. Thus the curvature and tangent approximations and the claimed flat seats follow. The seats have the fixed arclength parametrization, and their positions and directions converge to the original marked positions and tangents.

Use the analytic continuation of Section 3 of the annulus proof separately on each closed sector, with this $\psi$. The equations there are regular for these higher-order zeros as well. They give exact metrics
$$
                 (1-(\lambda u)^6\psi^5)^2 ds^2+du^2
$$
through $|u|\le Z$ and a fixed small extra interval, with $\lambda>0$ common and sufficiently small. At each zero the position is the vertical generator, the frame is constant along it, the second form vanishes together with its first derivatives, and the metric agrees through order three with the flat metric. Thus the sectors join in $C^3$ to one another and to the exact vertical products on the seats. Within the annulus the two-sign comparisons continue to hold. To see this, first use the approximating planar products. Their planar reach is uniformly greater than one by the principal rate bound, local graphical chord estimate and compactness away from the diagonal as in the annulus proof. Hence the planar two-sign argument of Section 2 applies. At fixed planar approximation the transverse deformation tends to zero in $C^2$, so strict two-sign separation persists by the quadratic short-pair argument of the logarithmic construction and compactness elsewhere.

Apply the small endpoint adjustments of Section 3 to the actual positions and frames at the top of the new $.70$ extensions, using the seat centers and horizontal tangents. Choose a strip width smaller than the straight widths available on both walls. In the coordinates of the flat collars the positions and frames then agree exactly across the entire ends of the strip. The two extensions are themselves vertical products with the same flat metric. For their comparisons with the annulus use the product separation at the seats. More explicitly, near a join both lie on one flat sheet. Away from it, the product of the approximating planar curve with the transverse interval, extended upward on the seats, has strict separation, which persists for small $\lambda$ by compactness. The bridge portion after the $.70$ cuts has uniform strict separation from the original annulus by Section 2, so the approximations of the two pieces preserve it as well.

The order of choices is permissible. The smoothing and endpoint map of the controlled paths first allow a fixed small tolerance in the centers and frames of the wall seats. Choose the planar approximation with errors inside that tolerance, then take the annulus deformation small. The positive strip width can be reduced after these choices, with affine end data on both sides. In particular the exact metric on the joined pieces is fixed throughout the motion.

All these pieces are embedded together. The strict two-sign test implies that distinct material points cannot coincide since their two unit normals would then give opposite centers at distance at most two. The end intervals are identified only once. One may round the boundary corners within slightly extended flat seats. In fact reserve a smaller width and an open extension of the whole prescribed portion by making the checks on slightly larger charts. At the four ends there are flat neighborhoods on which the straight side edges can be extended a little beyond a corner. The extra points retain separation by the local flat calculation and compactness away from the join. The result is an embedded sphere portion with four boundary circles. Topologically each band attaches along two disjoint intervals of one boundary component of the original annulus and splits that component into two, with consistent orientation by the frame data.

There is a visible change in the upper crossing relative to the old core. At the last pose its planar projection crosses the circle of radius $a$ since the first and last radii are $R$ and $r$. The crossing occurs below $y=0$, since the projection lies on the segment from $A$ to $C$ and both ends are strictly below that line. Its height is at most $Z+v+b<3.209$ for the unsmoothed path. Hence it enters the open unit neighborhood of the final spine times $[-2.40,2.40]$. This persists after the small perturbations. The position of this crossing differs from the particular pair in the two-mark test. The inward movement here concerns the new bridge itself.

## 5. Filling the four disks as embeddings

We include the embedding argument to specify which closing conditions are still needed. Initially the two reference strips are pieces of the ordinary rounded section of the left straight leg, translated along $y$ through a small width. The prescribed positions and first derivatives there, in transverse arclength and the straight seat parameter, are arbitrarily close to those of the reference section. This uses the fact that at zero relative angle $\ell=2b$ and the unsmoothed path and frame are precisely that section. The annulus is likewise $C^1$ close on its product chart. In these initial charts the central seat parameter in both strips corresponds to increasing $y$.

For detail, start with the initial $C^{1,1}$ level of the constant-width core, and extend the small displacement of the product annulus by cutting it off in the vertical product past the two boundaries. Use the exact seat continuation for a short fixed interval before the cutoff. On the reference strips the remaining displacement after subtraction then vanishes near each attachment. The initial leg has a product chart containing the whole transverse route and a fixed open $y$ neighborhood of the chosen station, since $y_*$ is strictly interior. A small $C^1$ displacement defined on a narrow strip extends across its two long edges in this chart with a $C^1$ bound independent of its width. For example at a right edge $x=w_0$ extend $F$ to $x=w_0+t$ by
$$
             2F(u,w_0)-F(u,w_0-\zeta(t)),
$$
where $\zeta(t)=t$ near zero, $0\le\zeta\le w_0$, with derivative bounded by two and constant past $t=w_0$. Use the reflected formula at the other edge, then cut off in the fixed larger chart. The support still misses the attachments. The two transverse routes have disjoint interior neighborhoods after these ends are omitted. The resulting $C^1$ perturbation of the initial embedded sphere is arbitrarily small, so is an embedding, by uniform local graph and separated-pair comparisons. It has the required surface on slightly larger prescribed pieces.

To obtain $C^2$ regularity on the rest, use a collar inside the extra prescribed surface and smooth elsewhere. One explicit method takes a signed $C^1$ defining function near this compact $C^1$ sphere, obtained by projections along a smooth transverse vector field. On the $C^3$ prescribed part that function is $C^2$ on a neighborhood. Convolve the defining function at a small scale and use a cutoff between it and the original entirely inside the extra regular neighborhood, keeping the original near the prescribed portion. The result is $C^2$ and $C^1$ close. The zero level remains an embedded sphere by the transverse coordinates and agrees with the prescribed pieces. The four complementary components are disks by the sphere topology and the preceding description of the patch.

The prescribed maps on the enlarged pieces vary continuously in $C^3$. To transport the closed sphere, on a short pose interval extend the displacement of the pieces from the first pose to a small normal neighborhood, multiplying by a smooth cutoff supported inside the larger charts. Use normal projection onto the pieces at the first pose. The resulting $C^2$ displacement of space is small in $C^1$, so adding it to the identity gives a diffeomorphism. The choices of neighborhood and pose increment can be made uniform by compactness of the enlarged family on a slightly smaller collar. Concatenating finitely many such intervals gives the desired continuity in $C^2$ without any time derivative assumption.

The initial diameter is arbitrarily close to the reference value below $9.97908$. The controlling initial and last chords from Section 1 of the wide U proof give the asserted material bound. At the last pose the annulus alone has diameter arbitrarily close from below to at least
$$
                 2b+a+\sqrt{a^2+(2H-e)^2}>11.5911 .
$$
This proves the unmarked bound from half the change in diameter. The argument supplies the four disks as embedded surfaces. The strict test (1) and the common metric were proved on the annulus and crossings, and a choice of the disks satisfying both requirements simultaneously is still needed.
