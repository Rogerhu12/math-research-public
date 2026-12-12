# R2946. Consecutive strict decreases through degree sixteen on twelve common fine positions

Fix the R2698 initial position and its own metric $g'$. Write $M'$ for full-material, full-time relative spectral peaks in ppb. Extend the R2938 construction by replacing the $.776$ position as well. Include the analogous modification of $Y_{16}$. The six embedded motions pass through **twelve** R2846 spheres, and
$$
\begin{aligned}
 M'(X_1)&>18506>11917>M'(X_2)>7619>2314>M'(X_4)\\
 &>1377>1098>M'(X_8)>567>517>M'(X_{16})>125.77,\\
 M'(X_8)&>567>183>M'(X_R).
\end{aligned}
$$
This proves four consecutive decreases using polynomial degrees on the two peak pieces, even before changing the interpolation rule. The inequalities here do not order the last two competitors.

**Proof.** Use stored dyadic endpoints. At the common $.776$ knot the R2818 calculation on $784+520$ cells bounds the two regular derivative columns in millionths by $(1.11,6.98)$ and $(9.83,1.97)$. Thus the combined bound $.000024$ still holds and R2878 applies to all six paths by R2742 and R2874. In particular the upper bound for degree sixteen is $(350+10^9/6000000)/(1-1/6000000)<517$. On the set of times in R2938 remove also the open support at $.776$ to retain its thickness assertion for $X_R$ and $X_{16}$.

For the lower bounds use these binary64 shoulder coordinates, adding $2^{-40}$ to every listed $x$ including zero. At each time all the R2878 replacement weights vanish.

Degree|Time|$x$|Angle|Peak witness in ppb
---:|---:|---:|---:|---:
1|.375|0|.5830404793992948|18506.95809
2|.350296875|0|.6380489110769371|7619.05047
4|.6366757916666667|0|.943651309286061|1377.38472
8|.6394674583333333|0|.9497633572502434|567.06955
16|.37080092592592595|.0017543344419602787|.7238987367818442|125.77358

The last column is rounded down. Apply the R2726 point calculation with R2646 row 1 added only at zero, using the R2818 grading. For $G=g'$ and $H$ the actual Gram difference the evaluated price is
$$10^9\frac{|\operatorname{cof}(G):H|+\sqrt{(\operatorname{cof}(G):H)^2-4\det G\det H}}{2\det G}.$$
The signed enclosure is within $10^{-10}$ ppb of each unrounded result.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/139b61820db3c9cc7c2f5fbd46459da7bfaf90bf/.github/workflows/larger-6b811939-match-the-thirteen-new-spheres-to-the-continuous-time-motion-by-actual-spatial-jets.yml) · [Public run 48977239463](https://github.com/Rogerhu12/math-research-public/actions/runs/48977239463) part 11 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d3a55c603032fef538a6662624104fb3da430f7b/.github/workflows/larger-6b811939-refined-new-input-prices.yml) · [Public run 48989378499](https://github.com/Rogerhu12/math-research-public/actions/runs/48989378499) parts 0–2. The inputs are pinned in each driver. Report SHA-256 in that order

```
5053258f07d39823aeb0336f3ec88a2495240288226cbd8e6d3047e393a00ccd
2341b3aff73b5b24f24c784d96ecadaa06d1454cce6a3b73ecb7553d435e129b
d73102ce7891c9d748eb64dad1a6982769f75c7b15584f30a8d6a920412dfb42
17feebc0cf159b469b1ac39f815967523cb45852874cdbb82add5eb70927bf0e
```
