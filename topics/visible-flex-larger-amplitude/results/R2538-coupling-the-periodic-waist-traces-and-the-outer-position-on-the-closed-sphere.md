# R2538. A single closed surface from free waist traces and a fitted outer position

Use R2526 on the original R2151 metric. On the upper shoulder take $c$ equal to one up to .86, zero from 1.61 on, with R2534's quintic return in between. Use $c=0$ on the disk. The position tested is
$$
 P_t+c\left(V+\sum_i b_iH_i\right)+(1-c)U_y.
$$
Here $V$ is the third nonlinear substitution and $H_i$ are the responses of the original linear transport with zero forcing, zero radial covariant component at the waist and tangential covariant component $\sin(mq)/m$. Use $m=4,6,\ldots,2s+2$. Subtract the needed multiple of the $m=2$ response from each column and from $V$ so that the first world coordinate at the waist mark does not move under the correction. Use the exact same operation on the discrete splines, before measuring their physical metric. $U_y$ is a whole R2162 field of grading .56, with all three rim jets. Apply both cutoff derivatives to every radial basis and the mixed entry. The reflected surface retains $C^2$ matching. This linear response experiment does not require that the transport equations be hyperbolic over the entire numerical range.

Whiten with the original $g_0$. At $P_t+cV$ let $r$ be the full nonlinear residual, $J$ the derivative with respect to $y$ and $D$ that with respect to $b$. Minimize
$$
 \|r+Jy+Db\|_2^2+y^TLy+\eta |b|^2,
 \qquad L_{ii}=3\,10^{-14}\max((J^TJ)_{ii},10^{-5}).
$$
Eliminate $y$ by the eight-block band solve, forming the reduced Gram from residuals and penalties separately. Take $\eta$ equal to the maximum of $10^{-10}$ and $10^{-13}$ times its largest diagonal entry. Train at five radial sites with shift .5 and $3L_q+5$ angles plus axes. Audit at eight with shift .231 and $4L_q+9$ angles plus axes. No further nonlinear fitting was used.

Level|Angles × steps for transfer|$s$|Outer cells and $L_q$|7/512|.25|.75|1
---:|---:|---:|---|---:|---:|---:|---:
1|504 × 6|12|80,60,32|4.67200|1.95776|1.66808|1.62148
2|648 × 10|20|128,96,48|3.11426|1.70265|1.59742|1.71741
3|792 × 14|28|176,132,62|2.53428|1.69502|.90803|1.71685

These are **whole-surface** relative spectral peaks in ppb. At the finest level the original peaks are 2.61087, 1.09582, .87888 and 1.09885. With $b$ fixed to zero and the exterior fitted, they are 3.49776, 1.44417, 1.67920 and 1.77902. At .75 freeing the waist nearly halves the latter value but the original remains better there. At the early clock even a half step along the jointly fitted increment from the fixed-waist fit gives 2.43317, below the full-step peak. At that clock the full-step maximum is in the transition. Its disk maximum is only .244812. The largest whole-surface peak decreases on these four clocks but stays far from tolerance.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/a58d661162afc14dc24e6bda4e11e37e3e9c401e/.github/workflows/larger-6b811939-couple-periodic-waist-and-polar-response.yml) · [Public run 48947445674](https://github.com/Rogerhu12/math-research-public/actions/runs/48947445674). Level-major then time. Part, solution NPZ SHA-256, artifact and ZIP SHA-256.

~~~text
0 8cd4083bb7747e03804024f18324bfed5ac3e860cab99794fb42d1b277f84109 16605138438 89468605869f9aed5e762b90d976c7ce8fa07acbc1f42f04b9b3c61f0580033a
1 dab5ab9b3eb58582a75a8f4ef6dfc16cae63e041963b2aff5dbde5da479f7b5a 16605146920 40d6cd07914d71e55af13f995ceda8389f18cf6116d3e95de0b01a90db4f2374
2 f95af59c2e937ebf5b031f5b5d0bed95db008f6e1fed5bfa7e615d16c3044e7e 16604842751 b3c9604887ed316b9ef8403e2c49b294dc29c64d05bf0dad4849381ca63d3d27
3 49db5ddfe369f197849d93b40b877c8e6a5be9e2680b8d18633940c57144a306 16605333288 a6505d08c912d87a40e5586116f19a908645d6a0daf1c9774b58f2c5a72fa463
4 4340bedf4de48f6b345767e5ecc1901eb959225057b0e54ed14ce2083da5356d 16605118767 3d9269d6550d3ffd2778cf4a8347a554c5885234a54d49587ebbd1f220d84563
5 49692dcd1603c34769fe6ad42e629d7421c52f027b7ccc869bbf1b2d6f139a29 16605677683 920b9ded1454380918cc30bf4306bdec832876eb8156fe82a9d56e6381143948
6 5fa9693a9081c5ba6440359ac0800c608027029bb474328afec2593f52716103 16605437398 237ef9bfc73be2093014c979497b43e225dd2e5e2fbc9174c724df3fc433373f
7 3faa46094483b1d1d8ad6d788b866df91dd584b90925cfc0d11f15c3ece55ea2 16605009183 ca7774f322cde5d0c5077aba8e248e9566acb88ed1d94d52ca1f9975bfefaca0
8 0145750ab69c1bbd363c579f504711186be21cb52f3659876070fa0c079f93ba 16605906482 85174bcbe8e13b6f5c05d21155466c7994f94cc15ab0301c404a61aa117b7b6b
9 1a58e3cf6826317b851eb8105df1d7a6b3ee8c7d7d2844a2e6e782ce2011ccd7 16605249288 d8c6a30d631441a5561dcdf1b23eeda0fc0c90f3598da3d08b93e65b24cdbae5
10 2d09aea83fa5f5387cb92d779a636fd375fdf9d8f0a84e2656a79b54c1e5ee71 16605427981 55f8d1c89b7b6772de48aa7a4a8455d6cd1c967c9a63ed19c17b113b20798bb8
11 02c5f4df84552f78d33dd302e2ac7b5c3dbbaaf89a457dabe2c45ef99e8c4659 16605289845 aab196c63e6275ba857d8e9fdec1d8cdde8d1288f87ed7c412a0f5791dff736c
~~~
