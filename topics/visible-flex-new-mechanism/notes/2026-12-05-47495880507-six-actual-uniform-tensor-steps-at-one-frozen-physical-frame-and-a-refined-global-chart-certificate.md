# An actual frozen midpoint tensor, six new complete physical steps, and a sharper proof for the unchanged material chart

Run [47495880507](https://github.com/Rogerhu12/math-research-public/actions/runs/47495880507), job 145598754081, restored the selected complete sphere from [47492079995](./2026-12-05-47492079995-six-more-complete-uniform-tensor-steps-and-the-first-unaccepted-chart-certificate.md). It replaced the former original-coordinate mean target with the actual induced tensor of that world's frame at time $1/2$, expressed through that frame's already solved material chart. The physical coefficients and that one reference chart were then frozen for all six new directions.

The initial comparison **changes the reference**: the unchanged physical world has peak error 0.5026207917 against the former mean and 0.5676627261 against the new real-frame target. Neither number is reported as a decrease at fixed reference. The subsequent six accepted steps all use the same new fixed tensor.

## 1. Definition and numerical consistency of the real reference

The target is $G=(\chi_{1/2}^{-1})^* I_{1/2}$, where $I_{1/2}$ comes from the selected physical coefficients of evaluation 13 in the parent run. Its complete core tensor and both derivatives are read from actual physical two-jets. The exact common polar metric is retained on both infinite ends. Inverse-chart first and second jets give the tensor and its derivatives in common coordinates.

No reference PDE, nodal tensor fit, or averaging over frames was performed. The saved real-frame definition is 'fixed_true_frame_reference.npz'. Every new target query records its definition hash. Former mean-target queries are not loaded or mixed into this cache.

The independent numerical anchor self-error was $4.5556594608\,10^{-8}$. Reference derivative differences at steps $2\,10^{-5}$ and $10^{-5}$ had maximum relative metric-scaled discrepancies $7.16\,10^{-8}$ in the radial direction and $3.830\,10^{-7}$ in the angular direction. These are consistency checks of the current physical evaluator, not directed bounds or the required same-definition convergence proof.

## 2. Reusing every already paid initial coordinate column

The parent run's last unaccepted direction was based at exactly the selected physical world. Its complete coordinate responses depend on that physical world, its coordinate equation and gauge; they do not depend on which target tensor is subsequently evaluated.

All nine 'complete-response-06-time-*.npz' files were restored. Each retained operator matrix matched the current matrix exactly, and all 6,804 scalar response right sides and solutions were reused. The new target and its two gradients were inserted into the existing full-tensor response formula. No initial response equation was solved again.

One new physical-direction centered difference at step 0.0005 checked the changed target's moving-query term together with the complete response. Its scaled discrepancies were:

| Quantity | Maximum relative discrepancy |
|---|---:|
| Coordinate coefficients | $7.334\,10^{-11}$ |
| Pulled-back actual physical tensor | $8.165\,10^{-12}$ |
| Moving evaluation of the new fixed target | $3.510\,10^{-8}$ |

The plus and minus physical worlds and their nine fields were saved separately. Later accepted physical states required genuinely new response systems.

## 3. Exact restriction strengthens the existing whole-time chart certificate

The new proof kernel extracts the exact cubic Bernstein coefficients of each compact radial B-spline cell. The four sample-to-Bernstein transform has rational coefficients. It then restricts both radial and time Bernstein tensors by exact midpoint de Casteljau operations. On each harmonic polar end it partitions $q=e^{-|x|+\mathrm{cut}}\in[0,1]$ into four intervals and encloses each integer power $q^k$. The trigonometric bounds and final determinant products use the existing directed integer arithmetic.

This changes only the enclosure of the **same** finite coordinate map. No coordinate solve, physical shape, time interpolation or chart coefficient changes in this proof operation. The eight time pieces and 17 radial pieces are each bisected, with 48 angular sectors and both partitioned infinite ends, for 32,256 boxes.

For the initial unchanged nine-chart family, the earlier lower bound 0.0001491563137 improves to

$$
\det D\chi\ \ge\
\frac{162354623122390158672007645184136504413}
{340282366920938463463374607431768211456}
>0.4771173557756278.
$$

Thus failure of the earlier coarse enclosure was not a proof of folding. The previously rejected physical worlds remain preserved; this run does not repeat their PDE solves or claim they were selected.

For the final new world, the same refined proof gives

$$
\det D\chi\ \ge\
\frac{122315520276410012455417340075583549759}
{340282366920938463463374607431768211456}
>0.3594530077570222.
$$

The source is [exact radial/time Bernstein restriction](../scripts/r939_refine_the_existing_whole_time_chart_certificate_by_exact_radial_and_time_bernstein_restriction.py), blob '3d1c37668a9865aa0ba2fba046ba7b9d6f5aad81'. This is a stronger implementation of the existing whole-chart proof, not a new physical mechanism.

## 4. Six actual finite steps at the same real-frame target

| Direction | Amplitudes tried | Selected amplitude | Actual maximum tensor error | Saved evaluation |
|---|---:|---:|---:|---:|
| 0 | 1 | 1 | 0.5110080305481688 | 3 |
| 1 | 2 | 0.4 | 0.49539317125654847 | 4 |
| 2 | 2 | 0.4 | 0.47312046595243706 | 5 |
| 3 | 2 | 0.4 | 0.45205424595947363 | 6 |
| 4 | 3 | 0.16 | 0.44505083884930197 | 7 |
| 5 | 4 | 0.064 | 0.44068928881316727 | 8 |

All six directions had an accepted amplitude. The original actual geometry gates were unchanged: radius 0.736, initial sampled diameter limit 7.36, complete sampled two-sign rolling-ball tests, dense sufficient bending bounds and the actual whole-time chart proof. Fourteen amplitudes were attempted. Apart from the two difference evaluations, six new finite nine-time states were read; all six were selected. The other eight attempts failed an earlier geometric gate.

There were 55 quadratic separation models. Every reported phase metric slack was zero; the final model had 1,072 hard rows and 167 metric rows. The actual finite checks, rather than the finite affine model or phase slack, decided acceptance. The integrated quadratic objective increased from 0.0460613547 to 0.0510183690 while the maximum tensor error decreased. The objective was not used as a surrogate for the required maximum.

| Independent 17-time complete layout | Tensor peak | Largest sampled absolute curvature | Maximum point-to-ball defect at r=0.736 | Initial sampled diameter |
|---|---:|---:|---:|---:|
| 55 core rows, 43 angles, 16 rows in each tail | 0.4605961932695337 | 1.352851395360044 | -0.0000010643084494946412 | 6.9912670827023495 |
| 69 core rows, 47 angles, 19 rows in each tail | 0.4807237909935167 | 1.3419433068676043 | -0.0000006319498553456843 | 6.993893167537049 |

This reaches the registered six-direction budget with continued actual progress. Continue from evaluation 8 and preserve the **same saved real-frame target**, rather than choosing the new physical midpoint as a fresh target. Its physical coefficients differ from the coefficients that defined the frozen reference. The final state's next coordinate response is not yet paid: direction 5 used the preceding selected state. The target derivative and response checks in this note need not be repeated.

Continuous physical embedding and reach, continuous diameter and endpoint-motion bounds for this newly changed world, and fixed-definition metric refinement remain open. None of the earlier endpoint witnesses automatically transfers to this world.

## 5. Recovery and actual cost

Trigger 'cf86dfcae7871d62ea4006932ca1fb5a474ffa57'. [Entry](../scripts/r939_continue_all_column_uniform_tensor_steps_on_one_true_frame_metric_and_a_refined_whole_time_chart_proof.py) blob 'e75bf458e4cc9ce76e965e84e61706aef72854dc'. [Actual reference helper](../scripts/r939_freeze_the_actual_induced_tensor_and_the_already_solved_chart_of_one_saved_physical_frame.py) blob '971030f3201081e36b7d59b3186a34203f2517a3'. [Configuration](../computations/registered-actual-midframe-reference-and-reused-all-column-responses-with-a-refined-global-chart-certificate-20261205.json) blob '9b5abb709a24e161c3a891133a48bcda6ccfec71', SHA-256 'd6486e58caa6f463c6e79594947e454cab84efd531c460a7469ee1d7dfc6c9ef'. Workflow blob '20ca9c667e962c28e54c82528f13ae11486f09fb'.

**72 new forward solves, nine restored forward fields, zero adjoints, 34,020 new scalar coordinate-response right sides from 45 current factors, and 6,804 restored scalar responses.** Scientific wall time 259.227154191 s, including import 260.194035046 s.

Summary 7,763,975 bytes, SHA-256 **d7410e1effa6fe667e6a39ff1d6d87de648e7fbf57d4e6007d9aa4fc9cb45abf**. Artifact **15922058011**, 369,755,234 bytes, SHA-256 **5650fa262ea008537b0bbe054434f7a8378d5c6b67396c03d0d893aad86a6ef2**.

The selected nine fields are 'field-008-uniform-iteration-05-amplitude-0.064-time-00.npz' through 'time-08.npz', paired with 'final_cartesian_world_and_two_global_charts.npz'. The artifact includes the exact fixed real-frame reference file and manifest, all new target queries, all new coordinate fields and responses, the restored initial response files, the three original geometry bases and the original physical world/operators. Recovering this definition requires no old physical solve.
