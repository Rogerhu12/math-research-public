# R3438. Metric of the 58 other intervals on the fine B grid

**Proved metric bounds.** Use one fixed $g_B$, the actual background and all 62 clocks of R2738. On every closed piece take the linear interpolation of the two knot displacements plus the seven interior fields with the degree-eight Lobatto rule, zero at the two ends. Use the unaltered R2738 fields on 20,21,36,37. On the other 58 pieces use [run 49054183047](https://github.com/Rogerhu12/math-research-public/actions/runs/49054183047). The precise input archive numbers and hashes are in the three checking sources below. This path has no switching to a 26-piece exterior. Its true maximum relative Gram error on the entire closed sphere and clock in ppb satisfies
$$
 .78190<E<9.86 .
$$
By R2838 this gives the same two strict joint drops on **the entire interval** as on both peak windows, from $(566.448,931)$ through $(321.785,520)$, using R3050. Replacing only the late peak window with R3019 gives $.52842466<E<9.86$ by the unchanged early witness. The assertions here are metric bounds. The full curvature and embedding tests on the 58 added pieces are separate.

Remove $20,21,36,37$ from the increasing zero-based list. Use file number equal to the index in the remaining list modulo 12, selecting the entry by the actual piece ID. For these 58 pieces the checks match all stored times and both spatial knot sets, use the R3231 seam row $(C,-B-C,B)$ and require both end rows zero. True upper bounds on the resulting **closed intervals** are

File numbers | Shoulder | Disk
---|---:|---:
0–1 | .331 | .327
2–8 | .508 | .364
9–11 except piece 61 | .272 | .322
61 alone | 1.131 | .348

Use R3111's direct $H,K$ test with R3203's two separate local truncations. The grid has 1234 and 812 radial cells. At all test times the combined spectral masses are below $.007624,.021896$ respectively. Native rows are below $3.1,10.1$, correction rows below $.014$, absolute clock sum below five, test matrix norm bounds $4.81,2$. Thus the nonspectral Frobenius bounds $9,27$ suffice. The R3179 tail argument gives $2\cdot10^{-12}$ after restoring the spectral terms. The cleared radial degree is at most 34 and the angular bound $2(165+16)=362$. Use 76 cosine intervals radially and 400 per quadrant angularly. The secant product is below 1.75. Let $r=1.266$ on positive disk cells and 1 elsewhere.

For grid arithmetic use R3179 with lengths $10,6,166$ and sum five, smaller contraction and export allowances than its sum 49. In particular the shoulder native and spectral entry cost is below $[343(3.1)+18960(.008)]2^{-53}$. The correction contractions cost at most $3(182)(5)(.014)2^{-53}$ and the layer exports and sums below $2\cdot10^{-14}$ by R3203. On the disk use R3111 with native mass $10.1$ and these same correction terms. Raw entry bounds $2.5\cdot10^{-13},9\cdot10^{-13}$ and raw Frobenius bounds $10,29$ suffice. Applying $W$ as there gives transformed errors below $3.5\cdot10^{-12},1.1\cdot10^{-11}$. At the nodes the measured $K,H$ themselves, with these errors, give transformed operator norms below $1.11$ on **both** maps. Thus the two Gram errors together including the short kernel fit $d=2.8\cdot10^{-11},6.7\cdot10^{-11}$ in chart order. Use $2\cdot10^{-7}$ for the initial defect.

At the $4\max(8,d_{13})+1$ time nodes of R2618 take the measured maxima $m,k$ of $H,K$. On each radial cell use
$$
 B=1.75 r(k+2\cdot10^{-7})<.10,\qquad
 1.415\left(\frac{1.75 r(m+d)+2\cdot10^{-12}}{1-B}
             +2.01\cdot10^{-13}\right)+2.01\cdot10^{-13}.
$$
This is the last SURFACE_SLAB maximum column in ordinary units. Use R2618 at the nodes and then over the interval, as in R3179. The spatial price first bounds the nodal lengths by $1.000001$, and time norming gives the same bound for the substituted length before returning. The table rounds outwards including the short scalar arithmetic. In particular no curvature assumption is used for this metric test.

[Run 49098266300](https://github.com/Rogerhu12/math-research-public/actions/runs/49098266300) and [source](https://github.com/Rogerhu12/math-research-public/commit/9cae67340a660f639e1a77467806fab9e278851b). [Run 49110537425](https://github.com/Rogerhu12/math-research-public/actions/runs/49110537425) and [source](https://github.com/Rogerhu12/math-research-public/commit/eee029ea0ad760ed7ff8592c3fb6d130849fe97b). [Run 49115856420](https://github.com/Rogerhu12/math-research-public/actions/runs/49115856420) and [source](https://github.com/Rogerhu12/math-research-public/commit/67580e0a96101e6a66f32de3e987112afe089b31). Cumulative report SHA-256 in the three groups, in part order, shoulder before disk per file number

```
5c1b36b672769deeebfa46701841a1febf23986d7fd5fec1c8cb4bd3599c970e
6a98083fdaf8aa968968aadb657a5831ade94e0b571719da8def609135b86a9e
7bb4e75b2adf535f4f2bd55e845b708ab3d114fb226159c8af74278674999ee4
f54eaaf0925dbf85d1b1f6b449b42d0623423fffb46d7b709626da0028f678b8
85417c70187a2fe0fdb58b4ee9aadb508bb42a209ff51ecf5467776397879cb5
3535c14591a5cabf684270c7212a09a3c749bf7ebe8f046701bde64951432130
3722b2d97980c3786e3e00375ddcd115da1a8239a81a5f31d818f2b23cb8c9b1
5fdcb200016e06bc6a9d8498f1de6f617a46a4d1eef885b654f6c01d54d7c43f
597cfd130f251d66b54d7f5f72909c4a80a1684d52ba055be6f121b2bee4b306
cd730e0f5491d59a9a74c3fd5810fa8e8801b634ba26afb54d209aa421659114
7e4d137e798e15e824158de8192fa48b312b9ce9aab6dc17e9cd29cb838ee288
08290a3a8aa41d61dc901875fc81e54f587e3e072fdfab9d7a0143ca88cbde87
d6de8eddb9c977712546c686de3061762f30402ec06361cd7491b5bd7132e862
387f97c8a76aabaeb4c032f57e16cd8fe97d3335914c9cdf5b232cccb1e95908
0b710b7e3b8e4c0ab71fbabec7f830f96650d0978202d62c358f4fa819d7d7db
ad79edeac2905abef6f531c57e8db06eda6fd7ccca86761f579bc389a05fa118
684e216a944a5a2a2cec3529c9b7d2f398fb6321be5da210f9a59b97622dc794
40e22ee8c0834035630c2697c901f6afe1ab5bd230daad7507023835b16f192f
445db553f5209a3d0527a11efb07edd3fcfb64d65aff817f539114c29fc1fb51
ac5105cf4a0c2bb1ede56ca610fc2f5cd29eec3922d873d73164be932930afc3
3529d60ba779506f7db9a1e5d8f827d041d3948dbd1a7b6655f7f067ab7d5d32
e2a1c82b7f07dee1b56a143f5aa14d5b79a89f155874e616875d409e6fae68e9
01e96ec193e34de0cd260cf1a44b1d2f227416b618c52950b9c91b812226ac80
37b8ddc07eeded206b2e8e49959ee5f7bfecf9b8ddf6d7ef810ff1198de2c5a6
```
