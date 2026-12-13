# A smooth elliptic and hyperbolic material prescription along every changing turn

**Proved.** On the [concave taper sphere](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md), one can use a common metric with **strictly positive Gaussian curvature over the entire moving lengths**, including the changing angular joins. This applies to both outer and inner walls on both arms. There are no periodic restarts in longitude and no moving seams in this prescription. For example the following simultaneous assignments work.

* On the full two-turn interval of each wall take $K\ge .999\mu^2>0$ through absolute height $.70$ outside and $1.65$ inside. The combined strictly positive area is greater than **53.65**. The two principal curvatures can have substantial reciprocal changes there.
* Take the original height assignment on the rest of the equator and retain the whole transverse middle cylinder and rigid ends. The connected common region has area greater than **76.96**. The curvature passes smoothly between signs in the material, including the switch from the negative metric of the middle cylinder to the positive moving wall.
* More generally on each of the moving pieces a fixed small curvature profile may depend analytically on longitude and smoothly on height. Its sign may vary in either variable. The construction only needs smallness of the common scale chosen after the profiles are fixed.

The two independent clock ranges, the simultaneous bounds
$$
       D_0<9.964,\qquad \inf\operatorname{reach}>1,\qquad
       \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.517
$$
and the global area form, volume and integrated mean curvature prescriptions can be kept. The [middle to outer test](R940-the-entire-raised-middle-to-outer-rim-test-across-the-tapered-shoulder.md) continues to hold with its original labels. Four disk interiors still need the full metric. We do not lock the outer wall up to the [two high marks requiring a change of the initial cap](R940-the-angular-momentum-of-the-normal-path-adds-a-real-shoulder-length-cost.md).

The local issue is that Cauchy continuation of fixed-metric immersions through positive curvature can require analytic data. Such data cannot in general be cut off in an analytic chart. We give a smooth prescription with a shrinking interval of complex continuation near the ends. The physical height of the solution stays fixed up to the two ends. The allowed Gaussian curvature approaches zero sufficiently fast at those ends. Elsewhere a positive interval in longitude can be genuinely elliptic at **every** height, including the equator.

## 1. A signed curvature prescription on an open interval

Take a fixed interval $(a,b_*)$ of longitudes $x$ and $|v|\le V$ with $V$ fixed. The initial curve in space is planar of unit speed, with signed curvature $p(x)$ in $X_{xx}=pN$, and initial second tangent the constant unit perpendicular to the plane. Let
$$
 k(x,v)=\exp\left(-\frac{\sigma}{(x-a)^2}-\frac{\sigma}{(b_*-x)^2}\right)k_0(x,v),
       \qquad K=\mu^2 k ,\qquad \sigma>0 .                          \tag{1}
$$
We use metric $g=J^2dx^2+dv^2$ with
$$
 J_{vv}=-K J,\qquad J(x,0)=1,\qquad J_v(x,0)=0 .
$$
In particular this gives exactly the prescribed Gaussian curvature and the initial curve is a geodesic.

Assume $p$ is smooth up to the real ends, bounded away from zero, and $p,1/p,k_0$ are holomorphic and uniformly bounded in the disks about each real $x_0$ of radius
$$
          4d,\qquad d=c\min(1,x_0-a,b_*-x_0),
                    \qquad 0<c\le1/40.
$$
For $k_0$ assume this for all fixed orders of height derivatives as well, with the corresponding bound at each order. Smooth compact real parameters may be included with the same condition on their derivatives. For sufficiently small $\mu>0$ there is a smooth immersion of the entire closed rectangle up to the endpoints, with second form entries
$$
                  (A,B,C)=(p,0,0)+O(\mu^2)                          \tag{2}
$$
in the orthonormal frame in increasing $x,v$ directions. The estimate holds in every fixed derivative norm. **The errors vanish to all orders at both ends**, exactly for fixed $\mu$. The immersions match the jets of the corresponding vertical products there. A version with the exponential factor at just one end holds with the same estimate and matching at that end, provided the coefficients have a regular analytic extension at the other end.

Here is a proof with the dependence on the interval made explicit. Write $\tau=1/A,\ u=B/A,\ q=J_v/J$. Gauss gives $C=(B^2+K)/A$, and Codazzi as in the [smooth passage to the ruled wings](R940-switching-smoothly-to-ruled-wings-on-over-76-units-of-the-two-turn-sphere.md), Section 2, gives
$$
 \begin{split}
 u_v &= J^{-1}(u u_x+K\tau\tau_x+K_x\tau^2)-q u(1+u^2+K\tau^2),\\
 \tau_v &= J^{-1}(u\tau_x-\tau u_x)+q\tau(1-u^2-K\tau^2).
 \end{split}                                                       \tag{3}
$$
The initial data are $u=0$ and $\tau=\tau_0=1/p$. This equation uses neither a division by $K$ nor a choice of its square root.

For a fixed real $x_0$ put $z=(x-x_0)/d$. There are constants $c_1,C_1>0$ independent of $x_0,\mu$ such that, with
$$
            \eta=\mu\exp(-c_1/d^2),\qquad h=\eta/d,
$$
we have on $|z|\le 2$
$$
          |K|+|K_z|+|J-1|+|q|\le C_1\eta^2 .                      \tag{4}
$$
In fact in the disks of radius $4d$ the real parts of each reciprocal squared distance to an endpoint are at least half their value at the center, by the bound $4c\le1/10$. One can use $c_1=\sigma c^2/8$ with a fixed additional constant when $d=c$. Cauchy's estimate supplies the derivative. Twice integrating the ordinary equation for $J$ gives the remaining estimates for small $\mu$. These statements hold in fixed height derivative orders. For the one-end version drop the other distance from the definition of $d$, working on a smaller rectangle in the regular end extension if necessary.

For $W=(u/\eta,\tau-\tau_0)$ the system in the disk takes the form
$$
 W_v=h\big(\mathcal A(z,v,W)\,\partial_z W+\mathcal B(z,v,W)\big),
                   \qquad W|_{v=0}=0 .                            \tag{5}
$$
On $|z|\le1$ and the unit polydisk of $W$ the coefficients are holomorphic in $z,W$ with a bound independent of $x_0,\mu$. For instance the terms $K\tau\tau_x/\eta$ and $K_x\tau^2/\eta$ in the first equation use just $K/\eta^2$ and $K_z/\eta^2$ after removing the factor $h$. The derivative of $\tau_0$ in $z$ is uniformly bounded. The $q$ terms obey (4). Both matrix and vector coefficients are polynomials in $W$.

## 2. The continuation estimate

We include a majorant argument so no analytic dependence in $v$ is needed. Freeze the coefficients on the right of (5) and expand the solution with a formal scalar $h_*$ in place of the leading multiplier $h$. Successive integration in $v$ determines the expansion uniquely. The coefficientwise absolute values of the Taylor series of each entry of $\mathcal A,\mathcal B$ in $z,W$ are majorized by
$$
                  \frac{M}{(1-z)(1-W_1)(1-W_2)}
$$
for a uniform $M$, by Cauchy's estimate. For $s\ge0$ small consider
$$
 Z_s=\frac{M(1+2Z_z)}{(1-z)(1-Z)^2},\qquad Z|_{s=0}=0.
$$
This scalar solution is holomorphic in a fixed bidisk about $s=z=0$. Indeed it is given by the implicit equation
$$
       M s=\int_0^Z (1-z-2Z+2t)(1-t)^2\,dt .
$$
Its differential in the unknown at $s=z=Z=0$ is one. Differentiation gives the displayed equation, also seen by keeping $z+2Z$ constant on a characteristic. All Taylor coefficients of $Z$ are nonnegative by the recursion. For each component of $W$ the expansion in $h_*,z$ is majorized by $Z(|v|h_*,z)$. This follows by induction on powers of $h_*$ using the integrated equation, since products, sums and $z$ differentiation preserve coefficientwise majorization, and the integration of $|v|^j$ gives the divisor $j+1$. This works separately on the two sides of $v=0$.

As $\sup_{x_0}h=O(\mu)$, this proves existence on $|v|\le V$ on a smaller fixed $z$ disk at every center for a **single** sufficiently small $\mu$. The solution is $O(h)$ in the variables $W$ there, also for any fixed number of $z$ derivatives on a further smaller disk. The equation gives smoothness in $v$. These constructions depend smoothly on the auxiliary parameters. For detail, one may complexify a finite number of independent linear variations of the bounded coefficient functions of $(z,v)$ in the polynomials $\mathcal A,\mathcal B$. The same majorant with a slightly larger $M$ gives a normally convergent series on a fixed polydisk for these variations in the uniform norm. Each coefficient is a finite integral of polynomial expressions in the data and their $z$ derivatives. Cauchy estimates in the variations give bounded multilinear derivatives in every fixed order on the smaller disk, including the corresponding Taylor remainders by taking one further order. This proves smooth dependence along the real parameter maps with the indicated derivative bounds.

The local solutions agree. For example on a complex disk strictly inside an overlap, apply the original equations to the difference of the two solutions. On a smaller disk with radius reduced by $\Delta$ the bound for the difference of the right hand sides is at most $C(1+1/\Delta)$ times the difference norm on the larger one, by Cauchy's estimate. At fixed parameters $C$ may depend on the overlap and on the two smooth solutions. Start with zero difference at $v=0$ and iterate the integrated inequality $n$ times, shrinking by $r/n$ per step for a fixed total loss $r$. The factor $[C(1+n/r)|v|]^n/n!$ tends to zero on a short interval independent of $n$. By holomorphic identity the agreement extends to the overlap on that interval. Repeating with the same bounded data gives equality through the whole height.

Now $u=O(\eta h)$ and $\tau-\tau_0=O(h^2)$ in the local scaled coordinates. The second estimate improves the first majorant estimate by substituting the bound for $u,u_z$ in the second equation of (3) and integrating, using $q=O(\eta^2)$. The same estimates for all fixed $z,v$ derivatives follow by further Cauchy estimates and (3), and for auxiliary parameter derivatives by the preceding bounds. Returning to $x$ costs at most one factor $1/d$ per derivative. The exponential decay therefore gives (2) and the exact flatness of its error at both ends. In particular $\tau$ stays away from zero. Solving the compatible frame and position equations now gives the immersion, with the prescribed planar initial data. The jets of the frame and position at either end agree with those of the vertical product by integration in $v$, since the metric and second form jets agree there. This finishes the proof of Section 1.

## 3. Closing the equatorial data and returning to the original negative solution

Recall the dimensions of the [extended common walls](R940-switching-smoothly-to-ruled-wings-on-over-76-units-of-the-two-turn-sphere.md). With $b=1.004$ and $\epsilon=+1,-1$ for outside and inside respectively, use arclength $x$ measured from the middle. The full moving intervals in the ideal geometry are
$$
       I_\epsilon=[.97,.97+6.5+\epsilon\,1.95b].
$$
Extend each by $.03$ at each end to obtain the interval $(a,b_*)$ in (1). On it start with $k_0=1$, $\sigma=10^{-7}$. The exponential is greater than $.999$ on all of $I_\epsilon$. Use $V=2$ for the auxiliary Cauchy solutions here. Later use fixed cutoffs inside the available vertical products. The extension in longitude is solely into the straight pieces.

We specify how to arrange the analytic initial curves with the **exact original end matching**. Use the equatorial preparation in Sections 1–2 of the [connected hyperbolic construction](R940-one-hyperbolic-metric-through-both-complete-crossing-geodesics-and-all-four-moving-walls.md) through its exact planar corrections. In our interval and a buffer of both endpoints the mixed entry is zero, the plane is horizontal, and the signed curvature $p$ has a single sign with $\delta\le|p|\le.998$ for a fixed small preparation size $\delta$. On end neighborhoods it is a constant $p_*$ with $|p_*|=\delta$. The three planar controls can be taken inside the moving intervals. Their linearized pose map for this plane curve has rank three, uniformly for the compact clocks and close preparations by noncollinearity of the three sites. All joins near the two end stations can be smoothed within $.02$ of those stations in parallel arclength.

Write $k_+(x)$ for the exponential in (1). Replace the curvature in this interval by
$$
                         p_*+k_+(x)P(x),
$$
where $P$ is a polynomial with clock-dependent coefficients. To do this first divide the difference $p-p_*$ by $k_+$, extending by zero in the end neighborhoods, and approximate the smooth result uniformly by polynomials, for example by Bernstein polynomials after affine rescaling. Do the same for the three additive curvature controls. The final plane pose and its differential in the controls depend continuously on those functions in uniform norm by integration of the plane frame. For a sufficiently accurate approximation the three approximated controls still have full rank. Adjust their coefficients by the implicit function theorem to obtain the same end position and tangent exactly. These adjustments are uniformly small and smooth in the clocks, by the uniform inverse bound. All derivatives of the deviation from $p_*$ vanish at the ends. In particular the interior jets match the exterior data smoothly.

For fixed preliminary smoothings and $\delta$, the approximation degree and the accuracy can be fixed before taking $\mu$ sufficiently small. Indeed the curvature on these intervals comes from the smooth planar bend profiles and their three corrections. The corrections have bounded coefficients as $\mu$ tends to zero at those fixed choices. The approximations of these fixed profiles and of their smooth compact clock families therefore work uniformly for small $\mu$. Preserve $|p|\ge\delta/2$ and $|p|<.999$. On the complex disks of Section 1 the polynomial times the exponential is uniformly bounded. Shrinking $c$ if necessary also ensures that $1/p$ is holomorphic and bounded. For this last assertion use the decay towards the two ends and compactness away from them.

We next switch to the old negative solution beyond both ends. Keep $p=p_*$ on an additional straight collar. If $y_*$ is the longitudinal distance back into this collar from its switch at $k=0$, take $k=-\exp(-10^{-7}/y_*^2)$ for $0<y_*<.006$. This uses the one-end case of Sections 1–2 with the same initial tangent plane. The exact agreement of the jets at $y_*=0$ attaches both sides smoothly. Beyond $y_*=.004$ one may use the strictly negative equation to continue and smoothly cut $k$ to $-1$ by $.010$. Here take the cutoff so $|k|$ remains bounded below by $.9$ on this negative continuation. Keep the constant $p_*$ at least through $y_*=.025$. The outer sign change on the central lead was at $.75$, the inner one on the terminal lead at distance $.45$ back from the end. The old ordinary data and controls leave room on both sides for the stated collars.

To check the last continuation in detail, extend the coefficients on the strictly negative part smoothly with $-k=l(x)^2$ bounded above and below by positive constants, independent of $v$. Use constant initial $p_*$. With $U=u/\mu$, (3) has principal matrix
$$
 \frac{\mu}{J}
   \begin{pmatrix} U& -l^2\tau\\ -\tau&U\end{pmatrix}
$$
on the right in $(U,\tau)$ and a smooth source $O(\mu)$ on bounded sets. The two components $U\pm l\tau$ satisfy diagonal transport equations of speeds $O(\mu)$ with smooth sources $O(\mu)$, since the terms involving $l_x$ acquire the same small factor. Their values and first derivatives stay bounded on $|v|\le2$ for small $\mu$ by integrating along characteristics. For instance the first derivative maximum is bounded by its initial bound plus $C\mu$ times the integral of one plus its square while the values stay in a fixed larger box. Higher derivatives satisfy linear estimates at each order. This gives smooth solutions by the local characteristic construction and continuation, retaining $\tau$ away from zero since the changes in $(U,\tau)$ are $O(\mu)$. On a smaller overlap in $.004<y_*<.006$ they coincide with the analytic-in-longitude solutions by uniqueness, since the speeds are small compared with the fixed buffers. On the constant buffers past $.010$ the same uniqueness gives the original constant-data negative solution. The latter agrees with the old horizontal immersion on smaller buffers there. In comparing on a constant-data overlap one can put the small speeds of that explicit solution on the left in the difference equations. The other solution has bounded derivatives for each fixed $\mu$, which suffices. This proves all overlap statements including the poses, by the fixed equatorial data and frame integration.

The two end switches just constructed have no moving longitudinal locations. All clocks use the same $K,J$. A prescribed signed $k_0$ in (1) instead of 1 needs no change to the outer switches or the opening sizes, only sufficiently small $\mu$ depending on the stated bounds. In particular this allows smooth changes of sign as height increases on an interval where all longitudinal data are still analytic. The outgoing data at the switch to the exterior negative region agree there because of the flatness of (1) in $x$.

## 4. The whole smooth carrier

In the positive version take the announced heights on all $I_\epsilon$ with small open buffers. The lowest upper end of the original vertical walls on these intervals exceeds $1.68$ by Section 3 of the extended wall construction. There is room to use the inner height $1.65$ on all of them. For example the bend interval can have longitudinal buffer $.003$ and the returned product cutoff can finish by height $1.665$ there. The horizontal chart can extend a little farther in longitude than those buffers, decreasing the retained height back to the old assignment in the neighboring straight regions. The smaller retained height there is $1$ on the inside. The outer straight comparison region for the middle to outer test can be kept through $1.85$ from lead station $.43$ through the start of the first turn as in that proof. All these are choices of where to use the **same** Cauchy solutions of the current construction. The common metric includes the entire straight comparison neighborhood, though its curvature value need not be constant.

Use the old negative assignment in the rest of the equatorial network, with the same middle, sign patches and rigid end frames. It agrees on open intervals with the new assignment as proved above. Insert the extended chart positions with fixed cutoffs inside the unassigned vertical products of the smooth sphere. Their positions and first jets approach the products over the prepared curves by (2), the estimates in Section 3 and frame integration. Their second forms have norm strictly below one with a uniform margin. The prepared plane curves can in turn be taken arbitrarily close in first jets to the original ideals by the approximation and correction above. As in Section 3 of the concave taper proof, in each cutoff the second form is a convex combination up to a vanishing error. Derivatives of the fixed cutoffs multiply only first-jet differences. In common near-tangent graphs a strict shape bound gives both short normal-chord inequalities by taking the slope sufficiently small. Separated pairs have a uniform strict margin from the original carrier, so the full reach remains above one. The two displacements and initial diameter use the same strict witnesses. In the middle to outer test, equality in the ideal comparison was possible only on segments in the retained common neighborhoods. Thus the compactness proof for smooth preparations there still applies to its original marks.

The positive area lower limit is
$$
            4(.70\cdot8.4578+1.65\cdot4.5422)=53.66036 .
$$
Indeed the common area factor $J$ tends uniformly to one. The count of the connected common region before these changes in Section 4 of the concave taper proof gives lower limit $65.16$. The extra $.65$ on the inner bends contributes $4(.65)(4.5422)$, yielding more than $76.96$ in total for sufficiently close choices. The common curvature on the two full bend intervals in the positive version is as claimed by (1). There is also actual shape variation on their interior. For example choose the nominal first-turn labels at distance $.50$ from the start on either parallel. At the equator $B=0$ and $C=K/p$ in the notation of Section 1. The absolute values of $p$ at the end clocks can be as close as desired to the corresponding reciprocals of $3.25/t\pm1.004$. Thus the change ratios can exceed $3.4$ outside and $8.2$ inside, with exact reciprocal changes in the other principal entry. Strict ratios persist on open regions.

The extra common portions are attached along entire arcs, so the remaining interiors are four disks. The area removed on each disk is independent of the clocks because it has common metric and the collars agree. The residual area differences and the volume and integrated mean curvature differences tend uniformly to zero as before. For integrated mean curvature use the graph argument with coefficients frozen at the limiting first jets and integration by parts once, as in Section 5 of the concave taper proof. Use the three small normal controls on each side on the flat lead near station $.60$ and height $2.22$, on the outer first cylinder near its middle at $1.65$, and on the shoulder there at angle $\pi/4$. The sites are clear of the new assigned pieces. The first-variation rank for area, volume and integrated mean curvature is unchanged because the limiting sites have successively zero curvature, nonzero cylindrical curvature, and nonzero Gaussian curvature. The uniform small corrections and the relative area registrations therefore work as in that proof. With these choices a smooth full material motion has the announced common regions and integral constraints, leaving the metric in the four interiors undetermined.
