# R3107. The actual rational peak and two required changes at shared B clocks

For the **same** $Y_R$ and $g_B$ of R2874 and R3006, write $E$ for the full directional squared-speed error in ppb. Then
$$
 3.10349449<E(Y_R)<16.2.
$$
Any refinement keeping the 27 physical maps of that sequence has $E>1.88554018$. Even allowing an arbitrary rigid motion and uniform dilation at each of $.697,.703125$ while keeping the material correspondence, these two maps respectively require more than $.97761,.81878$ ppb. Thus improving the interpolation alone at the large interior peak must be accompanied by changes at the shared poses.

**True values at fixed labels.** Write $v$ in the radial and angular frame on the shoulder and the orthogonal polar coordinate frame $(\partial_r,r^{-1}\partial_\theta)$ on the disk. The entries before the last column specify binary64 numbers. The last column gives
$10^9(|dY_R(t)v|^2/g_B(v,v)-1)$ to within $10^{-8}$ ppb.

$t$ | Chart | Radius | Angle | $v$ | Signed price
---:|---|---:|---:|---|---:
.63012809 | shoulder | 1.1990819047619048 | 0 | $(-1,0)$ | 3.103494503
.697 | shoulder | 4.76837158203125e-08 | 0 | $(0,-1)$ | −1.885540198
.703125 | shoulder | 2.384185791015625e-08 | 0 | $(0,-1)$ | −1.566968647
.697 | disk | 1.1735140407639775 | 1.5707963267948966 | $(-1,-1.1382094925311451\cdot10^{-15})$ | .069683266
.703125 | disk | 1.1735140407639775 | 1.5707963267948966 | $(-1,-1.1320916682578071\cdot10^{-15})$ | .070611206

Use the actual R2151 rational background with the common B layers. The first clock uses piece 13 from $.622$ to $2/3$, the endpoint secant in displacements, and all internal fields combined with R2682's third positive denominator. The other two clocks are shared grid positions. As in R2726 use 640-bit balls. Evaluate the spectral polynomials directly and recover the first two coefficients of each local polynomial with radial scale $2^{-44}$. After summing the angular series use the displayed vector in the two actual Gram matrices. The floating-point search only proposes the labels and directions. The script bounds each final signed price within $10^{-9}$ ppb of its unrounded output.

**Consequences.** At either shared clock, let the shoulder and disk prices be $-a$ and $b$. The best single squared scale on these two tests costs $(a+b)/(2+(b-a)10^{-9})$ ppb, by equalizing the opposite errors. Moreover, keeping the maps at $.63012809$ and zero, no common metric in these labels can reach $1.5517472$ ppb. Indeed if the first row has value $c$, the fixed direction at those two times has squared lengths in ratio $1+c10^{-9}$, so the maximum cost against any one denominator is at least $c/(2+c10^{-9})$. This argument also allows any single common change of labels.

[Run 49052956350](https://github.com/Rogerhu12/math-research-public/actions/runs/49052956350) and [source](https://github.com/Rogerhu12/math-research-public/commit/4dedc89ed0e4f536c64ffb22c51264d6350bf53a). Shoulder and disk report SHA-256

```
04b1a6422441296bcad71c42e6e5a306deda103e7b597a139c312f9a2c24e7d2
746ea4b5dc8eff295a4c0b04b61bbd2aaa88924cea7aa31601feca41ca3b1981
```
