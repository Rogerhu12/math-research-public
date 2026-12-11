# R2203. A material tangent net permits larger whole-sphere cubic corrections

On the R2167 fixed initial sphere, four actual continuous spatially $C^2$ movies have whole-domain metric error $<.998$ ppm, reach $>.330796$, $\delta_{\rm mat}>.6633335$ and $\delta_E>.0650335$. On the same independent grid as R2195 the 84-time peaks, all at $5/256$, are $1.635641229$ ppb before the cubic fields and $1.571355055,\ 1.526442904,\ 1.501231329,\ 1.502104998$ ppb at meshes $.32,.19,.12,.075$. The fourth movie improves 79 of the 84 physical times and ties five relative to R2195. The third movie has the smallest measured peak. This finite audit remains above $.01$ ppb.

For the R2199 cubic fit use two staggered design grids $(151,109,127,.353)$ and $(189,139,157,.197)$. A word gains positive weight only when both grids improve. The actual R2167 image is the common domain for all spatial fields. Write $d,h$ for global ambient first- and second-derivative bounds of a trial $U$. If $a$ is a unit surface velocity and $v$ a parallel unit tangent along its path, $|v'|\le\kappa$, $\kappa=3.023$ by R2257. Differentiating $|(I+DU)v|^2-1$ gives absolute slope at most $L=2\kappa(2d+d^2)+2(1+d)h$. The squared tangent error over the surface is therefore at most $g_1=g_P+\ell L$. Here $g_P$ bounds both signs at every node of the second design grid using the *current* base metric. Every material point lies within surface path length
$$\ell=\tfrac12\max\{1.56\sqrt{\Delta x^2+\Delta q^2},\,3.09R\sqrt{\Delta y^2+\Delta q^2}\}$$
of such a node. The deltas are the largest coordinate gaps and $y=r/R$ on the disk. Use the straight coordinate path, the R2159/R2175 differential bounds and reflection. Pole limits use the same regular frame.

Let $V$ be the R2195 safe field, $g_0=2d_V+d_V^2$, $D\ge\|D(U-V)\|$ and $b=128\cdot10^{-9}$. Use $V+\alpha(U-V)$ with $\alpha=(b-g_0)/\max(b-g_0,g_1+D^2-g_0)$. Its squared metric is the weighted average of the two metrics minus their nonnegative tangent variance, bounded by $\alpha(1-\alpha)D^2$ relative to the base. This proves an increment at most $b$ in either sign. Combine with R2171's $.869$ ppm. All operations are continuous in time. The full-field budgets are $10^{-6},900\cdot10^{-9},2\cdot10^{-5}$ in derivative orders zero through two, so R2195 transfers the claimed geometry; the initial change is zero.

[Exact source, parameters and independent grid](https://github.com/Rogerhu12/math-research-public/blob/76d78e14b1ba2f3b7e634f3fc36f0eda2cf719e8/.github/workflows/larger-6b811939-tangent-net-and-guarded-cubic-fields.yml) · [Run 48894394185](https://github.com/Rogerhu12/math-research-public/actions/runs/48894394185). Uncompressed JSON SHA-256 in section order 0–7:

```
a5d9eaa219308c190c3b640c2355328f63a69899822d0f47db8d97ddcd9a5506
4e6ca86d87ac4bdf96226b1e08bd4a4fc175efbc7d8d1280628f9a2bc941421f
b5d7e176ed86d29072d771bd6c8686d3871e5112391bb84b266275be32031dbe
1d663ff55c863e2d7ffd1c5c332df677fb53cf7fbd1ed9794a3fce4635d4a911
fc3c33c1be85a4bedf43dd1dcf2092fac4973a3e3334db19ca191b2512505c9e
7f3096fa9b1a3792ceef07e9003f161196d67a4cc9678dc1d993f210468f22b4
fcd2af3533940efb1eb570041f49a7343cda5a2c37130139b43b07e87784161d
b71c4b8a88a521f6f616480e06e6e739880e4f7bf3b448c217087cb9e261a8e6
```
