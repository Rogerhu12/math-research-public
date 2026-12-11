# R1938. Cartesian shoulders with a prescribed numerical Dirichlet rim and full inversion conditions

**Numerical failure.** This is a different boundary problem from [R1934](R1934-off-grid-curvature-and-integrated-gram-at-the-true-mirrors.md). The trial cap is removed. We use the developed high-order height solution on the R1878 disk as numerical boundary data. The controlled jet is the one from a single interpolated position trace and two radial traces. There is a measurable difference between their derivatives and the six uncorrected numerical traces. This distinction matters even before seeking a small metric error.

## Affine subspace of spatial positions

Put $X=3.2$, $u=x/X$, $w=u-1$. Use the position $P$, $x$ derivative $U$, and $xx$ derivative $A$ at the rim. Subtract the mean of $P$ and project each trace to the mirror subspace (the $y$ component odd, the other two even). Use the three periodic interpolants on 257 equidistant angles. The particular position is
$$
  u^3[(1-3w+6w^2)P+X(w-3w^2)U+\tfrac12 X^2w^2 A].
$$
It vanishes to second order at the waist. Its values and first two $x$ derivatives at $X$ are the prescribed traces. Add Fourier terms up to $M$ with radial Chebyshev polynomials through degree $D$. For each harmonic require both radial derivatives zero at $X$, and value zero there except for a constant translation. At the waist impose value and second derivative zero in each even harmonic and first derivative zero in each odd harmonic. Then reflection by $(x,q)\mapsto(-x,q+\pi)$ and ambient inversion gives a $C^2$ waist, including the mixed derivative. Differentiating this one ansatz supplies **all** spatial jets and all three Gram rows. There are no additional rim penalty weights.

Take the null space of these linear conditions and condition its columns by a weighted QR decomposition applied to the value and first and second derivative matrices, with respective factors $m+.1$, $1$ and $.006$ in mode $m$. Initialize by a single rotation about the mirror normal aligning the R1934 derivatives at $X$ by least squares. Project the old position and both first derivatives into the new affine space with weights $.6,1,1$. Optimize the three actual normalized Gram errors with residual $e\sqrt{1+(e/.001)^2}$, both signs of actual principal curvature with softplus threshold 2.936, slope 142 and weight .10, and the prescribed physical half chord with weight .75.

## Reproduction and checks

Run 48767249247, WORD=0, PART=waist, SECTION 0–3. Use [the Cartesian program](../scripts/r1938/coupled.py), [the height lookup](../scripts/r1938/cap_rim.py), and the fixed_dirichlet_cap.py member of [the Dirichlet source](../scripts/r1856/fixed-dirichlet-cap-source.json) with the actual_endpoints.py and directed_geometry.py dependencies of R1910 and its pinned libraries. The program restores each R1934 section once and reads the high order holonomy-cap.npz in artifact 16506048369, ZIP SHA256 5063c269ad48b4c10b6e00a8fc867953856c8ae363521baab88d4671a7e96815. The height uses 13 time nodes and orders 23,36. The development uses $d=2.9430145053315812\cdot10^{-6}$ and the shoulder target uses $2.94301450533\cdot10^{-6}$. These are floating representatives. Neither the height nor the rounded boost is asserted to be the exact solution.

Sections 0–2 have $(D,M)=(22,18)$ with $47\times61$ fit points and 36 new steps. Section 3 has $(29,25)$ with $61\times82$ and 45 new steps. Each fit includes both mirrors. Every requested step was accepted. At differential step $10^{-8}$ the discrepancies were below $2\cdot10^{-8}$. Each initial state is checked on $93\times228$ and each final state on $165\times412$ over the full circumference. The table gives absolute maxima, including the larger of the two principal magnitudes.

| Section | Phase | Half chord | Radial | Mixed | Angular | Maximum curvature |
|---|---|---|---|---|---|---|
| 0 | 1/2 | .99990032 | .00468433 | .00498062 | .00499061 | 3.23443 |
| 1 | 1/8 | 1.24920093 | .00523695 | .00515370 | .00452615 | 3.36857 |
| 2 | 1/24 | 1.30444191 | .00222880 | .00195148 | .00166428 | 3.39998 |
| 3 | 1/2 | 1.00010113 | .00445565 | .00438798 | .00425514 | 3.30233 |

The inversion errors over the six jets are below $2\cdot10^{-11}$. At half phase the uncorrected developed turn misses $2\pi$ by about $1.71\cdot10^{-7}$ and a horizontal period component reaches $2.48\cdot10^{-7}$. Against the six separate returned traces after removing a common translation, the actual fitted rim has position error about $1.24\cdot10^{-7}$ but angular and second angular errors about $7.02\cdot10^{-6}$ and $.000277$. Thus differentiating the periodized position and separately interpolating a returned angular derivative are not interchangeable. The interior errors reach far outside the rim. These failures do not prove an obstruction for unrestricted spatial fields, or even for all finite orders of this fixed-trace approach.

Uncommitted output archives by section with SHA256

- 16513047516  3fda4a799da4f71b5a79af47f80d92e0d21d7d03c174fe668f33d00ed1ee9fc5
- 16512503192  49b757e7e1cab0233740e9858c22f1ac966e5e150279a5ca5b52c5f2c42d2294
- 16513082511  23e99f56633930aa0c7f4197942c6e7a3a2305148c467d663e6e884cf62c303a
- 16512972773  5e47a0db2d5db27722449c429d3140df9e2bfd7ca7515502ca807894e3ebccc1
