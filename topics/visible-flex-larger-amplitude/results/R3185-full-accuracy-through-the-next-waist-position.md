# R3185. An accurate continuous motion beyond the R2698 clock .735

Use the R3181 motion with its twenty-two accurate positive positions, including all of R3173. On
$$
 [a,t_*+2^{-51}],\qquad a=.735,\quad T=a+(3/4-a)/32,\quad
 t_*=\operatorname{fl}_{64}(T)=.73546875
$$
the new full motion has relative spectral error below $.01$ ppb on the entire sphere. Binary64 inputs denote exact dyadics. On $[0,1]$ the error stays below $20.18$ ppb, and the embeddings are continuous in spatial $C^2$ with reach above $.3307>.1 D'_0$. The same initial metric $g'$ and both R3082 endpoint displacement lower bounds are retained.

## Positions

Use the notation and hash-bound fields of R3153, with $Z_T$ at the exact new key $T$ as in R3173. For $a\le t\le t_*$ put
$$
 u=(t-a)/(t_*-a),\quad v=u(T-a)/(b-a),\quad
 p=v^3,\quad w=(v-p)h,\quad w_2=(v^2-p)h_2,
$$
$$
 X(t)=P(t)-wD_c+(1+w-p)D_a+pD_b+
 A(wz_1+w_2z_2+u^3 Z_T).
$$
The unrounded key enters the displacement coefficients only. Thus $X(a)=Y_a$, $X(t_*)$ is the exact R3173 center map, and both are taken with unchanged labels. Replace just $[a,t_*]$. The R3173 right chord retains its terminal accurate fraction under R3198. No claim is made here for the intervening gap to $3/4$.

## Full chart and time bounds

Use the R3165 Gram proof with $n=8$ and multiplier $101\cdot10^9$. The correction is exactly cubic. Interpolate each rational R2151 coefficient $f/D$ at $u=j/8$ and enclose the Bernstein coefficients of $f-DI_8(f/D)$ over a positive Bernstein lower bound on $D$. After the same tangent gains, the resulting error on $g'$-unit directions is below $1.345\cdot10^{-15}$. The polarized Bernstein controls use the R2698 mass, integer rounding, radial truncation and interpolation reserves, with both signed matrices subdivided together. The least margins exceeded $5.615\cdot10^{-8}$ and $.005361$ on 1278 shoulder and 834 disk cells respectively. Hence the rational error is below
$$
 \epsilon+2\sqrt{1+\epsilon}\,\eta+\eta^2<9.904\cdot10^{-12},
 \qquad \epsilon=(101\cdot10^9)^{-1},\quad\eta=1.345\cdot10^{-15}.
$$

For the R2778 two-jet test use degree $20$ in time with the cosine expansion in R3165. The rational remainders sum to less than $10^{-45}$ before the native and global spectral derivative gains of $10^{30},10^{25}$. For the six displacement columns the total time mass is below 500 and each spatial jet mass below 100. With the same radial truncation, interpolation charges and final $6\cdot10^{-6}$ reserve as R3165 the two signs at $3.02378$ give the following lower margins and stretches. The last three columns are upper bounds on the changes from $P(t)$ itself.

Chart | Cells | Stretch | Signed margin | Position | First differential column | Second differential column
---|---:|---:|---:|---:|---:|---:
Shoulder | 1234 | $.21725$ | $.0014494$ | $.00006763$ | $.00024090$ | $.00097390$
Disk | 812 | $.81765$ | $.269837$ | $.00010112$ | $.00097128$ | $.00261107$

Combining the last two columns in quadrature gives the differential bounds $.00101,.00280$. These fit the R3157 support proof, establishing the reach assertion. The two opposite waist marks have half-distance decreasing from between $.87674119866$ and $.87674119867$ to between $.87643463534$ and $.87643463535$ on $[a,t_*]$, at speed in $(.6537965,.6542070)$. For this use the true rational horizontal cosine sum $N/D$, bounding $(N'D-ND')/D^2$ by Bernstein division on eight equal intervals and converting from $u$ to $t$. The forward decrease continues on the R3173 chord.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/60d105b3ba214eaf21b36d8d76a08a8824ac8b20), [run 49071995428](https://github.com/Rogerhu12/math-research-public/actions/runs/49071995428). Report SHA-256 for Gram parts 0 and 1 on the shoulder, 2 on the disk, then the two charts in part 3

    ae152792080db1fd697e712f5a1488e80e86ba19ab50fdd3691ecaf817b116ab
    0705407c6f00c1106388cb0519df8748e5e9bce02da72c9faf8ea68de6f29a27
    56d722076fd35a48e0226d0b7f533a39712454dc7cfafce84468abc1601a85f7
    3101f6e0c53979bb852c4498aad39677d1200bceb3daded497fc7af07eb5cf83
    07be98da08b0dfcce1b8f7e3eafe0f2442aef50015ce4b363e98b4ceb4b1458c

## Joint refinements

The same unchanged-label positions can replace this interval on all three R3173 joint motions. The endpoints agree at the same times on every level. The replacement costs below $.01$ ppb and misses the three comparison windows in R3178 as well as both lower witnesses for each strict drop. Thus the joint conclusions and all twenty-one positions are preserved, with the respective full-time estimates of those motions.

The final R3218 motion can also serve as a further joint fine level with this same replacement. Its whole-time cost is below $20.18$ ppb, and the lower witness above $25.82$ ppb on the preceding fine level is unchanged on the strip just beyond $2/3$. This preserves the additional strict global drop above $5.64$ ppb.

The extra R3181 position, both its attachments and its accurate neighborhood can be retained unchanged at every level because their support is disjoint from the replacement. Thus all twenty-two R3181 positions persist. The continuous comparison in R3177 still applies because the common exterior bound and the core laws are unchanged.
