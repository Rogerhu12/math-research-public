# The two exact receiver-axis integrals transfer the initial curvature cover to the continuously resealed physical bridge

**已证明并已计算。** For the time-zero center of the continuously resealed family the complete initial diameter is at most $2.97908560511$. On $91.8139565785\%$ of the original $(Z,\xi)$ parameter rectangle, the resealed center has smallest outward principal curvature at least $-1.672240804218$. Its outward parallel at distance $r_0=.30$ satisfies the local two-sided curvature bound with radius $.29794>D_0/10$ there. Here $\xi$ is the normal angle on the normalized convex section. The coverage fraction uses $dZ\,d\xi$. The remaining boxes, the global normal strip and the time-dependent common metric still require independent control. [Previous directed cover and time-zero definition](R939-inverting-the-actual-frozen-sections-certifies-over-ninety-one-percent-of-the-initial-rolling-bridge-and-bounds-its-continuously-resealed-initial-diameter.md)

## Geometric transfer

At time zero the two normalizations use identical stopped donors and identical section weights. The resealing adds two scalar quintic Hermite polynomials $q_i(Z)$ to the logarithms of the two physical mirror widths. The center therefore changes by the actual spatial map

$$\Phi(X_1,X_2,Z)=(e^{q_1(Z)} X_1,e^{q_2(Z)} X_2,Z).$$

The same normalized $(Z,\xi)$ identifies the two center points. Let $\|D\Phi-I\|\le\eta<1$ and $\|D^2\Phi\|\le L$. Write $A=D\Phi$, $N'=A^{-T}N/|A^{-T}N|$, and take $II=-N\cdot d^2X$. For a unit tangent direction $V$ of the old surface the new second form is

$$ II'(V,V)=\frac{II(V,V)}{|A^{-T}N|}-N'\cdot D^2\Phi(V,V).$$

The denominator is at least $1/(1+\eta)$ and the new squared length is at least $(1-\eta)^2$. Thus an old bound $S\succeq-BI$ gives

$$ S'\succeq-\frac{(1+\eta)B+L}{(1-\eta)^2}\,I.$$

Only the negative curvature bound on the old surface enters. In the proof of this implication $\eta,L$ are needed on the old surface itself. The parallel-surface formula $\kappa_{r_0}=\kappa/(1+r_0\kappa)$ then provides the local outer bound. This calculation changes the second form of the outer surface as well as its positions.

## Bounds at the two ends

At the constant-meridian end of the strong axis the vertical normal component is $m=(Z_R-O)/(b-r_0)$. The horizontal endpoint is the fixed strong-axis meridian intercept plus $(b-r_0)\sqrt{1-m^2}$. The intercept contains the hard elliptic integral and the entire short taper integral. The verifier includes (i) the true elliptic integral using 100 positive binomial terms integrated with the exact recurrence for $\int\sin^{2j}$ and a geometric tail, (ii) the stored floating-point intercept, and (iii) both the exact taper integral and the literal positive 16-node rule. The taper polynomial in $\cos\gamma$ times $\cos\gamma$ is integrated with the cosine-power recurrence, at 256-bit Arb precision. The weak axis has $c=1$ and axial and meridional center radii $Sh-r_0$ and $S/h-r_0$. Both slopes and accelerations use the same exact support axes. The lower endpoint intervals are the two previously isolated original native inverse roots.

For each axis use the signed right endpoint interval and the old lower endpoint interval of the log value, normalized slope and normalized acceleration. The six Bernstein coefficients of the quintic are $b_0$, $b_0+b_1/5$, $b_0+2b_1/5+b_2/20$, $c_0-2c_1/5+c_2/20$, $c_0-c_1/5$, $c_0$. Taking interval first and second differences in physical height gives the following upper bounds.

| Axis | $|q|$ | $|q_Z|$ | $|q_{ZZ}|$ |
| --- | ---: | ---: | ---: |
| Strong | $1.456\,10^{-12}$ | $1.195\,10^{-11}$ | $1.441\,10^{-10}$ |
| Weak | $8.525\,10^{-12}$ | $6.717\,10^{-11}$ | $8.108\,10^{-10}$ |

For the prior center radius $R=1.18954280254$ put $q_*=\max_i\|q_i\|_\infty$, $v=e^{q_*}\max_i\|q_i'\|_\infty$ and $w=e^{q_*}(\max_i\|q_i''\|_\infty+\max_i\|q_i'\|_\infty^2)$. The spatial bound above has $\eta\le e^{q_*}-1+Rv<8.842\,10^{-11}$ and $L\le2v+Rw<1.099\,10^{-9}$. Also $2(Re^{q_*}+.30)<2.97908560511$, with the retained true hard parts inside the previously certified $1.484061$ ball. The free weak halfwidth is below $.733037000004$. Hence $B=500/299$ on the original covered subset certifies the stated new curvature bound and an outer local curvature radius exceeding $.2979999994484$. The modified initial first fundamental form is defined by its new embedding. The two second forms and diameter calculation give no pointwise identification of this metric with the earlier one.

Workflow 47533045247, job 145714275125, exit 0 in 1.519 s of measured subprocess time. Archive 15937743006 has 2051 bytes and SHA-256 `a7eca66f804d1e1b7dc4f291c51654bd5952c77dfd64ec222fc7f103aba2870b`. The recorded 1381-byte summary has SHA-256 `b772ad8c7a0520863c9de71ca3f2e09138584997f50b13be620fa37bcfdf0223`. No native evolution, earlier accepted box or material solve was repeated. [Exact axis integration](../scripts/r939_enclose_the_two_genuine_initial_spindle_support_axes_by_their_exact_short_meridian_primitive_and_the_stored_positive_quadrature.py) · [Transfer computation](../scripts/r939_transfer_the_directed_one_sided_curvature_to_the_continuously_resealed_initial_bridge_with_two_exact_spindle_axis_integrals.py) · [Configuration](../computations/transfer_the_initial_schur_cover_through_the_actual_spindle_axis_resealing_by_two_physical_jet_bounds_20261205.json)
