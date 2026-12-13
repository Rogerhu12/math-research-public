# R3246. Twelve accurate poses on the last two B refinements

On the same $g_B$, insert the **same fourteenth prescribed positive position** at $e=5/8$ on the last two levels of R3234. The new position has whole-sphere price below $1/130$ ppb. Exactly twelve of the fourteen now have price below $.01$ ppb, also on relative neighborhoods. As before, the other two clocks are $.972,1$.

Keep the first five levels of that chain. The two new whole-time maxima in ppb satisfy
$$
 12.19>M_R>3.10349449,\qquad 1.20<M_*<1.424.
$$
In particular all six strict global decreases remain. All seven levels retain the thirteen R3234 positions. The extra position is on the last two only. Both new motions are continuous into spatial $C^2$ and retain the same endpoints, displacement bounds, embeddings and reach above $.3307>.1D_0$ on the whole time interval. The old thirteen-position version still has the smaller certified upper bound of R3275.

## Physical position and two comparisons

Use the three common B layers of R2718 and the $(434,284,83)$ third-level addition at $e$. Add the new $(1229,768,92)$ Cartesian increment on the stored knots from [Run 49062890636 source](https://github.com/Rogerhu12/math-research-public/commit/fdd66799db26dfbe5029aebc04867e1ac635d7a1), part 1, to form $Z$. This is the second of its two positive positions. Use artifact 16609780297 for the preceding addition, with its exact state digest in the verification source. Use R2546 at the sewing and polar sets. The training method follows the R2634 fit on the specified new clocks. Only the resulting dyadic coefficients are used in the proofs.

Apply the R2658 polarized integer convolution test with multiplier $130\cdot10^9$ and the R2778 curvature test at $k=3.02378$ to $Z$. The denominator for the metric is the actual B initial Gram throughout. The columns give counts and strict lower margins.

Chart | Gram cells | Both signs | Curvature cells | Scaled stretch | Both curvature signs
---|---:|---:|---:|---:|---:
Shoulder | 1234 | .00003291 | 1234 | .21783 | .00001228
Disk | 802 | .00003784 | 815 | .81784 | .42728

For $D_R=Z-Y_R(e)$ with the original R3006 motion, take the exact cubic cardinal coefficients of the three common layers at $e$, subtract the piece 13 endpoint secants, and subtract the rational degree-sixteen interpolant of its interior vectors. This uses the same cosine cardinal functions, positive denominator and time convention as R3179. Combine the fields on their joint radial partition. Use R3134 for the absolute jets and R3090 for $g_B-M_0(dD_R)^T dD_R$, including the regular polar limit. Both tests pass. The first three columns after the count are upper bounds in regular frames using Euclidean combination of the first derivative columns and summing the two second derivative charges.

Chart | Cells | Position | First | Second | $M_0$ at least
---|---:|---:|---:|---:|---:
Shoulder | 1234 | .00000420 | .000105 | .00407 | $3\cdot10^8$
Disk | 812 | .000000240 | .00000675 | .00491 | $1.5\cdot10^{11}$

Here the differential inequality uses the full initial Gram and separate integer convolutions for the difference field. The absolute first derivative column alone would give a considerably worse estimate on a unit material vector.

For $D_*=Z-Y_*(e)$ add the R3179 correction bounds to this table. Thus for $g_B(v,v)=1$
$$
 10^9 |dD_R(v)|^2< 3.34,\qquad
 10^9 |dD_*(v)|^2\le(\sqrt{10/3}+\sqrt{.057})^2<4.28 .
$$
Both differences have first and second jet norms below $.000108,.009$ in the table frames.

## Joining without a change of clock

In the local construction take $Y$ to be the old thirteen-position motion on either level. It agrees with $Y_R$ or $Y_*$ on $|t-e|\le10^{-4}$. Write $D$ for the corresponding difference and set $C=1.67$ or $2.14$ respectively. Use $m(t)$ as in R3230, now centered at $e$, and put
$$
 s=(1-10^4|t-e|)_+(1-10^{16}m(t))_+,\qquad
 \widehat Y(t)=\frac{Y(t)+sD}{\sqrt{1-10^{-9}Cs(1-s)}}.
$$
All other prescribed clocks and the R3107 witness at $.63012809$ are untouched. The vector $D$ is constant in time. At $e$ the result is $Z$.

On this support $Y(t)+D$ has price below $.008$ since its first jet differs from that of $Z$ by at most $10^{-16}$ in the regular frames. The R3230 allowance with this smaller cutoff is below $.000002$ ppb. For $A$ the old true maximum on the **entire** movie, R3234 gives the bound
$$
 \frac{A(1-s)+.008s+Cs(1-s)}{1-10^{-9}Cs(1-s)} .
$$
For $Y_R$ this is at most $A$, since $A>3.10349449$ and $A<12.19$. For $Y_*$ insert $A=1.348765$ as an upper bound by R3275. The maximum is bounded above by
$$
 \frac{1.348765+(2.14+.008-1.348765)^2/(4\cdot2.14)}{.999999999}<1.424.
$$
The lower witness on 13 in R3179 exceeds $1.204$ ppb. Even if it lies in the open set $s>0$, move it to an endpoint of its component, keeping the material direction. The old differential changes by at most $2\cdot10^{-16}$ in the regular frames by the triangle inequality through $e$. The change costs less than $.000004$ ppb, and the new motion equals the old there.

## Curvature with an intrinsic tangent estimate

Freeze first at $e$ and ignore the similarity. The two frozen endpoints pass the signs at $3.02378$ by R3006, R3179 and the table. The Hessian bound $400$ in R3179 can be increased to $401$ for this segment. Write $U$ for a segment differential. The norm of $dD$ on a unit direction for $U^T U$ is below $.000066$. Indeed the corresponding $g_B$ norm is below $\sqrt{4.28\cdot10^{-9}}$ and the stretch of $U$ relative to $g_B$ is at least $\sqrt{1-12.19\cdot10^{-9}}-\sqrt{4.28\cdot10^{-9}}$. Hence the ordinary stretch is above $.20$ by R2159 and R2506.

In the normal differentiation of R2830 we may use $r=.000066$ in place of $p/b$. Differentiating $n^TU=0$ once gives $|n'|\le r$ using the inverse of $U$ on its image. A second differentiation gives a tangential part of size at most $2r^2$, and the normal part is $-|n'|^2 n$. For either sign the loss, including the R3230 live allowance, is therefore below
$$
 \frac{2(3.02378)(.000108)^2+2r(.009)+3(401)r^2}{8}
 +3\cdot10^{-8}<.000001 .
$$
The increase of $k$ by $.00010$ more than pays this at live stretch above $.199$. For the global comparison with R2151 add the table, the R3179 new-field bounds and the live allowances to the R2742 bounds. The position and two chart differential bounds stay below $.00039,.00783,.00834$ respectively throughout the segment. Hence the R2694 normal difference is below $.035$ and the support reduction applies. The similarity preserves the embedding and never decreases reach.

## Reproduction

[Run 49080054882 source](https://github.com/Rogerhu12/math-research-public/commit/e3de672e420d5aef52a73eec0c414a5c18d69eb5) parts 0 and 1 check the physical Gram and curvature. [Run 49072711483 source](https://github.com/Rogerhu12/math-research-public/commit/0aea02710d6f10079f121c769328ec5ba96aaf60) parts 2 and 3 check the chord. The state SHA-256 from part 1 of the fit, the two combined reports and the two chord reports in order are

    5a956aea0d74b3eb2b9ef2f7dcb75232b5905c855d85bf1994cec83f936d1125
    c9a308233232cce30c968a42a1e74a7fe919a99fb371ec0d16490dd81791152a
    69e1bc9f8c44260efa0cd6e702c8f6cd54ea317377c6d382122c264171379eb4
    1b00122c9263def3da52011d4a3d9a527d145049f54cc0e3458baf90f189b777
    6ffe4f590e9dd76a387f92a8e9b0b481db855cda09855b405c6dd610c568dae6
