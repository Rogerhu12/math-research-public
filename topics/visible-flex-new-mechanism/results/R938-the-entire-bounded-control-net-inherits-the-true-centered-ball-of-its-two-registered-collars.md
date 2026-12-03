# A continuous diameter bound for the Cartesian control net with the actual cut-68 shoulder and hard disk

**Proved for the registered donor definitions and exactly certified control points. The full reach and common metric remain unproved.**

Write $P(t,\theta)$ for the retained 7c8 position in its registered material longitude, and $D(t,\theta)$ for the selected finite higher-order polar disk in the same longitude. These letters refer to the underlying positions. The five observed arrays are evaluations of those positions; pointwise radius samples alone would not suffice here. In the normalized units of the [7c8 producer](../scripts/r938_vary_the_spatial_bridge_by_complete_latitude_velocity_and_curvature_equations.py), put
$$
R_P=\frac{6868847718148713}{4503599627370496},\qquad
R_D=\frac{839437230163793}{562949953421312}.
$$

**Sources and physical domains.** The 7c8 archive is run 47163542843, artifact 15754574734, frozen application state SHA-256 starting with 7c8de9c5. It stores the exact dyadic $2R_P$ in its state. Its map composes the earlier bounded position with ball automorphisms of the ball of radius $R_P$. Specifically, in units of $R_P$ each displacement has $|a|<1$ by the pointwise coefficient-sum bound and nonnegative spline weights. With $x=P_{\rm before}/R_P$ the formula used in the parent code obeys
$$
1-|M_a(x)|^2=
\frac{(1-|a|^2)(1-|x|^2)}{1+2a\cdot x+|a|^2|x|^2}.
$$
Its denominator is at least $(1-|a||x|)^2$. This preserves the original closed ball through every accepted step. The earlier [hard-disk map](../scripts/r938_fit_a_complete_wide_sphere_with_the_full_positive_disk_clamped_at_its_physical_rim.py) used the same radius and nonnegative positional transition; the subsequent [three-trace replacement](../scripts/r938_upgrade_only_the_accepted_disk_trace_and_test_every_returned_spatial_latitude.py) bounds the replacement by its radial map before the convex transition. Away from the transition the earlier position or the bounded polar disk is unchanged. The separate frozen waist-to-cut-68 prefix has the stronger certified diameter upper bound 2.8544746551874876 in its centered frame (run 47090131163); the 7c8 spatial corrections vanish there. Changing longitude at fixed $t$ changes none of these radius inequalities. Thus $|P|\le R_P$ on the entire old finite sphere, in particular on the retained waist and shoulder and throughout its open collar ending at $t=0.30131541102249393+0.094$. This is an ambient bound on that particular finite position, independent of whether its metric error or normal-tube estimates extend through the collar.

The polar donor is the fine member of run 47154827256, artifact 15750549332, SHA-256 $513\mathrm{f}8413\ldots$ for the stored definition. The [original Bernstein enclosure](../scripts/r938_resume_the_returned_hard_disk_at_the_two_actual_bridge_peaks_with_a_complete_CMC_exterior.py) takes the supremum on complete radial polynomial spans with all angles and uses the maximum over every span from the pole. The returned record for extension length .165 gives the bound $R_D$ through **absolute physical polar arc length** .5433111380502584. The archive marked that entire portion unclipped. The new hard disk begins at $t_R=1.4435$ with pole at $T=1.929127911022494$. Its left transition has width .045. Consequently the largest required polar arc is $T-t_R+.045<.531<.5433111380502584$. The material pace is one, and the same disk is evaluated at the prescribed material longitude. This enclosure controls the whole transition independently of the previously established .5 range for certain other disk geometry estimates.

**Position and convexity.** Let $C_{ij}\in\mathbb R^3$ be the Cartesian control points on the receiver. The radial basis consists of clamped cubics with nonnegative basis functions $b_i$ of sum one. The angular basis on the complete material circle consists of periodic cardinal cubics $d_j$, also nonnegative and of sum one. The $d_j$ here are the scalar translates before reflecting and combining coefficient columns. Reflect the Cartesian points in the two coordinate planes to fill the circle from its quarter, with the normal coordinate zero at each fixed mirror. These reflections preserve the control norms. Hence the inner position
$$
B(t,\theta)=\sum_{i,j} b_i(t)d_j(\theta)C_{ij}
$$
satisfies $|B|\le R_C$ provided every control norm is at most $R_C$. The program projects the control *points* during selection and then compares every squared norm with $R_C^2$ using exact rational arithmetic on the returned binary coefficients. Here $R_C$ is the binary64 value of 1.518. No normal or radial compression of $B$ at individual material locations appears in this construction.

Put $a=0.30131541102249393$, $b=1.4435$ and let $H(x)=10x^3-15x^4+6x^5$ on $[0,1]$, extended constantly at the ends. Set
$$
w_L=1-H((t-a)/.094),\qquad w_R=H((t-b+.045)/.045),
\quad w_B=1-w_L-w_R .
$$
Since the two transition intervals are disjoint and $H'=30x^2(1-x)^2\ge0$, all three weights are nonnegative, of sum one. The position $Y=w_LP+w_BB+w_RD$ equals the retained position to the left and the registered disk to the right, with the same two derivatives there. Only the donor with nonzero weight is required outside the free interval. The cubic splines are $C^2$ across their interior knots and the quintic weights have zero first and second derivatives at their plateau edges. The reflected lower half has the same norm bound. Therefore, for each independently checked set of control points,
$$
 \sup |Y|\le\max(R_P,R_D,R_C)=R_P,\qquad
 \operatorname{diam}Y\le 2R_P
 =\frac{6868847718148713}{2251799813685248} <3.050382 .
$$
This argument uses neither the number of observation grids nor a largest observed chord. The radius target .30505 exceeds $2R_P/10$. Verifying the full signed normal tube at this radius, both principal curvatures and the common metric on the complete surface requires additional evidence. Prior certification of the frozen prefix's tube to .3005 remains a separate result.
