# Frozen physical fifth residue and recovery without repeating completed scans

Run [46905249341](https://github.com/Rogerhu12/math-research-public/actions/runs/46905249341), job143545546528, keeps the actual interior secant shape, q and first ray fixed. The source is6a8bb5a52d4378a08e3adbdc671fa945d49b4c93, SHA2569494f254c8955ea6371e81405f537113086a66eca6b7c59c521442f505fb6389. It performs no shape or quartic refit.

| Grid | Strong cubic projection | Integrated-by-parts projection | Independently computed unit response | O5 using direct unit | O5 using reciprocity square |
|---|---:|---:|---:|---:|---:|
| 1024,12,112 | .00010250061066615788 | .000102499021511809 | -.07761101456475497 | .035620688777205256 | .047065527301414334 |
| 1536,12,112 | .0001025008205500734 | .000102500817705835 | -.07761103611521579 | .023824376478544296 | .02384110714474208 |
| 2048,13,112 | .00010250082088267486 | .00010250082092770792 | -.07761103626005947 | .023802310504834112 | .02379944862335115 |

The regular part is the explicitly reused archived fine regular term. It is not recomputed or charged again. The direct unit/reciprocity relative discrepancy is1.7271582e-5,2.5247621e-8,-4.3187578e-9 on these grids. The final strong and integrated projections differ by approximately4.5e-14, while the remaining full work is positive near.0238. Thus the previous coarse near-zero is not an established root. New lambda tuning, if undertaken, must use this actual physical operator and preserve the subsequently chosen g during refinement.

Mode12 has a true source about.00105049, solution about4.09904e-5 and measured source-relative off-node BVP defect1.3666880e-8 at the fine level; it is not a tiny eigenvalue resonance. Its contribution to the fifth projection is about1.48e-27, as the exact angular selection rule requires. The unwrapped zero-energy phase gives nearest index2 and phase.740869256, not a phase root. The old mode12 field defect was a completeness problem, but did not cause the cubic-five drift.

Outer actual entry34914634833ns includes source execution33994890143ns; they are not additive. Summary106904 bytes, SHA256185989678db020c83f69ea84433917c98a641eecaaa85caa6ff264f3e813d6a8. Artifact15618745907, ZIP22281 bytes, SHA256e9b9819cc3286fd58f27ff4854b785ca203fa567eb1df1a34bdfe2a2d21eb200. Recomputable full frequency diagnostics stay in the artifact, with source and exact identities in git.

## Original-octic unit chart: configuration fault, no field result

The first unit-Gauss run46906160725/job143548793075 stopped at the original archive guard because the new config omitted original_identity. The source did not reach a computed first field or scalar solve. Its actual entry was575907205ns, source SHA2565bfe8696ef6b2ba43063ba6dbe0ac0f2321cee4c6d1906a7d855f86ded31f535. The omitted value is restored from the successfully used original config; the archive guard stays intact. This is an input repair, not a mathematical change or a completed numerical result.

## Resume and unequal-cap inputs

The repaired double-negative source3c0876615cef0f554d90f439b9df59e8d8357899 consumes the exact saved summary08a152e7e287ff55eabbdeaae4ebf5267edb65aed002746220954448909c1df3 and NPZfa98991ca9d887c74215f7970b5af5fe81c3be00163a8f16bfc39815a482322f, checks908 rows and records recomputed_grid_rows=0. The only source correction broadcasts the spherical shoulder derivative to the input shape and robustly takes scalar values in DOP853. It continues the genuinely uncomputed independent pole and cubic refinements.

A separate sourceb74cdfd91c7750bbaea2fdddffb09d19c09adfc6 reads these908 and the old222 recorded source rows. It computes the previously unmeasured incoming flux columns, determines the actual material width algebraically, relocates each selected first mode independently, and re-integrates the actual matched second and third fields on both caps. The k6 forced solve is included; cubic cancellation alone is not used as a complete three-jet claim. Both new jobs retain their own timing and actual return before further nonlinear cap work.
