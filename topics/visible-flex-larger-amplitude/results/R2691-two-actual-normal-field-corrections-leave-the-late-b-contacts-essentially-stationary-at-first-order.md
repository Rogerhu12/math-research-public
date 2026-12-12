# R2691. Two actual normal-field corrections leave the late B contacts essentially stationary at first order

At the original B times .972 and 1, start at the R2663 candidate-3 sphere $Y$. With $R=W(g_Y-g_B)W^T$, $Wg_BW^T=I$, and $S=2WII_YW^T$, minimize $\|R-hS\|_{op}$ in the signed scalar $h$ at each material point. Normalization uses the actual first and second spatial derivatives. A bounded scalar search and the Frobenius alternative precede any spatial fit. The maximum fitted heights are $1.495,1.431$ times $10^{-11}$ length, far below the search cap.

| Time | Initial training peak | Pointwise spectral fit | Full physical spectral field, held .317 / .863 | Full physical Frobenius field, held .317 / .863 |
|---:|---:|---:|---:|---:|
| .972 | .01813961 | .01799006 | .322321 / .335656 | .049958 / .049353 |
| 1 | .01490655 | .01489206 | .298990 / .298884 | .215623 / .220475 |

All metric entries are in ppb. For a scalar height the linear term is $-2hII$. The physical test projects $h n_Y$ as three actual position functions into the complete native 92-pair quintic Cartesian spline space, imposing all reflection, pole and rim relations, and recomputes the three Gram entries on independent nine-probe meshes. Large derivatives of the reconstructed field can alter the final price. An exact Gram line search over the listed combinations in the workflow accepts zero at its first step at both times. The small change in the pointwise model motivates solving for the two material tangent components as well. Neither these sampled values nor the selected finite fields are a lower bound for arbitrary nonlinear normal graphs.

[Workflow and input hashes](https://github.com/Rogerhu12/math-research-public/blob/d110f46e7960212586798bd9844517993ebf4199/.github/workflows/larger-6b811939-integrate-the-optimal-full-sphere-normal-heights-on-the-last-two-original-b-members.yml) · [public run 48972308408](https://github.com/Rogerhu12/math-research-public/actions/runs/48972308408). SHA-256 for each pair of output files follows.

| Time | Spatial fields | Full report |
|---:|---|---|
| .972 | `8ed50fcaa2a1b7d148272d69efeb9cd66f02259660043a9c30928a010ed273c8` | `84f7a4c08672c399d98f8b1489b2caaaa497c0104c95da333ba01ad0548be883` |
| 1 | `1b71f029baab3d974826589368e2b6e76a0e932929209286dcb7cadc928275f8` | `ccdc729a0bf167c21bdd3d1486cb86b4924f747680c8b3e53074e38079bbd6b4` |
