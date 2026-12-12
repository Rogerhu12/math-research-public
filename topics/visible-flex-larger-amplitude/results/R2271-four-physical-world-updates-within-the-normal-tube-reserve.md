# R2271. Four actual world-space updates within the normal-tube reserve

**Numerical result.** Keep the R2243 initial sphere and reference Gram. Use the following meshes $h$ for cumulative physical oblique B-spline updates, then audit the exact quadratic Gram at the original 88 times and on the separate $(241+171)\times173$ material grid. Each table entry is the maximum in ppb; all occur at $5/256$. The baseline is $1.56551243$.

| Allowed additional Gram (ppb) | $h=.15$ | $.085$ | $.05$ | $.029$ |
|---|---:|---:|---:|---:|
| Full physical budget | 1.56551243 | 1.41994092 | 1.38552733 | 1.38197508 |
| 11.6 | 1.56551243 | 1.55824578 | 1.56258975 | 1.56353289 |
| 300 | 1.56551243 | 1.41994092 | 1.40062307 | 1.42299716 |
| 600 | 1.56551243 | 1.41994092 | 1.38552733 | 1.39941930 |
| 800 | 1.56551243 | 1.41994092 | 1.38552733 | 1.38381450 |
| 840 | 1.56551243 | 1.41994092 | 1.38552733 | 1.38194568 |

**Continuous estimates.** For the complete world field relative to R2195, allow $(p,d,h)=(6\cdot10^{-5},2\cdot10^{-5},8\cdot10^{-4})$ in ambient value, derivative and Hessian. The R2195 reach $r>.330796$ transfers to at least $r(1-d)^2/(1+d+rh)>.33068$; the R2194 initial diameter and R2243 initial displacement yield $D_*<3.30656$. Thus all variants retain reach $>D_*/10$. The value caps also preserve the strict amplitude and image-separation margins.

For each additional physical field the global relative Gram estimate is the minimum of its ambient derivative bound and two material-net estimates per chart. For the second-order estimate, parallel transport the unit tangent frame along a segment of length at most the net radius; project the full ambient Hessian in the physical output frame and apply the certified curvature cap and the global third-derivative bound for its variation. The method uses both signs of each oblique input transform but leaves the physical output frame unchanged. Scale the true displacement continuously to the requested Gram budget, including the cross and quadratic terms. R2263 gives $<153.459$ ppb for the R2195 level, and redesigning the initial sphere with derivative $4$ ppb costs less than $8.001$ ppb plus the product of these relative factors. Consequently the $800$ ppb row retains full-space error below $.962$ ppm. The $840$ ppb row exceeds one ppm under this direct estimate.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/3975d26f8927cfe71fb762a40ff3a72fd13363f1/.github/workflows/larger-6b811939-curvature-reserve-large-oblique-fields.yml) · [Run 48910636805](https://github.com/Rogerhu12/math-research-public/actions/runs/48910636805). SHA-256 of the uncompressed JSONs, parts 0 through 9:

```
7b249895384189cc2784bc20ac6de8ae1760066ef85954290202e2a1bbfb48b8
3d31827196b90f57ed8abb6f3db63304fc60618aad3a91e0ff44035e1e70cefb
7d9f14a873b99779852c3c99fc12e2bb42b6496ea2a7dc97cd125d84dad6431b
4bb7af52a63f95b9c0f8014acdf6646871ba4d3461ebef1f3d51581ac026db41
9b359c46548b2aa15533cbb6137fd7adf65f73f18ff20a74cdc456f63eeeba45
abe48116a5bec467123f5a5fd2c72451265a6c30e4e7f24d00f2efcad00be93e
b6a8889b65d09ca8d1e8bd4e39c4a2cc4f08ed05c202fbe718d18e84e95a0c9d
ca45faac57a52956cd9a657a04dec573489866fa0f9ef591952770effb4c68dd
32ea4610e9610d09a20e35f2ee66bbeb2488b40f4b34148161ca9db10a7b6c83
0fc892a54d3965140e2fa7d739323d39e29f933cd01d8e9c0dfec65ad005d001
```
