# An enlarged round receiver and its moving nonround isometric caps preserve both hard normal orders and a diameter budget

Use $S=1.69$, $\alpha=.68$, $r=.36$, $h=.92+.08t$ and $H=1.715+.076t$ for every real $0\le t\le1$. The north pole is $(0,0,H)$. Write $b=Sh$ and $d(\eta)=\sqrt{1-h^2\sin^2\eta}$. With $E$ the incomplete elliptic integral of the second kind, put
$$
X(\eta,\psi)=\big(S E(\eta,h^2),b\cos\eta\sin(\psi/h),H-b+b\cos\eta\cos(\psi/h)\big).
$$
On the original material cap $\cos\eta\cos\psi\ge\cos\alpha$ take the component around $(0,0)$. All these cap metrics equal $S^2(d\eta^2+\cos^2\eta\,d\psi^2)$, including the complete marked boundary. At $t=1$ the material rim is a horizontal circle of radius $1.69\sin(.68)>1.0626$. The same formulas apply to the reflected lower cap. [Enlarged cap and physical collars](../scripts/r939_construct_an_enlarged_final_round_receiver_and_a_new_initial_nonround_receiver_on_the_same_intrinsic_disk_with_guarded_physical_center_collars.py)

The outer normal is $N=(h\sin\eta,d\sin(\psi/h),d\cos(\psi/h))$. Use as the retained cap a level region of its inward center $C=X-rN$. In particular the following region contains the cap and the full upper donor used through the restoration window of half-width $.00255$:
$$
 C_z\ge Z_t=H-b+(b-r)\cos(\alpha/h)-.00735,\qquad |\psi/h|<\pi/2 .
 \tag{1}
$$
Use the component containing the pole and the branch $|\eta|<\pi/2$. To verify the location of this cut, set $v=\cos\eta=\cos\alpha/\cos\psi$ on the original rim. Its center height above $H-b$ is $(bv-rd)\cos(\psi/h)$. It is nonincreasing on $0\le\psi\le\alpha$. Indeed $\tan(\psi/h)/h\ge\tan\psi/h^2$ and differentiation reduces the sufficient inequality to $bvd\ge r(1+h^2v^2)$. Here $v,d\ge\cos(.68)>.77$, so the left side exceeds $.92$ while the right side is at most $.72$. At $h=1$ the product is constant. Symmetry gives its minimum at the weak axis. The selected inward-center height is $.0048$ below this minimum. The inequalities in (1) also enclose the donor samples in the open restoration window.

For the entire region (1), the following simultaneous estimates hold:
$$
 \begin{split}
 |X|&<1.775+.022t-.00595,\qquad X_z>1.2439,\\
 |\eta|&<.72915,\qquad \min_i |\kappa_i|^{-1}>1.4674 .
 \end{split}\tag{2}
$$
At $t=0$, $|X|<1.75055$ on that full region. These are hard-cap estimates. Control of the intervening free annulus is a separate condition.

To prove (2), write $A(v)=S E(v,h^2)-rh\sin v$ and $D(v)=b\cos v-rd(v)$ for $v=|\eta|$. The former increases and the latter decreases on the strip. The allowed interval ends at the unique $v_*$ with $D(v_*)=Z_t-H+b$. At fixed $v$, the center norm is largest at $\psi=0$ because $H>b$. Its square there is $F=A^2+(H-b+D)^2$. Direct differentiation yields
$$
 F'/2=(Sd-rh\cos v)B,\qquad B=S E(v,h^2)-h\sin v(H-b+b\cos v)/d,
$$
and $d^3 B'=S(1-h^2)-h(H-b)\cos v$. The last expression is nondecreasing, $B(0)=0$, so $F$ reaches its maximum at $0$ or $v_*$. The physical norm is at most $r+\max\{H-r,\sqrt{A(v_*)^2+Z_t^2}\}$. Also
$$
 X_z\ge Z_t+rd(v_*)\frac{Z_t-H+b}{b-r}.
$$
The two principal radii are $Sd/(h\cos v)$ and $Sh\cos v/d$. The second is the smaller and decreases in $v$. All bounds remain valid with a slightly lower fixed cut in each time interval. The executable rational interval proof uses 512 closed time intervals, positive-denominator division, integer roots, Taylor bounds and 44 bisections. It uses $E(v,h^2)\le v-(h^2/2)(v/2-\sin(2v)/4)$. For the upper bound on $A$, its monotonicity permits evaluation at the right end of the root bracket. The largest fixed-point errors and output thresholds are checked in the executable using integers of scale $2^{64}$. [Directed interval verification](../scripts/r939_enclose_the_entire_moving_enlarged_spindle_caps_including_both_true_hard_collars_at_every_real_time.mjs)

For injectivity of the full normal tube, at offset $w\in[-r,r]$ replace $A,D$ by $A_w(\eta)=S E(\eta,h^2)+wh\sin\eta$ and $D_w(\eta)=b\cos\eta+wd(\eta)$. On the fixed enlarged rectangle $|\eta|\le.74$, $|\psi/h|<\pi/2$ one has $A_{w,\eta}>0$ and $D_w>0$. At fixed first coordinate $A_w$ the derivative of $D_w$ with respect to $w$ is $1/d>0$. The attainable intervals of $A_w$ on the symmetric strip expand as $w$ increases. Thus two different signed offsets cannot meet, and the remaining longitude is recovered uniquely. Together with the principal-radius bounds this gives the two-sided embedded normal tubes on the retained caps. To obtain the ordered rolling-ball inequalities also at their cut edges, observe that the slope of $D_w$ as a function of $A_w$ is $-h\sin\eta/d$ for both $w=-r$ and $w=0$. This slope decreases, so each corresponding profile is concave. Rotating its tangent support line about the first coordinate axis gives a support plane with outer normal $N_i$ at every point of either profile. For two material points $i,j$ this yields $(X_j-C_i)\cdot N_j=r+(C_j-C_i)\cdot N_j\ge r$ and $(X_i+rN_i-X_j)\cdot N_i\ge r$. Thus both complete hard-cap ball orders follow for every pair. For any retained upper shoulder with $z\le.485$, (2) gives a vertical separation greater than $.7589>2r$ from the upper cap. This excludes every ordered cross normal-ball penetration with that shoulder. Reflections give the corresponding opposite-side statements.

If a completed moving sphere has initial diameter at most $3.55$, its terminal poles already imply an unmarked Hausdorff displacement at least $(2(1.791)-3.55)/2=.016$ after every rigid motion. The conditional diameter argument uses only the two terminal poles. A bound on the initial free bridge, reach of the entire closed body, and approximation of the same metric on that bridge still require separate proofs.

The directed verification completed in [run 47504103605, job 145624400326](https://github.com/Rogerhu12/math-research-public/actions/runs/47504103605/job/145624400326). With denominator $2^{64}$, the all-time lower numerators for radial room, physical height and least principal radius are $109887830907840100$, $22946195480132811501$ and $27069681800203756342$, respectively. The initial radius upper numerator is $32291835063334456880$.

## Seven further receiver sizes with a common hard tube for the entire motion

For each row take a **fixed** $S,\alpha$, put $h(t)=h_0+(1-h_0)t$ and $H(t)=H_0+(1.796-H_0)t$. Within that row both moving caps at every time retain exactly the same material metric $S^2(d\eta^2+\cos^2\eta\,d\psi^2)$. Between rows the proposed polar metric is allowed to change. The last four columns bound the entire cap including the recovery allowance for every time. The initial and terminal polar radii are attained by the poles.

| $S$ | $\alpha$ | $h_0$ | $H_0$ | Upper bound on $|\eta|$ | Lower bound on $X_z$ | Lower bound on principal radii | Upper bound on $|X|$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.29 | 0.71 | 0.84 | 1.767 | 0.802 | 1.337 | 0.945 | $H(t)$ |
| 1.14 | 0.87 | 0.83 | 1.77 | 0.960 | 1.230 | 0.740 | $H(t)$ |
| 1.15 | 0.79 | 0.88 | 1.76 | 0.858 | 1.305 | 0.887 | $H(t)$ |
| 1.05 | 0.88 | 0.82 | 1.77 | 0.962 | 1.257 | 0.665 | $H(t)$ |
| 1.26 | 0.65 | 0.9 | 1.753 | 0.710 | 1.402 | 1.061 | $H(t)$ |
| 1 | 0.76 | 0.87 | 1.753 | 0.821 | 1.371 | 0.768 | $H(t)$ |
| 0.95 | 0.65 | 0.9 | 1.74 | 0.702 | 1.459 | 0.802 | $H(t)$ |

For the curvature and height bounds, partition $t$ into 128 closed intervals and $\psi$ into 160 closed subintervals of $[0,\alpha]$. On every resulting rectangle enclose $v=\cos\alpha/\cos\psi$, $d=\sqrt{1-h^2(1-v^2)}$ and $(bv-rd)\cos(\psi/h)$. Add $H-b$, take the lower endpoint over all angles and subtract $.00735$. This lower bound $J$ for the cut allows the azimuth of the least rim height to move. It applies to a cut based either on the exact minimum or on the minimum of any subset of the original rim. On the enlarged cap $C_z\ge J$ the same endpoint proof for $F$ applies with $J$ in place of $Z_t$. For every time interval the directed upper bound for $r+\sqrt{A(v_*)^2+J^2}$ lies strictly below the **lower** value of $H$ on that interval. This proves $|X|\le H(t)$ for all times. The same computation gives $|\eta|<.962$ for the entire enclosure. Use the fixed strip $|\eta|<.97$ for the normal-coordinate injectivity argument. Indeed $b\cos(.97)-r>0$ since $b\ge .855$ and $\cos(.97)>.56$. Also $Sd-rh\cos\eta>0$. The concavity and the two ordered cap-ball inequalities established above therefore hold on every retained cap. [Directed enclosure of all seven families](../scripts/r939_enclose_every_azimuth_of_seven_replacement_isometric_spindle_families_and_their_extended_true_caps_over_all_real_times.mjs)

There is also a direct allowance for locating the true material rim from a uniform grid on its original angle $u$. On that rim $\eta=\arcsin(\sin\alpha\cos u)$ and $\psi=\arctan(\tan\alpha\sin u)$. Since $\tan\alpha<1.22$, one has $|\eta'|,|\psi'|<1.22$, $|\eta''|<3.05$ and $|\psi''|<4.86$. Throughout $d>.63$ and $h\ge .82$. From $D=b\cos\eta-rd$ one obtains $|D|<1.65$, $|D'|<1.58$, $|D''|<2.23$. Thus the second $u$ derivative of $H-b+D(\eta)\cos(\psi/h)$ has magnitude below 28. Its true minimum is within $14(\pi/1024)^2<.000133$ of the minimum on 1024 equally spaced **true** original labels. On the shoulder $|(C_z)_u|\le P(|e_z|+r(|\ell e_z|+|mT_z|))<.175$ by the complete true shoulder bounds. Its true upper extremum is within $.175\pi/1024<.00054$ of the sampled maximum. Thus the exact counterpart of the cuts at $+.006,-.0048$ reserves a positive hard neighborhood even after $.00255$ restoration on each side. Applying this last statement to finite reconstructed rather than exact input traces requires their own position and normal transfer errors.

The entire actual waist and two shoulders through $s=.485$ lie inside origin radius $1.76912$: the conormal starts vertically and $|T_s|\le .632$ gives horizontal radius at most $1.627+.632(.485)^2/2$ and $|z|\le .485$. Every upper cap is above $1.2304$, leaving more than $.7454>2r$ to the whole shoulder. The signed width $.36$ of the two original shoulders, the cap inequalities above and this gap give the full disjoint normal tube and ordered balls on the hard union. In each of the seven families its diameter at every time is at most $2\max(1.76912,H(t))\le3.592$. If the initial free bridge is also inside radius $1.779$, the terminal poles give a whole unmarked Hausdorff displacement at least $.017$ after any rigid registration. The true marked waist discrepancy remains greater than $1.087$. These conclusions concern the hard union and the specified conditional diameter of the free bridge. The complete meridian, full normal tube across the free region, and a common full first form are separate requirements. [True moving waist and shoulder estimates](R939-a-finite-trigonometric-waist-widens-through-a-complete-negative-shoulder-and-bending-polar-disks-with-a-strict-space-and-material-displacement.md)

The seven-schedule integer certificate completed in [run 47505281345, job 145628047343](https://github.com/Rogerhu12/math-research-public/actions/runs/47505281345/job/145628047343). The 143,360 closed time-and-azimuth boxes and endpoint norm checks are independent of the numerical selection of a free bridge.

## Thirteen moving receivers for the four shorter true shoulder cuts

For each row, fix $S,\alpha$, interpolate $h$ linearly from $h_0$ to $1$ and $H$ from $H_0$ to $H_1$, and take the same complete material disk as in (1). The rows are different hard inputs. Within a row the induced spherical material metric is independent of time. The last three columns hold on the full expanded hard cap, including its rim, at **every real time**. The maximum norm of the expanded physical cap is at most $H_0+2^{-60}$ initially and at most $H_1+2^{-60}$ throughout the corresponding row.

| $S$ | $\alpha$ | $h_0$ | $H_0$ | $H_1$ | Lower $X_z$ | Upper $|\eta|$ | Lower principal radius |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.1 | 0.79 | 0.91 | 1.768 | 1.794 | 1.3356 | 0.8425 | 0.9077 |
| 1.18 | 0.815 | 0.895 | 1.77 | 1.794 | 1.2843 | 0.8771 | 0.9306 |
| 1.24 | 0.79 | 0.89 | 1.773 | 1.796 | 1.2904 | 0.8566 | 0.9767 |
| 1.31 | 0.79 | 0.935 | 1.773 | 1.796 | 1.2782 | 0.8369 | 1.1399 |
| 1.19 | 0.895 | 0.9 | 1.773 | 1.794 | 1.2056 | 0.9553 | 0.9117 |
| 1.15 | 0.952 | 0.915 | 1.771 | 1.794 | 1.1678 | 1.003 | 0.8893 |
| 1.415 | 0.712 | 0.945 | 1.771 | 1.795 | 1.3315 | 0.7539 | 1.2782 |
| 1.395 | 0.681 | 0.875 | 1.771 | 1.795 | 1.3521 | 0.7566 | 1.1102 |
| 1.46 | 0.744 | 0.965 | 1.772 | 1.796 | 1.2903 | 0.7768 | 1.3643 |
| 1.49 | 0.723 | 0.944 | 1.771 | 1.796 | 1.2995 | 0.766 | 1.3406 |
| 1.52 | 0.765 | 0.967 | 1.772 | 1.795 | 1.2497 | 0.7969 | 1.4223 |
| 1.47 | 0.831 | 0.955 | 1.772 | 1.795 | 1.1835 | 0.8698 | 1.3244 |
| 1.325 | 0.858 | 0.935 | 1.772 | 1.795 | 1.1989 | 0.9058 | 1.1288 |

For each of 128 closed time intervals and 160 azimuth intervals per family, bound the material-rim center height exactly as in the seven-family calculation above. For the bisection bound $\bar\eta$ on each cell the program additionally checks $D(\bar\eta)>0$ and $S d(\bar\eta)>r h$. Thus all $A_{w,\eta}>0$ and $D_w>0$ on that symmetric strip for $-r\le w\le r$. The comparison at fixed first coordinate and the two supporting-plane inequalities from (1) apply. The size bound takes the larger of the two endpoint bounds, with the independent singleton time $t=0$ supplying the initial size. The estimates use the exact decimal schedule endpoints as rational numbers. The displayed $2^{-60}$ radius allowance includes the final upward rounding to the dyadic grid.

The sampled height cuts also retain a positive physical neighborhood in the true-data counterpart. Here $\tan\alpha<1.41$, $d> .57$, $h\ge.875$ and $b\le1.52$. The rim formulas above give $|\eta'|,|\psi'|<1.41$, $|\eta''|<4.22$ and $|\psi''|<7.02$. Since $0<D\le b$, $|D'|\le b+r/(2d)<1.84$ and $|D''|\le b+r/d+r/(4d^3)<2.65$, the magnitude of the second $u$ derivative of $D(\eta)\cos(\psi/h)$ is below 45. Its minimum on 1024 equally spaced original material angles differs from the true minimum by at most $(45/2)(\pi/1024)^2<.000213$. The shoulder estimate $.175\pi/1024<.00054$ holds on each of the shorter true shoulders. The cuts at $+.006$ and $-.0048$ leave room for the $.00255$ restoration on their respective hard sides. A finite approximation to the true shoulder still requires its own trace error to apply these margins to that particular represented surface.

For each of the cuts $s=.045,.12,.205,.29$ even the shoulder retained through a further $.09$ satisfies $z\le .38$. The smallest hard separation exceeds $1.1678-.38=.7878>2r$. The two opposite shoulders have the previously proved true normal tube and lie inside the origin ball of radius $1.76912$. Consequently the true hard union and its reflected counterpart have both ordered rolling balls of radius $.36$ and diameter below $3.592000000001$ for the whole motion. If the complete initial free bridge lies inside radius $1.779$, the terminal poles imply unmarked Hausdorff displacement at least $.015$. The waist retains its previously proved marked discrepancy greater than $1.087$. Each of these conclusions explicitly leaves the shape and fundamental form of the free bridge to be determined.

The new [dyadic verifier](../scripts/r939_enclose_all_thirteen_new_isometric_polar_disk_schedules_and_their_moving_outer_and_inner_centers_over_the_entire_time_interval.mjs) ran in [47509271407, job 145640549130](https://github.com/Rogerhu12/math-research-public/actions/runs/47509271407/job/145640549130). Its source was `1982adca0ba7bab6c6f812c7bc591cfda1e80008`, its fixed-point arithmetic source was `2b4f4c11cf715dbaacc0ad0adbbf85e2d06f9ebf`, and the thirteen-line output SHA-256 was `7c35986f33753114718e7d723d0663929ddf6241291b7bb83edeae4ba56583d7`. All thirteen rows returned enclosures across the 266,240 closed time-and-azimuth boxes.

## A true physical-height receiving plane for the selected $S=1.49$ disk

In the selected ninth-index family, $S=1.49$, $\alpha=.723$, $h=.944+.056t$, $H=1.771+.025t$, the actual (outer) surface can be cut directly by physical height rather than by the height of its inward parallel. Write $Z_m$ for the true minimum height of the original rim at the given time. The whole component of $X_z\ge Z_m-.016$ about the north pole has $|X|\le H$, $X_z>1.29$ and both signed normal-ball inequalities at $r=.36$. This supplies the actual donor open section used in the direct physical-height continuation, without inverting an intervening free parallel body.

Indeed $X_z=H-b+b\cos\eta\cos(\psi/h)$. On the material rim, $\cos\eta\cos\psi=\cos\alpha$. The ratio $\cos(\psi/h)/\cos\psi$ decreases for $0\le\psi\le\alpha$ because $h\le1$ and $\tan(\psi/h)/h\ge\tan\psi$. The exact rim minimum is therefore $Z_m=H-b+b\cos(\alpha/h)$. In this input $b>1.406$, $H-b\ge .306$, and $\cos(\alpha/h)>.719$. On the expanded cap one has $\cos\eta\ge\cos(\alpha/h)-.016/b> .707$ and $|\eta|<.80$. The lower height follows directly.

In the preceding proof of the two candidates for the maximum of the center norm, set the offset radius to zero to obtain the corresponding *physical* norm test. Here
$$
 d^3 B'=S(1-h^2)-h(H-b)\cos\eta
 <.163-.944(.306)(.707)<0.
$$
Thus $B(0)=0$ and the norm at $\psi=0$ decreases with $|\eta|$; at fixed $\eta$ the norm is largest at $\psi=0$. Its maximum is the pole norm $H$ exactly. Throughout $|\eta|\le.80$, $b\cos\eta-rd>0$, $S d-rh\cos\eta>0$, and both principal curvature radii exceed $.97$. The same ordered supports and injectivity of the entire interval of normals follow from the fixed-first-coordinate computation above. Reflection gives the other cap.

The evaluating upper cut lies $.0078$ below the minimum on a 1024-point true rim grid, then samples an additional $.006$ below that level. It remains within this expanded cap since a sampled minimum is at least the exact minimum. Conversely the rim really lies on the retained side of the cut: its true minimum is already attained at the two weak-axis labels included in this grid. The lower cut uses the physical-height maximum of the selected shoulder at $s=.045$ plus $.0082$. Since $|X_{z,u}|=P|e_z|<.175$ on the previously certified true shoulder, the error of this maximum on the same angular grid is below $.00054$. The true lower donor extends through $s=.13$; it is separated vertically from the true receiving cap by more than $1.16>2r$. These are hard-domain inequalities. Numerical inversion errors on finite fields, the full radius bound and principal curvatures of the new outer support changes, and their common tensor require independent control.

## Complete continuously moving surfaces with the diameter fixed by the two true poles

For the selected $S=1.49$, $s=.045$ family, an entire embedded completion can attain the smallest diameter allowed by the two prescribed poles, at every time. In particular,
$$
 D(t)=2H(t),\qquad D_0=3.542,\qquad \delta_{\rm E}\ge .025,\qquad
 \delta_{\rm mat}>1.087>.3 D_0 . \tag{3}
$$
This statement supplies the full free bridge as well as the hard pieces. Its construction has no curvature estimate on the free transitions and no estimate of their common metric.

Write the horizontal convex sections using their support $h(z,\phi)$ about the vertical axis. Their parametrization is $(hn+h_\phi e,z)$, with horizontal unit normal and tangent $n,e$. The true shoulder has positive horizontal curvature and contains the axis from the waist through $s=.13$. To check convexity at fixed physical height, its tangent is proportional to $e-cT$ with $c=e_z/T_z$. The [true shoulder estimates](R938-the-larger-marked-shoulder-continues-to-one-half-arclength-with-a-strict-point-three-six-normal-strip.md) give $|c|<.0343/.950<.0362$ and $\ell=2/(p(r_++r_-))>1/(1.178\cdot11.06)>.0767$. Thus its normal curvature numerator $\ell-2cm+c^2 n>.0767-2(.0362)(.22)-(.0362)^2(.632)>.059$. The horizontal section is regular since $T_z>.950$. Its planar tangent has winding one by continuation from the waist, and its signed curvature is everywhere positive since the surface normal has nonzero horizontal component. It is therefore a strictly convex closed curve. Its central symmetry puts the axis in its interior. The hard shoulder height at $s=.045$ is at most $.045$, by unit speed. At $s=.13$ it is greater than $.13(.913)>.118$, by the uniform vertical tangent bound in the negative shoulder proof. Thus the full physical interval $[.056,.075]$ lies above the marked shoulder and within its true support graph. Its entire hard portion through this interval has norm below $1.76912\le H(t)-.00188$.

Use the true upper support from $Z_m(t)-.007$ to its pole and the true lower support from the waist to $.056$. In $[.056,.075]$ blend the lower support with the support $.35$ of a fixed round disk by a smooth nondecreasing cutoff in physical height, constant on neighborhoods of both ends. Use the constant disk up to $Z_m(t)-.013$. In $[Z_m(t)-.013,Z_m(t)-.007]$ blend it with the real upper support in the same way. This whole upper interval is in the certified cap enlargement. All blends act at the same physical height. Linear combinations with nonnegative coefficients summing to one preserve positivity of $h$ and of $h+h_{\phi\phi}$. The resulting surface is regular throughout the open cylinder, with simple convex sections in disjoint height planes. Near its pole and its waist it is the original surface. Attach its reflected half at the original waist. The marked collars are literal open subsets of the original hard surfaces. The analytic hard family and cutoff formulas are continuous in $C^2$ in time, including their disjoint pole neighborhoods. A fixed material cylinder for the transition is obtained by interpolating the strictly ordered section heights and their increasing angle lifts, or by retaining fixed physical height near the waist and translating by $Z_m(t)$ near the cap, interpolating the two translations on the long constant cylinder. To retain the prescribed hard markings, use the original fixed material charts on the two hard pieces and extend their smooth orientation-preserving rim diffeomorphisms along the cylinder. Convex interpolation of their angular lifts has positive derivative and can be constant in the interpolation parameter near each overlap. Equivalently a smooth family of the two open collar embeddings extends over the compact cylinder by integrating the collar velocity with interior cutoffs. This leaves all hard markings unchanged.

Every section of the true lower and upper portions lies inside the centered horizontal disk of radius $\sqrt{H(t)^2-z^2}$ by the two separate physical norm estimates. The constant disk does also everywhere it is used: $H\ge1.771$, $b=Sh>1.406$ and $\alpha/h\ge.723$ give $Z_m=H-b(1-\cos(\alpha/h))<1.45$. At a given height the centered budget disk is convex. Hence it contains the Minkowski blend of the two physical sections at that height. All points of the closed surface have norm at most $H(t)$. Both opposite true poles attain it and give (3); diameters differing by $.05$ force Hausdorff distance at least $.025$ after every rigid pose. The last inequality in (3) is the earlier true waist registration estimate.

In this class the largest possible curvature budget from the initial diameter is $10/3.542$. The positive-curvature-radius numeric supports with initial measured diameter $3.55802$ are different complete surfaces. To enforce the diameter in a later free support one can use the [smooth maximum of polar section gauges](R939-smoothing-the-maximum-of-polar-section-gauges-keeps-the-two-actual-wide-polar-openings-and-enforces-the-global-initial-size-and-motion-budgets.md) with the disk gauge $1/\sqrt{H(t)^2-z^2}$ on the free region. For this use the polar gauges need only be joined across compact strict *hard* collars. The lower collar has strict norm margin. The upper collar is separated from the pole and has strict norm below $H(t)$ by the negative derivative estimate above. Compactness then supplies a common positive smoothing width for the whole time interval. The unchanged polar neighborhoods use the original true caps directly. The entire area equation and the two principal curvatures must be evaluated on the clipped shape.


### An explicit common smoothing width on the complete hard donors

In the preceding selected input let $R$ be the physical horizontal radius at height $z$. On the entire expanded upper donor through $Z_m-.016$ one has
$$
 \frac{\sqrt{H^2-z^2}}{R}>1.038\qquad(R>0).
$$
In particular the polar-gauge maximum may use any width $\eta_0\le .015$ simultaneously for all times. It agrees with the original cap on every punctured neighborhood of the pole and has the original smooth value at the pole.

To check the ratio where the numerator and denominator both tend to zero, write $\chi=\psi/h$, $b=Sh$, $d(s)=\sqrt{1-h^2\sin^2 s}$, and $E(v)=\int_0^v d(s)\,ds$. By symmetry it suffices to take $0<\eta\le .80$. The quotient $E(\eta)/\sin\eta$ is the mean of $\sqrt{1+(1-h^2)\tan^2s}$ with density $\cos s/\sin\eta$ on $[0,\eta]$. Jensen's inequality for the square gives an upper bound on its squared value by the mean of $1+(1-h^2)\tan^2s$. Convexity of $\tan$ bounds $\tan s$ by $s\tan\eta/\eta$. The $\cos s$-weighted mean of $s^2$ is at most $\eta^2/3$, since $\cos s$ decreases and $s^2$ increases. It follows that
$$
  S^2 E(\eta)^2\le C\sin^2\eta,\qquad
  C=S^2\bigl(1+.109\,\tan^2(.80)/3\bigr)<2.307 .
$$
Here $1-.944^2<.109$. The physical coordinates give $R^2=S^2E(\eta)^2+b^2\cos^2\eta\sin^2\chi$, $z=H-bv$, $v=1-\cos\eta\cos\chi$. As $C\ge S^2\ge b^2$ and $H\ge b$,
$$
 R^2\le C(2v-v^2),\qquad H^2-z^2=2Hb v-b^2v^2\ge Hb(2v-v^2).
$$
The lower bound follows from $H\ge1.771$ and $b\ge1.49(.944)$. The case $\eta=0$ also follows by continuity away from the pole. On the lower donor through $s=.13$, $R\le1.627+.632(.13)^2/2<1.633$ and $|z|\le.13$, giving a ratio greater than $1.08$.

In the compactly supported smoothing of the two positive gauges $a=1/R$ and $b_0=1/\sqrt{H^2-z^2}$, the larger gauge is unchanged whenever $a/b_0\ge(1+\eta_0)/(1-\eta_0)$. This threshold is below $1.031$ at the specified width. Thus both hard collars retain their entire six traces. For a strictly convex free section its polar gauge has positive angular curvature, as does the gauge of the budget disk. The cited convex homogeneous smoothing preserves this inequality and enforces $R_{\rm new}\le\sqrt{H^2-z^2}$ throughout each section. The expression also applies after a free, positive height-dependent homothety that is the identity on the hard collars. This gives exact size control on any such actual bridge through a scalar deformation whose remaining metric and curvature are determined by its own derivatives.
