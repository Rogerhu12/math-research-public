# Strong center, first missing angular Darboux equation

At the a253 field and fixed metric 25b77868, the nonlinear M40 and M48 native cut centers, their 113-bit charts and complete physical derivatives are already returned. With these cuts attached, run 46880133796 continued the actual 977-node, 512-angle annular equations with the outer height fixed at the given 32 coefficients plus zeros. The maximum of the unmodified equations at the initial zero lift was the same for both orders. It is the projected Darboux equation at physical frequency 66, node index 525 and radius 1.1873782109004936e-10, with value −0.02848439258572633.

| Order | Paid partial artifact | Attained fraction | Replayed maximum after subtraction of the homotopy source | Remaining original row 66 |
| --- | --- | ---: | ---: | ---: |
| 40 | 15601628921 | .32327447143554694 | 2.1756642517057312e-11 | −.01927611562855141 |
| 48 | 15605915625 | .02480370556640625 | 1.1262996009196742e-11 | −.027777874099120015 |

The first checkpoint has SHA `e00276eeb4479b377adc6edaa64d866beda15c712db5daa9eba5a2e45f0e3dcb`, the second `334ac2f45aa69b09cdc7583c956a8fadfa2a51c8adc3d59c9337b841ce92bad7`. Each original solution and all 1,152 original native stage derivatives were rebound using the preserved fresh F/J and the complete physical cut. All 158,274 and 189,538 annular node, midpoint and boundary equations, respectively, were reevaluated at their paid partial states. The corrected equation at fraction s is F(X) − (1−s) F(X₀) = 0. In both cases the maximum remaining *original* row stayed at the same physical node and frequency. The original physical-domain minima at the two partials exceeded .9936.

## Which low modes force 66

At the initial 32-mode state the largest represented frequency is 64. Kinematic and linear Darboux terms have no frequency 66, and differences of two represented frequencies have absolute value at most 62. Products in the Darboux equation therefore generate its frequency 66 only through the 16 unordered pairs (2,64), (4,62), …, (32,34). Write u, p, pₓ for the angular height, momentum and radial momentum derivative. At this point, the angular quadratic expression is

$$
(p+E u_{\theta\theta})p_x
 +A(p^2+p u_{\theta\theta}+w^2u_\theta^2)
 -E(p_\theta-u_\theta)^2 .
$$

Using the original scalar coefficients and exact rational Fourier convolution gives −0.028484392585726263. The largest term from a single frequency pair is −0.026892218382503982 for (2,64). Next are −.005021643341502086 for (18,48) and +.003078821219513516 for (14,52). The absolute pair sum is .05084972265464872. The independently integrated 512-angle original row using the single-node call differs from the exact real polynomial coefficient by less than 2.8e-16.

## A local correction allowed by the actual equations

With the point state fixed, the Darboux equation is affine in pₓ with multiplier S = 1+p+E uθθ. In the ordinary cosine convention, restrict the unknown pₓ coefficients and tested outputs to indices 33 through M. The diagonal is 1+p₀. The off-diagonal entry at (i,j) is S_|i−j| / 2, since i+j exceeds the highest represented frequency index in S. For M40 and M48, at both the seed and each genuine partial, exact rational LDLᵀ factorizations give strictly positive pivots in these complete 8- and 16-dimensional blocks.

At the M40 partial, changing the frequency-66 pₓ coefficient by +.023335811736214 together with the other seven high pₓ corrections brought the entire newly represented local Darboux block below 5.52e-17 on original reevaluation. The M48 partial required +.03376188223050346 for frequency 66 and the other fifteen high derivatives, bringing the entire new block below 1.44e-16. The physical-domain guard depends only on the point state and remained identical. The low local Darboux equations changed by as much as .007060823100752567 and .01050655368753656. The neighboring midpoint and common-boundary equations remain to be solved. The largest point-state Jacobian column of the frequency-66 equation at both partials is the new height u₆₆, with derivative +12721.0553 at M40 and +12695.2665 at M48.

The annular boundary code places each independent physical outer height H_j in its outer equation as −H_j/(RW) at full load. Its explicit derivative in the interior frequency-66 row is zero. These local evaluations therefore identify a new interior degree of freedom capable of affecting the residual. Releasing the common high-frequency H_j across the actual shoulder and annulus is a separate way to obtain global matching controls. A nonzero required H_j does not follow from this one interior row.

When two exact Darboux height fields have the same metric, height and first normal derivative along a common boundary, tangent differentiation gives the same tangential and mixed covariant Hessian components on both sides. Their Dirichlet and normal derivatives also fix the same right-hand side of the intrinsic Darboux determinant. Subtracting the determinants at the boundary gives Hθθ (Hrr⁺ − Hrr⁻) = 0 for the common tangential covariant Hessian. If Hθθ is nonzero on a dense subset of the boundary, continuity gives the same radial second derivative along the entire boundary. Verifying these hypotheses for a whole fixed-metric interface requires pointwise equations and common traces beyond the present finite annular returns.

## Independent readback and reproducible scope

The root independently re-executed the exact pair decomposition and complete local-block programs from the same original field and both saved nonlinear partial states. The two outputs reproduced every byte of `8880ca04b48e03e62817302a0a7bf15852a2fbae2587afa830220e8552704366` and `6374bbbda7b0a73ecbb0f2bc44c0ac3b14e3bd605ced48d48e10a07e33826303`. The exact polynomial calculation treats each stored physical scalar and Fourier coefficient as its represented binary64 rational. The separately evaluated original sampled equation retains its reported floating-point discrepancy.

[Full partial replay](../scripts/resume_980f70e5/parameters/fixed-angular/true-angular-ring-partials.json), [exact pair receipt](../scripts/resume_980f70e5/parameters/fixed-angular/true-angular-mode66-forcing.json), [all local block receipts](../scripts/resume_980f70e5/parameters/fixed-angular/true-angular-added-local-block.json). Sources are `fixed_native_angular_partial_replay.py`, `fixed_native_mode66_forcing.py`, and `fixed_native_added_local_block.py` in the original geometry directory; each receipt records its entire source SHA256.

The genuine augmented continuation is run `46888132424`, source commit `2121153e791d56f68cb9bacc471107961d00906b`, continuing each distinct paid partial. No local derivative correction above is substituted for an accepted global state.
