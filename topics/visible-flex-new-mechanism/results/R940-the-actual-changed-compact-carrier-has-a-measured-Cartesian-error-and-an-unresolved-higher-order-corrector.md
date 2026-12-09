# The changed compact carrier has a measured Cartesian error and an unresolved higher-order corrector

**Status: numerical evidence; no higher-order solution was accepted.** This restores the [actual .070 input](R940-physically-weighted-continuation-advances-the-actual-compact-carrier-to-amplitude-070.md).

Run **48415005754/J148700568772**, trigger **0f6a17e555fe637f074c0711cda621dc27f2d618**, used continuation source **9b73ccca33cbfb1d801e20a3fd63332b7187feeb**, config **27764350e6edacbd9eeb25eefcce0bfe1e050c37**, physical solver **c3edcef07a9e5d0c4144b4050b49118c338613a7**, base equation **e2ab8cfc8aea039175fd10612238a08c474413df**, and Cartesian helper **68df7411400fb836edcbb912c63088e78183ae80**. Its preceding attempt 48414487473 stopped before scientific work because the helper source identity had changed; the inspected change only factored radial evaluation and added an optional position object. No scientific output from that stopped run was claimed.

## One actual position, not a determinant alone

On 699 by 376 independent material sites the actual .070 field's maximum relative spectral Gram error is **1.9294978927e-6**. The separate yy, mixed, and angular maxima are 1.9294600200e-6, 5.6437964562e-7, and 6.67e-16. Thus this particular approximation does not yet meet the ppm gate, even on this sampled grid.

The unprojected angular primitive has maximum position return 9.14e-10, angular turning return 2.06e-9, and normalized radial return 1.67e-7. The computation keeps those actual returns. It does not declare the primitive literally closed.

Its pole height is .9615352123984582, the sampled conditional paired-chord witness is .03594786802309802, and its sampled waist box has x extent approximately +/-1.00488783 and y extent +/- .9951291174. No sampled radius or box is promoted to a continuous diameter or normal-tube certificate.

## The higher square correctors failed honestly

At the same requested pole amplitude .070 the first lifted K16,N256 state reached retained physical weighted peak **2.4188968868e-10**, then rejected all actual Newton backtracks. The original scaled peak was 4.5895576477e-6. It missed the declared 3e-12 gate.

K20,N288 subsequently stopped with weighted peak .0006895142, and K24,N320 rejected all steps from its initial lift, with weighted peak .0006867731. These were not accepted inputs. The placeholder positive_horizontal_metric=false in the unexecuted outer audit of a failed corrector is not a measurement of negative projection.

All actual arrays were saved. The nearly corrected K16 state is **amplitude-0-K-16-N-256.npz**, 35113 bytes, SHA256 **3aef6bf5074e489d5f0dac3a2635c742a37688d3187fcac57e91b6982112ef5c**, beta=.08342353868516583. It can seed a different, explicitly declared representation, without being reclassified as an old success.

The 190.600-second scientific run is artifact **16339237440**, ZIP 115628 bytes, SHA256 **cc8ecb09589f83a7c2a5a63e0911d104fcfa2f95085e149bee191089612d7b93**.

## The finite shape steps changed the active curvature region

The old six-control gradients agreed between two difference scales to less than 1.60e-9. Nevertheless all five actual corrected .060 shape trials increased the geometry score. Before the step the sampled active curvature lay at y approximately .914; all five trials moved it to y approximately .480-.490. The same switch explains which recorded finite constraint became active at .065 and .070. A single active-point gradient is therefore inadequate for these tested step lengths. This is finite trial evidence, not a claim that every shorter descent direction fails.

The next solver uses the already independently differentiated integral basis V''=y^2 P, whose first three waist derivatives vanish identically, and keeps the beta and six-control dependence. The next geometry selector must account for the competing curvature regions. Neither step removes the need for one final frozen metric, full continuous verification, macroscopic material displacement, and a genuine positive unmarked image change.
