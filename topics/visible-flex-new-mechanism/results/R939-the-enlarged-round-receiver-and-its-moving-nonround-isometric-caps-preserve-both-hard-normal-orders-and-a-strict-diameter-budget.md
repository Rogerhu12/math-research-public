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
