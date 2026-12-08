# A fixed polar metric can enforce a strictly positive defect for every smooth exterior

Let a smooth marked disk have a fixed connected open subdisk \(D\) containing its pole \(o\). The entire intrinsic metric on \(D\) is fixed. The exterior, the outer boundary, and their metric can vary. Normalize the Dirichlet Green potential \(u\) by the positive outward flux \(2\pi\) in absolute value. For regular levels put
\[
 J=\int\left[
 \left(\int_{u=t}|\nabla u|\,d\ell\right)
 \left(\int_{u=t}|\nabla u|^{-1}\,d\ell\right)
 -\left(\int_{u=t}d\ell\right)^2\right]dt .
\]
Each integrand is nonnegative. Assume there is a point \(p\in D\setminus\{o\}\) on an open smooth part of the fixed metric at which \(dK\wedge d|\nabla K|^2\ne0\). Then **the infimum of \(J\) over all smooth disk exteriors is strictly positive**. The lower bound can depend on the fixed interior \(D\). It makes no quantitative assertion about the values of \(J\) on polygonal meshes.

Choose a smaller simply connected material disk with compact closure in \(D\) containing both \(p,o\). Fix its conformal coordinate on the unit disk with \(o=0\). For any proposed sequence of larger disks let \(f_n\) be the restriction to this fixed chart of their conformal disk maps taking \(o\) to zero. The normalized maps \(f_n/f_n'(0)\) are schlicht functions with derivative one at zero. The distortion theorem and compactness for normalized univalent functions give a subsequence convergent on compact subsets, with all derivatives, to a univalent \(f\) with \(f'(0)=1\). The corresponding potentials \(-\log |f_n/f_n'(0)|\) differ from their original Green functions by constants. Integration across all levels is invariant under these translations. All gradients here are taken in the *same fixed* smooth material metric.

In a small rectangle about \(p\), the pair \(v=-\log |f|\), \(w=\arg f\) gives regular coordinates. On any smaller closed product rectangle these same nearby normalized coordinates for \(f_n\) have smooth inverses converging in \(C^1\). On each common level use only the short arc with \(w\) in this smaller fixed interval. The defect of the whole level is at least that arc's defect: partitioning a level into two pieces gives the two separate defects plus a nonnegative cross term by Cauchy–Schwarz. The arc integrals converge uniformly on a compact \(v\)-interval. If \(J_n\to0\), the limit has equality on every such arc. Then \(|\nabla v|\) is constant along each of those arcs. In \((v,w)\) the fixed metric is \(|\nabla v|^{-2}(dv^2+dw^2)\), with coefficient depending only on \(v\). The nonzero Killing field \(\partial_w\) annihilates both \(K\) and \(|\nabla K|^2\), contradicting the two independent covectors at \(p\). This also proves the assertion when different exteriors have no uniform geometric bounds. The proof uses compactness on the fixed subdisk and does not exchange arbitrary boundary data or assume global \(C^2\) compactness.

## The literal Enneper transition

For the [two registered polar disks](R940-two-true-radial-Enneper-polar-disks-fit-a-complete-broad-carrier-with-a-protected-common-normal-tube.md), write \(\zeta=x+iz\), \(\rho=|\zeta|\). The true planar horizontal coordinates are \(\zeta-\bar\zeta^3/7500\). In \(1/10<\rho<6/25\) the vertical coordinate relative to the top is
\[
 \big[1-10t^3+15t^4-6t^5\big]
 \left[-13/10000+(x^2-z^2)/50\right],\qquad t=(\rho-1/10)/(7/50).
\]
At \(x=16/125,\ z=12/125,\ \rho=4/25\) every Taylor coefficient through order four is rational. Reduce the ordinary Taylor coefficients modulo the prime 10007. If \(E,G,F\) denote the two diagonal and the off-diagonal metric coefficients, \(\Delta=EG-F^2\), and \(L,M,N\) are the second derivatives contracted with the *unnormalized* cross product of the two tangents, then
\[
 K=(LN-M^2)/\Delta^2,\qquad Q=|\nabla K|^2=(G K_x^2-2F K_xK_z+E K_z^2)/\Delta .
\]
The resulting residues are \(\Delta=415,\ K=4725,\ K_x=5346,\ K_z=1520,\ Q=4730,\ Q_x=2633,\ Q_z=5831\); consequently \(K_xQ_z-K_zQ_x=1361\bmod10007\). In particular every inverse in this calculation is legal, and the true rational determinant is nonzero. [Reproducible finite-field Taylor certificate](../scripts/r940_verify_the_curvature_registration_of_the_actual_soft_Enneper_polar_connector.js).

This retires attempts to obtain \(J\to0\) by changing only the outer annulus while fixing this transition as an open material metric. Both the .10 polar disk and its complete radial metric are compatible with a circle action. The obstruction lies strictly outside that disk. Future compact polar inputs may prescribe that genuine disk, with the whole joining region available to change. The two-sided thickness, marked motion, exact equal-length meridians and previously measured whole-body decreases hold for those particular complete geometries.

## A verified discrete whole-field pressure before releasing the transition

On each triangle let \(a\le b\le c\) be its potential values, \(A\) the area, \(g=|\nabla u|\), and \(T\) the tent function equal to zero at \(a,c\) and one at \(b\). Its length on level \(t\) equals \(\ell T(t)\), \(\ell=2Ag/(c-a)\). If \(L,F,B\) are the total level length, flux and inverse-speed integral, differentiating \(\int(FB-L^2)\) gives the weights \(W_\ell=gB+F/g-2L,\ W_g=B-F/g^2\). Integrate these against \(T\), the two linear tents on each side, and its moving endpoints. All integrands are polynomial through degree two on the stored intervals. Maximal dyadic subintervals and nonnegative endpoint weights avoid subtracting nearby large antiderivatives. After assembling the nodal potential load, a single transposed Dirichlet solve supplies the physical vertex loads. Every free degenerate triangle interval at a repeated vertex level was checked in both meshes; the observed count was zero. World translations and rotations have zero work to \(1.9\,10^{-13}\); dilation gives \(2J\) to \(1.5\,10^{-14}\).

Twelve independent smooth support directions were priced in the real material annulus. The first mesh selected a single normalized combination, retained on the second. In the variable \(q=(y-a)/(b-a)\) each height profile is \([4q(1-q)]_+^5\) on its own interval of width .96, extended by zero on both sides. The angular factors are \(\sin^2(2\theta)\cos(2m\theta)/4,\ 0\le m\le3\). All axial supports and derivatives at the mirror feet remain fixed. The sum of absolute coefficients is one. At amplitude .00012, the angular perturbation of \(h+h_{\theta\theta}\) has norm at most \(.00012(17+.25)<.00208\), below the original contribution \(a_{\rm core}/\kappa-a_{\rm core}R>.2(.01868)>.00373\) on the supports. The new \(h_{yy}\) is at most .530 there: each original sectional support is at most \(1-.32\cos^2\theta\), \(w''=.530\) throughout this height range and its allocations are nonnegative. The added term is at most \(.00012(40/.96^2)\cos^2\theta<.0053\cos^2\theta\). The unchanged axis supports thus bound the complete convex sections by the same Cartesian boxes. The two real nearby objects have the same strict tube, diameter, hard caps and exact equal meridians.

| Vertices | Original \(J\) | Actual positive step | Actual negative step | Adjoint slope | Independent central difference |
|---:|---:|---:|---:|---:|---:|
| 135169 | 10.4886295449 | 10.4885526833 | 10.4887064065 | −.6405134675 | −.6405134956 |
| 483841 | 10.1813115016 | 10.1812345126 | 10.1813884903 | −.6415734917 | −.6415734014 |

[Complete source](../scripts/r940_transpose_the_exact_all_levels_of_one_physical_hemisphere_green_function_and_apply_its_global_shape_pressure.py), blob `e5d2a7fe2f1d6f88bd1ffad04442a827946b5aad`. Run 47982542802, job 147195046580, artifact 16132044050, 18889939 bytes, SHA-256 `beca1f3c10008fcbe2693522eee765f76d755b2490c0a8ba3e1c8c9dc01bdb79`. It contains every world vertex load, the two adjoint solutions, the true Dirichlet loads, and the independent perturbed-body prices.
