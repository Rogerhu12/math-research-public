# R2455. Six free gradient directions and a variable clock in the actual isometric spacetime jets

The tangent polar correction gives the exact Gram at a material seed. Its spatial Jacobian has six free first-order directions, three infinitesimal rotations of the corrected tangent frame and three images of the unused normal input. Optimize these along with three nodal position values and three derivatives in the scaled clock coordinate. Reflect vectors, axial rotations and normal columns with the appropriate parity and set the initial spatial correction to zero. After the linear update, recompute the finite tangent Gram and apply its positive polar inverse square root. This puts every selected physical site back on the exact nodal isometry constraint. R2451 then fits the free nodal values by the all-pair circulation criterion.

For each group of three runs use the spacetime coordinates $(\tau(t),P_t)$ with $\tau=.5t,\ 1.5t,\ t+.35(1-e^{-t/.0234375})$, in that order. This changes only the geometry of the ambient extension problem. The clock $t$, the entire physical interval and the original reference metric stay fixed. The 10, 17 and 24 original material seeds generate the stated full reflected site counts. In the table $H$ is the root sum of the squares of the three coordinate gradient Lipschitz budgets, measured in $10^{-9}$ units. Prices use actual finite Gram in ppb. Power-gap upper values concern numerical optimization of the extension, with the native surface evaluated separately in binary64.

| Part | Sites | Starting $H$ | Fitted $H$ | Nominal held peak | Maximum gap-upper estimate |
|---:|---:|---:|---:|---:|---:|
| 0 | 966 | 338.0795 | 147.5628 | 2.596488 | 14.524953 |
| 1 | 966 | 56.3752 | 49.1207 | 2.601200 | 2.601232 |
| 2 | 966 | 13.4497 | 8.8447 | 2.650850 | 2.650855 |
| 3 | 2430 | 344.2134 | 151.5203 | 2.610853 | 25.428537 |
| 4 | 2430 | 56.8315 | 49.8924 | 2.678154 | 2.678172 |
| 5 | 2430 | 19.0731 | 16.7298 | 2.934961 | 2.934966 |
| 6 | 4278 | 344.2134 | 151.5177 | 2.610741 | 2.610798 |
| 7 | 4278 | 56.8315 | 49.9135 | 2.678210 | 2.678224 |
| 8 | 4278 | 19.0731 | 16.8349 | 2.898008 | 2.898013 |

The smallest fitted budget occurs at 966 sites with the third clock, going from $13.44970$ to $8.84470$, with coordinate budgets $4.268877,4.781159,6.094743$ or less. Even that candidate has a held early-shoulder peak $2.65084971$ instead of $2.61086254$. With 4,278 sites and the third clock, the nominal peak is $2.89800807$. At scale .5 some power-center primal-dual gaps are wide. Use those rows for the nodal-cost comparison alone. The actual fixed gradients between the nodes remain an independent constraint even at a lower Lipschitz cost.

The [pinned workflow](https://github.com/Rogerhu12/math-research-public/blob/729c021f2b818dfff3163838007ca43314c143b8/.github/workflows/larger-6b811939-six-exact-isometric-gradient-freedoms-on-the-whitney-spacetime-net.yml) includes the sparse graph, retraction, all-pair test, canonical spacetime interpolant, seeds and held sets. [Nine successful public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48941948774) archive the generated `free-i.json` and `free-i.npz` with SHA-256 values in that order.

| i | JSON | NPZ |
|---:|---|---|
|0|`023978e40ece31def21103140d64013c1be4728c5c3333103ba3a03a5e871dc9`|`e262a0c4431b0a5dce3dee4cca49c2e26342db323306f913c0da1a32a3556514`|
|1|`d43559a639058e964883fd0c846a86361eb5887f5897942381666fb1197fa977`|`e41fc8f18a8655d4ddd07f85ae015d0d4cb412da89189fb969c3961185e956ba`|
|2|`d1e79cfa92b37fd125e63ff179d685208d92be0dad9a652be65dbc8a27c94b04`|`6db7c3b058dde8655a1819adb840f4de43a5da273ed7aa2a81a690ed74e126a7`|
|3|`3676223af0470a2f6112d986067b142f9ee70cfb5c41a4ebc5c429bd85cf2aeb`|`fa196a9cbd0d96c10caa84fd3443ccf98cb3cb8ab6d89e09ecb7e42a013bf8de`|
|4|`a648ceea6f46986e948695181ede37fff2be6b2f4c37dc271030f1f832d3974a`|`2bdb546fb840fee933fc5f25c69aa90ea52b2da81bd04f6ff257803eae38435b`|
|5|`1f0778bf1ba19d1b9902373a58185393a0ef9e4414489388190adb358dac075b`|`a2295602bc46e66311b39aadbedea954798ac4838c17ca91bf8722e6b76ea059`|
|6|`3e93545c6d1e8f1a13845d8a1adf549058056ca8817b80dacadbf67e2a367c36`|`d9d0e778643e69d3f327ac0d336c6899b11b2f63722f92f4c8278d0e84607774`|
|7|`edf8f62d105247fdae6d5d682c17a6dc5fba74294375fbfa0f3c61fa13b11a58`|`fa2f80e75b24ccf7e21b854eb1e3efaa4a4e87f5073e704025e9e6dbeeda054a`|
|8|`28115a464499543f2c71b6f8a4babd919db7d45bbff93752d88675bad9e6a5a5`|`2cc74ed38457423d844c9c95c2a7bf3f03a40a21d0a9ae5300b47f74574a94a1`|
