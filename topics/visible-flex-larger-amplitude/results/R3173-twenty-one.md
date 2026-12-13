# R3173. Twenty-one accurate positions with the same two strict joint refinements

Use the R2698 initial map with its own metric $g'$. Add three positions to the eighteen of R3169. The following closed neighborhoods each have all-direction whole-sphere error below $.01$ ppb at **every** time. Speeds are for the decrease of the marked half-distance on both sides of each center over the entire replacement, including both one-sided values. The listed clocks are stored binary64 values.

Center | Accurate radius | Replacement radius | Speed
---|---:|---:|---:
$.71109375$ | $2^{-34}$ | $2^{-18}$ | $(.6590889,.6590898)$
$.715078125$ | $2^{-34}$ | $2^{-18}$ | $(.6582846,.6582855)$
$.73546875$ | $2^{-51}$ | $2^{-21}$ | $(.65394988,.65394999)$

The motion using the rational B parent retains the R3169 global price below $21.80$ ppb, the R3165 continuous accurate arc, all other stated neighborhoods and R3126. The three joint motions in the last section of R3169 can make the same insertions, giving the same twenty-one prescribed positive positions at every level and retaining all four rows of strict peak decreases. All motions are continuous into spatial $C^2$ through embeddings of reach $>.3307>.1D'_0$ everywhere and retain $\delta_{\rm mat}>.66289$ and $\delta_{\rm E}>.06459$. A global solver-tolerance bound remains open.

## The two clocks before the R2645 midpoint

Use $t_j,F_j$ of R3169 now with $j=2,3$ respectively. Take $z_j$ from the first and third rows of the absolute correction array of archive 16650351589. Its rows have identifiers $2,1,3$. Its ZIP, report and NPZ SHA-256 are

    4313d5577366f2652705d39a28aadca06f1428d20e79b5dde5c9634b2eef16a2
    44e8f5bd43e424c1abe3842f81b2d51791680e5217776b8b67d39d5a580fda0b
    ddea250dcb3b3e8d3a66e387c257b2eddd03a02ec65a066aaff81cb76b2dbd1c

Use R3169 on the four actual chords with the same metric multiplier $180\cdot10^9$, curvature multiplier $3.02378$ and signed difference multiplier $10^8$. The following bounds have the same meanings and reserves as there. There are $1278$ shoulder and $844$ disk cells for each center.

Chart | $j$ | Gram margin | Stretch | Curvature margin | Position | Differential | Hessian
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 2 | $.00003524$ | $.21737$ | $.001222$ | $.000004495$ | $.00002150$ | $.001105$
Shoulder | 3 | $.00002256$ | $.21736$ | $.0006646$ | $.000004387$ | $.00001896$ | $.000917$
Disk | 2 | $.00001785$ | $.81765$ | $.30525$ | $.000001099$ | $.000006471$ | $.003605$
Disk | 3 | $.0001340$ | $.81765$ | $.29954$ | $.000001097$ | $.000006596$ | $.003704$

The resulting support budgets still fit R3157 by addition to R2798 at the exterior endpoints. In the R3169 curvature estimate replace $.00001491$ by $.00002150$. The loss coefficient remains below $.000007$, absorbed by the same R2986 margins. Thus the reach proof and the estimates on the moving metric and on the accurate terminal fractions remain valid. The center price is below $1/180$ ppb. The speeds are from the same signed cosine sums and physical differences as in R3169.

[Run 49064691315](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691315), [source](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726), part 0. The cumulative report includes the unused $j=1$ check. Its clock is already inside the fully accurate R3165 arc, which we leave untouched. Report SHA-256

    57e562c0e42db9034a3cb3868acce0601d2e6d5efe50f9e011be0c293fb29d5d

## The clock after .735

Replace the motion of R3169 on the interval of radius $2^{-21}$ around
$$
 t_*=\operatorname{fl}_{64}(T)=.73546875,\qquad T=a+(3/4-a)/32,\qquad a=.735 .
$$
Use the same convention for binary64 inputs.

**Map.** Use both R3153 archives and the displayed formula for $F$ there, with the exact key $T$ above and background $P(t_*)$. In particular the cubic coefficients use $T$ before rounding. Use the R3161 relabeling on the two R3153 chords with $t_*$ in place of $t_0$ and $\rho=\min(1,s/(1-2^{-30}))$. Their exterior times remain more than $.0001$ away from $.735$. At the center the half-distance between the same two material marks lies between $.87643463534$ and $.87643463535$. Its forward rate of decrease on both chords lies in $(.65394988,.65394999)$. There is no dilation. The relabeling fixes these marks by the reflection argument in R3161.

**Bounds.** All columns and charges have the R3153 meanings. Both signs are at multiplier $10^{11}$. The signed difference estimate at $2\cdot10^9$ passes everywhere on both chords.

Chart | Cells | Signed Gram margin at center | Stretch | Curvature margin | Position | Differential | Hessian
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 1278 | $.00006438$ | $.21735$ | $.001550$ | $6.07\cdot10^{-7}$ | $.000004978$ | $.0003727$
Disk | 844 | $.015108$ | $.81765$ | $.27029$ | $1.385\cdot10^{-7}$ | $.000006494$ | $.003913$

These costs fit the same nonlocal and focal estimates. Dividing the signed Gram margins by $2.5,11$ respectively and multiplying by $.01$ gives a center error below $.01-2\cdot10^{-7}$ ppb. On $1-s\le2^{-30}$ the added cost is below $200\cdot2^{-30}<2\cdot10^{-7}$ ppb. Elsewhere $|\rho-s|\le s/(2^{30}-1)$. Use R3161 with $.011$ instead of $.006$ and $2^{30}-1$ in place of $2^{16}-1$. With the R3166 exterior price $12.19$ in place of $16.2$ this gives a pretransport bound below $12.191$ ppb. Including the $9.6025$ ppb transport and the product term gives the unchanged R3169 total. The intervals of modification are disjoint, so all twenty-one prescribed maps occur on the same motion.

[Shoulder source](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726), [run 49064691835](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691835) part 2. [Disk source](https://github.com/Rogerhu12/math-research-public/commit/186f309d3e98022a49d5f60451214bb90e7f9689), [run 49061456819](https://github.com/Rogerhu12/math-research-public/actions/runs/49061456819) part 3 only. Report SHA-256

    64651659e4db2db79b19756da2b8d6f258b0ff198e0c17e9f80354043584c4e9
    eee0f3d3b4d2a5d1332d74fda50c705349afa8bbb46fa8cf32c3e85f31be9eea

## Compatibility with the two refinements

The first four chords lie strictly within piece 16. The last two lie strictly within piece 17. The B parents used by R3178 agree there, since only pieces 8 and 13 change in the coarse rule and both joint windows and their extensions miss these six chords. Each full motion of R3169 thus has the same exterior maps and label changes at the replacement ends. All modified parts cost below $21.80$ ppb on every level, less than the three respective full-time upper bounds. None of the three comparison windows or their lower witnesses is touched. This proves the joint assertions.
