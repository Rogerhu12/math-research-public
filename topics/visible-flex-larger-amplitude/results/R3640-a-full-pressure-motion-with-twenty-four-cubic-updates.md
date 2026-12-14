# R3640. A full pressure motion with twenty-four cubic updates

Take R3608 with all twenty-three cubic updates of R3552 and the additional cubic update of R3632. Add, optionally, either patch of R3620. Use the same physical initial map and metric. Then the geometry conclusions of R3532 hold and the true whole-time error is below $304$ ppb. This gives another choice after the first two levels of R3580. Comparing this upper bound with $311$ does not give a strict comparison with R3608 itself.

The supports in the clock of these interventions have disjoint interiors and their increments vanish at their end clocks. Thus the geometry follows from the separate tests. The frozen joins at 36 and 38 retain the same endpoints.

Apply R3576 on each quarter in R3552 and on each eighth in R3632, using its trilinear approximation $S$ to the background differential. Take the four time Bernstein controls $D_j$ of the **total** increment differential on that interval from R3552 or R3632. For the norm bound $d$ use all four. Denote by $M(L,D)$ the spatial Bernstein product for $L^tD+D^tL$. For the left and right values $L,R$ of $S$, take the five time controls
$$
 (1-j/4) M(L,D_j)+(j/4) M(R,D_{j-1}),\qquad 0\le j\le4 ,
$$
omitting zero terms. These are exact by the linear times cubic product formula. Use R3552's doubled position allowance on quarters and R3632's fourfold allowance on eighths before R3576's differentiation, then keep the maximum derivative allowance over the four controls. Use $.2247$ for initial B stretch and differential distance $.00449$ except on arc 20, where use $.00771$. Indeed the R3576 refinement using R2694 sets 1 and 2 and the R3442 interior bounds applies to each of the ordinary 58 arcs.

[49217944760](https://github.com/Rogerhu12/math-research-public/actions/runs/49217944760) gives the resulting transfer bounds below $247.73,251.76,245.77$ ppb for the three residue classes of the increasing arc list in R3552, starting at the first, second and third entries respectively. For the eight terminal cubics [49219770023](https://github.com/Rogerhu12/math-research-public/actions/runs/49219770023) gives below $255.42$. For remaining arcs, R3576 on 0 through 17 gives below $291.22$, and on 18 through 32 below $276.32$. Arc 33 uses the new cubic estimate. On 34 through 60 keep the previous refined exterior bounds below $271.55$ and on the central pair at most $168.50+8.158$ with the optional patch. Taking $B=291.22$ and $A=2.2$ in R3576 gives the claim.

SHA-256 in part order, then the final arc

    345812105c663188c3394dbc8b0e0aad28f0292c0e1dd333b5da6f8b7f7c23c0
    032ae67f1b431cfc276a5a846805dae098eb0c64eb46c06885b99c3984e5f9ce
    1639e3bb64554bcf0a3a939feafd1dbddb1fb7a09d0f5b3f8b62efe253a436fe
    bd4fb16d724b2e18a4711a89b287bae0904d3b75cd85bd66ad5c079b2e42bf34
