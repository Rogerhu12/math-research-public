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
