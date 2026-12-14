# R4515. Enlarged compact corrections on the retained nonuniform reference

Use the R3979 controls on the R3719 arc of the original B motion. Use the simultaneous realization in R4523. The strips below are original R3979 indices. On each stated support replace any earlier compact correction before applying the common time cutoff. All stated additions have zero jets through order two at the ends of their **whole** support. Activating a pair of adjacent strips always uses a single smooth expression across their joint. A row selected here uses no other overlapping corrections.

### Increased compact controls in two temporal modes

Use the same interior angular translates and the same triples as in R4499, with the angular index in the same order. The first block has $j=0,1,2$ as before and time weight $A_0=4t(1-t)$. In the second block use $j=0,1$ only, multiplying by
$$
 A_4=\frac{T_4(1-2t)-T_6(1-2t)}2.
$$
Both weights vanish at either end and have absolute value at most one. The coefficient sums $3,3,1$ still apply over the two blocks together. Use $.00795$ instead of $.00265$ for velocity and $.00081$ instead of $.00045$ for height.

The two added velocity components each have value at most $.00795(.015)6$, radial derivative at most $.00795\cdot6(3.5+4)$ and angular derivative at most $.00795(.015)6(312)$. The total combined field therefore satisfies $|V|<.0076$, $|DV|<.85$, still inside R3522's $.047,1.3$. The added height jet bounds are at most $1.8$ times those of R4499. Thus the total has height below $.064$, intrinsic gradient below $28$, intrinsic Hessian below $69000$, and absolute height coefficient mass below $.138272+.00162<.14$. Use R3979 for curvature and realization. The time degree in the added height product is at most $96+6=102$, and no new spatial degree is needed.

For the tighter Lie allowance use R4159 with $.85,.0076$ in place of $.41,.007$. The long-contraction error still fits $10^{-8}$ through first derivative in the term carrying these allowances. For example
$$
 4.81^2[2(.85)(5.1\cdot10^{-8})+.0076(1.7\cdot10^{-7})
         +2(6.26)10^{-8}+28\cdot10^{-10}]<.0000052.
$$
Adding $.000001$ for the final contractions still fits $.000010$. The added coefficients have their angular and radial terms evaluated as in R4499. Allow $4\cdot10^{-10}$ for the tensor of velocity value and first derivative errors due to the added columns. Even multiplying by $(2\cdot6.26+28)4.81^2$ is below $.00000039$. The error for the added height stays below $2\cdot10^{-12}$ in value. Keep $.000003$ for combined additional costs after interpolation and division.

### Joint reports

Take the last array of report 0 of [49353129115](https://github.com/Rogerhu12/math-research-public/actions/runs/49353129115), interpreting the printed coefficients as exact dyadic numbers. Read each active control as $(l,r,k,\alpha)$ with indices and angle as in R4499. Concatenate the two time-mode blocks in order using the original order of $m$ and then $j$ within each. The rounded controls are multiples of $2^{-14}$ and the absolute coefficient sums are checked on those rounded values. Select the following supports.

| First | Last | $k$ | Printed upper below |
|---:|---:|---:|---:|
|549|549|1600|.400082020|
|30|31|1188|.400809303|
|545|546|1368|.400848334|
|662|662|1640|.400080828|

The maximum printed cost for each group is taken over all its constituent strips. Apply R4499 with R4523. The signed cuts and surviving interior witnesses thereby use the reductions of R4159, the direct return and the combined $.000003$ extra arithmetic and $.000005$ implementation allowances. In particular each displayed linear upper bound can be reduced by $.00021963$ for the physical prices. No LP residual is used.

### Retaining unmodified strips

In addition to the other R4503 estimates we can keep the original strip 63. On this strip the reported R4503 bound is $.401466527$ including the old implementation allowance. The stencil cap product is $L=1.565^2(1.65)$. Use R4159 with R3979's smaller velocity bounds. They give
$$
4.81^2\big[2(.25)(5.1\cdot10^{-8})+.0065(1.7\cdot10^{-7})+
 2(6.26)10^{-8}+28\cdot10^{-10}\big]<.0000036.
$$
Keep R4159's $.000001$ for the last contractions, so the $.000010$ allowance can be replaced by $.000005$. Thus on strip 63 subtract at least $.000005L/1.1$ from the original upper bound, as well as $.000115$ by R4523. This gives below $.401334$. The same reduction applies on other unmodified strips with the corresponding $L$.

These prices can be used for any selection of whole rows in a later replacement. No whole-motion decrease is counted here.

SHA-256 of coupled-report-0.json

    0b826930de37754d39b4abcfbea9e3fd77cf867a8e44f6c0f265ecb6c4d5a1c9
