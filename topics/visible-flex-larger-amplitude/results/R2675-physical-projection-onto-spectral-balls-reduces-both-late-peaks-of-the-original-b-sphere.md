# R2675. Physical projection onto spectral balls reduces both late peaks of the original B sphere

Start at R2663 candidate 3 with its original B initial metric. Write the whitened Gram error as $(a,\sqrt2 b,c)$; Euclidean distance in these variables is Frobenius distance. Projection onto the spectral ball of radius $\tau$ clips both eigenvalues of this symmetric matrix to $[-\tau,\tau]$. Use an alternating split between these local projections and a single globally integrable displacement in the native quintic Cartesian space. The banded Jacobian inverse is free of the waist-radius anchor. Recompute the full nonlinear Gram after each update, retain the best iterate of each stage and repeat with radii .0145, .0115 and .0092 ppb, sixteen steps per radius.

| Original B time | Starting peaks, ppb | 54-pair physical peaks | 72-pair physical peaks |
|---:|---:|---:|---:|
| .972 | .01814982 / .01821585 | .01657896 / .01669635 | .01655304 / .01666076 |
| 1 | .01498835 / .01494255 | .01326067 / .01333486 | .01321470 / .01328517 |

Each pair uses the independent full-material .317 and .863 nine-probe meshes. For .972 select checkpoint 1. For 1 select checkpoint 3, with the zero-based order in the output state. The strongest .972 held contacts are on the disk near normalized radius .758 and angle .029. The last .0092 stage does not improve on the retained members. Both 72-pair held peaks lie below the rigorous R2695 lower bounds for *every* material normal graph of the starting R2663 embeddings. These new peaks are sampled. The earlier continuous upper bounds in R2671 belong to the starting positions.

[Workflow, split and input hashes](https://github.com/Rogerhu12/math-research-public/blob/1fc062119f174ff71951706c9ea3813a40a5fa1e/.github/workflows/larger-6b811939-project-the-true-unanchored-b-position-onto-the-full-spectral-ball-at-two-late-clocks.yml) · [run 48971519335](https://github.com/Rogerhu12/math-research-public/actions/runs/48971519335). The spatial state and report SHA-256 follow.

| Time / pairs | State | Report |
|---|---|---|
| 0.972 / 54 | `abfdb4ea3bf52060ae7b38f77cf67244471d2205043c9274ef282a5e42161494` | `169518de634b6426c2745147d5930b0b3972057bd4972166a0d767a7ed8851ae` |
| 1.0 / 54 | `5ebe71f3c7d2b187cb682145cb78218fbd7d041504b6f164f3cda4054c15e4a4` | `c7ad1b838a1a0904f0f20db1a84a736a32f6e7716766eca2fb143b3f5620a74f` |
| 0.972 / 72 | `30bcbe37ae841880184164976386e947cc10ee9343be75c6a8a729e4f0349480` | `3f10a36842a1513cd94d252cc622b8d1f318b671b2c724b61915c9b5572cb020` |
| 1.0 / 72 | `0e63215478e451474a9e2f30d90252e26fd49ef7990f9b53d609c99f6940aa33` | `320ae240548dda5403db6edde39d045c0bdbbef4bcec0f1b8f50fb336b5ffd1d` |
