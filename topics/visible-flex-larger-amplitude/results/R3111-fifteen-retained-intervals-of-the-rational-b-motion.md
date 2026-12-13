# R3111. A direct full-Gram bound below 1.519 ppb on fifteen B intervals

On the fixed B initial sphere consider $Y_R$ of R3006. The following **closed** intervals, indexed from zero in the original 26-piece motion, have simultaneous upper bounds in ppb on every material direction and all real times, including the polar limit.

Piece | Shoulder | Disk
---:|---:|---:
10 | 1.5180 | .7357
19 | 1.3631 | .8078
11 | 1.5180 | .7357
17 | 1.2215 | .7565
18 | 1.3631 | .7733
12 | 1.1379 | .6795
6 | 1.4005 | .6168
7 | 1.0850 | .6301
20 | .8566 | .8219
22 | 1.0464 | .8588
23 | 1.0273 | .8814
24 | .7195 | .8946
0 | .6866 | .4361
1 | .4607 | .4418
2 | .4368 | .4759

R3107 proves a true peak above $3.10349449$. Thus the peak lies in the remaining eleven pieces, numbered $3,4,5,8,9,13,14,15,16,21,25$. A replacement there matching all exterior endpoints and proving a maximum below $3.10349449$ suffices for a strict whole-time decrease. The present result keeps the original positions. The threshold $.01$ ppb remains open even on the retained intervals.

**The direct price.** Use the same signed material vectors and regular frames as R2654. On a radial cell take its trigonometric preconditioner $W$ of degree 16. Let $A$ and $B$ denote the R2151 and added tangents. Put
$$
 G_t=(A_t+B_t)^T(A_t+B_t),\quad
 H_t=W^T(G_t-G_0)W,\quad K=W^TG_0W-I .
$$
Compute **all** of $H_t$ together. This uses the cancellation of the original background and the new correction at each physical position.

For each piece take the $N+1$ actual clocks of R2618 with $N=4\max(8,d_{13})$. Use the R2654 subdivisions in radius and the same regular disk convention. Within each radial cell use 84 equal subdivisions in the radial cosine variable and 384 equal subdivisions of the first angular quadrant. Write $m,k$ for the largest evaluated spectral norms of $H_t,K$ on this grid in the cell. Set $r=1.266$ if the angular denominator is cleared and 1 otherwise. Then a price in absolute dimensionless units for that entire cell over the full time interval is
$$
 1.415\left(\frac{2.25r(m+8.3\cdot10^{-11})+2.1\cdot10^{-11}}{1-2.25r(k+2\cdot10^{-7})}+2.01\cdot10^{-13}\right)
     +2.01\cdot10^{-13}.
$$
The checked subtrahend in the denominator is below $.10$.

**Arithmetic at the grid.** Use R2654's 384-bit directed ingredients and the same export tests, physical control basis, polar cancellations and exact seam repair. In each of the following positive mass tests the relaxed numbers absorb summation error. A native row has mass below $3.01$ on the shoulder and $10.01$ on the disk. Its weights are nonnegative of unit sum. Each spectral control row has mass below $.081$ and the cardinal sums with the initial term cost at most 21. For the added field use $.0131$ per combined control, with absolute weight sum below seven, and $.251$ for each of the at most seven contributions to one control.

Use $3l2^{-53}$ times the absolute product sum as in R2654 for each contraction of length $l$. With $u=2^{-53}$, the native errors per entry cost at most
$$
 [3(27+6+58)+2(27+8)]10.01u < 3.9\cdot10^{-13}.
$$
The 27 here in the second parenthesis pays for absolute errors in the clock table. The other eight cover coefficient and table exports and lower-order terms. The spectral contribution costs below
$$
 [3(114+120+58)21+2(114+8\cdot21)](.081)u <1.8\cdot10^{-13}.
$$
The correction contractions of lengths $10,6,124$ cost less than $5\cdot10^{-15}$. Its exports and summing the layers at the two endpoints and initial time cost less than $10^{-13}$ by R2654. With addition of the native and spectral arrays and all higher-order terms, the total error in each entry of the actual tangent is below $8\cdot10^{-13}$. All tiny underflow charges in these finite sums fit $10^{-200}$.

The fitted coefficient mass of $W$ is below $4.82$ on the shoulder and $2.01$ on the disk. The nine-term contraction with its angular table costs below $2\cdot10^{-14}$ in Frobenius norm. Since the raw tangent has Frobenius norm below $30$, applying $W$ including final arithmetic costs less than $1.1\cdot10^{-11}$ in tangent Frobenius norm. The checked initial Gram and the same estimate first bound the true initial transformed operator norm by $1.1$. R3006 then gives an operator bound $1.11$ at all grid times. Thus the difference of the two transformed Grams costs less than $5.0\cdot10^{-11}$ including short arithmetic. For example the squared lengths and cross product sums have three terms on columns of norm below $1.12$, and the norm formula uses only sums, absolute values and a two-component Euclidean norm.

**Space and time.** In the proof only, truncate each spectral derivative entry to local degree 26 as in R2654, with entry error below $3\cdot10^{-13}$. This applies to every component of both derivative columns. Thus the transformed tangent tail has norm below $3.6\cdot10^{-12}$. The difference of the two transformed Grams incurs less than $2.1\cdot10^{-11}$ from this change. The grid reserve $8.3\cdot10^{-11}$ covers arithmetic and this change together. For the initial defect use $2\cdot10^{-7}$, enough for both the grid and the return from truncated to actual derivatives.

After the disk denominator clearing of R2654 both truncated matrices have radial and angular degrees at most $54,278$. Applying the strong Bernstein norm rule once per variable to fixed unit contractions costs
$$
 \sec(54\pi/168)\sec(278\pi/1536)<2.25 .
$$
The reflection parity extends the angular rule. Clearing the denominator costs the additional $r$. Apply this first to the initial defect, then R3006 as before to bound the actual transformed tangent, now on the whole cell. This justifies returning to the full background for $H_t$ at the same cost $2.1\cdot10^{-11}$. Division by the lower initial Gram bound proves the stated spatial estimate. Finally replace the true R2151 derivative by R2618's degree $d_{13}$ approximation on any fixed unit material vector. Its norm error is at most $1.001\cdot10^{-13}$. The actual derivative length is below $1.000001$ by R3006. The squared speed change is below $2.01\cdot10^{-13}$ each way. The polynomial time price between changes is multiplied by at most $\sec(\pi/4)<1.415$, proving the formula.

[Run 49053077033](https://github.com/Rogerhu12/math-research-public/actions/runs/49053077033) and [source](https://github.com/Rogerhu12/math-research-public/commit/f9e2ddcfbbe03a7558b08ed2740992818ebfefe9). Each interval covers 965 shoulder cells and 634 disk cells. The table rounds outwards, allowing also for arithmetic on the final bound. Report SHA-256 in table order, shoulder then disk

```
3f8a74dc536d7ed13baa3dddb159f8d5af7d1dba05415d742215e6ece18b727c
4a6b93a70c1a122a0d60b4cea08e80d776dcc166e8a3a1eaec6e0802f344b9d8
15bda130e053a8e295b8438496ff96ad78c535ecddde7e0b689ac3ee0919a856
f407b8c73a58b5c3656bbb98ee19a2df5dac6f2ef022f66a3e7efb2301afb503
d168bf3cbec7ab1e4de3016bce42306c62c957b80ced90be24117be3d2531964
f4638275ce6f0e1f5cd5e42ff95ef398cb7f7d3100c40fdfda9b9d468c72febf
9ed6f68c3190bde1d3ed8d36c9f3f4ee4dbe476a6a55d9547e773bb404a7dc17
4dc838eb2ded071c5ba80b90bfe2972dbe6d99cffe4f37826818b20374bf027d
9f3616e89c82050bb1c4315245862a1929ae5c2e3e619f8c91806b03d6e35dc4
0be123fb95987d8f1965a36481bf5b9253fb1de02919e192971920b8e21a5957
343538dce676a66477fdfa4a8f78a6b413ee257d134a546ca1f65d4de185889a
fc2e652701971f9f1a5ddb5d06d80e7456b005896de7c0b737f4b8d0fe8e89a8
97414018795430a10e5411bca4de7368876529db7bcf7af4257f237fe55b98f4
7a0b37dca3a3d969b085adf9f635ecc0e3dff06e98686c890b5e54ff9d8877c2
685a977c8848da0b1a7e84e77f453d12b0e50ba4d2aadec08bc99a20417866c0

63115fe7d878ede1f55d13c64ec5578e3eb91e258fa27a4c03221f28ae83ba49
2229366aee07aa9c0c8a95a34066f512e1f0421282878b51cc0cdb9fa2d1fec2
e22979ba7ec1d3656fa6247b1786123e68f78f45508890e6adcbd49a31a9de57
b4a2b58dfe7e56a0b65389c78718b37ee9492d652e0bf14a7ac32ee7c7e38458
bad457cefde4f915366221ed96afcc0f121bba2720c51cabfd907fb14b62e6f3
1fb5108504c53ef89e4822db06b4905a2bc285e4f03fe1ce185f811932e21859
6c003413a99a87a695431a40250b1775b64cc6f5968f9d01328be854712f15f3
e829ac5488a3232e4f14468275ad0114d5e2b6d05875e662d0f06b0763bd0dbc
ce78f8aeb99bff70f838bafb18a4cd679ba80abbc67235450baaa5c7bf338941
f47cf5e6a4af176cf5975fb1f0deab2e79f0eaefec1d9f566d0598d966537135
0b164616f1ed0368f34d432271e52c27641d12b3f503e44188bbe161a7ed8abb
47bed981897cf48cf1216da6536adc0a2adf325532da5b9b31d22a1c23e35c2e
d67164665cb7c7b72e6a5707c286a8c9d6a1dbf05a76e0aceca59b06017efbfe
d1392441cefdb3b448d6c5df6dc2e937323a1b92f54a99ef20102c6da0fcad8d
e637e9ff5ebc9b9e1e808ab36b7033e9c43e1691146a0b3a5a47107d547f3e0c
```
