# R2866. A single rational refinement lowers both second-mesh peaks

On the **same** 38-piece B path replace only intervals 12 and 21 by the two degree-32 rational positions of R2858 from parts 4 and 5 with zero-based weight row 2. R2858 gives the embedded motion and the same geometric reduction. On the full regions $J_-=[1/3,3/8]$ and $J_+=[5/8,2/3]$ of R2782, respectively, the maxima over all times, labels and directions satisfy in ppb
$$
 M_-(Y_8)>37.9289>10>M_-(Y_{32,R}),\qquad
 M_+(Y_8)>321.785>14.1>M_+(Y_{32,R}).
$$
Thus there is also a strict decrease on the union.

Only the last bound is new. Run R2834 on piece 21 with the R2686 phase checks and the same $h=32,d_9=16,n=81,N=162$. The denominator lies between $.001749$ and $12.553$ and the autocorrelation discrepancy is below $1.2\cdot10^{-15}$. Use all 163 phase nodes. The interior absolute cardinal sum is below 2592 here, exceeding the 200 limit of the earlier calculation. With the secant included use 2594. All other mass and speed inequalities of R2834 still hold. The three correction contractions cost at most
$$
 3(34+6+138)2^{-53}(2594)(.0131)
$$
per entry up to negligible underflow. The R2706 additions and exports fit a total $2.5\cdot10^{-12}$, hence $4\cdot10^{-11}$ in transformed Frobenius norm. The two propagated product errors cost at most $2(2(.0021)4\cdot10^{-9}+2(1.61)4\cdot10^{-11}+10^{-16})$. With the short kernel and truncation charges the $.5$ ppb allowance still suffices. Discard the final diagnostic column.

On the 1044 shoulder and 669 disk cells use $72,416$ subdivisions. The raw correction peaks are below $3.465,.617$ ppb. The enlarged frame defects are below $.0423,.09$. Thus the R2834 extension gives in ppb
$$
 1.415\left(\max\left\{\frac{1.62(3.465+.5)}{.9577},
 \frac{1.266(1.62)(.617+.5)}{.91}\right\}+.013\right)+.013+4.51<14.1 .
$$

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1690d1bc216a5f3700dbe8a452d4635949baa22d/.github/workflows/larger-6b811939-nested-positive-time-adjustments-deeparches.yml) · [Public run 48968270000](https://github.com/Rogerhu12/math-research-public/actions/runs/48968270000) part 5 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/76c05e9466db962263b0f6ba941c60819eae6a37/.github/workflows/larger-6b811939-all-direction-test-on-the-late-rational-arc-with-the-measured-cardinal-norm.yml) · [Public run 48984137554](https://github.com/Rogerhu12/math-research-public/actions/runs/48984137554) both parts. Input archive ID and SHA-256, internal coupled-state.npz, common coupled-phase.json and both coupled-report.json digests follow.

```
16618105974 803d0a7d47c2d63eff8eb919713b3252384315e5e1c172cfc02a4e6c3628b60c
17e90a456fcc4140d370d75ebfc25647bf527e71aef39b372ad96ef59ff2f2f4
9d3775cd09cae3d2c2d962987cca858bbd098dcfc720728838af4bed37798dab
5abe2320bad02c65c4ce4ec653bdd5d65525952ff74ec074f6408b626471a050
545d1b3748b7e9a0fbf1e2db09bbb679c56fb5b23d2cd93edb26862dedf3efdb
```
