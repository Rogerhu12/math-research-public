# Actual open patches on the fixed smooth initial surface certify shear in its Hamiltonian flow

The compact initial surface is the [specified relative box-spline zero level](R940-a-fixed-relative-box-spline-regularization-defines-the-complete-smooth-nonreal-initial-metric-with-explicit-geometric-error.md). For the selected [global Hamiltonian](R940-a-cubic-compatible-hamiltonian-extends-the-actual-nonreal-disk-material-flow-across-its-fixed-complete-sphere-and-reduces-measured-shear.md), one genuine material point of that surface has instantaneous relative Gram spectral rate in **[7.4909466, 7.4909522]**. The calculation identifies 1,002 open spherical patches of the unsmoothed zero level with 431 distinct free sphere centers. It transfers a shape-operator enclosure to the corresponding fixed smooth surface and evaluates the prescribed field at 123 points. The reported interval concerns one point at time zero. Time integration and a change of physical velocity require separate calculations.

## Continuous active-cell check

Write the exact inner and outer radii as \(R_i=181/200, R_o=199/200\) and \(c=181/380\). For one exact binary free site \(a\) and a rational unit vector \(n\), put \(z=a+R_i n, y=a+(R_i+R_o)n\). In the underlying envelope minimization over probability distributions of centers, the first variation from the unit atom at \(a\) toward any other center \(b\) is proportional to \(|b-y|^2-|a-y|^2\). Its convexity makes this test sufficient for global minimality. Perturbing \(z\) by \(h\) moves \(y\) by \(h/c\). If every other center satisfies \(|b-y|>R_i+R_o+2\delta/c\), the same atom wins throughout the open ball of radius \(\delta\) about \(z\). There the actual implicit function is \((|x-a|^2-R_i^2)/(2R_i)\).

The computation takes \(\delta=10^{-6}\). It constructs exact unit normals by stereographic rational parametrization. Every proposed open patch checks the integer nearest competing free site with the designated site's index excluded. Rounding the exact binary-query and free-site positions costs at most two lattice units altogether. For the continuous native competitors it applies the registered squared-distance loss 17443805625 and the linear loss 1218 before subtracting the query rounding allowance. Each lattice unit is \(1/6553600\). The entire hard disk stays farther than \(.445+\delta\) at these centers. This last calculation includes the directed donor-point radii and full inter-node cover \(1/128+4\pi/1024\) from \(|X_P|\le1, |X_u|\le4\).

## Transfer of the two derivatives to the fixed metric

In a ball of radius \(\delta/4\) the raw signed distance equals \(|x-a|-R_i\). Radial projection remains in the larger ball, and a competing zero point outside that larger ball would be farther away. The hard protection cutoff equals one here. The fixed convolution samples only within \(5.2\cdot10^{-12}\) of its argument. The corresponding true smoothed point \(z_*\) lies on the old normal line, within \(4\cdot10^{-23}\) of \(z\).

For the spherical signed distance, \(D^2d=(I-nn^T)/|x-a|\) and \(\|D^3d\|\le3/|x-a|^2\). Averaging this formula and dividing by the norm of the averaged first derivative gives
\[
 \big\| S_*+I/R_i\big\| <10^{-10}
\]
on the true tangent space in the convention \(II=N\mathbin{\cdot}X_{ij}\). The corresponding normal error is less than \(2\cdot10^{-11}\). The proof applies in a neighborhood of each selected point, with room for the whole convolution stencil.

Here the actual Hamiltonian equals the ambient polynomial and compact radial function sum \(U\). With \(B=D^2U(z)\), \(b=Bn\), and \(v=n^TBn\), the squared spectral rate for the raw sphere is
\[
 2\bigl(\operatorname{tr} B^2-2|b|^2+v^2\bigr)-(\operatorname{tr} B-v)^2.
\]
Indeed the intrinsic Hessian contributes an isotropic multiple of \(II\) on the sphere, which cancels from the difference of its principal values. This difference is the absolute spectral rate of the Lie derivative for \(J\nabla U\). For the smooth surface the possible residual due to the anisotropic part of \(II_*\), the tangent-plane change, and the position displacement are all included. Writing \(M_j\) for the elementary bounds on the first three derivatives of \(U\), the code charges \(4(10^{-10}(M_1+M_2)+10^{-21}M_3)\), bounded by 0.000002649376. Interval arithmetic at 132 bits evaluates the binary coefficients and the exact rational point before this allowance. At this same point a separate pure normal speed \(w\) contributes at most \(4\cdot10^{-10}|w|\) to the difference of the two metric rates.

## Reproduction

The fixed witness uses free site 7851 and the unit normal numerator \((70080528384,-412045279232,-115995919539)\) over 433759894349. The calculation checked 5,500 candidates. All 1,002 positive certificates include the site, rational normal, three directed lower distance bounds and originating proposal number. The stored rows distinguish proposed mesh points from the verified smoothed points. The Python source blob is `9605148d6db0cd5b70167ef0e8452c19f19a6e4a`, the integer nearest-site backend is `1a70422fa84ea1029a04009007e29bd8cfc49dbd`, and the registered configuration is `78583bed2ec2d5eb04dd25fc0db310e11e39b474`. Run `47788215506`, job `146523633499`, returned artifact `16046665043`, 37,657 bytes, SHA-256 `8dde745c840e81a7b785017a769f46b9ca783ef3fb0f6148ec4c118e223b2fe9`. Its scientific computation took 1.155689108 seconds. The remaining cap still needs its own analysis if its shape operator is used.
