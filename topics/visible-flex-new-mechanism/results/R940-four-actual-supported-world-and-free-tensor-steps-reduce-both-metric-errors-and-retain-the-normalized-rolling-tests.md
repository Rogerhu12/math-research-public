# Four physical torus steps with a complete shared tensor

The selected parent is run 48247405760. Four independently recomputed updates moved the actual three-dimensional map and the three smooth entries of one spatially varying symmetric comparison tensor. The accepted fractions were $1/8,1/16,1/8,1/16$. On the same 241 phases and 2,125 materials, the largest absolute log eigenvalue fell from 0.13987057430 to 0.13805965828 and the RMS from 0.04527462175 to 0.04462175140.

| Accepted layer | Log peak | RMS | Focal factor |
|---|---:|---:|---:|
| 1 | 0.139459686 | 0.044952247 | 0.999060041 |
| 2 | 0.138878905 | 0.044828848 | 0.998969789 |
| 3 | 0.138466331 | 0.044670599 | 0.998467832 |
| 4 | 0.138059659 | 0.044621752 | 0.998563592 |

The last full proposal would have given 0.1856332405 for the log peak and 1.044713715 for the focal factor. The accepted final state gives 0.997002979 for ordinary rolling and 0.997429173 for the normalized opposite-center test at radius 0.9531. Its sampled target-curvature absolute peak is 0.789245687. The separate continuous endpoint guarantees for this fourth body are $D_0\le9.530759448$, $\delta_{\rm mat}\ge2.879964993$ and $\delta_E\ge1.132196149$. Complete positive reach and machine-refinable agreement with one metric are still open. The field, four physical layers and comparison controls are in run 48248867071/J148114011993 at 4ed0c161980c30bdb231b9354a18e43a1ffdec1a, artifact 16258600637 (71,748,417 bytes, SHA-256 b6c8a0ff78e6720c1dc77401d96685ea4f0fd4ca6c9e1c5d2c56436773ed82f7).

## Independent closed spatial candidate

The new candidate uses precisely 49 by 31 regularly shifted material nodes. At each node the position, both first derivatives and all three second derivatives come from the returned world. To obtain a genuine periodic biquintic Hermite surface, three additional nodal derivatives with orders $(2,1),(1,2),(2,2)$ must be prescribed as single-valued fields. The trial uses periodic differences of the two pure second derivatives and tests three common factors. Every patch sharing an edge reads the same endpoint jets. Along each shared edge the function and its two transverse derivatives are the same one-dimensional quintics. This proves global spatial $C^2$ including the vertices.

At a retained time each of the six normalized world jets is rounded to a specified dyadic lattice and becomes part of the new shape's definition. The nodal position and jets of this candidate refer to these rounded numbers. The denominators of the mixed stencils and the two tensor Hermite conversions are retained in the integer control points. An exact integer bounding-box search encloses the initial control-hull diameter and the terminal nodal diameter. The two original material labels are evaluated as exact rationals in their own current patches. These establish endpoint facts for the new shape without inheriting the four-step body's certificate.

For a continuous time definition, denote by $A(t)$ the finite array of six normalized nodal jets evaluated on the original parent, by $A_i^b$ the frozen binary arrays at the retained times $t_i$, and by $\ell_i(t)$ their continuous piecewise linear cardinal functions. Use the single field
$$A_*(t)=A(t)+\sum_i \ell_i(t)(A_i^b-A(t_i)).$$
It has exactly the stored values at each $t_i$. The interpolation operator from nodal jets to the full spatial surface is bounded and linear, hence this family is continuous in the spatial $C^2$ topology. An immersion, embedding or rolling-ball bound for this reconstructed family still requires measurement and proof. The comparison metric is reconstructed from the log diagonal and lower off-diagonal entries of its Cholesky factor, ensuring positive definiteness at every material coordinate. Fresh world jets and all metric errors are evaluated at independent interior positions. The original parent remains available even if this alternative spatial reconstruction fails.

[Physical parent and its full-SPD continuation](R940-the-normalized-opposite-radius-passes-the-measured-smaller-diameter-torus-and-guides-an-actual-second-world-step.md). [Independent reconstruction and endpoint proof code](../scripts/r940_rebuild_one_complete_periodic_spatial_torus_from_the_selected_four_physical_steps_and_enclose_its_own_endpoint_diameters.py).
