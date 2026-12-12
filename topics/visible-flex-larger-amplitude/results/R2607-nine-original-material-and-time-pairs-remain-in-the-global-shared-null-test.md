# R2607. Nine original material-cell and clock-slab pairs remain in the global shared-null test

For the original R2151 physical sphere, 82,935 of the 82,944 complete material-cell and clock-slab pairs now satisfy the witness condition of R2571 at any persistent asymptotic ray. The remaining nine contain 190 unresolved closed dyadic subboxes. These are candidate boxes, with no assertion of a common null vector in any one. R2551 and R2539 already confine persistent asymptotic material labels to a finite set.

Start from the 784 boxes in 170 distinct pairs saved by R2579. On each of the three native time slabs take its five equally spaced clocks, including both ends. Form the ten rows of their raw true second fundamental forms $(P_x\times P_q)\cdot P_{ij}$, with the regular disk frame and its analytic polar limit used by R2579. Any one nonzero determinant among the 45 pairs of rows rules out a common null vector. At a persistent asymptotic direction $v$, if $\det B_t=0$ at every selected clock then each symmetric form satisfies $B_tv=0$ (a singular real symmetric form has only its kernel as null directions, unless it is the zero form, which also annihilates $v$). Thus the witness supplies a negative-curvature clock at each such label.

Assemble every radial Fourier coefficient from the exact dyadic body, repaired spectral bases and rational time weights at 1100-bit precision. Evaluate the midpoint radial powers by Horner with directed coefficient, error and first-derivative allowances. Enclose sine and cosine on the whole rational half-angle box before forming normals and determinants. The depth-first split keeps integer dyadic area counters, stops at total depth 46 or a per-input budget of 8192, and retains every incomplete leaf. Each of the 19 remaining native radial intervals belongs to exactly one shard, so summing incomplete pair counts introduces no duplication.

| Five-clock refinement | Count |
|---|---:|
| Input boxes / distinct original pairs | 784 / 170 |
| Tested boxes / strictly certified leaves | 483,774 / 242,089 |
| Newly completed original pairs | 161 |
| Original pairs still incomplete / stored leaves | 9 / 190 |

[Public run 48957520823](https://github.com/Rogerhu12/math-research-public/actions/runs/48957520823) · [Immutable program](https://github.com/Rogerhu12/math-research-public/blob/da5a0cb4d81c134e590a576a99985385d6f58661/.github/workflows/larger-6b811939-resolve-remaining-shared-null-vectors-with-five-native-clocks.yml). Shards 3, 4 and 5 respectively retain 3/55, 5/132 and 1/3 original pairs/leaves. Reproduce the union from the integer table named `missing` in the twelve NPZ files. Their file SHA-256 values in shard order are

```
516f081d65cf8ff54c03b594555b1a38ee5953de35619fba04cd112bf9282de6
746c3c046e5b305714cc3905281512df693feb54d64f6f7d2b92052e92e07083
a48c3efe4c17ee708e3e80c868f8acfe9a361e0095d2afb3fcdaf7c84c0f616a
5f16a6344665fd1f2348e1de726bc0abc8e44dff79896455b08273e937921a79
0172702ae725f2d43bba1ba27dfcd7823c66361e5f7352470bdcef7c2ae274e2
098d32698768e7ac976ac955d8e05b0cb8bbabb51c2aeb3fca1368010de6c25b
406dab9713108a0325fbcd32824cf304ef0708dffa4c2a420ca346b05c8216d0
c6a7f05726a66de2a75519824ec2ce4b3033a2ca204e248b0f3f099f4865aed2
9b174189c0262a0f4e4f1ab6176f4985ed66be89ef8a7f524162a05aeb8408fe
c9508e08eba8fa290eca8e0bb8d9b19761f86a166d7c4ded07200e6bc3519e0d
4aae92e45bc1baaceeec504b05fd81b4afd12fca0ea88789f62bb0bec05d54b5
41f0d9f6c221d0c1772ad47754c5156bc6516ef23d846136f64d93692595c9fd
```
