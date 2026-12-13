# R3098. The coarsest two secants give thick motions on both fixed metrics

Use $Y_1$ of R2874 on the B metric and $X_1$ of R2970 on the R2698 metric. Both are continuous in spatial $C^2$, embedded, with reach $>.3307>.1D_0$ throughout $[0,1]$. The material and image displacements exceed $.66289,.06459$ respectively. The latter movie has all thirteen accurate positions even at this first level. Its error at other times can be large by R2946.

**Two interiors.** Outside pieces 8 and 13 the first movie agrees with R3006. On each remaining piece retain the entire background motion and affine interpolation of just the endpoint fields. In the R2778 calculation with R2850 conversion the two added Chebyshev rows are $(A+B)/2,(B-A)/2$ for the endpoint fields $A,B$. At $k=3.02378$ the following are strict lower bounds for stretch and for the smaller signed margin including interpolation and arithmetic losses. Each row covers all 965 shoulder and 634 regularized disk cells. Retained masses are below 6.85 and discarded masses below $4\cdot10^{-51}$.

Piece | Shoulder stretch | Margin | Disk stretch | Margin
---:|---:|---:|---:|---:
8 | .20853 | .00001093 | .81763 | .37152
13 | .21234 | .00006056 | .81764 | .30600

Apply R2742 and R2874 for the conversion to reach. For $X_1$ all the base maps at the replacement times, including their full spatial jets, agree with those in R3006. The supports can use exactly the R2878 cutoff on this new base movie. The frozen segments of R2998, R3022 and R3082 are therefore the very same ones, and the live jet penalty has the same bound by the definition of that cutoff. This uses no uniform bound on time derivatives. R2798 now gives the claimed geometry. One can also insert the R2994 quartic as in R3022 without any new endpoint changes. These conclusions make no tolerance claim over the remaining time interiors.

[Run 49043872170 source](https://github.com/Rogerhu12/math-research-public/commit/f4fbbdd3d57822766b54fdc2c69a1f235b892b0d), sections 0–3. Report SHA-256 in order

```
08eb12add6011db1d02cec9f70110efc711f105fc784bdc8f6087b3bbfe678cc
2979acbde69816ec1f466de5d20f4299c4ab9fbc6bf339490447850637c332b8
b9e7e4681ee59a6bb11447daff7c1d0f61c93c93b0adbe77aa3659e70bc63f43
d211c87b2fbd1ad74a255fd0607192c059015168375e8797ce3e3b22bcb9b91c
```
