# Two complete physical layouts of the cropped initial rolling sphere

The reference is the [closed rolling sphere at phase 261125/262144](../results/R940-a-small-certified-change-of-initial-time-gives-the-complete-area-preserving-rolling-spheres-a-global-radial-reference-and-an-exact-product-collar.md). Its smoothing radius is fixed at (10^{-9}). The actual cylinder and its original arclength parametrization extend through the computational rim (y=0.30) with an open collar to (y=0.38).

Each layout covers the upper wall, the full normal arc between the cylindrical and spherical constraints, and the entire spherical roof above the inner planar disk. The scanline rule for the disk pairs successive intersections of the inner curve at each quadrature height. Each point has a local graph over its true orthonormal tangent plane, a second chart over the unit sphere centered at ((0,0,2.68487)), and a positive surface-area weight. The outward convention is (II_{ij}=-N\cdot X_{ij}). In the physical chart the first derivatives are orthonormal and the second derivatives are normal.

The initial implementation stopped before evaluating any layout because a six-term interpolation of the tangent missed an independent original-source sample by nearly (10^{-6}). The registered implementation integrates a sixteen-term Chebyshev representation of the actual tangent on each piece and differentiates the same position polynomial. Against three independent nodes on every subinterval the largest position, velocity and acceleration discrepancies were below (4.5\times10^{-15},5.3\times10^{-15},3.45\times10^{-10}), respectively. The driver checks the small speed defect as well. The constructor without the interpolation parameter uses the original meridian oracle directly. The normal curvature on the lifted edge uses its actual speed (a\sqrt{1+m^2}), where (a=1-r\kappa). In particular (k_n=(\kappa U\cdot n +m' n_y)/(a(1+m^2))).

The isotropic kernel has second moment (3\epsilon^2/17). Away from the seam the sphere convolution is exactly obtained from (|p-c|+\epsilon^2/(17|p-c|)). At the other points the code integrates physical Hessians of the signed distance against the nonnegative kernel. Directional Taylor integrals give the value and gradient correction without subtracting nearly identical values divided by powers of (epsilon). At six stations on each interface, both chart expressions gave the same physical two-jet within (8.89\times10^{-16}) at kernel orders 2, 4 and 6. This last comparison tests agreement of two formulas at the same integration order. It gives no uniform integration error for the Hessian in the seam layer.

| Layout | Wall | Normal arc | Roof | Upper area |
| --- | ---: | ---: | ---: | ---: |
| First | 832 | 208 | 222 | 146.3791339212 |
| Second | 2,124 | 531 | 1,071 | 146.7205329221 |
| Independent raw integrals | | | | 146.7468461336 |

The independent component estimates are 70.1090594160, 54.9693890601 and 21.6683976575. They use arclength integration on the wall, analytic integration in the normal angle and a boundary Green formula for the spherical roof. The remaining finite quadrature discrepancy is visible. The maximum observed physical-frame orthogonality error was (6.7\times10^{-16}). The fixed axis marks have arclengths (.024,4.724,12.664,7.964). Their original and terminal Cartesian positions, the complete (y=.30) rim and all six complete patch records were retained.

The small smoothing scale also gives a uniform first-order comparison on the common radial material chart. In the distance tube the Hessian bound is (1/(r-2\epsilon)). Kernel symmetry gives (|s-d|\le3\epsilon^2/[34(r-2\epsilon)]) and (|Ds-Dd|\le\sqrt{3/17}\epsilon/(r-2\epsilon)). With the relative cutoff and the displacement along the ray this changes the unit normal by less than (.423\epsilon). The incoming normal has radial cosine larger than (.03514581/(4.989+.43633)>.00647). If the corresponding raw vector is (V), the true smoothed vector is
\[
 (\tilde\rho/\rho)\left[V-u(\tilde n\cdot V)/(\tilde n\cdot u)\right].
\]
The two material Gram forms differ relatively by less than (1.32\times10^{-7}). The physical solver can use the smoothed reference directly and refine its fixed-kernel evaluation. The comparison provides no smoothing-uniform transfer of second derivatives.

Run 47731417504, job 146341430626, scientific time 8.833004998 s. Artifact 16021846633, 1,339,076 bytes, SHA256 `97738ee06f5a27ed294db4adab4a5e5d67e92a9ed6ad0f09c7e5deee0cb0dfe2`. Source `356e83a777260868528fd0b3fc2c03bf926d77fe`, driver `7a797347ac2a523f68c00c6f39abdb6bcc8f30c6`, configuration `1d5444590a01d549af6b8cbd16cd4f7734bc3022`. A separate fixed-mark upper-path check for this particular initial and terminal pair is underway.
