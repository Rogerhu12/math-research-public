# R3396. A further strict descent on the entire 393 clock

Use the jointly scaled R3380 motion $A$ before local products. Write $E$ for the whole fixed-metric error in ppb. Run 49151407078 gives $E(A)>1.14853199$ ppb by R3320 at knot 19, shoulder strip 13, radial node 22, sector 7, angular node 19. Both incident entries in the unscaled R3368 table are below $1.170501$, within the R3380 optimum $1.173474360\ldots$, so its minimum-amplitude rule keeps this knot unscaled.

On intervals 9–31 add $C+hN$ to the unscaled $P+U$, interpolating each factor affinely. Use R3380 splines with $C,h$ zero at knots 9, 32 and beyond. Retain only 121 free meridian rows and no polar terms in $C,h$. Reflection gives full indices through 122, ending support at $x_{123}$.

Run 49148466961 fits $N$ as in R3380 and takes one 65-iteration proximal step at each interior knot. Apply the R3380 product test at knot $i$ with the maxima of the neighboring normal bounds including $i$, adding the separate bounds on $U_i,C_i$. This covers $U_i+C_i+h_iN_j$ for neighboring or equal indices and any common attenuation of $C,h$. Each intervening field combines four corners with weights $(1-u)^2,u(1-u),u(1-u),u^2$. The corner tests give curvature below $3.022836$ and size and converted differential below $39.81,7035$ in nanounits. Thus reach stays above $.330655>D_0/10$ under R3328 scaling and the original displacements persist.

Run 49150459864 checks overlapping normal files agree. Repeat R3368 with R3380 spatial degrees on 626 changed strips. Reuse the remaining 174 shoulder and 497 disk strips and the R3380 exterior. To affine interpolation of endpoint derivatives add $-u(1-u)d[(h_1-h_0)(N_1-N_0)]$. Charge one eighth of the absolute differential to the second mode since $u(1-u)=(1-T_2(1-2u))/8$. With corner loads below $.02$, allow $2\cdot10^{-15}$ per entry. Each corner costs below $3\cdot10^{-14}$ times its load, including products. The cross term costs at most another four corners times $1/4$.

On interval 31 reduce $C,h$ by a quarter, ramping the reduction affinely from zero on interval 30. Run 49155051794 checks shoulder strips 4–6 on interval 31 with 17 Lobatto nodes reproducing temporal degree 12. Their price is below $1.073748$. Use the same corner estimates and $2.2\cdot10^{-15}$ for the attenuated sum. For the remaining strips there and all of interval 30 use
$$
 \max_{0\le v\le1/4}\{(1-v)a+1.170501v+Jv(1-v)\}.
$$
Take $(a,J)=(1.04,.0292),(.970001,.0495)$ respectively by R3368 and the product runs. The added differential alone has bound $5397$ on interval 31 and $7035$ elsewhere, so $J$ covers the Gram variance. The results are below $1.078101,1.029408$ respectively. On intervals 9–29 contraction and expansion stay below $.970001,1.049588$ respectively.

Keep the band unscaled. Use R3380 `stitched-393.json` field `exterior.qnum` elsewhere. Thus $E(B)<T=1.095098034$. Interpolate additions and squared-scale increments from $A$ to $B$ as in R3368. The exterior Gram is affine in $s$. In the band the scale cross term costs at most $12\cdot10^{-9}\cdot16s(1-s)$. Gram variance worsens only contraction. Including the cross term it costs at most $.0495s(1-s)$ through interval 30 and $.01643s(1-s)$ on interval 31 by the reduced bound $3\cdot5397/4$. Adding these coefficients to the respective contraction bounds still gives less than $T$. Hence
$$
 E(B_s)\le(1-s)E(A)+sT<E(A)-.0534339s\qquad(0<s\le1).
$$

SHA-256 in run order for `wide-contacts.json`, `compact-0.npz`, `compact-1.npz`, `compact-complete-393.json` and `three-strips.json`

* `9c0ea5854e63cbe669826d804e3c99a7eb890b0b95ce57208d68064882f63a5a`
* `54e5b361bbb5e0bca4521b91e2c1b42d561d7e56edb8ab0c1d3b7acab4265a49`
* `634e82c5b8215e4cbf2388a0a42b48fccafa58fca710ac2fda29d3bf2eae5281`
* `0057249457a823fd0d3b26f4032fc2aab759c18b105b8510d2743321ee7c3938`
* `543310d2a150182e1c59c8ae3f82feb02e4c6b08c99355998cb7528928eb482f`
