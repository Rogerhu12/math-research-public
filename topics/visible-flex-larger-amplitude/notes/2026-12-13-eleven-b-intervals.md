# R3103. Shared B anchors and a second refinement of piece 13

**Numerical tests.** Keep $Y_R$ and its material metric unchanged at time zero. Apply R3099 to the additional eight intervals in the table. Use the same two held grids as for piece 9 in R3099. Every entry is the spectral peak in ppb over the complete tested time set, with shifts $.317,.821$ in order.

Piece | Original | First cubic | Second cubic
---:|---:|---:|---:
3 | 1.74368 / 1.74781 | .43752 / .43931 | .74148 / .74195
4 | 1.83448 / 1.84066 | .57330 / .56885 | .79745 / .80858
5 | 1.29940 / 1.30189 | .35158 / .35317 | 1.03143 / 1.04915
14 | 1.88554 / 1.88554 | .26352 / .25072 | .49373 / .49182
15 | 1.88554 / 1.88554 | .27331 / .25791 | .21433 / .20705
16 | 1.56697 / 1.56697 | .28551 / .28742 | .28551 / .28742
21 | .90301 / .90267 | .40115 / .39881 | 1.31397 / 1.31587
25 | .61208 / .61236 | .16356 / .16094 | .44108 / .43475

Use $h=8$ in R3099 and the $.14$ skip threshold. On pieces 14, 15 and 16 allow updates also at even indices, except the two outside ends of the union. At $.697,.703125$ store each update once and copy it to both neighboring arcs. The printed comparison uses the same not-a-knot cubic on each piece as in R3099 with first and second increments respectively. The first cubic moves both shared positions required by R3107. Its sampled maximum on 16 occurs at the unchanged $.735$.

**R3159.** The initially favorable piece 13 value of R3099 changes significantly on denser grids. In the following table all maxima of the changed trajectories are at $u=(1-\cos(\pi/128))/2$. This point was absent in R3099.

Grid | Original | R3099 first cubic | Plus new cubic | Plus new quintic
---|---:|---:|---:|---:
$.821$ | 3.10453 | 1.23746 | .88209 | .86293
$.317$ | 3.10361 | 1.24173 | .88514 | .86591

Add a $(256,164,73)$ position field to that first cubic. In each chart bisect the radial cells with zero-based indices $1\bmod 3$, and also every shoulder cell with midpoint in $(.94,1.87)$. Use all 63 internal order-64 cosine clocks with zero exterior increments. Take R3099's first solve with exponent $.23$, cap 16, mean addition $10^{-26}$, damping $1.25\cdot10^{-10}$ and free waist mark. Minimize peak plus RMS among steps $0,.25,.45,.6,.75,.85,.925,1,1.075$. Use four midpoint radii and 223 interior angles, then interpolate those same dyadic vectors by the not-a-knot cubic or quintic. Use $(4,.821,237),(5,.317,267)$ on this new partition with the R3099 boundary rules. Test the order-128 cosine times, $(i+.561)/61$ for $0\le i<61$ and $t=.63012809$. At the latter time the new quintic costs $.40060/.40021$. Neither this check nor the first table bounds the continuum or proves the tube.

[Run 49052941210](https://github.com/Rogerhu12/math-research-public/actions/runs/49052941210) and [source](https://github.com/Rogerhu12/math-research-public/commit/88b1935a08d2a7bde8d06d5076c711404f9f8293), parts 0,2,3. [Run 49060595962](https://github.com/Rogerhu12/math-research-public/actions/runs/49060595962) and [source](https://github.com/Rogerhu12/math-research-public/commit/24be3a610225ca50c0ea6b0b9c45c5d695e12210). Artifact, state SHA-256, report SHA-256 respectively

```
16654831295 c8d75d63b84938946f5927592a4cd5bd3b1004483e4a80133757096238f9ba8c 53b533cb542ec752bde36d95da9b6510639cbd5b49412dc8ab973961d16e2213
16656934478 5ea4fdbd144960ba783682ec2a48d3fbfd9531390405f257d18f457093d2eaa2 11c46ccdbaac429a5dee28f92550150735723ba332a12a43eb5cce2fd1c2f4ee
16658014779 f4839fed1d7ca45e8bf822ecf2f70625d4e419d57119946b22a7c617a3047415 9b977c5c695fb5110883aaf8126ad846fdc242c9cb4944376acc279131c45f87
16657377487 dff070dd0dd959fc8045826edad993b68bea5f8a7eb71b06c6d2195c9bdaac01 9b033dab8c7f285a514425afa4425ef4d4a42949304d8e0a6406664aa44b43b5
```

