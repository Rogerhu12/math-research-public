# R2217. Both principal curvatures on the entire waist throughout the redesigned motion

On the byte-pinned R2142 realization of the R2138 initial design, both principal curvatures on the full waist circle satisfy $|\kappa|<3.022$ for all physical times. This is a bound on the complete angular and temporal continuum of that circle. The remaining spatial region, and the global reach, require additional estimates.

## Reflecting waist

Use the shoulder coordinate $r$ starting at the waist and its angular coordinate $q$. At $r=0$ write
$$
 F_r=(0,0,A),\quad F_q=(B,C,0),\quad
 (F_{rr})_{xy}=(D,E),\quad (F_{qq})_{xy}=(G,H).
$$
The waist reflection makes the mixed second fundamental coefficient zero and the tangent rows orthogonal. Writing $b=(B^2+C^2)^{1/2}$, the two absolute principal curvatures are
$$
 \frac{|CD-BE|}{A^2b},\qquad \frac{|CG-BH|}{b^3}.
$$
The denominator tests also give $A\ne0$, $b>0$ on each certified box. The two vertical mirrors cover the rest of the circle by reflection of the studied quadrant.

Use all three verified spectral basis arrays from the R2151 geometry archive. Multiply their exact dyadic entries by the actual initial, 16 later, or 97 fine position words in rational arithmetic. For odd shoulder modes the Hermite repair changes only the disallowed first radial derivative at the waist. For even modes it changes only the disallowed value and second derivative there. None of the seven retained entries above uses a changed waist jet. The seam at the opposite end does not affect their values because the correction preserves the specified lower-end jets.

## Uniform enclosure

On an original time slab let $D_t$ denote the degree-at-most-137 product of the original degree-25 positive Bernstein denominator and the two cleared barycentric denominators of the 17- and 97-node time representations. These denominators use the actual stored binary nodes and alternating endpoint-halved weights. The R2151 denominator bounds and positive original weights give $D_t>0$ throughout. Each of the seven jets multiplied by $D_t$ has time degree at most 137 and angular Fourier order at most 57.

Use the cosine time variable $\theta$ in the affine cosine parametrization of each physical slab. At its 138 Lobatto points, compute the homogeneous time weights with 280-bit Arb enclosures. Multiply by the actual, exactly contracted waist data and apply the endpoint-weighted cosine transform in Arb. This gives ball enclosures for every coefficient $a_{km}$ in the time cosine and angular sine/cosine representation. The denominator coefficients are treated in the same way. For a box of half-widths $h_t,h_q$ centered in $(\theta,q)$, the change of any one homogeneous jet from its center value is at most
$$
 h_t\sum_{k,m}k|a_{km}|+h_q\sum_{k,m}m|a_{km}|.
$$
Bound the center values by the coefficient and trigonometric midpoint sums. Every conversion from an Arb ball to binary64 explicitly checks the absolute allowance $10^{-14}(1+|a|)$. The implementation uses the larger $2\times10^{-14}$ coefficient inflation in the derivative sums. It adds $1.001\times10^{-14}\cdot138\cdot58+10^{-11}(1+\sum|a|)$ in the seven center enclosures. The two ordinary dot products contain at most 138 and 58 terms, with binary64 unit roundoff below $1.12\times10^{-16}$. The allowances cover the rounded trigonometric table, multiplication, summation and final field evaluation. The scalar denominator, Euclidean norm and crossed products have separate outward allowances displayed in the source.

Apply the waist formulas to the enclosures of the homogeneous jets, multiplying each curvature quotient by $|D_t|$ once. Start with 128 cosine-time intervals and 64 angular intervals. Subdivide a rectangle into four equal children whenever either curvature upper bound reaches 3.022. The largest accepted upper value below is rounded upward.

| Physical interval | Rectangles tested | Unresolved | Upper bound for both absolute curvatures |
|---|---:|---:|---:|
| $[0,1/4]$ | 9,532 | 0 | 3.021852742 |
| $[1/4,3/4]$ | 25,700 | 0 | 3.021049990 |
| $[3/4,1]$ | 219,804 | 0 | 3.021999361 |

## Reproduction

[Run 48871986246](https://github.com/Rogerhu12/math-research-public/actions/runs/48871986246). Restore the [two script fragments](../notes/r2217-185.json). The matrix archive is the one with internal SHA-256 `244d228fa488a0916809c4bc3fa90e51de36609ea71279b5443eb98f0492b668` and ordered basis digest `3d4125773d6d8ce92c58809c041351878c0237f6e37af302093acb9c85d4a616`. The final fine position state has SHA-256 `49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4`.

| Slab | Job | Artifact | ZIP SHA-256 |
|---:|---:|---:|---|
| 0 | 150290640580 | 16566844175 | `5a409cbf80ba6e93f81d9cdfb6e87d8f8dacffe8df759fad865e631aeb181283` |
| 1 | 150290641157 | 16567542200 | `cbdb22f1b8b78218820e9b9a9a10ea6593a95a17386a5cf4af31ea2efea3f57a` |
| 2 | 150290641115 | 16567559610 | `64b68d483c2190123caf1959e36b41637f3026350d54be29c8dd8b771e95ec5d` |
