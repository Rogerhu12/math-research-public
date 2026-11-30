# A material-displacement witness on an actual twofold waist inlet

Take the upper circular material inlet of the independently generated R395 twofold shoulder. Its exact spherical tangent is
\[
T(\xi)=\cos(\alpha\sin2\xi)e_\theta(\xi)+\sin(\alpha\sin2\xi)e_z,\qquad
w(\xi)=\sqrt{\cos^2(\alpha\sin2\xi)+4\alpha^2\cos^22\xi}.
\]
Its material parameter satisfies \(du=w\,d\xi/k\), with \(k\) the full mean of \(w\). The spatial curve satisfies \(d\gamma/du=(51/50)T\). Use the same horizontal and vertical center as the actual twofold inlet producer. Consider a family which carries this ring at phase \(h\) to \(R_z(h)\gamma(u-h)\), up to an arbitrary common rigid placement.

The quarter-turn of the material parameter rotates the horizontal position through ninety degrees and reverses the vertical height. Each orbit of four labels \(u+j\pi/2\) therefore has zero centroid. Write \(\rho_i,z_i\) for the radius and signed height of its first point at phase 0 and phase \(h\). In the cross covariance of these four points the horizontal block is \(\rho_0\rho_1/2\) times a planar rotation and the vertical block is \(z_0z_1\). For \(0<\alpha\le .27\), one has \(.96<w<1.14\), \(|d\xi/du-1|<.2\), and \(\xi(u)=u\) at multiples of \(\pi/4\). Consequently \(|\xi-u|<.2\pi/8\). Comparing the horizontal material derivatives with those of the circle of radius 1.02 gives a difference below .119. Antipodality then bounds the position difference by \(.119\pi/2\), and \(\rho>.83\). The centered height satisfies \(|z|\le1.02(\pi/4)\sin(.27)<.22\). This establishes \(\rho_0\rho_1/2>|z_0z_1|\).

For an orthogonal alignment of prescribed determinant \(\eta=\pm1\), the least root-mean-square error on this orbit is exactly
\[
\sqrt{(\rho_1-\rho_0)^2+(z_1-\eta z_0)^2}.
\]
Indeed both horizontal singular values exceed the vertical one. In the determinant-constrained Procrustes formula the horizontal directions can realize their polar rotation for either choice of determinant. The remaining axis has sign \(\eta\). Translation is eliminated by centering. The maximum material displacement over the whole family bounds this four-label RMS from above.

At \(h=\pi/4\), take \(u=3\pi/8\) for a proper alignment and \(u=\pi/8\) for an improper alignment. The evenness of \(z(u)\) and its reversal after a quarter-turn give a lower bound \(2|z(\pi/8)|\) in both cases. This is a bound against all Euclidean motions and depends only on the specified ring and phases. Put \(\xi_* = \xi(\pi/8)\). Then
\[
2|z(\pi/8)|=\frac{2(51/50)}{k}\int_{\xi_*}^{\pi/4} w(x)\sin(\alpha\sin2x)\,dx,
\qquad \int_0^{\xi_*}w=\tfrac12\int_0^{\pi/4}w.
\]

The integer-directed calculation uses 4,096 equal panels of the generating interval. Machin's identity and alternating arctangent bounds enclose pi. The interval sine polynomial through degree 29 includes its next-term remainder. The speed and height integrand are enclosed separately in each panel. Upper and lower cumulative arclength sums bracket the cut index for \(\xi_*\). The following lower bounds are rounded down.

| Actual inlet parameter | Material lower bound from the four-label tests |
|---|---:|
| 9/50 | .12836505 |
| 23/100 | .16287363 |
| 13/50 | .18322469 |
| 27/100 | .18994092 |

The last two rows concern the corresponding analytic inlet curves. The search started at amplitudes 9/50 and 23/100 with their actual numerical full-shoulder archives. A complete closed continuation still needs its own diameter, normal tube, fixed-metric refinement, and endpoint-image certificate. The analytic four-point result applies to the specified co-rotation of the ring. An unrestricted Cartesian update would require a new material bound for its changed positions.

Run `node scripts/3f95_strong_waist_twofold_material_orbit.cjs 4096` for the integer endpoints, in units of 10⁻²⁶. [Twofold shoulder producer](../scripts/3f95_r262_waist_twofold_shoulder.py) · [Directed orbit integral](../scripts/3f95_strong_waist_twofold_material_orbit.cjs)
