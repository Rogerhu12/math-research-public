# R2638. A twelvefold drop at the entry to the second high interval

**Fixed-B material sphere, clock $.622$ (the stored dyadic).** For the fields $X_1,X_2,X_3,X_4$ of R2614 the true relative spectral maxima in ppb satisfy
$$
 E(X_1)>.21826972,\quad E(X_2)>.08153462,\quad
 E(X_3)>.07949468,\quad E(X_4)<1/160 .
$$
In particular the final step improves the actual maximum by more than a factor of twelve. The first three inequalities are separate lower bounds. They give no ordering among those three maxima. In R2614 and R2626 the same two fine meshes work at $81/256$ and $133/256$. On all three times together the maximum drops from over $.07949468$ ppb to below $1/110$ ppb.

**Exact witnesses.** At shoulder coordinate and angle $(0,0)$ use the R2614 eigenvalue formula in the fixed material frame. The first and third levels give $.21826972808360437$ and $.0794946874172064$ ppb. At $(.38037959660311765,.6348442249317311)$ the second level gives $.08153462585172426$ ppb. The positions use the binary64 labels as exact numbers. The three displayed point values are within $10^{-15}$ ppb by the directed interval test.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1ac16ab31ffd69b9cb136ce168e9cb6514de3a2f/.github/workflows/larger-6b811939-strict-material-witnesses-on-all-three-complete-clock-meshes.yml) · [Public run 48959203985](https://github.com/Rogerhu12/math-research-public/actions/runs/48959203985), part 3, coupled-report.json SHA-256 b9ec7261d47d13b061582795161cdfd935480de091364af98b3cfe79d1247787.

**Upper bound.** On the R2634 part 0 position for $.622$, keep all R2614 real seam and endpoint equations. Test the two matrix polynomials of R2594 for
$$g\ \pm\ 16\cdot 10^{10}(X_4^*e-g).$$
Use exactly the R2626 arithmetic allowance. The multiplier is smaller and both the quantization and truncation tolerances are unchanged. The least lower margin after the safety subtraction exceeds $3.85\cdot10^{-6}$. The two parities on each chart exhaust the 1,234 and 802 intervals. The reflected charts thus cover every material point. This concerns the actual norm at a clock, even where the maximum is off the solver grid.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/66deb88c219744423dc966874bdb515831fe3c76/.github/workflows/larger-6b811939-three-complete-signed-gram-bounds-on-the-native-knot-spheres.yml) · [Public run 48958709226](https://github.com/Rogerhu12/math-research-public/actions/runs/48958709226). Rows give part, chart, interval count, least lower margin, unresolved count and list, and coupled-report.json SHA-256.

```
8 0 617 6.671553221099818e-06 0 [] e72e81c74f6e91c6580d9c5b993596ee4d11bb424384b8dee327eba4d216c991
9 1 401 0.00728255590515172 0 [] f89da1027a8c0b5d15925372fb6251066152800371cfa725a1a60abab51aa4cc
10 0 617 3.856801943672108e-06 0 [] 95f62c3089c808c2693072306b07f1a9ed2701924dc8c6bb1c85ea9026b3225e
11 1 401 0.00442104420481381 0 [] 18db054284c67948ce0fe3c7ff199894d9336fc2360d3f2ea89e19ed981b55bc
```
