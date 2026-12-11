# R2030. Finite quintic closed motions with a full relative operator test

**Proved matching and numerical tests.** The worst sampled generalized eigenvalue on both polynomial reconstructions exceeds 247 ppm. It occurs in a different part of the shoulder and at a different time than the maximum individual entry reported for the original field in R2018. The design must account for the mixed initial form even when testing a diagonal direction after a coordinate change.

## Spatial reconstruction

Use the first field of [R2018](R2018-free-opposite-chords-with-the-true-initial-form-on-a-rational-sphere.md), archive 16522367202, ZIP SHA256 d8797fe1576b7f2ce6295b57dc593e584dcfb170ce6a85eb4f746adcd15232b3. Keep its nine time nodes and its denominator. For $N$ cells and radial chart length $b$ use
$$
       r_i=b(v_i-.58\sin(2\pi v_i)/(2\pi)),\qquad v_i=i/N .
$$
The shoulder has $b=3.2$ and the disk $b=R$ from R1942, using the physical radius, increasing from pole to rim. At the nine times extract the radius jets of orders zero, one and two through angular order 14 by 64-point Fourier analysis. The three position coordinates have cosine, sine and cosine dependence respectively. All analytical seeds have angular order at most three. The resulting *new* field is the two-jet quintic Hermite interpolant on each cell, using the rational time weights of R1998 on the stored jets.

At the waist set values and second derivatives of even frequencies and first derivatives of odd frequencies to zero. This gives the extension by central inversion and material half-turn through second order. At the center set the order $j$ derivative to zero for $m>j$ or $j-m$ odd. The degree-two Taylor polynomial is therefore Cartesian and the remaining terms $r^l e^{imq}$, $l\ge3$, have vanishing two-jet limit there. At the other common endpoint use the disk data $V$ and set the three shoulder data exactly to
$$
                 V,\quad r' V_r,\quad (r')^2V_{rr}+r''V_r ,
$$
with the recorded seam derivatives. In the mathematical interpretation use this relation as the definition, computing the products exactly. The stored floating evaluations can be overwritten from the common data. The changes in knot data before time interpolation were below $3\cdot10^{-13}$ in the floating reconstruction. Every condition is linear and the same for all times, hence the entire motion is strongly continuous in spatial $C^2$. This makes no assertion that its initial metric equals that of the old nonpolynomial field.

## Applying the phase grid

Use [R2026](R2026-a-rational-phase-grid-for-the-full-space-time-relative-gram-operator.md) with $d=16$ in time. The spectral factor of the denominator squared can be formed from the outside roots for the denominator itself, using that factor twice. The measured phase residuals were below $1.1\cdot10^{-14}$. In the radial variable use $n_r+1$ extrema including both ends. Use $n_q$ equally spaced angles, evaluating the mirror half with both ends. In the first disk cell use $(P_r,P_q/r)$ with exact division at zero. In subsequent disk cells multiply both these columns by the physical radius divided by the cell's fixed mean sample radius. This preserves the generalized eigenvalues, and makes the two columns polynomials of degree at most five. For the conditioning test take the diagonal means of the initial tensor over the cell grid as the entries of the constant comparison matrix. The two unscaled secant arguments in space are $5\pi/n_r,28\pi/n_q$.

For $\Delta=g_t-g_0$, the measured operator error is
$$
        |s|+\sqrt{s^2-\det\Delta/\det g_0},\qquad
        2s=\operatorname{tr}(g_0^{-1}\Delta).
$$
Multiply each cell peak by its own three factors, including $\sec(\pi/(2L))$ in time. All cells meet the numerical positivity and angle hypotheses of the comparison. The extensions in the table are floating-point evaluations of the proved bounds, without directed control of arithmetic or of the computed roots and phase inversions.

Run 48785832410 at f3cd8dad1f3e10c404ec32ad9368885b141b5447. Use [the script expansion](../scripts/r2030/source.py) with R2018 dependencies, SECTION 0 and 1. The configurations $(N_x,N_y,L,n_q,n_r)$ are $(108,60,6,384,32)$ and $(173,91,7,448,35)$.

| Section | Chart | Max $\sqrt{b/a}$ of R2026 | Peak in ppm | Extended in ppm | Peak absolute curvature | Min weighted support |
|---|---|---|---|---|---|---|
| 0 | Shoulder | 2.662 | 247.33 | 782.71 | 2.98478 | .29765 |
| 0 | Disk | 2.959 | 37.31 | 56.66 | 2.96560 | .12758 |
| 1 | Shoulder | 2.537 | 247.66 | 542.36 | 2.98486 | .29765 |
| 1 | Disk | 2.771 | 37.34 | 50.35 | 2.96568 | .12758 |

The sampled spectral peaks are near $(t,x,q)=(.44,1.12,2.64)$. Weighted support uses $(P-.33185 N)\cdot WN$, $W=\operatorname{diag}(1,1,.12)$. Both motions have sampled initial diameter below 3.30500 and final diameter above 3.60550. The marked half-chords start at 1.36711697 and end at .70211755. The last two columns, diameters and half-chords are sampled diagnostics. The secants for the Gram do not certify the normal tube. The two independent spatial fits already miss the metric target at actual nodes. Their comparison is not a convergence test on a fixed input.

Uncommitted archives with ZIP SHA256

- 16522856693  6be703ad1974d72dd9eb329fa81ea975d0720251ae92ff72a0dab451834f6fc0
- 16522831495  39a2e9bfa95943115ed450003995dd9cb9520a25d491e0a4c26ef72e66120a4e
