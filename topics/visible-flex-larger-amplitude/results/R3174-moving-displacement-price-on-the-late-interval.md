# R3174. A physical displacement through the largest observed R3143 late interval

**Continuous metric bound.** Keep the actual R2698 initial sphere and its metric $g'$. On the complete piece 21, from the stored $.856$ to $.916$, the following modification of R3143 has peak in **$(4.03,7.80)$ ppb**, including all directions of the material sphere. At **each** of these times it reduces the error of the untransported $Y_R(t)$ on this same metric by more than $121.65$ ppb, by R3071. This compares positions with the original material correspondence. It is a different motion from the prescribed fits of R3161.

## Exact map

Let $Y=Y_R$, $P$ the exact R2151 position and $W$ the R2698 initial field. Use the 53-clock first full update of R3143, state digest there, with the precise row selection below. Take the not-a-knot cubic interpolant of these corrections in physical time, sample at the nine degree-eight cosine extrema mapped to the interval, and fix the two endpoints and the midpoint exactly to the stored vectors. Interpret the resulting binary64 array as exact. Let $D$ be its degree-eight polynomial interpolant at the mathematical extrema. The positions are
$$
 Z(t)=Y(t)+W+D(t).
$$
Here $D$ acts through the $(102,69,44)$ space with grading $.76$. This rule extends across all 26 pieces by using degree sixteen on pieces 8 and 13 and eight elsewhere. Thus $Z(0)$ is the original R2698 map, and shared endpoints and every midpoint are exact. Only the present interval is certified here. In particular the in-between polynomial differs from R3143's piecewise cubic.

[Run 49068405693 source](https://github.com/Rogerhu12/math-research-public/commit/e1522d13342639fbb83d0649ca79fe0e8e4f7552), parts 0 and 1 through the completed SURFACE_SLAB for 21. Choose `controls[:,0,1]`. The array of shape $(9,23496)$ has SHA-256
`6f7f1a4666336faef3c56bfb3bf4f0dd29d1d248ae51611fbabffd88b4e532a6`. The subsequent piece 8 did not pass the separate clock mass assertion, so neither failed job is used beyond the complete first interval. Report SHA-256 for that interval in chart order

```
058b04e87521fc0af1adc9ea3514497fa43d78a59c9d282a88130f29d79605e6
0140ecce474717f2f0f97c8482a6f084e406ca51a4adeb6b28698344353ae184
```

## Space and time

Use the R3111 signed Gram kernel, with $Z$ in place of $Y$, the exact fixed $g'$ at zero and the fitted angular matrix denoted by $V$. The new spline columns enter the tangent **before** either square. Use 88 radial cosine intervals per cell, 384 equal angular intervals per quadrant, and 140 cosine intervals in time. The 19 correction columns include the reference column. Their largest absolute weight sum is below 5.42. Write $m$ for the largest measured norm of $V^T(G_t-g')V$ in ppb, $k$ for the measured defect of $V^T g' V$ from identity.

Chart | Cells | $m$ | $k$ below | Native mass below | Correction mass below | Spectral sum below | Frame mass below
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 1109 | $(4.17675,4.17676)$ | .01341 | 1.90 | .000422 | .007624 | 4.67
Disk | 731 | $(.14105,.14106)$ | .02138 | 7.23 | .01229 | .021896 | 1.56

In the R3111 arithmetic use $u=2^{-53}$, the same native and spectral bounds $3.9\cdot10^{-13},1.8\cdot10^{-13}$ per entry. The remaining correction contractions now have lengths $19,6,132$, costing below $3(19+6+132)7(.0131)u$. The initial and two endpoint columns have at most eight contributions each before cancellation of the tangent modes. They have weights of total modulus at most one at any test, with the other columns single fields. Charge $8(12)(.251)u$ for sums and exports before cancellation, $2(19+8\cdot7)(.0131)u$ for weights and tables. With final addition errors the total raw entry allowance of $8\cdot10^{-13}$ still holds. Underflow is covered as in R2654.

The raw Frobenius bound of 30 gives transformed tangent error below $1.1\cdot10^{-11}$ as in R3111. Here one can bound both transformed operator norms directly from the measured Gram defect and difference: the computed initial Gram differs from identity by less than $.022$, the other Gram differs from that by less than $5\cdot10^{-9}$, and the three-term kernel operations on raw norms below 30 and frame norms below 5 cost less than $10^{-9}$ even before using this improvement. Thus the true norms at the nodes are below $1.11$. The $5\cdot10^{-11}$ R3111 arithmetic bound on the Gram difference applies, with room in $.08$ ppb. In particular the actual nodal price at the shoulder maximum exceeds
$$
 (4.17675-.08)/(1+.01341+2\cdot10^{-7})>4.03 .
$$

Apply R3203 with degree 22 for the mixed spectral term and 32 for its square. The non-spectral tangent has Frobenius bound 5 or 19 by the table. Thus the same $.002$ ppb reserve covers approximation each way, also for the frame defect in the original units. The degrees of the matrix polynomials are bounded by $32,278$ on the shoulder, $34,278$ after denominator clearing on the disk. The extra columns have angular degree at most 87. The product of the two secants of R3203 is below $1.414$ on the shoulder and $1.45$ on the disk. Use $b=1.414,1.45(1.266)$ respectively, including the disk radial ratio.

R2618 uses degree 29 on this interval. Between the two changes of background the squared speed therefore has degree at most 58 with time norming factor $\sec(58\pi/280)<1.262$. The approximation on a $g'$-unit vector has error below $1.002\cdot10^{-13}$ using R2818 on the initial metric. At all time nodes the spatial bound first gives length below $1.000001$. The following time bound on the polynomial likewise gives length below $1.000001$ before undoing the replacement.

The resulting bound in ppb is
$$
 1.262\left(\frac{b(m+.08)+.002}{1-b(k+2\cdot10^{-7})}+.000202\right)+.000202
 <\begin{cases}7.80&\text{shoulder},\\ .55&\text{disk}.\end{cases}
$$
The full-time geometry and connections to the two high-accuracy endpoint fits require additional tests.
