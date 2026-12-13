# R3070. Both interior pressure positions pass on one initial surface

**Proved.** Keep the R3018 initial map, its induced metric, and the binary64 time $.6378843750000001$. Its full directional Gram peaks in ppb satisfy
$$
 E_3>1/35,\qquad 1/100<E_4<1/80,\qquad 1/132<E_5<1/100 .
$$
Together with R3034 this places **both** interior pressure positions below $.01$ on one metric. There is no interpolation claim here.

Use R3018 through level four. At five add the position row Z of [Run 49035177172 source](https://github.com/Rogerhu12/math-research-public/commit/8b953848dc1e3739ea08f872154072843c629b17) part 2 on the joint state's radial knots, size $(434,284,132)$. The checker compares both initial arrays, the joint moving row and every coefficient of the fourth-level seed for exact equality before adding this row.

For the last inequality repeat the R2958 two-form proof with multiplier $10^{11}$. Here each derivative has frequencies at most 263. Center its signed coefficients at 263 and use stride 1055, so even the whole Gram support $[-526,526]$ is isolated at every radial degree. Use 640-bit balls up to the checked $5\cdot10^{-20}$ total discarded tail and $2^{-90}$ coefficient rounding. The latter adds less than $6\cdot264\cdot50\cdot 2^{-90}$ in total before convolution. The component and priced masses stay below 10 and 1000, respectively. The R2958 error accounting with reserve $3\cdot10^{-5}$ covers also the larger multiplier $132\cdot10^9$. After the two linear interpolation remainders and this reserve, both signs give margins exceeding $.00001502,.0014064$ on all 1278 shoulder and 834 disk cells respectively.

For the opposite bound take the **plus** form with multiplier $132\cdot10^9$ at shoulder cell 551 (zero based), local coordinate $-.75$, nearest program angle to $1.5401167110371838$. Its minimum eigenvalue is below $-.01232$ even after adding the reserve. The previous minus witness on cell 447 still gives below $-.04039$. R3018 supplies the other bounds.

[Run 49046154660 source](https://github.com/Rogerhu12/math-research-public/commit/a065a00e238ad8a956badaef26853e33ba3d73e7) parts 0–1. SHA-256 of the added state and the two chart reports

```
fa36969cf07aebd01594c612bd852c9d62eb615eb8d6fcf6a05a283c7a482073
d302cdbff11cffc9764122cacd89102e6321c1d5e01ec84f5f6b84d1e037da3a
d46ce205b15141dfa3fe10364afa3e4476d5d884cae9d9d04ab23d548bcc5d73
```
