# Source-aligned refinement of the 90-degree high-amplitude fold

This is a prepared computational entry for a new H150 K25 fixed-C source-rule continuation. No source-rule fold, side bracket or richer-space critical thickness has been obtained with this entry. The code reads the stored input coefficients with SHA-256 verification. The original 64-by-128 K25 native candidate retains its previously reported status.

## Initial material field

Original Actions run 46931697963, case fold-a90-K25, archive 15667028418 contains the true-tangent center at order 1260. Its member states/e16c6686387666b29c45/3fd252d355977e81daef7131.npz has SHA-256 bc55e3c2bc66c7e3776feb10d0b80971633db39dd464597e73a3d4a68bd77b8b and its coefficient payload has SHA-256 3bac162659ae804a79aabb4c4cb3fe3915bd927e29a25acc29ddb5e9dea7c74c. Its storage key is h=0.018754786121 mm, C/C0=0.917337216912, tangent=true. The original fitted amplitude scale is C0=8.977425345094582 mm. Use its original 64-by-128 material rings, six original body-frame rows and the fixed natural reference at h=0.024 mm. The source G3 and G5 rules only modify the integration of the actual material energy, gradient and full geometric tangent. The full90 48-by-128 material rings and its h=0.6 mm whitener describe another control.

At h=0.018567238260 mm the separately verified native lower saddle and high-amplitude minimum have orders 1302 and 1314. These two fields were computed after the 1261 original sections. The full original-member and appended-field byte and raw payload hashes are in parameters/fold_source_center_4f20805d.json. Their source records and coefficient vectors are distinct from the center. Native energies, previous fixed-field integration and native stability do not stand in for new equilibria.

## Center correction and continuation

From the engineering directory, prepare the original geometry cache and use the same source files listed in the manifest. Keep the coefficient checkpoint in an Actions artifact or local restart directory. The next examples assume shell variables CACHE, GRID and OUT resolved to the selected directories.

```sh
python scripts/fold_source_center_4f20805d.py \
  --cache "$CACHE" --grid-dir "$GRID" --out "$OUT/K25-G3" \
  --K 25 --order 3 --mode fold --fetch-original
```

A locally restored original archive can be passed with --original-archive. A local extracted native member uses --native-label center and --native-member. The source rules retain the 855 raw shoulder spans and 128 material angles. G3 uses three Gauss points per span and 16 cap panels per hemisphere. G5 uses five Gauss points and 32 cap panels.

Read checkpoint_file and checkpoint_sha256 from progress.json after it records solved. Set FROM_FILE to the actual immutable NPZ path and FROM_SHA to the recorded checksum. Pass both to the independent G5 solve.

```sh
python scripts/fold_source_center_4f20805d.py \
  --cache "$CACHE" --grid-dir "$GRID" --out "$OUT/K25-G5" \
  --K 25 --order 5 --mode fold \
  --from-state "$FROM_FILE" --from-sha "$FROM_SHA"
```

Stop a failed comparison with its real status. A timeout saves the last physical iterate and its receipt. Within the same rule, mode and K, an incomplete iterate can resume through the exact --from-state and --from-sha pair, with a fresh output path. Only a solved prior section seeds a change of rule, space or mode. The center workflow next embeds an actual K25 solution in K33, repeats G3 and G5 independently, and compares the two critical thicknesses. K49 is available from K33 when needed. The ordinary coefficient counts for K25/K33/K49 plus the shared 15 enrichment fields are 840/1104/1632. Their full fixed sections have 832/1096/1624 independent columns. Zero-padding in the original (angular mode, radial order, Cartesian component) ordering and all six jets, original rings and body frame are checked before a space transfer. This radial hierarchy keeps M=5. An independent angular displacement-space test remains necessary where the full continuum claim requires it.

## Reaction and relaxed radial stiffness

Use the original fixed-section basis D and the first column l of its material-control lift, in mm per mm. For physical force gradient g and full physical Hessian H, the constrained section Hessian is A=DᵀHD. The relaxed field change per 1 mm of amplitude is w=l−D A⁻¹DᵀHl. The reduced energy derivative and second derivative are r=lᵀg in N and k=wᵀHw in N/mm. The code independently records the direct Schur expression. It retains full constrained inertia and original scalar HVP and centered-gradient tests. Its Hessian uses membrane, bending and geometric terms at the current deformed field. Every accepted material section uses its actual thickness h.

For h-dependent linear elasticity g_h=(g+2g_b)/h and H_h=(H+2H_b)/h. With v_h=−D A⁻¹Dᵀg_h, the components of the local two-by-two Newton system are r_h=wᵀg_h, r_C=k, k_C=wᵀH_x[w]w and k_h=wᵀ(H_h+H_x[v_h])w. Directional derivatives of the production analytic HVP are evaluated at a step and half-step then Richardson-extrapolated. The actual recorded fold residual uses r and the direct complete-Hessian k. The derivatives only propose new (h,C); each resulting section is solved. Sections with nonpositive constrained inertia remain unresolved. Corrected source states may follow a different branch and need the side checks below.

## Required physical side and convergence checks

For each candidate, at its own 0.99 h_c actually solve the two roots of r using --mode reaction_root --h-mm and an initial --c-fraction on each side. At K25 the signed native inputs with --native-label saddle or high_min are available as initial fields. Confirm that the lower-amplitude root has k<0, the higher-amplitude root has k>0, fixed-section inertia is positive at both, and the direct energy difference is positive. Compare the directly subtracted saddle-minus-well barrier across rules; it is sensitive to membrane/bending cancellation. At 0.99 h_c also solve --mode reaction_minimum between the two roots, checking k near zero, positive k_C and an actual negative minimum radial force. The two zeros themselves do not provide the lower-side reaction margin. At 1.01 h_c find the local minimum in radial reaction by --mode reaction_minimum and confirm positive r with positive k_C. Start from this solution to record actual outward fixed sections via --mode section at the original eight evenly spaced fractions on each side up to 0.38 and 1.03. Require the measured minimum and searched outward reactions to support disappearance of this local pair. A sampled local scan has finite coverage. A distant branch outside the tested neighborhood is a separate claim.

Match the two opposite-side radial-reaction margins and require the center residual below one tenth of the smaller actual margin, original projected tolerance 2e-5, section eigenvalue lower bound 1e-7 and convergence of the narrow event. Report the true direct native, G3, G5 and nested-space critical thickness separately, with absolute differences and relative differences divided by the finer level. When a fine denominator vanishes, retain the absolute difference and a null relative value. The script emits individual primitives, retains partial and failed checkpoints, and cannot label a complete physical fold certificate. Side scans and cross-run 2% comparisons should be aggregated only from actual returned states.

## Validation status

The underlying separable block tangent was checked previously against every column of full synthetic prestressed K21/K25 matrices. That software check does not validate this source fold driver. Its first physical solve, source side scan and input replay remain pending. The entry now records fixed-section sampling effects, centered derivative rank tests, verified restart identity and immutable block shard receipts. The actual fixed-space stationarity and complete stability checks are evaluated by the executable on the chosen new field.

## Durable resume and finite tolerances

Every field NPZ is content-addressed and immutable. A separate progress.json pointer changes only after the complete payload is flushed, renamed and synced. Retain all referenced state NPZs in the numerical artifact. A process killed between payload and pointer can restart from the earlier complete pair. Each full Hessian, directional derivative, near-zero check or line integral saves its numerical accumulators at 32-block intervals and at a requested time boundary. No completed geometry blocks are rebuilt when a verified partial is restored. Matrix-shard sizes are at most 1.2 MB before compression. The latest and preceding completed tile generations remain in private numerical storage rather than the Git report. Along with the signed field argument, use --from-block-index with the preserved source_block_receipts.json and --from-block-sha with its SHA-256. The index and every used shard are verified. A source block can resume only on the same physical field, rule, tangent representation, operator revision and directions.

The original compact 64-by-128 grid is regenerated in a fresh temporary directory from the 18 pinned source files and three pinned material archives. All native grid arrays, including reference and target samples, are identified by their raw hashes. A same-level or nested restart verifies the original physical ring functionals, the gauge row space, three actions of the physical natural reference operator, and all six jets on independent chart points. Eigenvector signs or rotations inside a whitening eigenspace can change without changing those physical tests. When resuming a partial sum the original numerical D and directions must still match that partial. The machine-readable receipt retains them.

A solved state used to start another rule, mode, control or richer space must pass its finite, bounded, recorded tolerance contract. The actual fixed-section force is stored in both its original coordinate and its relaxed lift. The correction (w−l)ᵀg measures the finite projected residual effect. A near-zero result keeps both stiffness evaluations and the observed derivative uncertainty. The analytic r_h is compared to centered full/half-step gradients along the relaxed fixed-amplitude direction. The C and h derivatives of k retain full/half-step HVP checks. The actual (h,C) Jacobian is scaled by h and C0 to compare force units. Its minimum singular value must exceed the observed finite-step matrix disagreement before a small center is passed to the next space. A source candidate with unresolved transversality or derivative sign remains explicit. A positive reaction minimum must also resolve k_C>0. Near the fixed-section eigenvalue threshold, the script independently recomputes the lowest eigenvector HVP and two centered gradient differences; a value inside that observed error remains unresolved.
