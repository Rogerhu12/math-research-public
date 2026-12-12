# R2679. Opposite initial perturbations reduce the old B contact but create a larger negative contact at time .972

Use the fixed reference position $F$ of B. The alternative initial position $F+D$ and its positive-time position $P$ are the pair certified in R2698. For each $s=-1/2,-1,-2$, fix the entire opposite initial position $F+sD$ and refit its actual positive-time position $N_s$. The starting B member $Y$ is R2663 candidate 3 at the original time .972. Initialize at $Y+s(P-Y)$, run the eight stored physical Newton updates, and retain iterates 1, 3, 5 and 8. They use the same 92-pair, 1,229/768 radial Cartesian spline space.

Set $a=-s/(1-s)$ and $Z=aP+(1-a)N_s$. The initial position of this combination is exactly $F$ at every material point. Writing $R_P=g_P-g_{F+D}$ and $R_s=g_{N_s}-g_{F+sD}$, direct expansion gives

$$
g_Z-g_F=aR_P+(1-a)R_s+
a(1-a)\{(1-s)^2 dD^TdD-d(P-N_s)^T d(P-N_s)\}.
$$

All components are evaluated in the original B metric. The next table reports two independent whole-material meshes, with angular/radial shifts .317 and .863. The first column of numbers is the actual positive spectral norm of $Z$. The last two columns are the signed contribution of the brace, including its prefactor, in the extremal direction of the new contact. All values are in ppb after eight steps.

| $s$ | Actual peak, .317 / .863 | Variance, .317 | Variance, .863 |
|---:|---:|---:|---:|
| -0.5 | 0.0223780 / 0.0226899 | -0.00003273 | -0.00024671 |
| -1 | 0.0224659 / 0.0227732 | -0.00055746 | -0.00056131 |
| -2 | 0.0229354 / 0.0232061 | -0.00144340 | -0.00144685 |

On the .863 mesh the old signed contact of $-.01821585$ improves to $-.01525782,-.01527630,-.01526746$, respectively. At the three new contacts the signed mean terms are $-.02244323,-.02221198,-.02175916$. The quadratic variance adds to each negative error. The largest full-mesh discrepancy between direct and decomposed Gram evaluation is below .0000017 ppb at the eighth iterates. No tested nonzero opposite-branch average at the four saved checkpoints lowers the two-mesh peak below the original .01814954/.01821585 ppb. This is a test of these specific averages with their original labels; R2671 supplies the independent whole-sphere upper bound for $Y$.

[Exact workflow, initialization and all input hashes](https://github.com/Rogerhu12/math-research-public/blob/fe8d185fff4bfdd06e1747755dc8a345ba7bb4b2/.github/workflows/larger-6b811939-recover-the-original-b-initial-surface-by-averaging-opposite-solved-physical-perturbations.yml) · [public run 48970194844](https://github.com/Rogerhu12/math-research-public/actions/runs/48970194844). The `coupled-state.npz` and `coupled-report.json` SHA-256 values are

| $s$ | State | Report |
|---:|---|---|
| -0.5 | `86a344be2e54402b8aa9d4f6a68733fe29c3830707023039da89577420f8a6c4` | `fea399ecad82f9202526075659e1279303924a76aeea461c5883bb02be5f5018` |
| -1 | `ec6b592ed647abd4b016d947f40fb0184c96d8febf376ef910007e912db4c188` | `0e3f8f96caee0a3cd691b14da3acd7620ab60267e078c7bcf3c77ed3f0d39f46` |
| -2 | `1bb00c9d6f21716cdbb5db5d2e19391cca84c0c307212726e5c2139814bfa83a` | `46af4f27511dd2201268d526a38d3629be53c370d5985f09e8b9ce1a550c7e99` |
