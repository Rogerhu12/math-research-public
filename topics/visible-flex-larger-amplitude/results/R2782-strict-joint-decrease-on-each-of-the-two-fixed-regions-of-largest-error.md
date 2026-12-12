# R2782. Strict joint decrease on each of the two fixed regions of largest error

For the two degree-eight motions and the same initial metric of R2750, both closed regions of R2738 separately undergo a strict decrease. Bounds on true maxima in ppb are

Region|First mesh|Second mesh
---|---:|---:
$[1/3,3/8]$|$(467.69,787)$|$(37.9289,81)$
$[5/8,2/3]$|$(566.448,931)$|$(321.785,520)$

The ends are stored binary64. R2762, R2746, R2730 and R2750 give the first column with both lower witnesses in the displayed regions. The second-column late lower witness is R2750. On the early region use R2726 on the second-mesh interval 12, with $x=2^{-40}$ and the angle and time below. The physical eigenvalue calculation has absolute error below $10^{-10}$ ppb.

**Tighter upper prices on the second mesh.** Both $d_9$ values are 16. Take the 73 cosine nodes of R2750 and the same arithmetic as R2758, with shorter correction contractions of lengths $10,6,138$. Apply the R2750 late spatial grid on interval 21. On interval 12 use 72 radial and 480 quarter-circle subdivisions on both charts, with checked factors 3.15 and 1.62. Everywhere retain the R2706 arithmetic reserves. In particular the combined control mass is below .013, the frame mass below 4.8 and the sampled transformed correction below .00176. Thus the time cross term with the background approximation again costs below .013 ppb each way.

The two early and late shoulder $\|H\|$ ceilings at the nodes are $38.31,328.16$ ppb. Corresponding extended frame defects are below $.0423,.0255$. On either disk the ceilings are $1.607$ ppb and $.09$. It follows that the whole-sphere correction bounds at time nodes are at most
$$
 B_-=\max\left\{\frac{1.62(38.31+.5)}{.9577},\frac{1.266(1.62)(1.607+.5)}{.91}\right\},
 \qquad B_+=\max\left\{\frac{1.32(328.16+.5)}{.9745},\frac{1.266(1.62)(1.607+.5)}{.91}\right\}.
$$
Apply $1.155(B_\pm+.013)+.013+4.51$ as in R2758 with the sharper time factor from R2750. This gives the two upper endpoints. The third refinement on the entire regions still needs further checks.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/d5520a56b3c5b36581e662e35d528d84967fc465/.github/workflows/larger-6b811939-signed-real-peaks-in-the-second-and-third-space-time-grids.yml) · [Public run 48971552528](https://github.com/Rogerhu12/math-research-public/actions/runs/48971552528) part 1 for the point with SHA-256 of coupled-report.json. [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/463fc54130811d06cc32a536216ef9e5e3c1baa9/.github/workflows/larger-6b811939-full-continuous-bounds-on-both-peaks-of-the-second-b-grid.yml) · [Public run 48971725950](https://github.com/Rogerhu12/math-research-public/actions/runs/48971725950) parts 2 and 3 in R2654 column order with SHA-256 of coupled-report.json last. Parts 0 and 1 with their hashes are in R2750. These use the R2714 inputs.

```
[12, 8, 0.35076874999999996, 0, 0.0, 0.653765431212036, 37.92890644603044]
1706e1173ea092dc6234a149482a789240456e351e0d316e695f296e46f0caa8
2 12 1044 0 [1043.0, 351.0, 3.1987407361470757, 3.2, 1.7892066321357292, 0.0006698172626508025, 4.666409457065197, 3.83080804738133e-08, 0.01341412206253767, 0.0005750769669905644, 1790735.0, 0.04225511449699366, 8.396833392602137e-08] 125248d6594b0f1abcafce780839a5cd653d821060b7910a7cc4a3caace18350
3 12 669 0 [668.0, 223.0, 1.1832427996397041, 1.1839549258101194, 7.190586993714548, 0.01232593031140352, 1.558057230703761, 1.1923229587676165e-09, 0.022333368911089564, 0.0017597702292474343, 2598361.0, 0.08906403946053407, 2.7950810699320422e-08] 3727565a84681fd07180a65bbe36da23dd08dca4fde7b6a38591c4dc26f8a2cd
```
