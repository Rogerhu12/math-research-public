# A moving actual anchor and all sphere frames: the complete paired response passes its difference and takes three finite steps

Run [47500202661](https://github.com/Rogerhu12/math-research-public/actions/runs/47500202661), job 145612280247, executes the already proved moving-anchor response from §14 of [the complete tensor derivative](../results/R939-two-exact-cylinder-adjoints-give-the-whole-spherical-scale-mismatch-a-cartesian-shape-gradient.md). It starts from evaluation 5 of run 47496814885.

**This is a new joint design input.** Within each candidate, every frame is compared with the actual induced metric of that candidate's one midpoint frame, through that midpoint's one material chart. The midpoint physical tensor and its chart move with the other frames between candidates. This is not descent at the preceding frozen tensor.

The unchanged starting physical world has error 0.426040513009466 against the preceding fixed reference and 0.44019169535926994 against its own current midpoint reference. Neither comparison is reported as progress. Three subsequent joint steps reduce the latter candidate-dependent merit to **0.4222535625693047**.

## 1. One forward solution per physical frame, including the anchor

Each candidate first solves or restores all nine physical coordinate systems. The midpoint system is solved exactly once. Its physical coefficients, coordinate coefficients, post-chart constants and paired matrix/right side define that candidate's actual reference. The second pass reads all actual tensor errors against this one reference.

At every new common-coordinate query, the inverse anchor location, its physical six-jets, its original metric and gradient, and its chart first and second derivatives are retained. The coupled response reuses these same anchor jets. It does not read a different physical interpolation or solve an extra coordinate equation at the inverse-anchor points.

Each of the three direction systems paired all 27 regions: nine compact cores and eighteen complete harmonic tails. In all 81 pairings, the metric-scaled difference between the paired anchor tensor and the reference was **exactly zero in the recorded arithmetic**. This is an internal consistency check, not a continuum error bound.

The original selected world's 6,804 scalar coordinate responses were restored. All nine operator matrices matched exactly; the largest restored response residual was $2.913\,10^{-16}$. Their dependence is on the physical coordinate equation, not the subsequently chosen reference metric.

## 2. Complete moving-reference derivative and one new physical difference

At paired common coordinates, the response uses

$$
\delta G
 =\delta H_a+\nabla G\cdot(\delta\chi_\tau-\delta\chi_a).
$$

Both physical frame variations share the same global Cartesian coefficient vector. The anchor coordinate response is evaluated at the inverse-anchor source point, using its already solved global coefficient response. The support rays are fixed when forming a row, so no eigenvector derivative is taken. The first variation is only a finite model; complete candidate metrics still decide acceptance.

One new centered physical difference at step 0.0005 checked this coupled formula:

| Quantity | Maximum metric-scaled discrepancy |
|---|---:|
| Current coordinate coefficients | $5.966\,10^{-11}$ |
| Current pulled-back physical tensor | $5.532\,10^{-12}$ |
| Moving actual-anchor target tensor, including both coordinate motions | $2.012\,10^{-8}$ |

Both perturbed nine-frame worlds and both independently changed actual anchor definitions are retained. The earlier fixed-target response check was not repeated.

The starting anchor's independent self-error was $4.5629109491\,10^{-8}$. The distinction between the current physical evaluator and a full fixed-definition refinement remains open.

## 3. Three finite joint steps

| Direction | Amplitudes tried | Selected amplitude | Actual joint-candidate tensor peak | Saved evaluation |
|---|---:|---:|---:|---:|
| 0 | 2 | 0.4 | 0.42452486822528 | 3 |
| 1 | 4 | 0.064 | 0.4225669501150453 | 4 |
| 2 | 6 | 0.01024 | 0.4222535625693047 | 5 |

All three directions had an accepted amplitude. Fourteen new quadratic separation models were solved in total. Every reported phase metric slack was zero; the largest inequality residual was $5.968\,10^{-16}$ and largest relative stationarity residual was $1.007\,10^{-16}$. The last model had 794 hard rows and 74 metric rows. These models are separate from the actual finite geometry and tensor tests.

The registered maximum was sixteen new separation models per direction. All three directions stopped earlier through the existing no-new-witness condition. Thus this run did not exhaust that finite separation budget. The twelve attempted amplitudes produced three accepted finite worlds; their physical and reference definitions are all saved.

The integrated quadratic merit also decreased, from 0.056940088196875946 to 0.05644432561849312, but the actual maximum tensor error remained the acceptance merit.

## 4. Whole-time material chart and independent physical layouts

For the final candidate the existing exact 32,256-box chart proof gives

$$
\det D\chi\ \ge\
\frac{107335274601707399511118373687365485879}
{340282366920938463463374607431768211456}
>0.3154300223456650.
$$

The unchanged initial world's certificate was restored; no initial chart proof was repeated.

| Independent 17-time complete layout | Tensor peak against the final actual midpoint | Largest sampled absolute curvature | Maximum point-to-ball defect at $r=0.736$ | Initial sampled diameter |
|---|---:|---:|---:|---:|
| 55 core rows, 43 angles, 16 tail rows | 0.44194126274042755 | 1.3665487758788284 | -0.0000010643084494946412 | 7.016780508050901 |
| 69 core rows, 47 angles, 19 tail rows | 0.4578731738084951 | 1.365382344812533 | -0.0000006319498553456843 | 7.014077625350184 |

These numbers are not compared as fixed-reference improvements with the preceding run, which used a different target. In particular the finite point-to-ball readings do not imply a continuous tube, and the sampled curvature exceeds $1/0.736$.

The final actual-reference definition SHA-256 is **b3467322630df007982baedbda5398baebd60e90935c84101510b99a5025d584**. It is frozen in the output files for a possible subsequent fixed-reference refinement. No such refinement or ppm conclusion is established here.

The required radius is relative to the eventual true initial diameter. The current auxiliary working radius 0.736 is stricter than the candidate design pairing 0.716 with an initial-diameter limit 7.16. Trying that latter pair is a distinct geometry design choice and still requires continuous proofs of both quantities. It is not a relaxation of the README criterion.

## 5. Actual cost and complete recovery

New cost: **45 forward solves**—eighteen for the one new centered difference and twenty-seven for the three new finite worlds—plus **nine restored forward fields**, **zero adjoints**, **13,608 new scalar coordinate-response right sides from eighteen retained current factors**, and **6,804 restored responses**. Pairing the anchor at all other regions required zero additional coordinate-response equations. Each new reference query's physical jets and local count are stored in its candidate manifest and query files.

Scientific wall time **180.984835643 s**, including imports **181.788452100 s**. Summary **2,219,363 bytes**, SHA-256 **3f125cf74a50a623817dc71fbdccb062340efbce19ce1076aff64fff236a7099**. Artifact **15924242588**, **601,077,202 bytes**, ZIP SHA-256 **1f28e543d919fce833aa59858d99a0271b4ea55c9ae276d60b37348a95c0919e**.

Selected fields: 'field-005-joint-anchor-iteration-02-amplitude-0.01024-time-00.npz' through 'time-08.npz'. The complete selected physical/time-chart definition is 'final_cartesian_world_and_two_global_charts.npz'. Its actual reference and all its paid query jets are copied to the root reference files and 'retained_true_frame_queries/'. All six candidate references, their true query jets, the difference fields, new responses, paired basis evaluations, finite models and witnesses remain in their own folders.

Trigger '627d6a982f7ab6435aa93d54e53fba09c4392d44'. [Joint entry](../scripts/r939_move_the_true_reference_frame_and_every_physical_sphere_with_complete_implicit_coordinate_responses.py) blob '7bdc97547b6d94c3ace2f2cad8e9720b8996ffd3'. [Candidate-reference helper](../scripts/r939_retain_one_actual_anchor_tensor_and_its_paired_physical_jets_for_each_joint_sphere_candidate.py) blob '0921df773ae31423028d9e0ed7897837f78dae2c'. The already registered paired band kernel is blob '7b4c2a896f77d5560d4f8e852d3cf3e0f063b84b'. [Configuration](../computations/registered-joint-actual-midframe-and-all-physical-spheres-with-complete-implicit-coordinate-responses-20261205.json) blob '2e6f1ced98beb783273ca06a303c38a19f3faae2', SHA-256 '6028510a451488d9b24b3882615e22a9aaea2a4757f16f86b515c9f5463091b5'. Workflow blob '10a5122494397dad855545ac2f84e075ceb5e1c1'.

The final selected physical state's next full coordinate response is not yet paid: direction 2 was based at the preceding accepted state. Continue with a genuinely new response on that selected state, preserving its current actual reference at entry and all already paid queries; do not reuse the preceding state's response under a new label.

## Later read of the retained anchor-query counters

The following continuation opened the already saved six candidate manifests without repeating their queries. Their new physical anchor-point counts were 33,377, 33,377, 33,377, 33,391, 33,395 and 126,581: **293498 actual anchor point reads in total**, with every six-jet retained. There were 27 target-coordinate queries in each of the first five definitions and 61 in the selected definition after both held layouts, for **196 saved target queries**. The next continuation restored all 61 selected paired queries and the identical definition hash without new anchor point reads.
