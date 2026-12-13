# The entire middle cylinder is one moving hyperbolic annulus on the raised-wall sphere

**Proved.** Use the [sphere with the two inner walls at unit height](R940-a-unit-height-on-the-moving-inner-walls-of-the-two-turn-sphere.md). Replace the **whole** central cylinder $|x|\le .10$ by one moving exact annulus of constant curvature $-\mu^2$. It contains the entire Fermi strip
$$
           |w|\le .10,\qquad s\bmod S,\qquad
           dw^2+\cosh^2(\mu w)\,ds^2,\qquad S>13.94 .              \tag{1}
$$
Its central geodesic meets the moving equatorial geodesic twice, at right angles. At **each** meeting we may independently prescribe a spatial position and frame near the preparation and an outward principal curvature anywhere in $[4.96\mu,5.04\mu]$. The other principal curvature is $-\mu^2/p$. Both the full height-one inner walls and the full height-$.10$ outer walls retain a common metric together with both complete terminal caps. The whole closed sphere has just **four** complementary disks in this assignment. No uncovered strip between neighboring transverse annuli is needed.

The independent arm clocks still give
$$
 D_0<9.982,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.509
$$
on smooth embedded spheres with both displacements at the same final time. The area form, volume and integrated mean curvature can be fixed. The two-end projection test holds for every initial path between marked points and every target time. For any prescribed $M>1$ the preparation can be made with independent additional controls giving changes of absolute principal curvatures in reciprocal ratios greater than $M$ and less than $1/M$ on sets of positive area on this same central annulus.

Here the widths $.10$ in (1) and $1$ on the inner wall are in the original world units. The small constant $\mu$, the open pose neighborhoods and the area bounds are fixed before the frequency is taken large. The common metric on the **four disks** remains open.

## 1. Two propagation scales

Use the [two crossing charts](R940-closed-hyperbolic-transverse-annuli-with-independent-spatial-poses-on-the-two-turn-sphere.md), Section 1. On a wall write $x$ for arclength in the positive axial direction on the initial equatorial curve and $v$ for the signed distance parameter increasing upward. At the outer meeting let $\sigma=s$, at the inner meeting $\sigma=S/2-s$, in their respective neighborhoods, where the transverse geodesic goes up on the outer side. The fixed chart change in the crossing region is
$$
 \cosh(\mu v)\sinh(\mu x)=\sinh(\mu w),\qquad
 \sinh(\mu v)=\cosh(\mu w)\sinh(\mu\sigma).                         \tag{2}
$$
It identifies (1) with $dv^2+\cosh^2(\mu v)dx^2$. On fixed rectangles (2) differs from $(w,\sigma)=(x,v)$ by $O(\mu^2)$ in every fixed smooth norm. It takes $x=0$ to $w=0$, and $v=0$ to $\sigma=0$. As in that construction use the actual product labels $x,s$ of the cylinder, using $v$ in place of the signed $s$ near its two vertical portions. Pull back by (2) there and smoothly interpolate the coordinate differences back to zero for $1.78<|v|<1.84$. This fixed map of the material is a diffeomorphism onto its image for small $\mu$. It has $|w|\ge |x|$, also in the interpolation where the cutoff is between zero and one.

Use the [continuation and weak convergence estimates](R940-fixed-width-for-oscillating-curvatures-on-the-intersecting-closed-annuli.md), Sections 1–2. With the normal chosen so the initial first entry $a$ of the unit second form is positive, put
$$
 W_\pm=(b_1/\mu\pm1)/a,\qquad z_\pm=\mu W_\pm,\qquad
 c=(b_1^2-\mu^2)/a .
$$
Here $b_1$ denotes its mixed entry. Use the signs $z_+>0>z_-$. The absolute speeds are $|z_\mp|/J$, $J=\cosh(\mu\,\cdot)$ in the evolution variable. The source for each $z_\pm$ is
$$
                   -(J'/J)z_\mp(1+z_\pm^2).                       \tag{3}
$$
Consequently in any fixed bounded box the changes along characteristics over a bounded interval are $O(\mu^2)$ independently of the derivatives of the data. We use boxes with lower bounds on $|z_\pm|$ as small as a fixed positive multiple of $\mu$. All individual constructions have fixed $\mu>0$ and positive separation. The continuation proof applies through the indicated intervals by taking $\mu$ small in (3).

We need the exact reciprocal rule. For $u=z_+$ and $v_1=-z_-$,
$$
 a=2\mu/(u+v_1),\quad b_1=\mu(u-v_1)/(u+v_1),\quad
                 -c=2\mu u v_1/(u+v_1).
$$
Exchanging the two unit directions and reversing the normal changes the two absolute $z$ values to $1/u,1/v_1$ in some order. The order can depend on direction conventions. This identity is used on $x=0$ in (2), where the directions really are exchanged. For fixed $\mu$ the range $l<|z_\pm|<L$ of the prescribed signs is given by linear inequalities in $a,b_1$ with $a>0$. It is thus preserved by convex interpolation of those two entries.

On the horizontal chart take the outward normal and nominal initial value $p_0=5\mu$, $b_1=0$. The corresponding explicit surface is (2) of the crossing construction cited above. Its transverse geodesic has **inward** signed curvature
$$
       f_*(v)=\frac{J''(v)}{p_0\sqrt{1-(J'(v)/p_0)^2}}
                         =.20\mu+O(\mu^3).                          \tag{4}
$$
Thus horizontal speeds are near $.20$ and transverse speeds are near $5$ on the vertical portions. The following strict inequalities explain the sizes used below,
$$
 \begin{split}
 5.08(.36)&<1.86,\\
 .204(1.71)&<.355,\\
 1.075+5.08(.115)&<1.68,\\
 .115+.204(1.075)&<.355 .
 \end{split}                                                       \tag{5}
$$
Small coordinate errors in (2) can be absorbed throughout. In particular it is possible to solve the two Cauchy problems with overlap reaching both the full central width and the raised inner wall.

## 2. Stationary preparation without straight segments

Begin with the symmetric smoothed vertical section used in the two-turn construction, with straight vertical portions through absolute height $1.89$ and actual circular subarcs on both rounded ends. Take its nonnegative curvature $f_0$ with inward normal symmetric in both axes, with just two long intervals of zeros, half-periodic in arclength and of total integral $2\pi$. The section can be chosen with curvature at most $1/1.004$ by the even smoothing of the original arclength curvature. The section has two semicircles and two vertical intervals of length $2(1.91)$ before smoothing, giving
$$
                          S=4(1.91)+2\pi(1.004)>13.94 .
$$
We use this actual value or an arbitrarily close one.

First use a smooth profile $f_\mu$ equal to (4) on both vertical parts through $1.86$. One may add (4) to $f_0$ through the straight parts, tapering only after $f_0$ is strictly positive, and remove the added integral by symmetric smooth bumps in the circular parts. Keep open circular intervals unchanged. This gives
$$
            .1997\mu\le f_\mu\le .997
$$
for sufficiently small $\mu$, with convergence to $f_0$ in every fixed smooth norm. Next make the positive real analytic approximation of [the straight-segment criterion](R940-a-straight-segment-in-the-geodesic-development-of-an-analytic-oval.md), Section 3, preserving symmetries and total integral and avoiding all simultaneous equalities $f'=0$, $2f''=f(f^2+\mu^2)$. Denote the result by $f$. This approximation can be arbitrarily close in any prescribed finite number of derivatives for each fixed $\mu$. Use $.1996\mu\le f\le .9975$.

Integrate the resulting closed convex section in its original plane centered at the original symmetry center. On it take the transverse Cauchy data $a=f$, $b_1=0$, with constant unit vector in the positive axial direction across the section. The complete frame and position return. By (3) the solution exists through $|w|\le .36$ for both the smooth and analytic data. Indeed the two absolute $z$ values start at $\mu/f$, and stay in
$$
                  \mu/.998<|z_\pm|<5.04 .
$$
The signed entries thus satisfy $a<.998$, $-c<5.04\mu$, $|b_1|<\mu$, with a strict shape margin. The analytic preparation has no straight segment anywhere in this solution by the cited criterion.

We check convergence in two derivatives to the original product in the part used for the surface. As $\mu\to0$, $b_1,c$ tend uniformly to zero. Write $a$ as the harmonic mean of $1/|W_+|$ and $1/|W_-|$. These quantities differ from $f$ at their respective initial feet by $O(\mu)$ since the source for $W$ is $O(\mu)$ and $|W|$ is bounded below. Near any point where $f_0>0$ both feet converge to the given arclength label on the fixed width. Indeed extend the data from a small initial interval there with $f$ bounded below by a fixed positive number. The extension has speeds $O(\mu)$, so uniqueness gives coincidence on a smaller interval through the width. For this use of finite propagation one can take the difference equations with the extension speeds on the left. The speed differences multiply bounded derivatives of the other solution for each fixed $\mu$, sufficient for uniqueness on that cone.

At any limiting label where $f_0=0$, one of the feet has limiting label in that same zero interval. The two feet are on opposite sides of the label, and their travel is at most $5.04(.36)<1.82$. From every point of such an interval the distance to one of its ends is at least $1.89$. Use the foot on that side, also for sequences approaching an endpoint. Thus the harmonic mean tends to zero there. Compactness proves $a\to f_0$ uniformly. Integrating the frame and using convergence of the metric now proves the asserted two-derivative convergence, including after the fixed material change.

### The horizontal initial data

For $f_\mu$ before analytic approximation, the transverse solution agrees with the explicit model of (4) wherever
$$
                         |\sigma|+5.08|w|<1.86
$$
near either meeting. This is uniqueness for the transverse problem from its common data on $|v|\le1.86$. The explicit model in the second chart has positive first entry in the inward convention on this region and the same speed bound for small $\mu$. For instance its diagonal entries divided by $\mu$ tend uniformly to $.20,-5$ there after the exchange and reversal, and the coordinate directions differ from the exchanged directions by $O(\mu^2)$.

Now extract the actual horizontal geodesic data from the analytic annulus on $v=0$, $|x|\le .36$. At $v=0$ the two distances $w,x$ agree. The first signed entry in the outward convention is arbitrarily close to $5\mu$ in fixed smooth norms for fixed $\mu$, by (5) and the analytic approximation. The mixed entry is exactly zero by the height reflection. Indeed the reflected data with the profile parameter reversed give the same section, cross vector and initial frame by the symmetry, so the solutions agree by uniqueness. The horizontal curve is in the reflection plane and the transverse vector is vertical there.

Keep these actual entries through $|x|\le.355$, interpolating the first entry smoothly to $5\mu$ by $.36$. Integrate the curve and frame from the meeting in both directions. Solve the horizontal Cauchy problem on $|v|\le1.71$. Its speeds are less than $.204$, and it is arbitrarily close in any required fixed derivative order to the explicit model for fixed $\mu$. In particular it has **no straight segment** in the horizontal region used below. To see the stability needed here, in the constant model the $Z_i$ of Section 1 of the straight-segment criterion equal $-J'$, and $D_j Z_i=-J''$ everywhere. Hence sufficiently close smooth data for fixed $\mu$ leave no simultaneous zero, by that same local test.

The extracted solution coincides exactly with the analytic annulus along $x=0$ through $|v|\le1.71$ and on $|x|\le.115$, $|v|\le1.075$. For the first assertion a backward cone to the horizontal data has $|x|\le.204(1.71-|v|)$, for the second $|x|\le.115+.204(1.075-|v|)$. On these cones the nominal solution is in the model region since $|\sigma|+5.08|w|<1.86$, by (2). Thus the analytic approximation makes the re-expressed annulus a smooth solution near the explicit horizontal solution on both cones, with the required noncharacteristic entry. The identical initial data and (5) give equality. This argument takes the approximation accuracy after fixing $\mu$, so there is no assumption of a uniform stability constant as $\mu$ tends to zero.

### Placement and the stationary length test

Take the preparation of Sections 1–4 of the raised-wall proof, before relative area registration. We detail the stationary portions used here. As in Section 6 of the [two-turn proof](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md), use constant small signed curvatures along the straight leads outside the rigid collars, making the pose corrections near the bends. All adjustments and the influence of the variable arm data can be kept away from $|x|\le .48$. Indeed $P=.97$ and the propagation on these old prepared walls can be made arbitrarily slow for every fixed smooth choice of their data by choosing their hyperbolic parameter sufficiently small. Keep the entire $|x|\le .48$ portion stationary in the original material, using fixed cutoffs of the changes into the old product there. This can be done before any of the subsequent changes and to the accuracy needed in the raised-wall proof. The old hyperbolic parameter can be chosen equal to the $\mu$ here, after the old smooth preparations are fixed. In the center we always use the original product labels.

Insert the stationary horizontal solutions on $|x|\le .31$, $|v|\le1.075$, interpolating the position differences back to zero by $|x|=.42$ and $|v|=1.14$. Then put the entire stationary annulus on $|x|\le.107$, interpolating it back to the preceding surface by $|x|=.114$. On the low parts the two solutions are equal, as just shown. These changes are small in two derivatives as the preparations approach the product, since all cutoff widths here are fixed. They are stationary in every arm pose. The terminal caps, the central cylinder, both full raised rims and the larger neighborhoods of all the equality wedges in Section 4 of the raised-wall proof still have a common metric. In particular the full stationary portion can be included in the common neighborhoods. The three integral properties are retained by the previous corrections since these changes in the center add the same contributions in every pose. One can perform the final relative registration later.

This stationary preparation satisfies the exact projection test of the raised-wall proof and has strict geometric margins. We may require additionally that every equality path is in the interior of the original common neighborhoods and is straight in the target. Here the common neighborhoods include the old wedges and the whole stationary center. To recall the compactness argument, choose the surfaces approaching the ideal one with fixed open buffers for its equality paths. The new changes are in the stationary region, arbitrarily small in two derivatives after the section smoothing. A sequence of equality paths outside the common neighborhoods would limit to an equality path for the ideal test outside its buffers, impossible by the equality localization there. Inside the common neighborhoods the target has the same length and the normal speed is strictly below one. Equality then requires straight travel. Fix this stationary preparation.

## 3. Independently moving both meetings

Use the original outward convention for the horizontal data. Denote the first entry on $v=0$ by $p_*(x)$, at each of the two meetings separately. We have arranged $|p_*(x)/\mu-5|<.0001$. At each meeting prescribe a nearby spatial position and frame, independently, and any $p_i\in[4.96\mu,5.04\mu]$. On the data take
$$
      a(x,0)=p_*(x)+(p_i-p_*(0))\chi(x)\cos(nx),\qquad b_1(x,0)=0,
                                                                    \tag{6}
$$
where $\chi$ is a smooth cutoff between zero and one equal to one near zero and supported in $|x|<.004$. Integrate from the prescribed pose in both directions, and on each side use six small controls of the two entries in $.006<|x|<.014$ to restore the exact incoming or outgoing position and frame there. The rank calculation is Section 1 of the crossing proof, with the circular base arc of curvature $5\mu$. Its rank persists for our sufficiently close smooth approximation at fixed $\mu$. Before these corrections the extra angle of (6) is $O(1/n)$ by integrating once by parts, so all the corrections tend to zero as the pose changes and $1/n$ go to zero, uniformly in the curvature choices. The same fixed local inverse for the end pose works throughout.

On the initial line $\mu/a$ is between $1/5.041$ and $1/4.959$ before these corrections. Taking the pose changes small and the frequency large after fixing $\mu$, we have throughout $|v|\le1.71$
$$
                     1/5.06<|z_\pm|<.204
$$
by (3), with arbitrarily small losses from the initial bounds as $\mu$ decreases. In particular the horizontal solutions exist with a strict curvature bound and their changes vanish outside $|x|<.25$ through $|v|\le1.14$, since $.014+.204(1.14)<.25$. The frame and position there agree by vertical integration from the unchanged data. By Section 2 of the fixed-width proof the immersions converge in $C^1$ on compact sets to the stationary horizontal solutions as the pose changes and $1/n$ tend to zero. All initial entries converge weak-* as required, and the data have been extended constantly outside a fixed interval.

### Closing the true transverse geodesic

Take the actual data along $x=0$ from both walls through $|v|\le1.68$, interpolating the first and mixed entries of the transverse Cauchy problem back to the preparation by $|v|=1.70$. These use the inward normal and the signs of $s$ in (2). The reciprocal rule bounds both absolute $z$ values above by $5.06$ on the extracted data. These two second form entries converge weak-* on this **line**. They are the inward normal dotted with the derivatives in signed arclength of the transverse geodesic tangent and its unit cross vector. First jet convergence and bounded derivatives imply the assertion by integration by parts. In particular one does not need the mixed entry to stay zero away from the meeting point.

On each remaining half profile the initial position and frame integrated from one meeting converge uniformly to the preparation. This follows from the linear frame equations, bounded coefficients and weak convergence, by passing to the limit in a uniformly converging subsequence. Restore the pose required at the other meeting by six small corrections on a previously unmodified circular subarc of the pre-analytic section. The same rank persists by the chosen approximation. Leave a separate interval there for a periodic cut. The corrections tend to zero in smooth norms. Thus the curve, frame and coefficients close smoothly over the entire circumference. On the two extracted germs the resulting data agree with the real horizontal solutions by integration from the respective prescribed poses.

Throughout this transverse Cauchy problem we can impose
$$
               \mu/.999<|z_\pm|<5.08,\qquad |w|\le .12 .            \tag{7}
$$
Indeed the prepared data satisfy strict interior bounds by Section 2, the extracted data by the reciprocal formula and the horizontal bounds. The interpolation of the two entries preserves the inequalities. The corrections can be taken arbitrarily small relative to the fixed $\mu$, and the source cost is $O(\mu^2)$. Hence the solution is a complete smooth periodic annulus with strict shape bound by Section 1, and the propagation bound in (5) holds.

For convergence of this annulus to the stationary one we explain the cut needed for the weak convergence argument. Its data agree on an open subarc with the stationary analytic data, which need not be constant there. Choose the cut inside a compact portion of a surviving circular interval of the pre-analytic section. In this portion $f$ is bounded below by a fixed positive number. Extend a smaller neighborhood of the cut by positive data bounded away from zero, with zero mixed entry. The extension speeds are $O(\mu)$ and therefore its solution lies in common domains of dependence at the cut throughout $|w|\le.12$. This leaves a common unchanged collar. The cut can now be made on the covering line with a copy of the collar on either side. Extend each copy in the same smooth way to identical constant data, still satisfying the strict initial bounds for (7). Uniqueness on the smaller collars gives the periodic problem there and on the interval between them, independently of these extensions. In particular the anchor with zero mixed entry in the fixed-width argument can be taken far out in the constant extension. The argument proves $C^1$ convergence on the whole annulus. Equivalently one can retain several periods before cutting, since the speed bound is uniform.

### The overlap at fixed width

At a point of the horizontal solution in the crossing chart the entries of the second form are $O(\mu)$ and both diagonal magnitudes are bounded below by fixed multiples of $\mu$. The change of directions in (2) differs from the exchange by $O(\mu^2)$ on fixed rectangles. Thus after exchange and reversal the absolute $z$ values differ by $O(\mu^2)$ from the two reciprocals, by the formulas in Section 1. In particular these re-expressed solutions have the correct strict signs and transverse speeds below $5.08$ for small $\mu$. This is a value estimate, independent of curvature derivatives.

For all $|x|\le.115$ and $|v|\le1.075$, the transverse domain of dependence now lies in the actual prescribed interval through $1.68$ by (5). The horizontal solutions are available on the entire needed cone by (2) and their extension through $1.71$. Consequently the two immersions coincide **exactly** by uniqueness. This proves compatibility across both crossing regions at once, even though the two spatial frames need not be related by a rigid motion of the original preparation.

## 4. Large curvature ratios on the same annulus

There is room for further independent controls on the initial transverse geodesic. For example, in each of the four signed vertical intervals $1.72<|\sigma|<1.78$, choose a smooth cutoff $\chi_1$ between zero and one supported inside the interval and equal to one on a subinterval. In that interval before restoring the end poses, change the prescribed first entry by
$$
                    \gamma\,\chi_1(\sigma)\psi(n\sigma),\qquad
                               0\le\gamma\le .8,                    \tag{8}
$$
leaving the mixed entry zero. Here $\psi$ is smooth periodic of mean zero with an open plateau of value one and $-.0005\mu\le\psi\le1$. A narrow bump of height one with a plateau, after mean subtraction and normalization, suffices. The analytic approximation of (4) was chosen so the old entry here is between $.1996\mu$ and $.201\mu$. Thus the new one lies in $[.1992\mu,.81]$ for small $\mu$. These data satisfy (7) with room for (3). The changes again converge weak-* to zero, the same six corrections work on each half and the overlap proof is unchanged. All conclusions on the annulus remain valid.

At $\gamma=.8$ the initial $|W_\pm|$ on the plateaus in the subinterval are less than $1.26$. Their changes along characteristics are $O(\mu)$ by (3) even with the larger bounds elsewhere. At meetings of one characteristic of each kind from those plateaus the first entry is greater than $.70$ for small $\mu$. These meetings occupy an area bounded below independently of $n$ in $0<w<.01$. To recall the argument, take a short fixed interval inside the subinterval, of length less than $.01$ times a common positive lower bound on the absolute speeds. All ordered pairs of labels in it with the $+$ label on the left meet before $.01$ and stay between the labels. The set of ordered plateau pairs has measure bounded below by periodicity. The Jacobian from meeting points to label pairs has an upper bound independent of $n$ by formula (3) of the fixed-width proof. The meeting area is therefore bounded below in (1).

In the preparation the second form is $O(\mu)$ on these sets. Indeed on the smaller signed interval and $|w|<.01$ the domain of dependence lies in $|\sigma|<1.86$, with initial $f$ close to (4). Take $\mu$ small enough initially for the resulting ratio of larger principal magnitudes to exceed the prescribed $M$. The smaller absolute principal curvature changes by the inverse ratio since $K=-\mu^2$ at those very same labels. This motion may start at the preparation by prescribing $\gamma=0$, the original poses and $p_i=p_*(0)$ in (6). It can be superposed on the arm motions leading to the asserted macro displacements.

## 5. Whole-surface placement and the four disks

Make the moving replacements by the fixed cutoffs of Section 2. In the horizontal charts keep the changes through $|v|\le1.075$ and cut off by $1.14$. The moving changes already vanish by $|x|=.25$ there. Then insert the moving annulus through $|x|\le .107$ and taper as before by $.114$. By the overlap argument both maps are identical on the common low region. The entire marked $|x|\le .10$ thus has one exact metric, including (1), as do the two wall bands through their marked heights and the unchanged complete caps. The horizontal geodesic through each meeting continues all the way around the equator. On the moving part it is the geodesic of the horizontal Cauchy problem. Outside the moving supports it was already geodesic by height reflection. The mixed entry at each meeting is zero, so the prescribed entries are principal. The two geodesics intersect orthogonally by (2).

The motions converge to the stationary preparation in first jets as the pose changes and $1/n$ tend to zero, uniformly for the indicated curvature ranges. Their second derivatives stay bounded since the solved charts have fixed smooth metrics and bounded shapes. In a cutoff the second forms are convex combinations up to $o(1)$ in the common limiting tangent frame. The other terms involve first jet differences times derivatives of fixed cutoffs. Thus the uniform strict shape bounds persist. As in Section 4 of the fixed-width proof, local graphs and the strict normal-chord inequality away from short chords give embedding and reach above one throughout. The displacement and diameter margins also persist. The integral corrections of the raised-wall proof can be used on precisely the same three unused patches per disk. In particular the integrated mean curvature converges by freezing its coefficients at the old first jet and integrating by parts once, as in that proof. Relative area registration still works since the hard regions have larger open collars with the exact common metric. There are exactly four complementary disks since the whole original middle cylinder remains assigned.

It remains to justify the exact length test. In the unregistered material all moving changes before the remote integral corrections lie in $|x|\le.25$. Consider a nonconstant equality path of the stationary baseline. It is straight in the target and lies in the larger common region, so avoids the remote correction supports. It cannot have an endpoint in the central cylinder, which is in the interior of the straight-free annulus. Nor can it have a low-band endpoint with absolute axial world coordinate at most $.28$. Such an endpoint lies either in the straight-free annulus or inside the straight-free horizontal chart through $|x|\le.31$, $|v|\le1.075$.

Here and for the following separation one may take the preparation sufficiently close to the product that axial material and world coordinates differ by less than $.005$ through the central stationary portion. The arms beyond that portion do not return to the axial interval $[-.30,.30]$. Along the straight leads this follows from their positions, then up to angle $\pi/2$ by increasing first coordinate of the parallels. Beyond that angle use the bound $E_1(A)-b>1.03$ from Section 1 of the two-turn proof, also valid for the complete terminal caps before smoothing. In particular the world plane of axial coordinate zero meets only the straight-free annulus.

Thus both endpoints of the nonconstant equality segment have absolute axial world coordinate greater than $.28$. They cannot be on opposite sides since the segment would meet the annulus. On the same side the whole segment stays beyond $.28$, so it avoids the closed supports of all the moving changes in the center. This proves the needed localization without requiring the unused high parts just outside (1) to remain stationary.

Finally, if projection violations occurred as the pose changes and $1/n$ tended to zero, compactness of the initial paths of bounded length, the clocks, directions and marks would give equality in the stationary test, exactly as in Section 6 of the crossing proof. At a constant limit the fixed larger common neighborhoods suffice. At a nonconstant limit the preceding localization keeps the entire approximating paths in the unchanged common regions. In either case their transport has the same length, with normal speed below one, which proves the projection inequality and contradicts a violation. Registration preserves the test since it fixes the marked labels.

All joint limiting arguments give a fixed positive pose neighborhood and a common frequency threshold. Otherwise there would be a failing sequence with $1/n$ and pose changes tending to zero. For each fixed sufficiently large integer the controls can be chosen smoothly in time. This proves the claims for the full moving central annulus, without any claim of a metric error bound on the four remaining interiors.
