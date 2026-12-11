# R2022. Two independent hemispheres in the quarter-turn metric problem

**Numerical result.** The extra vertical movement can coexist with a large sampled registration witness, but all four tested full bodies miss the rotational metric and curvature targets.

Use [R2002](R2002-whole-sphere-redesign-with-both-regular-disks-and-a-free-radial-metric.md) and its spatial grids. Build the upper half as $U+V$ and the lower half after reflection back to the northern chart as $U-V$. In $U$ keep the original waist parity. In $V$ interchange the two waist conditions, imposing zero value and second derivative for the odd harmonics and zero first derivative for the even ones. Horizontal components have odd harmonics and height has even harmonics in both fields. This gives exactly the required parity of the two-jets across the seam. The smooth polar basis and the two rim chain rules apply separately. Use the two angular mean diagonal metrics separately and the common waist witness on the actual sum. This allows a nonzero difference in height at the two waist labels.

Apply the counterrotated quarter shift $Q$ to the old position and initialize $U=((1+r)P+(1-r)QP)/2$. For $U=(a,b,c)$ use
$$
     W=\frac{h\exp(-fc^2)}{a(0,0)^2+b(0,\pi/2)^2},\qquad
     W(-2ca,2cb,a^2-b^2)
$$
as a seed for $V$. Fit its retained modes and radial derivatives in the reversed kernel. [source.py](../scripts/r2022/source.py) gives the precise transform, weighted fit, guard weights and three stages. The registration screen uses the latitude and pole lower bounds of [R2010](R2010-three-quarter-orbits-without-an-equatorial-mirror.md). The reported ratio divides the greater sampled witness from either half by twice the greatest sampled radius of the two halves, without assuming central symmetry of the new object.

Run 48784033840 at e89a20acf4068bda0b4f44522f0948ad447ba001. Sections in table order, WORD 0, PART waist. The earlier assembly error before optimization was recorded with R2014. Section 2 accepted 51 and 57 updates, stopped the second stage on a failed descent and missed the directional differential tolerance entering the last. Keep the saved 108th state from ZIP 16523610273 with SHA256 4e81f0fbd11cf35573e621af400ab981dceccac833a3e05a7eb1c62c7462e112. In [repair.py](../scripts/r2022/repair.py) use the principal-curvature half-gap in the form
$$
 \sqrt{(a/E-H)^2+(b-Fa/E)^2/(EG-F^2)+4\cdot10^{-8}}
$$
where $a,b$ are second-form coefficients and $H$ is the mean curvature in the chosen orientation. This avoids subtracting nearly equal invariants. Resume only the third stage with the derivative check and damping in that script. Run 48785918810 at 3dcbdfdfaca8c6c82c83b1d50d349d73a7464adc, SECTION 2. Both scripts emit the executable source for the R2002 environment.

At 361 shoulder, 191 disk and 768 angular samples, the two operator peaks compare the actual Gram to the respective angular diagonal averages. The curvature column takes the larger absolute peak on either hemisphere.

| Section | Prior | $r,h,f$ | Accepted | Height difference | Ratio | North | South | Curvature |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | .88,.275,1.75 | 209 | .03757 | .201138 | .006004 | .006197 | 3.1630 |
| 1 | 0 | .49,.557,.92 | 233 | .01408 | .201590 | .006192 | .005866 | 3.3020 |
| 2 | 2 | .73,.45,1.36 | 108+108 | .15679 | .200602 | .008169 | .013642 | 3.2061 |
| 3 | 1 | .71,.452,.68 | 201 | .06483 | .201707 | .006452 | .009031 | 3.3682 |

All measured waist jet jumps are below $7\cdot10^{-10}$. The apparent ratio above .2 does not certify the continuum bound. The largest height variation here comes with the largest full operator defect. No exact rotational action or full normal tube is inferred.

Final archive ZIPs with SHA256 in table order

- 16524125732  c9be923887560bf0194020b8479913e89a0d8ac845a651f8b1769239dbdaf5ae
- 16523719566  cb90383aa1beb1fc4bb81e169e30345cb5bbebba74451b3a7277c35e941f3f74
- 16523302737  20ac2115e2df550f87a2429449acc2cd12a89193ecd3f42a9a8f1d8af0334fd7
- 16526283897  524b24d33fc05f69e110f03beb0bcbcb73de013274238143bd9efac64b787160
