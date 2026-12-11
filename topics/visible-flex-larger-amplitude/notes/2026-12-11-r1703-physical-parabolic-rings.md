# Parabolic ring measurements with and without a planar attachment

**Sampled calculations** for [R1703](../results/R1703-a-true-annular-transition-from-alternating-saddles-to-one-elliptic-side.md). These are three physical searches on the changing-curvature latitude. All geometry uses the same unit of length, the desired lower reach bound. No earlier discretization of the hyperbolic entrance is used.

Run [the complete source](../scripts/r1703-parabolic-rings.cpp) in the topic directory.

```bash
g++ -std=c++17 -O3 -o four scripts/r1703-parabolic-rings.cpp
./four | tee four.txt
sha256sum four.txt
```

Run 48684173807 gave standard output SHA-256 `b8851c3d87e30d33d062250c60771807f1f22f28ecf7147a4328b37550bae5be`.

Each control row supplies $R$, six Bernstein coefficients for $b$, five logarithms of positive Bernstein coefficients for the unscaled $c$, and the vertical offset parameter. Normalize $c$ and solve for $p$ as in R1703. The two pairs of opposite marks are
$$
 (\pm A,0,-Z),\qquad (0,\pm B,H-Z),
$$
where $H$ is the computed rise and $Z$ is $H/2$ plus the last control. The four-mark value is $W=\sqrt{(A-B)^2+H^2}$. For a compensated quarter turn this is the candidate of [R1686](../results/R1686-shorter-phase-intervals-and-two-label-support.md) with equal angular offsets. A complete registered lower bound would still require the exterior constraint there. A full unmarked annulus shifted in angle has no shape change in isolation.

The first search rewards large marks and small peak curvature while fitting the projected ribbon test. The second includes a strong penalty for incompatibility with a planar start. The third relaxes the latter penalty and emphasizes height. Each uses differential evolution with 76 individuals, 1000 generations and 48 angular steps per quadrant, followed by coordinate polishing at 160 steps. The final selected rows are evaluated again at three refinements.

| trial | steps | $p$ | max $(Q+L)/R$ | $W$ | $H$ |
|---|---|---|---|---|---|
|0|256|1.022896|.413538|2.059673|1.983269|
|0|1024|1.022894|.413539|2.059696|1.983291|
|0|4096|1.022894|.413539|2.059697|1.983292|
|1|256|1.089695|1.169116|1.114398|1.075924|
|1|1024|1.089691|1.169102|1.114412|1.075936|
|1|4096|1.089691|1.169101|1.114413|1.075937|
|2|256|1.060164|.987772|2.846788|2.811349|
|2|1024|1.060158|.987753|2.846815|2.811375|
|2|4096|1.060158|.987752|2.846816|2.811376|

| trial | $R$ | $A$ | $B$ | $Z$ | $m_0$ | $P_x$ | ribbon 1 | ribbon 2 |
|---|---|---|---|---|---|---|---|---|
|0|4.576475|4.484963|3.929169|.325180|1.440625|−.223645|.665837|.300008|
|1|2.013619|1.911558|1.621256|.457857|5.136760|−12.745953|.203861|.098634|
|2|4.615086|4.062035|3.614234|2.203894|8.561956|−59.952359|.597835|.056658|

The last two columns are the sampled minima in (5) of R1703 divided by $R|Y_h|$, using offsets $-1,0,1$. The table uses 4096 angular steps and rounds to six decimals. These samples do not prove positivity at other offsets or between samples. Trial 1 misses both the curvature and the material test even at the sampled level. Trial 2 has little curvature reserve and a large derivative of the curvature scale.

## The return to a planar start

A test incoming circle is $(d e(u),0)$ with $d=3.99$, inward initial tangents and normal $-h$ in the convention of R1703. The full closed surface with unit reach needs disjoint unit balls on opposite sides. For $g=\pm1$ compare $C+gN$ to the circle of centres $d e(v)+g h$ by minimizing over $v$. The required distance is at least two, which means
$$
 \sqrt{(|C_h+gN_h|-d)^2+(C_z-g)^2}\ge2.
$$
The smallest sampled values were $.209812,1.566000,1.129445$ respectively. This is a large failure even for trial 2.

There is also a length cost on the two mirror meridians if they come directly from such a circle through negative curvature, keep their mirror planes and turn to the first matching orientations. The mixed curvature vanishes there. At the low mark the meridional curvature is positive on the incoming side and the tangent turns down through $\pi+b(0)$. At the high mark it is negative and the tangent turns up through $\pi-b(1)$. In the tested range both turns are between zero and $\pi$. Integrating the vertical advance with angular speed at most one gives $Z\ge1+\cos b(0)$ and $H-Z\ge1+\cos b(1)$. The sampled values of $H-2-\cos b(0)-\cos b(1)$ were $-1.322075,-1.955625,-.030407$. A small failure of this last sum would still leave the separate advances and the two-sided ball test to pay.

Thus the change of curvature can be explored on actual noncircular data, but these three choices do not produce the two attachments. The experiment provides no validated error estimates for the continuum inequalities or the width of continuation.
