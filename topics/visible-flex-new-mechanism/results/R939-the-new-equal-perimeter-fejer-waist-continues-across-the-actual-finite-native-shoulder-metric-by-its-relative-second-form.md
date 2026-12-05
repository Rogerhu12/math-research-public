# The moving Fejér waist admits a computed continuation across the original finite shoulder metric

**已推导实际度量的相对 Gauss–Codazzi 方程，已得到两个分辨率的数值接片。** The initial sphere is the [closed shared-jet spindle](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Keep its actual finite native biquintic coordinate map $X(s,u)$ on the shoulder from the straight waist through radial station 23, $0\le s\le .09657545225079935$. The changed initial curve is the [template-0 equal-perimeter moving waist](R939-the-two-endpoint-tangent-planes-exclude-eight-separated-screw-cap-poses-on-the-changing-equal-length-waist.md). All data below use the original direct induced tensor $I=dX^TdX$.

Let $\nu=(X_u\times X_s)/|X_u\times X_s|$ and $(L,M,N)=(\nu\cdot X_{ss},\nu\cdot X_{su},\nu\cdot X_{uu})$. Write $A,B,C$ for the differences of those three components on a proposed surface. The Gauss equation gives
\[
 A={2MB+B^2-LC\over N+C}.
\]
The differences satisfy the two Codazzi equations
\[
 \begin{aligned}
 C_s&=B_u+(\Gamma^s_{su}-\Gamma^u_{uu})B+\Gamma^u_{su}C-\Gamma^s_{uu} A,\\
 B_s&=A_u-\Gamma^s_{su}A+(\Gamma^s_{ss}-\Gamma^u_{su})B+\Gamma^u_{ss}C.
 \end{aligned}
\]
Every coefficient is obtained from the actual two-jet of the given initial surface. If $d^s,d^u$ are its dual tangent vectors, put $b=(A d^s+B d^u)\times\nu$. The evolving frame satisfies $R_s=R[b]_\times$, and $Y_s=R X_s$. With compatible equations and initial frames one also has $Y_u=R X_u$. This last integrability condition is sensitive to numerical angular differentiation. The characteristic speeds in the displayed conservation form are $(M+B\pm\sqrt{M^2-LN})/(N+C)$. At the true waist $B=0$, the angular second form is fixed by the actual new arclength-marked curve, and $R$ sends both old tangent columns to the new ones. The angular grid samples of the old Gaussian curvature lay between $-.684947$ and zero, and no positive sample occurred; this read alone does not certify hyperbolicity on every continuous cell.

Run 47562754221, job 145807590360, integrated the two differences and the relative frame separately at 384 and 768 angular points. Both calculations attained the full station-23 boundary at each of five times without a detected change of sign in the angular divisor. Their maximal measured characteristic Courant number was below $.139$. The actual finite candidate is defined by adding to $X$ the exact waist displacement and a periodic trigonometric correction whose radial values and first two derivatives share quintic Hermite data. Thus the finest reported check differentiates the reconstructed position in both coordinates, independently of substituting $R X_u$ or the proposed second form into the audit.

| Time | Maximum relative tensor error, 384 angular unknowns | Maximum relative tensor error, 768 angular unknowns | Actual signed curvature range on the finer independent grid |
|---:|---:|---:|---:|
| 0 | $2.21\,10^{-11}$ | $4.9\,10^{-12}$ | $[-3.225807,3.262730]$ |
| .25 | $.00003566$ | $.000001830$ | $[-3.225273,2.515676]$ |
| .50 | $.00011375$ | $.000007377$ | $[-3.225802,1.863399]$ |
| .75 | $.00030120$ | $.000090601$ | $[-3.225536,2.689505]$ |
| 1 | $.00011869$ | $.000003645$ | $[-3.225655,3.516146]$ |

The finer independent position grid used 27 radial and 519 angular sites. The inner correction had exactly zero computed two-jet on the straight opening at every time. At the terminal time the full station-23 shoulder exceeds the required curvature budget near $1/.29628$ despite its small metric error. The estimate is regional and sampled; the free annulus between this shoulder and the moving true disk is still required. In 21.560065 seconds the calculation saved the actual interpolating controls and independent field values at times $1/2,1$ for both layouts, in artifact 15950251953 (47,593,190 bytes, SHA-256 `d315e9842eee1ee48be99595e26d9d21ab117a895eaeaa32c492afeae614d2d7`). [Relative second-form and actual-position source](../scripts/r939_propagate_the_true_new_fejer_waist_second_form_through_the_actual_nonrotational_metric_of_the_finite_native_shoulder.py)


### Directed sign on the original material cells

The archived finite shoulder has 960 angular cells per radial interval. Directed Bernstein calculations certify the actual Cartesian biquintic metric on every cell of radial intervals 1 through 22. On these 21,120 whole cells the Gauss curvature is strictly negative, the area density is positive and the angular coefficient of the second form stays away from zero. On the first radial interval the radial acceleration and mixed derivative vanish all along the straight entry circle. Division of their Bernstein polynomials by the normalized radial coordinate is therefore exact. After subdivision the certified total parameter fraction, relative to the full 23 intervals, is $7531579/7536640$. The 60,732 remaining boxes lie near the entry circle of the first interval. The uncovered fraction belongs to the original finite metric. It cannot be filled by reading the sign of a different analytic reference.

Run 47563303487, job 145809290337, saved all unclassified boxes in artifact 15951171525 (1,148,670 bytes, SHA-256 `39ffebc3cc7f91820f7a9638bc2571ef4f4460a6944ad16e83921f042e60414b`). [Directed cell calculation](../scripts/r939_certify_the_sign_of_the_gauss_curvature_of_every_original_native_shoulder_cell_with_the_flat_waist_factor_removed_exactly.py)


Run 47563608954 (job 145810274592) resolves the sign at each of the 960 original angular knots by rational arithmetic on the original radial Hermite polynomial and its angular first and second derivatives. On the first native interval the Gauss curvature is positive at every one of these 960 angles at each of the normalized radial coordinates $2^{-20},2^{-16},2^{-12}$. The largest checked value is strictly between $6.37004\,10^{-8}$ and $6.37005\,10^{-8}$, at angular index 439 and normalized coordinate $1/512$. Its actual radial coordinate is $5302091224622775/590295810358705651712$. The complete numerator and denominator of its exact positive curvature are in the receipt. At normalized coordinates $1/128,1/64$ all 960 nodal values are negative. In particular the old finite metric has both signs, even at the scale of its first radial interval. A strictly hyperbolic Cauchy existence theorem from the entry circle cannot be applied to this input. Artifact 15951007190, 57,337 bytes, SHA-256 `9cba4d474f8a3e5432adb7af2f0e0ef00999085f049a3062c371256e533a5bcc`. [Exact rational nodal calculation](../scripts/r939_resolve_the_sign_of_the_exact_gauss_curvature_at_the_first_interior_dyadic_parameters_of_the_finite_native_waist.py)

### Reconstructing both angular primitives on the same metric

For the same old surface, subtract the known waist displacement from $Y-X$. Reconstruct the remainder from a periodic angular primitive of $(R-I)X_u$ minus the angular derivative of the waist displacement. Retain the mean from the original radial integration. The radial derivative uses the angular primitive of $R(X_{su}+B\nu)-X_{su}$. In the radial second derivative, integration by parts removes the apparent $X_{ssu}$ term, producing $(R-I)X_{ss}$ and an angular primitive containing $-R_uX_{ss}$. Each stored radial station provides position, velocity and acceleration coefficients of one periodic Cartesian correction. The reported independent audit differentiates that correction together with the actual initial XYZ chart.

| Time | 960 angular unknowns, maximum full-shoulder Gram error | 1,920 angular unknowns, maximum full-shoulder Gram error | Signed principal curvature range at 1,920 |
|---:|---:|---:|---:|
| .25 | $.000001150$ | $.000000192$ | $[-3.22517,2.51607]$ |
| .50 | $.000001739$ | $.000000327$ | $[-3.22571,1.86340]$ |
| .75 | $.000002281$ | $.000000342$ | $[-3.22581,2.68957]$ |
| 1 | $.000002389$ | $.000000344$ | $[-3.22581,3.51645]$ |

At time $.75$ the 1,920-angle direct radial reconstruction still gives a $4.46\,10^{-6}$ maximum Gram discrepancy. Its raw angular tangent error is $2.34\,10^{-6}$ or less. The angular primitive on this same computed field reduces the actual maximum Gram error to $3.42\,10^{-7}$. The angular second-form divisor stays above $.25429$ at this time and the largest measured Courant number is below $.175$. At the terminal time the signed curvature reaches $3.51644$ before the eighth radial station. That curvature exceeds the required upper bound $1/.29628$. No continuous supremum or complete sphere metric follows from the finite Gram readings.

The same terminal reconstruction supplies both actual position and normal at each of the new original-material cut circles. With the previously selected eleven-parameter cap pose, the largest sampled endpoint-turn excesses at stations 8, 12, 16, 20 and 23 are respectively $.0026161,.0047019,.0155831,.0286417,.0385580$. The path ceiling uses an initial short edge connecting the given cut to either the original waist or station 23, followed by a stored original route. The extra $10^{-7}$ charge on that first edge is numerical. An exclusion proof for these new shoulder poses still requires directed enclosures of their positions and normals. These five actual failures already prevent adopting this as a successful numerical bridge.

Run 47563465198 (job 145809813135) used 57.313 seconds and saved both resolutions, all four material times and the independently differentiated fine fields. Artifact 15950853726, 148,591,678 bytes, SHA-256 `cbc82fcd678333ae2a70c720926124dc647d1235d18af9cd5e7bea8953693cba`. [Angular primitives, five material cuts and path pricing](../scripts/r939_integrate_the_actual_angular_tangent_twice_on_the_true_fejer_shoulders_and_compare_five_original_material_cuts_at_finer_resolution.py)
