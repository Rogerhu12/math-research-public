# Material continuation on the moved R1337 body

This continues the second accepted **actual Cartesian** body in [R1337](../results/R1337-actual-cartesian-area-correction-on-the-fixed-material-shoulder.md). The physical image is held fixed during this step; the full material map changes on that image. The metric remains `8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a`.

The complete source `computations/199e704e_space_material_cycle.py` is 11939 bytes, SHA256 `5f8233482ad927ff77f9a27cba9d10a7a07059050dd364d759495baf6454d04f`. The published copy was compared byte for byte with the executed source. Starting inputs are R1337's authenticated input directory, first physical state, da28 spatial state and 68c material state. The changed physical parent is 6097 bytes, SHA256 `035a832a43c4f548971a8cf17dc2d3e44844f153de73b4ac8e057519fb3ae09f`; the material parent is 8437 bytes, SHA256 `68c025a84a0f4e6890bc198ed9c8583215755dca079582fa94a1c6fcf9d151c1`.

With those files at the following relative paths, the actual invocation was:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u \
 computations/199e704e_space_material_cycle.py \
 continuation-inputs vector-balanced/state-1.npz flat-small/physical.npz \
 material-joint/material-01.npz area-joint-03/physical.npz \
 fermi-da28-partition.json area-cycle-material-01 \
 --operation material --modes 8 --material-trust .002 --waves 9 \
 --station .2538595454545454 .445058959258554 \
 --station .39166666666666666 .1911986378944138 \
 --station .035 0 \
 --station .36098484848484846 .39269908169872414 \
 --station .17886363636363636 1.0682265870215641
```

The 756-column actual material derivative differed from its centered difference by at most `6.854947554035817e-9`. An independent Cartesian tangent-Gram calculation agreed with the material evaluator to `5.520757462296189e-16`. The accepted fraction was `0.5`. On the two complete Cartesian grids, 797 by 252 and 1588 by 503, the relative Gram maxima changed from `.0036917092722203344 / .003693522851379004` to `.00367291180665032 / .003674939311782982`. The changed chart's sampled minimum Jacobian was above `.67429`.

The proposal is 6674 bytes, SHA256 `ca4486f2c19b4fc59c7977f98759b8391eb468bf63da11ea9647ca1ff2d44941`. The combined checkpoint `joint.npz` is 13249 bytes, SHA256 `ff55f94b09f6e827f80d4564f7783906ec8ac6698d7c083550c31c1efe00af56`. It contains both the unchanged actual spatial coefficients and the new material coefficients, including the full parent identities. Its numerical arrays are retained outside Git.

The physical area, curvature and radius are unchanged by this material-only step. These are sampled acceptance results, not a continuous chart, tube, all-phase or whole-surface 1 ppm certificate. In particular, the older R1330 reach proof is not transferred to this changed physical body. Further changes of the target metric are separate design steps and are not fixed-input refinement of this result.
