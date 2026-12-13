# Eighteen independently positioned patches and six controlled transverse geodesics on one thick sphere

**Proved.** There are smooth closed carriers as in the [all-direction comparison](R940-all-projections-with-both-terminal-normal-costs-on-the-half-diameter-equator.md) with a common metric on the whole equatorial band $|v|\le .05$, two independent arm clocks and
$$
      D_0<9.972,\qquad\inf\operatorname{reach}>1,\qquad
      \delta_{\rm mat}>5.012,\qquad\delta_{\rm E}>3.044.
$$
The two displacements use the same last pose. We retain the registered area form, enclosed volume, integrated signed mean curvature, the relative chord test and the all-direction end-normal test with any prescribed positive losses. The first form on the two remaining disks is still open.

The new freedom is **across** the band. In six disjoint material intervals of the equator, take a common label $x$ measured from the middle of the interval. All six use the following three closed patches, with the same $x$ range for the three heights.
$$
     |x|\le .12,\qquad v\in
        [-.05,-.047],\quad [-.0015,.0015],\quad [.047,.05].           \tag{1}
$$
The band can be extended slightly past their outer edges. For the fixed metric one has the following controls.

* At **all eighteen patches** one may independently prescribe any sufficiently small proper rigid displacements relative to their reference placements. This gives a neighborhood in $\mathrm{SE}(3)^{18}$ uniformly through the clocks. In particular each of the six upper pieces may undergo any small change of pose, with the pieces directly below it in the other two rows held fixed. Each displacement acts on a neighborhood of the whole corresponding patch. A single preparation also handles arbitrary finite families of patches with mutually disjoint compact ranges of $s$ in the inclined interiors defined below.
* In each of the six intervals take the unit speed geodesic normal to the central curve at $x=v=0$. Follow it on both sides until it exits the band. On these six complete arcs, independently, any smooth changes of the signed normal curvature functions that are sufficiently small in supremum norm are realized. This is a change of the signed ambient bending of true geodesics. At any finite set of distinct labels along them we can also prescribe the values in $[-.98,.98]$ simultaneously. The metric and the widths are fixed before the number or spacing of these labels is chosen.

The two bullet points describe options on the same band. On overlapping labels one must choose compatible prescriptions. Continuous or smooth parameter paths of the indicated data give continuous or smooth motions, respectively, for smooth spatial data depending continuously or smoothly in the corresponding topology. The available small displacements may shrink with the chosen losses in the geometric tests. The construction does not claim a large angular displacement at every patch.

## 1. An inclined ruled strip

Start with an orthonormal frame $T,E,N$, $T\times E=N$. For smooth functions $a,\mu,p$ of arclength $s$, integrate
$$
 C'=T,\qquad T'=pN,\qquad E'=(\mu-ap)N,\qquad
 N'=-pT-(\mu-ap)E .
$$
Keep $a,\mu$ fixed and allow $p$ to change. Introduce
$$
 D=aT+E,\qquad Y=C+vD,\qquad x=s+v a(s),\qquad
 d=1+va'(s)>0,\qquad J^2=d^2+(1+a^2)v^2\mu^2 .
$$
As $D'=a'T+\mu N$, the derivatives in the $s,v$ chart are $dT+v\mu N,D$. The metric in the $x,v$ chart and the normal are
$$
 g=dx^2+dv^2+\frac{v^2\mu^2}{d^2}(dx-a\,dv)^2,\qquad
 M=\frac{dN-v\mu T+av\mu E}{J}.
$$
The second form in the $s,v$ chart is
$$
      b_{ss}=Jp+\frac{d v\mu'-v^2\mu a''-a v^2\mu^3}{J},
      \qquad b_{sv}=\frac{\mu}{J},\qquad b_{vv}=0 .
$$
Therefore $K=-\mu^2/J^4$. These formulas follow by differentiation and remain valid through zeros of $p$. In particular there is no derivative of $p$ in any of the first two Cartesian derivatives of $Y$.

We use intervals with $a=8$. At $\mu=0$ on such an interval the metric in $x,v$ is Euclidean and the second form is $p(dx-8\,dv)^2$. Thus the nonzero principal curvature is $65p$ and the curvature in the transverse coordinate direction is $64p$. At
$$
                         |p|\le .01534                                \tag{2}
$$
the principal curvature magnitude is at most $.9971$, while the transverse control range extends to $.98176$ in each sign. These strict margins persist in the required forms for sufficiently small $\mu$ in $C^1$.

More precisely, take $\mu$ sufficiently small in $C^3$. In the constant-$a$ region the metric is close to the Euclidean one in $C^2$, so its geodesic in the statement has $dv/dl$ uniformly close to 1 and $dx/dl$ uniformly close to 0, for arclength $l$ increasing with $v$. This follows by integrating the geodesic equation from the center on the constant-$a$ chart, using its smooth local continuation through length $.051$ in either direction. Thus $s=x-8v$ decreases strictly from one end to the other and stays within $|s|<.41$ up to the two edge crossings. Its signed normal curvature has the exact form
$$
       k(l)=J\left(\frac{ds}{dl}\right)^2 p(s(l))+b_0(l),             \tag{3}
$$
where $b_0$ depends only on the fixed data. The coefficient is uniformly close to $64$ and $b_0$ to zero. Hence every value in $[-.98,.98]$ is realized with $|p|<.01534$. In (3) there is a single material geodesic for all placements.

## 2. Six intervals and the fixed chart

Use the smoothing of the changed arm in the linked result, before the modifications of its equator. Its ideal straight lengths are $P=1.554$ at the middle and $L=3.115$ at the end of each arm. On either terminal parallel the straight material interval common to all clocks has length
$$
                    L-b(F-G)=3.115-1.005(2.02-.90)=1.9894.
$$
Indeed each has fixed length $L$ and its two ends shift by the same signed amount as the turn changes. The two arms supply four such intervals. The outer and inner straights across the middle give two further intervals of length $2P$. Use identical smoothing choices on the arms, retaining the straight interiors. We may take six closed intervals of length $1.97$ inside these six common straight regions. The unmodified product has an open vertical buffer about our whole band. In each interval take $s=0$ at the interval center.

Choose $a=8$ on $|s|\le.56$, and $a=0$ near and beyond $|s|=.985$, with $|a'|\le19.5$. For instance smooth a linear transition over length $.415$ by a kernel of radius below $.004$ with equally distributed end buffers. The material chart is then a diffeomorphism through $|v|\le.0508$ since $d\ge1-.0508(19.5)>0$. Its $x$ range on the interval at fixed $v$ is again the original interval. At $p=\mu=0$ there the formula for $Y$ gives exactly the original plane strip in $x,v$ coordinates even in the transitions. The whole metric is strictly negatively curved on these six intervals when $\mu>0$.

The preimages in $s$ of the three height ranges in (1), taking all $x$ there, are
$$
        [.256,.52],\quad [-.132,.132],\quad [-.52,-.256].
$$
Enlarge each listed interval at both ends by $.035$. They stay disjoint and lie strictly within the constant-$a$ part. Within each enlargement reserve two small open intervals of $s$, one strictly before and one strictly after the indicated preimage. In these intervals we establish the independent pose controls.

## 3. Position and frame control with $p$ alone

Consider one reserved interval with constant $a=8$. Fix a tiny nonzero constant $p_*$ on a smaller interval, using a smooth cutoff in the reservation. Begin with $\mu=0$ there, then add two separated narrow positive pulses of $\mu$, each of small integral $\lambda>0$. Leave three open windows with $\mu=0$ and $p=p_*$ before, between and after the pulses. On each window $D$ is a constant vector $D_j$.

These three vectors can be made linearly independent. In the zero-pulse frame, $N$ turns in $D^\perp$ at constant speed $\sqrt{65}|p_*|$. Choose the pulses where the two old normals are nonparallel. Since $D'=\mu N$, the first-order increments of $D$ are the integrals of these normals against the two normalized pulse profiles. For sufficiently narrow pulses the two integrals are independent in $D^\perp$. Hence the determinant of the three $D_j$ has nonzero coefficient at order $\lambda^2$. This works for arbitrarily small fixed $|p_*|$ and then sufficiently small positive $\lambda$.

Infinitesimal changes of $p$ at fixed $a,\mu$ act by rotations about lines through $C$ in the direction $D$, up to an overall sign. Indeed the generator has $T$ variation $N$ and $E$ variation $-aN$, corresponding to angular vector $-D$. The frame after a point variation propagates by that rigid motion. Integration gives the derivative for a distributed change by variation of constants. In each of the three windows the projection of $C$ onto $D_j^\perp$ is a circular arc of positive radius since $T\cdot D_j=8$, $|D_j|=\sqrt{65}$ and $T'=p_*N$. Rotations at three points with noncollinear projections span a translation plane $D_j^\perp$ and one angular direction. This follows by subtracting the moments $C\times D_j$ in their infinitesimal rigid motions. The planes from two nonparallel $D_j$ span the translations. All three angular directions together span the rotations. Six point variations therefore have rank six, and smooth narrow bumps of $p$ at those locations retain the rank.

Add a sufficiently small smooth positive background to $\mu$ through each of the six straight regions. The invertible derivatives persist, by continuous dependence of the frame and the moments. This step gives $K<0$ also on the preparation windows. We may require the $C^3$ sizes of the pulses and the background to satisfy Section 1, by taking the pulse weights small after their shapes have been fixed.

One can strengthen the preparation without changing the metric afterwards. Before freezing it, approximate $p,\mu$ in $C^3$ by real analytic functions on $|s|<.56$, blending back with a smooth cutoff outside that interval and still in the original straight region. For example extend the smooth coefficients to compact support and convolve with narrow Gaussian kernels before the blending. Choose the errors small enough to retain positivity of $\mu$, all the rank statements and every strict size condition. On $|s|<.56$ the six coordinates of $(D,C\times D)$ are now analytic by the linear frame equation and integration. They span $\mathbb R^6$ as $s$ varies on **any** nonempty open subinterval. Indeed a linear functional annihilating them there would annihilate them throughout that connected analytic interval, contrary to the prepared ranks. Freeze the coefficients $a,\mu$ at this stage. In each reservation the inverse function theorem now gives an open set of arbitrary changes to the exit position and frame using only $p$. Its size is independent of the entering pose by rigid equivariance.

Use the first reservation of an enlargement to apply the desired rigid motion before its designated patch. With no change of coefficients across the patch, this same motion holds on its entire neighborhood in $s,v$. Use the second reservation to return to the reference exit pose. Thus interpretation in the common $x,v$ chart gives (1) with exactly the imposed displacements. These corrections operate on disjoint intervals, each restoring its own exit. The reference coefficients on the six intervals can be fixed independently of the clocks. Their reference poses belong to a compact set, so a uniform neighborhood of the identity in world coordinates works through all clocks. For any finite family with pairwise disjoint compact enclosing $s$ intervals in the same inclined interiors $|s|<.56$, take fresh small open control intervals in the adjacent gaps. By the analytic rank property one can again choose six bumps before and six after each patch. This applies to arbitrarily many separated heights over the same central $x$ label by reducing the patch sizes. The pose neighborhood may depend on the chosen family. The same reasoning permits changes of $p$ with small sup norm across a designated interval in addition to specifying its incoming pose, since the new exit can still be corrected. In that case the shape on the interval is determined by its new $p$.

## 4. Closing the band and changing the true transverse geodesics

Use the [single reserved interval of the changing-turn sphere](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md#7-smooth-carriers-and-one-ruled-band-almost-around-the-whole-body), away from all six straight regions. There $a=0$ and the preparation with three independent directors gives a rank-six derivative of the closure pose using only six fixed bumps of $p$. This preparation is made first. On its complement start with the reference planar $p$ of the smoothed rim. It vanishes on the six intervals. Changing $a$ there has no effect on the frame at $\mu=p=0$. Insert the preparations of Section 3 with arbitrarily small coefficients, taking the positive background of $\mu$ across the whole complement and tapering inside the reservation as in that construction. Restore exact closure using the six reserved bumps. In detail, integrating the downstream frame backwards specifies the required exit of the preparation. That exit differs uniformly as little as desired from its old value by the integral equations. The derivative of the prepared segment is fixed up to rigid motion. Its inverse supplies the changes through both clocks. All germs at the cut agree, since the controls have interior supports.

This makes a closed band, with a single fixed $a,\mu$ and the indicated metric throughout all controls. Section 3 now gives the eighteen independent placements on this band without affecting closure. For the separate geodesic controls use (3) instead. On each geodesic invert the strictly monotone map $l\mapsto s(l)$ and the positive coefficient in (3). Small changes of the six curvature functions thus require only small changes of $p$ on the six subintervals. Continue the changes smoothly with at most twice the supremum size to $|s|<.43$ and cut off there. One may use any smooth continuations onto small end collars, cutting them off before that bound is exceeded. On a compact family choose the collars for a common prescribed positive size bound. Correct closure by the reserved six bumps as before. This inverse depends on $p$ through the frame equations only and has no loss of spatial derivatives in its size condition.

For the full pointwise ranges compute the required $p_j$ at each label by (3). In the corresponding $s$ intervals use disjoint smooth bumps $\chi_j$ in $[0,1]$, equal to one at the labels. Replace the baseline $p$ there by $(1-\chi_j)p+\chi_j p_j$. All changes stay within (2). Their integral in absolute value can be made as small as desired by choosing the total support length small. Consequently $C,T,E,N$ stay uniformly as close as desired to their baseline by the integral equations, and the same is true of $Y$ and its first derivatives. The same six reserved bumps restore closure with small corrections, independently of the choice of targets. All supports and bump shapes can be fixed before making those choices. Thus the fixed metric gives the entire product of target intervals.

## 5. Transfer to closed carriers

We spell out why the large slope and the possible large second derivatives at selected labels do not impair the rolling radius. Use the exact band through a slightly larger height than $.05$ and cut back to the smoothed product within $.0508$. The cutoff is in fixed $x,v$ coordinates. The transition of $a$ has a fixed positive lower bound for $d$. With $p=\mu=0$ the inclined chart in a straight interval agrees with the plane in these coordinates. Thus the preparations and all sufficiently small pose or function changes are small in two derivatives by the displayed formulas, after the previously fixed cutoffs. Throughout the straight intervals the reference areas for the cutoffs are planar. The small position and frame errors from closure are already included in the two-derivative bounds.

For the larger changes in (2) the region with $|s|<.43$ has $a=8$ and the old strip is planar. The ruled chart has absolute principal curvatures less than $.9985$ by (2) and a sufficiently small choice of $\mu$. Its first jet remains arbitrarily close to the old one by the support choice and the small preparation. In the cutoff, the second derivatives in the common coordinates are convex combinations of the two old arrays with an arbitrarily small remainder from the first jets. The induced metrics and normals there are arbitrarily close, so the same statement holds for the second forms in orthonormal bases. The remaining parts have the original strict margin after small changes. This gives a uniform curvature bound strictly below one. The nearby-foot graph estimate and compact separation for distant feet from the [fixed-width construction](R940-full-signed-longitudinal-curvature-control-on-unshrinking-ruled-walls-of-the-rounded-sphere.md) now give embedded closed spheres with reach above one. In particular the argument does not require any uniform bound on the derivative of a curvature bump.

Use the same three independent normal variations inside each of the two complementary disks as in the changing-turn construction. They lie outside the low strip. Restore each disk area and the two contributions to volume and integrated mean curvature. The first jets have arbitrarily small errors and the second derivatives are bounded. The integrated mean changes by an arbitrarily small amount by freezing its first-jet coefficients at the reference surface and integrating the linear second-derivative difference by parts. Thus all corrections are small in two derivatives. Relative area registration is now available in each disk, since the fixed metric already holds in a collar of its boundary.

First choose the reference smoothing with strict room in all geometric comparisons. Then choose the small preparations, the control neighborhood and the bump support budget. The first-jet changes before area registration can be made uniformly arbitrarily small in these steps. This retains the strict diameter and the two displacement bounds, by the same labelled witnesses and endpoint diameter comparison as in the changed input. It also retains its relative chord comparison by integration along initial minimizing paths. The additive projection comparison follows by continuity on the compact direction and label sets as in the linked proof. Interior registration leaves both comparisons intact. This verifies the controls on genuine carriers, with the common-metric defect still confined to the two disks.
