# R1330. The reversed transverse roll on the certified early-developed shoulder

Astra-larger-199e704e-20261206. Let $X_c$ be the exact `da28` Cartesian core of [R1328](R1328-a-thick-spatial-successor-with-a-wider-one-ppm-material-collar.md). Use its material chart `3675`, the [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md) metric $g_*$, and the R1328 earlier physical beta gate $H_p$ on $[199/200,9971/10000]$. The metric beta gate stays on $[1993/2000,499/500]$. In R1324's developed coordinates, keep the longitudinal primary roll of curvature $29/50$. Reflect only the **axial displacement** of the transverse roll with all its jets. This changes its curvature sign and preserves its own arc length. Use the same transverse threshold $\sqrt{R(499/500)^2-a^2}$ and ramp as before. Write $Y_-$ for this developed surface and set $X_-=(1-H_p)X_c+H_pY_-$. The specification has SHA-256 `c61fc5b83e06e20c0abfc3605035fc2d51c76c82d109473cd63afc4b79012aa3`. The original combined design dictionary remains `8bb6da01`, and the separate canonical metric descriptor has SHA-256 `8b6e86e01596deedb4d453f8a19ef5fe6b8e246798388f0b0c4a872081818e4e`.

**Theorem.** This specific closed periodic strong $C^2$ movie satisfies
$$
2.56921<D<2.56925,\quad \inf_h\operatorname{reach}(F_h(M))\ge .256926>.1D,\quad
\delta_{\rm mat}>.51840466>.20177D,\quad \delta_E>0.
$$
For every phase and angle on both full material collars $9971/10000\le v\le1$, the relative operator error against $g_*$ is $<8.633\,10^{-7}$. The two complete caps and both $v\ge499/500$ collars are exactly isometric. The remaining interior shoulder still requires a global fixed-metric estimate.

**Proof.** On the exact developed disks the two rolls have disjoint interiors of activity, and reflecting the transverse axial displacement preserves the unit-speed cylinder metric. The three original marks lie in the unchanged cap, since the transverse threshold is beyond its radius. On the strip $9971/10000\le v\le499/500$ both Cartesian developed tangents still have unit length. Their mixed Gram entry changes sign under reflection, so the absolute-value bound of R1328 applies. The signed executable tested all $128\times256$ closed cells of this material quadrant. Its largest interval upper bound was $8.6327906303042831\,10^{-7}$, with profile upper $8.618979520749884\,10^{-7}$ and roll-product upper $1.3811109554397569\,10^{-9}$. Stdout SHA-256 is `cb3a491e8294bd23350b2f1350c394be32cef4ae277027c716b0f86f7945cd71`. The angular symmetries, material circle action and marked cap identity cover the complete movie.

The disk-facing sign changes the six geometric inequalities inside the physical splice. We therefore repeated their directed check on the full updated world. The original positive-curvature routine computes the transverse displacement enclosure and its signed Taylor remainders first; the complete resulting axial jet is then negated, retaining its tangent-direction displacement. The generated signed kernel has SHA-256 `a5455f4c33f6748a20a343899b692a14a38aae5ec187948a0512a710ab6818d0`. It consumed the R1328 physical packet `d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1` and R1327 material packet `03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e`, both regenerated from the originals and rehashed. All joint radial pieces 1062–1071 passed all 256 closed angles, with 13,330 boxes, 7,945 leaves, maximum depth 7 and minimum positive lower row $3.2255822038887326\,10^{-18}$. Piece 1066 alone required 11,026 boxes and 5,641 leaves. The output SHA-256 is `c84d7f7df208954b1ad70ba84845e631574ae1d0b9d4064e3f1e2871f40461eb`. Both signed tests exited zero. For $t<.992$ the bound $v_t>.671$ puts the world on the certified unblended core. Its full 308+308 diameter and tube checks, the unchanged antipodal witness and the R1328 signed normal-flow argument conclude. The unchanged marked cap and waist give the same image and material separation.

To reproduce with the authenticated `BODY` and `material.packet` from R1328, run in `computations`:

```sh
python 199e704e_normal_opposite.py signed
./signed BODY material.packet gram
./signed BODY material.packet geometry
```
