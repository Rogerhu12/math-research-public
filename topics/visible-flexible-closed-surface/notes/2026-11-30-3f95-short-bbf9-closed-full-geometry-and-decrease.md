# Strict full-domain metric decrease and full strong geometry on the bbf9 torus

Run `46374306877`, job `141698109880`, used science `7277b02f9781e4c96c8d9108ad2fe6b97b772206`, workflow `de0b043318f196313358e32201be3a21118847e4`, trigger `04b00a536ac43e5ebf3e6e11c12db7680577e4a0`. The same physical 37adc torus goes from the complete parent $P$ to a complete child $Y$ with
$$
0.0006675691785606374\leq\Delta_g(Y)\leq0.0007348779761511275
 <0.0007423466288284793\leq\Delta_g(P).
$$
Here $\Delta_g$ is the supremum of the relative Gram operator norm on all phases and the entire closed surface. The strict separation exceeds $7.46865\,10^{-6}$. The original R365 strong geometric conclusions include reach at least $0.115$, held displacement at least $0.2D$ and quotient displacement at least $0.05D$. The lower endpoint for $Y$ exceeds the requested $10^{-6}$.

| Mathematical object | SHA256 |
|---|---|
| Complete fixed bridge metric | `37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b` |
| Frozen 181-angle reference, including both end germs | `335e5471fc85ec131577f65f160d9dc1cde6163606515ba6fd4b7cc83e9b61d1` |
| Parent field | `6774fd6c6cfe8ecbc3a7f119e9b232620b6c25a552a0b6e17ad1240e1c2d7b3c` |
| Parent correction coefficients | `f37ccca61e714fa2b295cd23a8996ac2cfa0d67ebb78d7b44bc3331acbae6a29` |
| Parent combined position packet | `62dd0240c1578a2a04979062afc4ccaa2e6a98033bca4b37ab5d840270e3fc09` |
| Original fitted 96-span packet shared by both fields | `6792e65b5a034d68add5662410072dc69f2c94a8b2b58f1fa806f5f2ebb18593` |
| Child field | `bbf9bbecd0ff8d700a8f107eb1b0a7934148086192b41902762d78005f98ff94` |
| Child correction coefficients | `5b38e71f1c4dec4d26b5195f0a2ac0b0826fd9197ca5558ea415f534bf51f501` |
| Child combined position packet | `e2bb381d971c40afe294b5c90cbf0c81ffc62302ba0f0897b936ef799508c8e9` |

The host first recovered the five stored physical corrections ending at the genuine 6774 field. Three new position tensors were selected. Each selection took the full coefficient step and was independently evaluated on the original six physical grids plus the shifted seventh grid. The 16 accepted training iterates inside each of the three selection rounds supplied the three final tensors. The last round's individual full-Jacobian inlet proposals each failed to improve the uncompensated training peak. Its joined position directions still produced a genuine accepted tensor.

| Selected field | Maximum over first six grids | Shifted seventh grid |
|---|---:|---:|
| `9223e37f8b0207f1befba909ed9e568f7bf2014b96238551137ab61068748ae8` | 0.0006781335884863634 | 0.000675838466429708 |
| `cfba809740c6e3c2cda9957ed49436b5f9de46efc7d68a780f0d2c0650f73b78` | 0.0006698660714503552 | 0.0006683283684570055 |
| `bbf9bbecd0ff8d700a8f107eb1b0a7934148086192b41902762d78005f98ff94` | 0.0006676602508053512 | 0.0006662089736312984 |

The complete parent witness used the center of cell $(1156,4017)$ on an $8192\times4096$ sector grid and the dyadic Rayleigh vector $(1/512,1)$ in normalized coordinates. The bound on the complete child's smaller endpoint comes from the center of $(275,7669)$ on a $5120\times8192$ grid. All eight correction arrays, the inlet remainder, the original 96-span spline, and the independent 181-angle frozen reference enter the child's evaluator. Each new tensor has zero two-jets at both physical cuffs, so the inherited donor and inner receiver and their phase registrations remain valid. The largest error allowed on those inherited patches is below the child's displayed lower endpoint.

The first pass evaluated the correlated relative Gram and all eight geometric gates on the true annulus. The Gram bound covers the entire material annulus including all final rows awaiting a curvature certificate. The geometric continuation resumed only the original 184 unproved rows.

| Radial count | Angular count | Rows evaluated | Rows accepted for this pass | Remaining rows |
|---:|---:|---:|---:|---:|
| 320 | 512 | 320 | 0 | 320 |
| 640 | 1024 | 640 | 4 | 636 |
| 1280 | 2048 | 1272 | 317 | 955 |
| 2560 | 4096 | 1910 | 799 | 1111 |
| 5120 | 8192 | 2222 | 1764 | 458 |
| 10240 | 16384 | 916 | 784 | 132 |
| 20480 | 16384 | 264 | 80 | 184 |
| 40960 | 32768 | 368 | 209 | 159 |
| 81920 | 32768 | 318 | 318 | 0 |

The first seven levels paid 20,296 of 20,480 finest radial units for both metric and geometry in 32,532,480 accepted closed angular boxes. For the remaining 184 rows, the first geometric continuation paid 209 of 368 children. The last level paid all 318 children of the 159 remaining rows. Since $4(20296)+2(209)+318=81920$, the final geometric cover has 49,801,216 closed angular boxes, with every radial unit accounted for. The entire bridge has area density $>0.08379656$, cylindrical radius $>0.44820912$, height $>0.72564858$, transverse support $>0.14658336$, positional norm $<1.699729$ and mixed diameter bound $<3.633466$. The least principal-curvature Sylvester margin exceeds $1.9926\,10^{-8}$ and the normal-offset test has upper bound $0.02554885<1$. The two-sided curvature gate uses the original value $8.65$. The R365 offset and covering argument then applies to this same closed family for every phase.

On the actual parent's and child's radial row 94, using $1280\times1024$, all 221,184 binary64 interval endpoints of the three tensors agreed bit for bit between the original and packed trigonometric evaluators. On the child the sum of the six comparison timings went from 601 ms to 225 ms. These are one-row measurements. The complete physical branch receipt is `2ee56718b602b755fbf86a1b9dafb957f7c4076e50891bed35b96001c76dd18d`. The original joint-cover receipt is `35fb034821b0985709ea4210e37f5ddc235e6ed90ea71830854e9bb57111d45a`; the complete geometry continuation is `6f1136b8766e5628d57a13e9597ffe5b6bf9544404658587408d2492bc62bd5e`. The printed success flag refers to the intermediate target $0.0007348779910261664$.
