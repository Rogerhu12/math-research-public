# Both hard parts of the corrected initial spindle pass the focal and inner-support tests

On the entire actual lower hard collar and upper hard disk of the corrected initial spindle, both signed focal inequalities at $r=57/160$ are strict. The same positive quadratic potential satisfies $N\cdot\nabla\Phi(X-rN)>.19625$ on both hard parts. These bounds also hold on their reflected counterparts. The free bridge has a separately measured curvature peak above $1/r$. The complete closed surface and its free bridge therefore require their own radius analysis.

## Lower hard collar

The supplied Cartesian shoulder is a single periodic tensor Hermite surface. Its common nodal data are the $3\times3$ mixed jets at each of 62 radial and 4,096 angular nodes. On each cell, an endpoint-relative tensor of degree $(5,5)$ gives position and all first and second derivatives. A value–derivative–second-derivative triple $(P,V,A)$ at the lower endpoint yields controls $P,P+hV/5,P+2hV/5+h^2A/20$. The upper endpoint uses the reversed controls with first-derivative signs reversed. The two knot spacings are the actual differences of consecutive stored nodes. The physical focal test is invariant under a positive constant change of the angular parameter, so this Cartesian proof uses the exact stored angle coordinate.

Write $T=X_s$, $U=X_u$, $N=(U\times T)/|U\times T|$, $G=(T,U)(T,U)^\top$, and $B_{ij}=N\cdot X_{ij}$. Outward-rounded interval arithmetic on all 118,784 original cells enclosed both leading principal minors of $G-rB$ and of $G+rB$. Across all cells the respective lower bounds were $(.79750866,1.12485836)$ and $(.99999992,.04573595)$. The inner support $N\cdot[A(X-rN)-b]$ exceeded .19625533 on the same cells. No subdivision or indeterminate cell remained. The proof covers all 29 radial intervals meeting $0\le s\le .045$, including the entire source interval $[.0438235294,.0576470588]$ at the upper boundary. The second calculation clips that last interval to its exact hard end when checking the hard position.

## Upper hard disk

Put $S=1.49$, $h=.944$, $H=1.771$, $\alpha=.723$. In signed local spherical longitude and latitude $(w,\eta)$ its intrinsic circular domain satisfies $\cos\eta\cos w\ge\cos\alpha$. Write $D=\sqrt{1-h^2\sin^2\eta}$ and $E(\eta)=\int_0^\eta D(v)\,dv$. Before any later physical motion the hard disk is
$$
X=(S E(\eta),Sh\cos\eta\sin(w/h),H-Sh+Sh\cos\eta\cos(w/h)),\qquad
N=(h\sin\eta,D\sin(w/h),D\cos(w/h)).
$$
The absolute principal curvatures are $D/(Sh\cos\eta)$ and $h\cos\eta/(SD)$. Trigonometric endpoint enclosures used 112-bit Arb arithmetic. Monotone Riemann bounds on each positive latitude interval enclosed $E$ and its odd extension. Including each sign choice and every potentially intersecting box gave 119,344 boxes. The curvature upper bound was .742491 and the minimum inner potential support exceeded .19841701. The pole belongs to these bounds in its regular surface limit.

## Identification with the final initial object

The height range of all nonzero coefficients of the last Cartesian field lies in $[.05337999913611284,1.035]$. The lower hard collar attained height at most .044999999136113 and the entire polar disk has height above 1.37476347. For the supplied ball gauge with budget $b_0=1.785$, smoothing width $d=.0005$, and $m=(1-d)/(1+d)$, exact identity holds whenever $m^2(b_0^2-z^2)-|X_h|^2>0$. The directed squared margins exceeded .54766185 on the lower collar and .04923702 on the upper cap. The other initial transformations were already established as zero or fixed hard data in the retained source. Consequently these are bounds on the two actual donor pieces of the corrected initial object. Their distances from the origin are at most 1.62240597 and 1.77112471, respectively.

Run 47566706298 / job 145819995677 took 4.354147543 scientific seconds. Its archive 15952014280 (2,602 bytes, SHA256 `4658c570a432dd9ac5a800cb91d2cd71b18e7ebf8d329c2703980ca29f703bbd`) retains the full radial accounting. Run 47567078942 / job 145821167024 took 2.724526907 seconds. Its archive 15952885458 (931 bytes, SHA256 `0c8355f1b22c980a947d90726956a752c3895be2cf84234e4962cf3270e11ba6`) records the two clearance checks and polar bounds. [Lower verifier](../scripts/r939_certify_both_focal_signs_and_a_common_inner_support_on_every_material_cell_of_the_resealed_lower_native_spindle_collar.py) · [Upper and cutoff verifier](../scripts/r939_enclose_the_entire_upper_spindle_disk_and_both_hard_gauge_and_field_clearances_of_the_corrected_initial_surface.py) · [Original physical arrays](../notes/2026-12-05-47566336882-the-complete-initial-spindle-donors-and-a-higher-free-bridge-curvature-are-measured-in-three-new-charts.md)
