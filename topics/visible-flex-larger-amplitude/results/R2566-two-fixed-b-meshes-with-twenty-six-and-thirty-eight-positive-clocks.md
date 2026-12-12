# R2566. Two nested physical B meshes with 26 and 38 positive clocks

**Fixed metric and time interval.** Use the same R2530 B sphere at zero in both rows. Fit actual physical displacements relative to the unchanged three-layer cubic predictor. The spatial counts increase from $(164,107,62)$ to $(244,142,69)$ and the number of positive times increases from 26 to 38. The largest sampled relative spectral norm falls from **1.885540 to .441836 ppb**, rounded up. The worst Frobenius RMS falls from .098678 to .027652 ppb. The largest measured absolute principal curvatures are below 3.019823 and 3.019800 respectively. These are nodal tests. They leave the intervals between clocks open.

Uniform positive times $j/12$ and $j/24$ are augmented by the same 14 additional times. The common zero surface has identically zero error. On the earlier grid only split the outer four percent of both R2426 section 2 radial charts in two, by the midpoint rule of R2530. The second grid is precisely R2530 B lower. Keep the full ten-step position solve, shifted R2530 audit rule and the same waist row at every time. The thirteen unchanged audits on the second grid come directly from that result. The other 25 times are new physical solves.

Time|First peak|Second peak|First RMS|Second RMS
---:|---:|---:|---:|---:
0.013671875|0.05058|0.01528|0.00748|0.00453
0.015225383132953851|0.03088|0.01649|0.00834|0.00574
0.01953125|0.04204|0.03027|0.01729|0.01601
0.041666666666666664||0.04041||0.00646
0.08333333333333333|0.25437|0.18285|0.02090|0.01190
0.125||0.24191||0.01020
0.16666666666666666|0.10727|0.10630|0.02215|0.01866
0.20833333333333334||0.07839||0.01851
0.25|0.19705|0.13075|0.01940|0.00912
0.2916666666666667||0.05208||0.01681
0.31640625|0.23891|0.09884|0.02673|0.01279
0.3333333333333333|0.20068|0.10200|0.04229|0.02765
0.375||0.10693||0.01400
0.4166666666666667|0.37635|0.23472|0.03200|0.01996
0.4583333333333333||0.34413||0.02133
0.5|0.08727|0.13425|0.01749|0.01095
0.51953125|0.36957|0.09890|0.02824|0.01094
0.5416666666666666||0.43538||0.01412
0.5833333333333334|0.25964|0.44184|0.02760|0.01828
0.622|0.21827|0.08153|0.02623|0.01140
0.625||0.07694||0.01178
0.6666666666666666|0.21074|0.17439|0.02633|0.01483
0.697|1.88554|0.08647|0.09868|0.01284
0.703125|1.56697|0.09455|0.09554|0.01247
0.7083333333333334||0.09362||0.01234
0.735|0.28644|0.11701|0.03355|0.01256
0.75|0.27337|0.23230|0.02772|0.01427
0.776|0.32732|0.23469|0.03514|0.01462
0.7916666666666666||0.09542||0.01270
0.8333333333333334|0.17234|0.08724|0.02447|0.01491
0.856|0.10057|0.13838|0.02000|0.01447
0.875||0.12784||0.01547
0.916|0.23072|0.20361|0.02117|0.01810
0.9166666666666666|0.22412|0.18596|0.02125|0.01789
0.951|0.13096|0.23557|0.02082|0.02366
0.9583333333333334||0.18548||0.01865
0.972|0.11715|0.08738|0.02364|0.01922
1|0.12672|0.25682|0.02297|0.02007

Units are ppb. The largest raw predictor error on each grid occurs at $5/12$ and exceeds 12 ppm. The second solve there gives .23472 ppb. The two largest new peaks occur instead at $7/12$ and $13/24$ on the shoulder. The last power-nine update is a significant cause. On the training grid the corresponding peaks move from .18091 and .12845 ppb to .44189 and .42752 ppb. This is a step reducing a frozen weighted quadratic score. It need not decrease the maximum of the full Gram error. At .951 even the audit RMS increases between levels. The two-level decrease of the worst error cannot imply an arbitrary refinement.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/7bf54121071521d9c1db62ebea32c8d585a66bdd/.github/workflows/larger-6b811939-whole-sphere-position-three-fixed-time-meshes.yml) · [Public run 48949350509](https://github.com/Rogerhu12/math-research-public/actions/runs/48949350509). Parts 0–2 use the first grid and 3–8 supply the new second-grid positions. In each group take increasing times in successive residue classes, omitting R2530's existing positions in the second group. Columns give part, position NPZ SHA-256, artifact and ZIP SHA-256.

~~~text
0 aafb41cb70780ff627ff2ba46cc116c356dd5c9ace8830090f4048a89874a40e 16607162579 15ef88352e371aa7f39e217eb570bbdf5884ecf8c2a9031b5860c0dfd63f7eb1
1 07863115aa1bd45205c937722a0c1283d5e76ad753e2e24ccaea5b018104aebe 16607611657 71e10249db89e76a626ec31187091a77956adedef63a8fb0635e9d167549b31c
2 b4ace27b1edf7c1b945aa5ba460f0ff95079b66b1e740dbf1301f5212c8b7846 16607109089 3807c3c807d5bcf3bd5c2c859398583d138e5e000d8105ffb3c63f7f160a60a3
3 a20e4a946decba8b8c8eaa1dd62403ded500b10ba1a2f752b696624298812140 16607253084 c0615e303a53f6fee02b9b45201152f435f5efb43b81f39f113597bdae1115fa
4 3f86d90760a34656fb930dfabbd96156b4f08edd8ba443bcd88d1ef2f7028409 16607835477 1741331bb4ac8fa7dbc6a364831bd2d7170e2864a7c3f03d3f1d363e20c6c046
5 f2904aeb0d5f5b7142614719502924c183f08014ccca8d9d1386adc013c1b363 16608240582 019ee5488ed098c57e5e7fa1699f311873fbe810d7907712c90d93470d0a01fa
6 c273eaad1683a23ad54071753a226a3358bfd38c521a069d531d94eac1687bb3 16608715211 c9319c1b28f5dd20a0d9e2e1857eefcd6559727c2e287e202c98acb75525f994
7 cba794b34e5182dfcd3655589717b9b347e8d7ec83520201b89fd69744b8447f 16607926996 5a77bd4c8ac66128828b5a9d76c8617c3c1bf8318738b71d532ef0d86e4fdd4c
8 a1bad9f94e1a40eb56dfee5caefda4f3f6b8ef3be27319a61886e788eedab564 16608571061 8b8f4abb58eba3c81fcc3f3e241c2492be5b5d5884204010c3506632be7db319
~~~
