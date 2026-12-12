# R2747. Three full-grid tests of two further position corrections with the original B metric

At each clock the anchor is the R2707 slow continuation, row 4. A single new Cartesian position per clock lowered the maximum on three separately shifted complete material grids. Prices in ppb are the operator norm relative to the unchanged initial metric of B. Each entry gives anchor and new price at nine probes per spatial cell.

|Time|Shift .317|Shift .863|Shift .571|
|---:|---:|---:|---:|
|.972|.01454500 → .01404733|.01465982 → .01383900|.01438195 → .01381587|
|1|.01191811 → .01160290|.01196304 → .01185763|.01182645 → .01158224|

Use the last saved coefficient row. The three new .972 peaks occur on the disk at radii .753, .632 and .602 near the first mirror. At the terminal time they occur on the shoulder at 1.432, 1.573 and .0452. The sampled maximum absolute curvatures are below 2.97625 and 3.01992. The continuum estimates in R2723 concern the input positions.

Reconstruction uses linear combinations of physical positions on the common material sphere. At .972 the eleven fields are the differences of five continuation radii from the anchor, three returned positive-initial fields, a signed return, the gradient of a quartic in the squared ambient coordinates and its addition to the difference of the warm and anchor positions. At 1 use five radii, three tangent/normal responses, four angular-primitive fields and the two ambient fields. For the ambient terms differentiate the actual composition through the full spatial second jet. With the inverse initial frame applied to the anchor tangents $U$ and the added tangents $D$, the signed change is $U^TD+D^TU+D^TD$. Eigenspaces of this tensor plus the anchor residual give supporting rows for coefficient updates. Fit on shifts .319,.741 at probe levels 7 and 5 respectively. On all three held grids independently rebuild the new position and its full Gram matrix.

[.972 program](https://github.com/Rogerhu12/math-research-public/blob/00e98a421ad0f8b58547d8a420eebb93677ca3d1/.github/workflows/larger-6b811939-jointly-price-physical-branches-and-spectral-continuation-on-the-original-b-sphere.yml) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48979670712) · [Terminal program](https://github.com/Rogerhu12/math-research-public/blob/b3d9a3cf542a7093a93b99ca8dd07b8af1bd7737/.github/workflows/larger-6b811939-combine-terminal-cap-and-shoulder-positions-with-spectral-continuation-and-global-potentials.yml) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/48982497822). Rows give artifact ID, ZIP, state and report SHA-256.

```
16619972967 1756fb56eca1b99fe31f4703762ff6771949e3ee6eb6bb875b1c50219b0eb720
8e31935fc760372f4b81e26366ac96e18a92c1c673d4a684e02faca562a7ad5c 7434c6bd2fc529efcb6d587a1fea60496f6f78e61f071dd6703fc593f87d77ee
16621825247 08ba63d7737eda5311aa6561dfa49166cc2f498b2486e9f5e1e445ab8320615e
c2915876d0f29aefd550c0932baee8ffcf4fd6333c25e3e436a89567674abe74 0f5f8d741ec569ebc7c9a0299c6ecb2e9e0ff83ef7b478684752991b6338fb42
```
