# R3421. A physical material direction in the surviving middle interval

The R3389 movie has actual R2698 supremum above $.96194903298462$ ppb. Together with R3381 this places it in
$$
 (.96194903298462,\ 1.0187)\ \text{ppb}.
$$

[Run 49232039804](https://github.com/Rogerhu12/math-research-public/actions/runs/49232039804). Use the shoulder at the following exact binary64 labels
$$
 t=.6457222628105795,\qquad \phi=.7520782413139202,\qquad
 x=-.619093949309834.
$$
Here the physical radial coordinate is $(1+x)u_1/2$ with $u_1$ the first positive knot of the joint partition of the native shoulder and the reference and current correction splines. The knot satisfies $|u_1-.0025185277058494566|<10^{-15}$. Time is strictly interior to the R3405 range. Phase indices $996,991,1001$ and the neighboring angular labels were used only for discovery. The run prints the cumulative maximum after each phase. The first phase already attains that maximum.

At this label form the two tangent columns by exact local polynomial translation and Fourier differentiation. Include the rational time weights, all corrected spectral fields of R2151, the piece 13 columns of R3179 and the displacement of R3362. Apply the same evaluation to the R2698 initial map. Let $g$ be its Gram, $G$ the current Gram, $B=10^9(G-g)$ and
$$
 a=\frac{g_{11}B_{22}-2g_{12}B_{12}+g_{22}B_{11}}{2\det g},
 \qquad d=\sqrt{a^2-\det B/\det g}.
$$
The 640-bit balls give
$$
 .46662401585378489<a<.46662401585378490,\quad
 .49532501713084128<d<.49532501713084129 .
$$
Hence the larger generalized eigenvalue $a+d$ belongs to $(.96194903298462,.96194903298463)$. The ranking column subtracts $10^{-10}$ after conversion to binary64. The stated enclosure uses the two balls before this subtraction. No spatial or temporal norm extension is needed.

Report SHA-256

    721ce442da75312ccb97c7a17ecc823ab05a9557b6a545de716b14151bf40508
