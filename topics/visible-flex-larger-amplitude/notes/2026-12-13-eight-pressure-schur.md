# Eight pressure positions and one initial field

**Numerical evidence.** Use [Run 49072073002 source](https://github.com/Rogerhu12/math-research-public/commit/be0be918d83f9b2cc147db1373d335fd03cb1035) part 0. A previous attempt (49066343358) stopped during cache cleanup. The completed run uses input archive 16654754743, the selected three-band initial field and all eight correction vectors over the two degree-eight background pieces 36 and 37 from archive 16615491506. Use the exact archive selectors in inp. This initial data set is separate from R3163.

Add nine independent rows in the $(208,140,57)$ space with grading $.76$. Fit the differences of the eight moving Grams against the same updated initial Gram. The run uses ten successive clipping and regularization pairs with three trial directions at each iteration. For each direction the line test forms the full quadratic Gram and includes the zero step. Retain by the least sampled peak over all iterations. The retained point came from candidate zero at step $.40$ on the first iteration. Later stages lowered the penalized objective without improving that peak. The training price was $.0229406$ ppb rounded up.

For validation reconstruct the new initial map first, recompute its actual Gram at every sample, and orthonormalize against that Gram. Use the two new shifted grids in the program. The sampled peak of the absolute relative squared-length change in ppb is below the respective entries, rounded up.

Stored clock | Shift .317 | Shift .863
---|---:|---:
.6378843750000001 | .022594 | .022654
.6354166666666667 | .024532 | .024525
.645625 | .022265 | .022466
.6447916666666667 | .022229 | .022464
.650625 | .022449 | .022610
.65625 | .022667 | .022797
.6460416666666667 | .022330 | .022476
.646875 | .022323 | .022514

The largest observed price on either grid occurred at the same clock and exceeded $.0245$ ppb, above the $.01$ ppb target. No claim of a lower bound for the search space, of a whole-sphere upper bound or of an interpolated motion is made. The report and NPZ SHA-256 are

    33bbc13e68a5c1d8ec6724284555f821d0d3c5bcc8a73e534eea6a243d8e2d12
    dd3d5d88540a177ad33bb74bb055cdcf93a0d84ba5a3c7028cb0c53caea82e7f
