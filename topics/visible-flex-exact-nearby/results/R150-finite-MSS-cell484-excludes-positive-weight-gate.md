# R150 finite. Cell 484 excludes the published scalar multiple-shooting certificate

**Proved.** Retain the full physical low193 two-end boundary problem, every original MSS method choice and the actual eight upper-bound coefficients already computed on cell $i=484$. Then *for every positive choice of the 2850 node weights and every completion of the other cells by nonnegative bounds*, the number $\theta$ tested in [MSS.2](R149-supplement-full-physical-multiple-shooting-with-dyadic-signed-propagators.md) is greater than $18.4537$. In particular the unchanged sufficient margin $1-\theta>0$ is impossible. This conclusion concerns the original positive scalar certificate. It implies no lower bound on the true block residual or the inverse of the physical problem.

## The actual input

The original [run 46154201300/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46154201300), scientific checkout `8901ab490f31958cca3a1f08c21eed676cde94ea`, reached its wall limit in the first target. Its [whole 79921-byte terminal result](../notes/full_physical_MSS_ci/run-46154201300-1/actual-scientific-conclusion.json) has SHA256 `cff8c08b0600416b0c22f37c8cbc72d416911cdeeee3c58fe9199d149cfae667`, bound by the [execution](../notes/full_physical_MSS_ci/run-46154201300-1/execution.json). It contains both 1424-cell nominal sweeps, all 1424 physical packets and a 485-row complete prefix of eight directed coefficients. Its prefix chain is `1081c592edc2897c4c7fc0a56aad1fd308177a266a79e0c4c9cae0ab23202257`. The original recorded target count remains zero. In particular, the original computation did not execute its second (inverse) gate.

Let $a$ be the actual directed *scalar upper bound* stored at `preparation_prefix.detail.complete_eight_induced_norms[0][0]`, with cell index 484. Its representation gives the integer inequality
$$
 a\ge(18453729693491135028169543879571958594400954888086059-2)\,10^{-51}>18.4537 .
$$
The lower endpoint here is for the value of the scalar fed to the subsequent positive estimate, not for the matrix norm this scalar bounds. Both the stored ball and the definition of the scalar matter.

## Why the self contribution survives the dyadic propagation

For any positive weight pair $(w^c,w^d)$ and any cell $i$, [the exact original implementation](../scripts/fourfold_codazzi_multiple_shooting_envelopes.py), `shooting_defect`, sets
$$
 q^c_i=(a_{i,00},a_{i,01},a_{i,02},a_{i,03})
       \cdot(w^c_i,w^d_{i+1},w^c_{i+1},w^d_i).
$$
The order follows the genuine $y_i=(c_i,d_{i+1})$ and $v_i=(c_{i+1},d_i)$ in MSS.1. All terms are nonnegative, so $q^c_{484}\ge a\,w^c_{484}$. For the $c$ channel, `all_observations` uses the reverse suffix. Its leaf on $[i,i+1)$ is $q^c_i$. Its merge on a consecutive pair $L,R$ is $h_L+\|R_L\|h_R$. By induction the sum on every aligned block starting at $i$ is at least $q^c_i$, with no factor in front. The outermost reverse evaluation of the aligned cover of $[i,1424)$ is the sum of the first block plus its nonnegative product norm times a further nonnegative term. It therefore preserves the same lower bound. This remains true for $i$ with nontrivial binary divisibility, including 484. Directed rounding of an upper bound cannot reduce the mathematical upper endpoint below that positive contribution.

The final `verify` takes the upper endpoint of every quotient and the maximum across both channels:
$$
 \theta\ge {\mathrm{observation}^c_{484}\over w^c_{484}}
          \ge {q^c_{484}\over w^c_{484}}\ge a>18.4537 .
$$
No proposal, angular orthogonality, later temporal product, candidate node weights or remaining cell result can change this implication for the stated certificate. No old computation, nominal basis, packet, or induced norm was rerun. The original strict gate remains unexecuted in its own report. Any method claiming an actual positive inverse must replace this particular scalar majorization or use a different block pivot while retaining the full original ODE, all 193 coordinates, both physical boundary rows and sources.
