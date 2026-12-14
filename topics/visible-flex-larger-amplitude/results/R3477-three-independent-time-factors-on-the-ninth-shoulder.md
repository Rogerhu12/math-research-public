# R3477. Three independent time factors on the ninth shoulder

Start with R3433. On that same support replace the field $A$ by
$$
 A_0+T_6(1-2u)A_6+T_{14}(1-2u)A_{14}
$$
with the same R3433 cutoff and $\beta(u)$. Here $T_j$ is the first-kind Chebyshev polynomial. Each column uses the exact R3433 prescription with 29 harmonics per component. The true ninth peak against the unchanged R2698 metric now lies between $.77033049602996$ and $.873879$ ppb. On the closed union of cells 0 through 40 in R3349's shoulder numbering the actual peak falls by more than $.04743973$ ppb from the R3433 motion. The outer shoulder is still needed to compare the complete ninth peaks.

[Search](https://github.com/Rogerhu12/math-research-public/actions/runs/49272257131), artifact 16743765599. The local fit with one time factor in run 49269231232 met opposite signs at neighboring spatial labels for phase indices 168 and 216 of the 768 mesh. The new exchange uses a separate field for each of the three factors, keeping the same time and spatial samples. Its largest sampled linearized price fell from $.83896$ to $.76781$ as upper bounds. Use only the exact saved coefficients below.

**Full enclosure.** [Verification](https://github.com/Rogerhu12/math-research-public/actions/runs/49275255050). The new spatial columns retain the old quintic knots. Their largest angular order is 57. The largest time degree on the added field is $5+14=19<32$. Consequently the grid, time degree and two spatial estimates of R3433 still apply. The 31 correcting columns have absolute weight sum below $10.45$. Use R3465 with the native, spectral, correction and frame bounds $1.79,.008,.00070,4.67$ respectively, including $.0038$ for grid arithmetic and $.00015$ for return from spatial truncation. For the R3433 direct shortcut use $.73$ and sum the three derivative bounds before evaluating $e$. In residue order the maxima before final rounding are below $.873878161,.860671155,.860395536$. The running maxima printed by PROOF_CELL on residue classes 0, 1 and 2 through respective cells 120, 40 and 80 are below $.797102,.794453,.796283$. Each is a maximum over every processed row, including shortcuts. Thus the first 41 cells have price below $.797103$ ppb with the reserves below.

By direct sums of absolute power coefficients, with differentiation first, the sum over all three columns has position, differential and Hessian bounds $4.749\cdot10^{-12},4.324\cdot10^{-10},2.356\cdot10^{-7}$. Use $|T_j|\le1$ throughout. The cutoff error is below $3.847(13\cdot2^{-35})<2\cdot10^{-9}$ ppb. Include $10^{-7}$ ppb separately for final arithmetic. With $d,h$ bounding the differential and Hessian of either perturbation, the signed geometry loss relative to the R3458 exterior is below $9.71\cdot10^{-7}$ by R3433. This holds for every convex combination. The difference variance costs below $10^9((4.324+1.667)\cdot10^{-10}/.22476)^2<7.11\cdot10^{-9}$ ppb. Apply the squared-length identity on cells 0 through 40 with R3433's lower bound $.84454274316318$ there at cell 26. This proves the stated decrease times each positive interpolation fraction. All marks, prescribed positions and accurate intervals persist together with both amplitude bounds, spatial regularity and reach above $.3307$.

[Material label](https://github.com/Rogerhu12/math-research-public/actions/runs/49275254785). Take cell 61 of the R3349 partition, local coordinate zero on $[-1,1]$, angle $.6452945847705598$ and time $.4319002798265148$ as binary64 values. The extra cutoff is one. In R3421 notation, the 640-bit evaluation gives
$$
 -.36438391544218690<m<-.36438391544218689,\qquad
 .40594658058777571<r<.40594658058777572.
$$
Hence $r-m>.77033049602996$ ppb without the ranking discount. On the smaller domain, cell 26 at local coordinate zero and angle $.7168803548718896$ with the same time gives $m<-.37755811437521$ and $r>.39093541139678$, so the new inner peak exceeds $.76849352577199$ ppb.

ZIP, array, verification reports in residue order and material report, SHA-256

    e429e1e138fba60f57490a3963356c91cee54374fbecb39c203bb85306d57fbf
    15538555936f0f57f76bc960512851bcd2633e0d61bcc6bf1be3ff64f7b4bd48
    225037e669fb4b6be2b0d5db49e1de62377bc0d0b78ba9a525e37e7c5e4ed7dc
    468ae6caf26d292ab1a6377daac5740e62a23994a7d6e421c1d0fd68f2efa976
    135eaec3f373110fb5ad4746bda11ae72f0f51f985c546c624607d5a77ced2da
    0e50a9720b0dca5f6a9af912b901e5fc2eebb830883a8c1052984d155e2b8bd7
