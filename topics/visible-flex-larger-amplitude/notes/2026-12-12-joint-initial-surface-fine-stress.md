# One common initial sphere at two of the previously failing times

**Numerical evidence.** On both shifted nine-probe grids the spectral error of each of the two actual refined positions is below $10^{-11}$. The new common initial surface is different from both columns in R2802. Comparisons down each row keep it and its induced metric unchanged.

|Time|Shift|Before in ppb|After in ppb|After Frobenius RMS in ppb|
|---|---:|---:|---:|---:|
|$31/48$|.317|.037591|.0099180|.0041380|
|$31/48$|.863|.037434|.0098373|.0041368|
|$1/3$|.317|.044675|.0094254|.0038462|
|$1/3$|.863|.044408|.0094835|.0038459|

These are upward rounded **measurements**. The first row leaves very little slack. Neither a continuum bound nor any accuracy for the intervening times follows.

**Reconstruction.** On R2530 B retain the full three correction layers. At zero add the $(46,33,27)$ field with grading .76 from R2722 row 13 and the $(434,284,83)$ field W on the stored higher B knots from part 0 below. At a listed positive time start with its three layers and its own Z from this same part. The four jointly fitted times are $31/48,1/3,17/48,.972$ in binary64.

The joint run uses four iterations on five radial probes, shift .5. To choose extra initial directions it takes the remaining residuals after one and four applications of the penalized moving solve at each time and maps them back through the initial solve. It solves the common minimax problems in this subspace, reusing up to two recent initial increments. It scores the resulting changes as physical increments of both initial and moving positions, including the quadratic Gram terms in the step search. Use the final arrays. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f113842c8b4e01a19204560e90bf7a02831713ee/.github/workflows/larger-6b811939-jointly-adjust-the-true-high-initial-modes-and-all-hard-position-responses-on-the-same-physical-input.yml) · [Public run 48982063191](https://github.com/Rogerhu12/math-research-public/actions/runs/48982063191) part 0.

With this initial map now fixed, add only the $(1229,768,92)$ moving field from parts 0 and 1 respectively of the second run. Use its ten nonlinear steps with free waist, seven radial probes at .5 and independent validation on nine probes at each indicated shift. The stored w and M are the two shared initial arrays. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/7ace8f2ab50eca3e4526ec99180ab756b504f79a/.github/workflows/larger-6b811939-finer-stress.yml) · [Public run 48988349993](https://github.com/Rogerhu12/math-research-public/actions/runs/48988349993) parts 0 and 1. Part 3 and 4 input tuples in this driver require the separate late-time repair. The R2151 and R2798 amplitude and thickness bounds must also be checked for this new initial surface.

For the first run followed by the second, the rows give part, NPZ SHA-256, artifact ID and ZIP SHA-256.

```
0 3a4b83b570e89b1f18a64b96c44f7d7107bca27c2615acb8837cefd107b4a8f2 16621457459 bdcc270a1107118e3f05b2b46eceda2e01a1ba326c58af08bd5ec449bfd46193
0 ecbb05e7b765c94762a1106e70dbd30dd8fd3ac4b55cc4df993e6f7e6d727f9d 16626925212 75ffa94c8846c71e7d4430eb7f2ca70645bd4ca42571bddeadf2dd72b565fa62
1 d448aca4f8e96b28ba91fe6d9121c71b7123fb9566bf1c52b18a6ba642b6926a 16625559813 bf6463f8cc4447c4748f722ad82423badda0a3cc5486951c54b7d8c7b0211a79
```
