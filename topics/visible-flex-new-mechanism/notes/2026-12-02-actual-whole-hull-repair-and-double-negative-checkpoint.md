# Actual whole-hull repair and checkpointed double-negative caps

## Entire original hull, complete new power complexes

Run [46905249192](https://github.com/Rogerhu12/math-research-public/actions/runs/46905249192), job143545547627, used fixed source blob23ed8e7be166f1af48273fdd4ff4effb17f62a9f at commit23ec026df2620f02c7a6a1e2eec1d4ad08211173. Script SHA25697b5dd056ab5820bfafb1a32560c09c67b16b4552cf78297a428c26f1553d938. Outer measured entry7080446197ns, contained source execution7067080600ns; they are not additive.

The restored eight-center source had reach .21598403748065825 and D=2.194512477457523. A new D2 orbit of four original-hull points, each of squared weight .060416556453568915, raises the complete finite-skin reach to .21860552622749188, or **.09961461986343308 D**. The preserved recorded band material lower bound is .30001426716577395 D. It remains below the required .1 D thickness, and it does not yet supply a common-metric motion.

The center comes from original hull vertices741/742/822 with probabilities .43998450793076277/.3331109064785504/.22690458559068674. The recorded reconstruction error is1.1754e-13. Recomputed finite contact slack is .001127115086684477. The target support improvement is .0018389772466957208. The LP reports lower/upper separated by -4.16e-17 from floating roundoff; this is a numerical comparison, not a validated two-sided enclosure.

The old small-weight spheres with radius .21621901578824235 were previously strictly exposed, with genuine full-dimensional power-cell witnesses. After the accepted orbit their minimum dual power becomes approximately .11584585, above their forced level .0935013255768724: they are hidden. The new worst cells are [34,851], [34,35,851] and their symmetric copies. Eight bad cells remain. Two subsequent new candidates worsen the whole geometry, so they were rejected. Removing the old last orbit also gives no improvement. The whole weighted-body Betti numbers stay [1,1,0,0].

Continue from the actual twelve centers and their weights in [the necessary state](../computations/whole-hull-and-double-negative-actual-states-20261202.json), modifying the newly exposed worst mixed cells. Do not repeat the previous radius or hull search. The independent full-surface normal-speed equation is proved [here](../results/global-normal-speed-equation-in-marked-flat-coordinates.md).

Summary12495 bytes, SHA256340fb8ad645e86f2187521840f7ea0fddca116e68690fe715e8528f8f1195b63. Artifact15616909890, ZIP10527 bytes, SHA25670dd5ad197a67627e8139d81db825c965bfb6d2059310f0b572652f00b775d6f.

## Genuinely new double-negative metrics: partial return, resume the saved roots

Run [46905249572](https://github.com/Rogerhu12/math-research-public/actions/runs/46905249572), job143545547986, used source db8f3941ad678d352113c407353f064f8b73a011, SHA256cabf899419ad5a377d3bf42e0e73aa3ebbabd78c4ff1942cf190ba20c6e34f51. The measured scientific entry5840523948ns includes the actual scan, import and partial-output handling; no contained timer returned. The previously measured222 one-saddle rows were not run again.

1368 new physical input families gave24767 distinct first samples,927 sign brackets and908 retained coarse first roots.393 pass the measured local-curvature and conditional macro inequalities.18 cubic readings are negative, including11 of those393. The coarse range is[-1156596027.2679565,306855367565.31915]. There are18 cubic crossing cells away from opposite k4 signs and38 k4 crossing cells. These are coarse numerical candidates, not established continuous cubic zeros.

The first independent DOP853 continuation failed in exact() because one scalar-returning segment passed float k to k[0]. It did not produce a validated root. The entire completed908-row NPZ was saved before the error, SHA256fa98991ca9d887c74215f7970b5af5fe81c3be00163a8f16bfc39815a482322f. Repair the scalar/vector contract and resume the archive; do not scan the1368 families again. The unequal-cap flux matcher can independently consume these archived source rows after the same interface repair.

Partial summary7994 bytes, SHA25608a152e7e287ff55eabbdeaae4ebf5267edb65aed002746220954448909c1df3. Artifact15619210448, ZIP134889 bytes, SHA256ddbab63d0457087cfa83b62eaf47748e95f233c6bc1fef408a69ef7c18483a4f. It contains the actual fixed_new_input_roots.npz and the partial summary. All source metrics remain distinct from the old flat-rate scan; each must be fixed before checking refinement.
