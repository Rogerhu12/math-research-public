# R2802. Five actual failures on each input and a two-pose obstruction on four clocks

The following are **strict lower bounds** in ppb for the actual physical positions of R2770. Both columns keep their specified initial map. On the 21-clock reference the two external times are $1/48,17/48$.

Clock|Thirteen-clock input|Twenty-one-clock input
---|---:|---:
$31/48$|.166389|.029077
$1/3$|.046305|.025570
$1/16$|.038825|.031527
$1/48$|.028928|.037113
$17/48$|.025042|.020726

**Necessary change of positive positions.** In the first column retain only the positive sphere at $.972$ of R2698 and one row of this table. For *any* positive definite common reference tensor on the same material labels the maximum over this pair is at least
$$
 \frac{b-1/152}{2+(b+1/152)10^{-9}}
$$
in ppb, where $b$ is the first-column entry. Indeed on the witnessing direction of unit R2698 length, the two squared speeds differ by more than $(b-1/152)10^{-9}$, using R2698. The best common denominator is their arithmetic mean. For a positive discrepancy the relative difference divided by the sum increases with the larger value, and the negative case only improves the bound. At $31/48$ this exceeds $.07990$ ppb. For the smallest entry the pair estimate is below $.00924$ ppb. Thus the pair obstruction alone excludes four of the five rows at $.01$ ppb, leaving $17/48$ open for such a *changed* reference.

**Witness specification.** Use the R2770 archive order $0,1,3,4,5$. In each row use the four shoulder probes in the program, retaining the largest for each input. Interpret the binary64 values exactly and add $2^{-40}$ below $.8$, subtracting it otherwise. Reconstruct the two true first derivatives per position with the R2726 spectral repair and spline endpoint maps. For reference Gram entries $E,F,G$ and difference $A,B,D$ form $T=AG+DE-2BF$, $V=EG-F^2$. The maximum absolute generalized eigenvalue is
$$
 (|T|+\sqrt{T^2-4V(AD-B^2)})/(2V).
$$
All these values times $10^9$ lie within $10^{-12}$ of the reported numbers by 640-bit balls. The probes at $29/48$ do not establish a failure.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/5d199857eb630834094ba4e25f55f7610561aadd/.github/workflows/larger-6b811939-compare-the-common-reference-changes-at-the-identical-real-material-points.yml) · [Public run 48974872566](https://github.com/Rogerhu12/math-research-public/actions/runs/48974872566) parts 0–2, archives of R2770 with checked hashes. SHA-256 of coupled-report.json by part follows.

```
b532d0cdc2cad3158d92c2981bdb49313fc8fcee592a5b03d777874061ebd672
a6d1cb3e86f6e94e45a274d1a8834e0d3051b6b23765657bbfcefa52eb9d822e
c259e69e2746afc75214f2e7a24c4b39f301175453d726be16ea274c7bdfcf99
```
